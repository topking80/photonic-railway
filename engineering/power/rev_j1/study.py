"""J1 energy accounting. Run with Python 3.10+ in this directory."""
import csv
from math import isclose
from pathlib import Path
ROOT=Path(__file__).parent
NIGHT=354.4
BAT=22.4 # L01 6.4 + BB1 16 usable
RFC=40
# Infer pre-recovery heat demand from the rounded 1.38% S1 margin, p851.
S1=62.4/1.0138
def save(name,rows):
    with (ROOT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows([{k:round(v,6) if isinstance(v,float) else v for k,v in r.items()} for r in rows])

def cycle(label,heat=.5,budget=.5,rte=.313,solar=1,store=1,hours=240,load=1,aux=0):
    """Steady co-dispatch in 0.4 h intervals. All energies at delivered bus."""
    assert 0<=heat<=1 and 0<=budget<=1 and 0<rte<=1 and 0<=solar<=1 and 0<=store<=1 and hours>0 and load>0 and aux>=0
    demand=S1*load+aux*NIGHT/1000
    gain=heat*(1/.55-1)
    # Conservative heat sink ceiling inferred from S1 no-heat .030 W minus
    # non-droid loads and droid keep-alive. 50 W is intentionally restrictive.
    cap=.050*NIGHT
    b=min(BAT*budget,demand)
    f=min(RFC*store,max((demand-b)/(1+gain),demand-b-cap))
    recovered=min(f*gain,cap)
    unmet=max(0,demand-b-f-recovered)
    charge=b/.90+f/rte
    surplus=9.35*solar-5.55
    battery,cell=BAT,RFC*store
    trace=[]
    for i in range(886):
        battery-=b/886
        cell-=f/886
        trace.append(dict(case=label,h=(i+1)*.4,battery=battery,cell=cell,unmet_night=unmet*(i+1)/886))
    assert isclose(BAT+RFC*store-battery-cell+recovered+unmet,demand,abs_tol=1e-8)
    for j in range(hours):
        available=max(0,surplus)
        add=min(BAT-battery,available*.9)
        battery+=add
        cell+=min(RFC*store-cell,max(0,available-add/.9)*rte)
        trace.append(dict(case=label,h=NIGHT+j+1,battery=battery,cell=cell,unmet_night=unmet))
    deficit=max(0,-surplus)*hours
    gap=max(0,charge-max(0,surplus)*hours)
    return dict(case=label,kappa=heat,battery_limit=budget,rte=rte,solar_fraction=solar,rfc_fraction=store,day_h=hours,load_factor=load,extra_W=aux,night_before_heat=demand,battery_out=b,rfc_out=f,heat_credit=recovered,unmet_night=unmet,recharge_input=charge,day_load_gap=deficit,recharge_input_gap=gap,end_battery=battery,end_rfc=cell,screen='SHORT' if max(unmet,gap,deficit)>1e-7 else 'BALANCED'),trace

def run():
    cases={'reference':{},'no_heat':dict(heat=0),'no_heat_emergency':dict(heat=0,budget=1),'half_RFC':dict(store=.5),'RFC_offline':dict(store=0,budget=1,heat=0),'solar_65':dict(solar=.65),'solar_60':dict(solar=.6),'one_of_two_equal_feeds':dict(solar=.5),'load_plus_10':dict(load=1.1),'aux_10W':dict(aux=10),'partial_heat':dict(heat=.25),'staged_370':dict(rte=.370),'full_battery':dict(budget=1),'short_day':dict(hours=24)}
    results=[]; traces=[]
    for key,kw in cases.items():
        row,trace=cycle(key,**kw)
        results.append(row)
        traces.extend(trace)
    save('cases.csv',results)
    save('trace.csv',traces)
    save('trade.csv',[cycle(f'{k}-{b}-{e}',heat=k,budget=b,rte=e)[0] for k in [0,.25,.5] for b in [.25,.5,.75,1] for e in [.313,.336,.370,.393,.413]])
    states=[]
    for tag,w,area,fc in [('L02',61.8,5.2,0),('L03_original',92.5,14.7,0),('L03_power_first',71.8,5.2,40),('L04_both',102.5,14.7,40)]:
        for eps in [.02,.03]:
            power=w+(eps-.02)*5.670374419e-8*area*(233**4-100**4)
            need=power*NIGHT/1000
            states.append(dict(state=tag,epsilon=eps,watts=power,night_kwh=need,available=BAT+fc,margin_pct=100*((BAT+fc)/need-1),gap_kwh=max(0,need-BAT-fc),operational_margin_pct=100*(BAT/(w*.12)-1)))
    save('sequence.csv',states)
if __name__=='__main__':run()
