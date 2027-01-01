"""PR-POWER-002 Rev J0 candidate: reproducible energy-screening model.

Non-flight, no hardware ratings or pressure-system sizing. The 37.463 kWh base
survival case and the 1.4 kW x 336 h emergency module are distinct requirements.
Efficiency is a common electrical input-to-delivered-output energy boundary,
including conversion, storage and system auxiliaries; do not subtract these twice.
"""
from pathlib import Path
import argparse
import csv
import json
from math import isfinite

def finite_nonnegative(v, name):
    if not isinstance(v, (int, float)) or not isfinite(v) or v < 0:
        raise ValueError(f'{name} must be finite and nonnegative')
    return float(v)

def fraction(v, name):
    v=finite_nonnegative(v,name)
    if not 0 < v <= 1:
        raise ValueError(f'{name} must be in (0,1]')
    return v

def delivered_energy(continuous_kw, dark_hours, peak_kw=0, peak_minutes=0, peak_events=0):
    """Peak is total load, so add only the incremental energy above continuous."""
    c=finite_nonnegative(continuous_kw,'continuous_kw')
    h=finite_nonnegative(dark_hours,'dark_hours')
    p=finite_nonnegative(peak_kw,'peak_kw')
    m=finite_nonnegative(peak_minutes,'peak_minutes')
    n=finite_nonnegative(peak_events,'peak_events')
    if n != int(n) or n*m/60 > h:
        raise ValueError('peak events must be whole, nonoverlapping, and fit in outage')
    if n and p<c:
        raise ValueError('peak load cannot be less than continuous load')
    return c*h + n*max(0,p-c)*m/60

def target_capacity(delivered_kwh, reserve_fraction, usable_fraction):
    e=finite_nonnegative(delivered_kwh,'delivered_kwh')
    r=finite_nonnegative(reserve_fraction,'reserve_fraction')
    if r>1:
        raise ValueError('reserve_fraction > 1 is outside this screening model')
    u=fraction(usable_fraction,'usable_fraction')
    return e*(1+r), e*(1+r)/u

def required_input(delivered_kwh, rte):
    return finite_nonnegative(delivered_kwh,'delivered_kwh')/fraction(rte,'rte')

def recharge_mean_kw(delivered_kwh, rte, available_hours):
    h=finite_nonnegative(available_hours,'available_hours')
    if h==0: raise ValueError('no recharge window: HOLD, not zero array size')
    return required_input(delivered_kwh,rte)/h

def margin(capacity, required):
    c=finite_nonnegative(capacity,'capacity')
    r=finite_nonnegative(required,'required')
    if r==0: raise ValueError('required energy must be positive for margin')
    return c/r-1.0

def phase_gate(available_usable_kwh, demand_kwh, reserve_fraction, recharge_verified, interfaces_verified):
    """Concept gate, NOT flight/control software. Unknowns cannot return PASS."""
    if any(v is None for v in (available_usable_kwh,demand_kwh,recharge_verified,interfaces_verified)):
        return 'HOLD: missing verified phase inputs'
    available_usable_kwh=finite_nonnegative(available_usable_kwh,'available_usable_kwh')
    target,_=target_capacity(demand_kwh,reserve_fraction,1)
    if target<=0: return 'HOLD: missing positive demand'
    if available_usable_kwh<target: return 'HOLD: reserve deficit'
    if recharge_verified is not True or interfaces_verified is not True:
        return 'HOLD: recharge or interface evidence absent'
    return 'SCREEN PASS: energy gate only; independent review required'

def generate(cfg, output):
    output.mkdir(parents=True,exist_ok=True)
    s=cfg['survival']; e=cfg['emergency']
    r=cfg['proposed_reserve_fraction']; u=cfg['illustrative_nominal_to_usable_fraction']
    baseline=cfg['baseline_round_trip_efficiency']
    cases=[
      ('SURVIVAL_TIER',s['required_load_energy_kwh'],'Rev 2.23 repository README, published load energy'),
      ('EMERGENCY_14D_NO_PEAK',delivered_energy(e['continuous_kw'],e['dark_hours']),'Rev I continuous net output; separate scope'),
      ('EMERGENCY_14D_ONE_PEAK',delivered_energy(e['continuous_kw'],e['dark_hours'],e['peak_kw'],e['assumed_peak_minutes'],e['illustrative_peak_events']),'Rev I continuous + one assumed incremental peak; recurrence unknown')]
    with (output/'scenarios.csv').open('w',newline='') as f:
        w=csv.writer(f); w.writerow(['case','load_energy_kwh','rte','recharge_for_consumed_energy_kwh','recharge_saving_vs_313_pct','proposed_reserve_usable_kwh','nominal_if_80pct_usable_kwh','recharge_if_full_reserve_used_kwh','scope'])
        for name,demand,source in cases:
            target,nominal=target_capacity(demand,r,u)
            for eta in cfg['screened_round_trip_efficiencies']:
                w.writerow([name,f'{demand:.6f}',eta,f'{required_input(demand,eta):.6f}',f'{(1-baseline/eta)*100:.6f}',f'{target:.6f}',f'{nominal:.6f}',f'{required_input(target,eta):.6f}',source])
    with (output/'recharge_windows.csv').open('w',newline='') as f:
        w=csv.writer(f); w.writerow(['case','rte','available_charge_hours','mean_net_surplus_kw_for_consumed_energy','mean_net_surplus_kw_if_full_reserve_used'])
        for name,demand,_ in cases:
            t,_=target_capacity(demand,r,u)
            for eta in cfg['screened_round_trip_efficiencies']:
                for h in cfg['recharge_window_hours']:
                    w.writerow([name,eta,h,f'{recharge_mean_kw(demand,eta,h):.6f}',f'{recharge_mean_kw(t,eta,h):.6f}'])
    with (output/'routing_example.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['route','delivered_kwh','illustrative_net_efficiency','input_kwh'])
        v=cfg['illustrative_shifted_noncritical_energy_kwh']
        for n,eta in [('direct_daylight',cfg['illustrative_direct_path_efficiency']),('buffer_battery',cfg['illustrative_battery_round_trip_efficiency']),('rfc_baseline',baseline),('rfc_candidate',0.40)]:
            w.writerow([n,v,eta,f'{required_input(v,eta):.6f}'])
    with (output/'phase_gate.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['case','current_published_margin_pct','result','reason'])
        w.writerow(['O-147 early survival',s['early_phase_margin_fraction']*100,phase_gate(None,None,r,None,None),'reported early deficit; phase-specific denominator and verified available energy unavailable'])
        w.writerow(['SURVIVAL 40 kWh',f"{margin(s['published_capacity_kwh'],s['required_load_energy_kwh'])*100:.6f}",phase_gate(s['published_capacity_kwh'],s['required_load_energy_kwh'],r,False,False),'conditional 40 kWh usable; does not meet proposed reserve; not same scope as O-147'])
        w.writerow(['Emergency Rev I','','HOLD: unverified capacity and peak recurrence','installed mass, EOL usable capacity, charge window, peak profile and interfaces unknown'])
    print('Generated screening tables; no flight acceptance.')
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,default=Path(__file__).with_name('inputs.json'))
    p.add_argument('--output',type=Path,default=Path(__file__).with_name('results'))
    a=p.parse_args(); generate(json.loads(a.inputs.read_text()),a.output)
if __name__=='__main__': main()
