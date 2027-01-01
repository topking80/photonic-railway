"""Pre-night allocation study. No hardware control."""
from study import BAT,RFC,S1,NIGHT,cycle,save

def plan(label,heat=.5,store=1,load=1,aux=0):
    # Retain the largest possible fraction of both stores after the
    # 50% routine battery allocation becomes insufficient.
    need=S1*load+aux*NIGHT/1000
    fuel=RFC*store
    def capacity(x):
        return x*(BAT+fuel)+min(x*fuel*heat*(1/.55-1),.05*NIGHT)
    routine,_=cycle(label,heat,.5,store=store,load=load,aux=aux)
    if routine["unmet_night"]<=1e-8:
        routine.update(action="ROUTINE",full_store_margin_kwh=capacity(1)-need)
        return routine
    lo,hi=.5,1.
    for _ in range(48):
        x=(lo+hi)/2
        if capacity(x)<need: lo=x
        else: hi=x
    row,_=cycle(label,heat,hi,store=store,load=load,aux=aux)
    row['full_store_margin_kwh']=capacity(1)-need
    row['action']='SHORT' if row['unmet_night']>1e-7 else 'RESERVE' if hi>.50000001 else 'ROUTINE'
    return row

if __name__=='__main__':
    save('reserve.csv',[plan('nominal'),plan('partial',.25),plan('zero',0),
        plan('zero_plus_3W',0,aux=3),plan('half_RFC',store=.5),
        plan('offline',0,0),plan('growth',load=1.1)])
