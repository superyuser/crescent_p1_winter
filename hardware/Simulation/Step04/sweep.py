"""Crescent Step 04. Standard-library DC screens, no assumed battery equivalent circuit.
Edit parts or uncertainty budgets below for a supplier's guaranteed parameters.
All generated CSVs are in the directory containing this script. Python 3.9+.
"""
from pathlib import Path
from itertools import product
from math import log,exp
import csv
folder=Path(__file__).resolve().parent
# ohms in kOhms in this file. 1e-3 * current in microamps times kOhm gives volts.
sets={'A6.3B':(2000,510,120,120),'R24-only-180k':(2000,180,120,120),
      '2M2-220k':(2200,220,120,120),'A6.3B-T':(2200,200,120,120)}
modes={'reference':(.01,.045,.000,.5),'stress':(.015,.100,.005,.5),'one_sided':(.015,.100,.005,1.)}
# 'one_sided' means charge trip shift up to a full width in the adverse direction.
# It bounds edge sensitivity only. Do not interpret it as a single comparator's loop.
edges=['cold_stop','cold_release','hot_stop','hot_release']
sign=(1,-1,-1,1)
I=(36.5,39.5); R25k=(9.9,10.1); B=(3435*.99,3435*1.01)
def T(r,r25=10,b=3435):
 return 1/(1/298.15+log(r/r25)/b)-273.15
def R(t,r25=10,b=3435):
 return r25*exp(b*(1/(273.15+t)-1/298.15))
def ref(p,v,pin):
 a,b,c,d=p
 return v*(c+d+(b if pin<2 else 0))/(a+b+c+d)
def evaluate(vals,edge,index):
 a,b,c,d,v,e,h,i,r25,beta=vals
 u=ref((a,b,c,d),v,edge)+e+sign[edge]*h*index
 r=1000*u/i
 return T(r,r25,beta),r,u
def run(network,mode,key):
 tol,rail,extra,hf=modes[mode]
 parts=sets[network]
 args=[(r*(1-tol),r*(1+tol)) for r in parts]+[(3-rail,3+rail),(-.008-extra,.008+extra),(.003,.025),I,R25k,B]
 nominal=evaluate((*parts,3.,0.,.01,38,10,3435),key,.5)
 corners=[(evaluate(v,key,hf),v) for v in product(*args)]
 assert len(corners)==1024
 L,U=min(corners),max(corners)
 return nominal,L,U
def dump(fname,rows):
 with (folder/fname).open('w',newline='') as f:
  w=csv.writer(f);w.writerows([[round(v,7) if isinstance(v,float) else v for v in row] for row in rows])
def main():
 bounds=[['setting','screen','transition','nominal_C','min_C','max_C','typ_R_kOhm','typ_trip_V','corners']]
 corners=[['setting','screen','transition','extreme','temp_C','trip_kOhm','trip_V','R23_k','R24_k','R25_k','R26_k','V3_V','input_error_V','hys_V','bias_uA','NTC25_k','B_K']]
 lag=[['setting','screen','lag_C','cell_low_C','cell_high_C','cold_margin_C','hot_margin_C','cold_release_max_sensor_C','hot_release_min_sensor_C']]
 for network in sets:
  for mode in modes:
   stats=[]
   for key,edge in enumerate(edges):
    n,l,u=run(network,mode,key)
    stats.append((l[0][0],u[0][0]))
    bounds.append([network,mode,edge,n[0],l[0][0],u[0][0],n[1],n[2],1024])
    for tag,c in [('low',l),('high',u)]:corners.append([network,mode,edge,tag,*c[0],*c[1]])
   print(network,mode,'cold trip min, hot trip max',round(stats[0][0],3),round(stats[2][1],3))
   for err in (0,1,2,3,4,5,6):
    lo=stats[0][0]-err;hi=stats[2][1]+err
    lag.append([network,mode,err,lo,hi,lo-10,45-hi,stats[1][1],stats[3][0]])
 dump('Thresholds.csv',bounds);dump('Extreme_inputs.csv',corners);dump('Cell_error_budget.csv',lag)
 nt=[['T_C','R_typ_k','R_min_k','R_max_k','V_TS_unclamped_typ','V_TS_unclamped_min','V_TS_unclamped_max']]
 for j in range(0,101):
  t=j/2;rr=[R(t,a,b) for a,b in product(R25k,B)]
  nt.append([t,R(t),min(rr),max(rr),.038*R(t),.0365*min(rr),.0395*max(rr)])
 dump('NTC_beta_approximation.csv',nt)
 # U3 TS limits from TI BQ25185, table 5.5. Voltages in mV.
 internal=[['transition','nom_C','min_C','max_C','Rtyp_k']]
 for e,lim in zip(edges,[(957.5,1007.5,1057.5),(777.5,820,860),(105,115,125),(125,135,145)]):
  vals=[T(x/y,r,b) for x,y,r,b in product(lim[::2],I,R25k,B)]
  internal.append([e,T(lim[1]/38),min(vals),max(vals),lim[1]/38])
 dump('U3_TS_only.csv',internal)
 cur=[['R6_k','nom_mA','min_factor_only_mA','max_factor_only_mA','pre_typ_mA','term_typ_mA','min_rate_6h_mAh_ideal','min_rate_90min_pre_mAh_ideal','budget_min_after_100mAh_CC','budget_min_after_110mAh_CC']]
 for r in (12,15):
  i=300/r;lo=285/(r*1.01);hi=315/(r*.99)
  cur.append([r,i,lo,hi,i*.2,i*.1,6*lo,1.5*.2*lo,360-6000/lo,360-6600/lo])
 dump('Charge_budget.csv',cur)
 # These sensitivity rows are not empirical charge-time predictions.
 time=[['R6_k','effective_fraction','fast_stage_mAh','ideal_CC_minutes_at_low_factor','remaining_of_360_min']]
 for r,f,q in product([12,15],[1,.9,.8,.7],[90,100,110]):
  minutes=q*60/(f*285/(r*1.01));time.append([r,f,q,minutes,360-minutes])
 dump('Timer_sensitivity.csv',time)
 # Confirm the proposed trip points using direct evaluation and inverse beta model.
 for e in range(4):
  n=run('A6.3B-T','reference',e)[0]
  assert abs(38*R(n[0])*.001-n[2])<1e-8
 for k in (1,2,3):
  l,h=lag[1+7*k][3:5]
  assert h>l
 print('U3 internal stops at nominal sensor temperatures',internal[1][1],internal[3][1])
 print('R6 and time budgets',cur[1:])
if __name__=='__main__':main()
