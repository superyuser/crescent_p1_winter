"""Run with Python 3 in any directory. All resistances in ohms and voltages in volts.
Independent extremes bound each threshold separately. Quasi-static model, no response delay.
"""
from pathlib import Path
import csv
from itertools import product
out=Path(__file__).resolve().parent
rise=(1.183,1.200,1.223)  # TPS259474L OVLO
fall=(1.076,1.090,1.116)
tol=0.001+25e-6*60  # each arm, independent signs
leak=0.1e-6          # positive enters OVLO
bottom=11300
def threshold(top, vp, a=0, b=0, s=0):
    t=top*(1+a*tol)
    return vp*(1+t/(bottom*(1+b*tol)))+s*leak*t
def extreme(top,p):
    vals=[threshold(top,v,a,b,s) for v in [p[0],p[2]]
          for a,b,s in product([-1,1], repeat=3)]
    return min(vals),threshold(top,p[1]),max(vals)
def crossing(vpin,sign,target=5.5):
    return (target-vpin)/(threshold(10000,vpin,sign,-sign,sign)-vpin)*10000
r14s=(39200,41500,42000,47000)
def write(name,head,rows):
    with (out/name).open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(head.split())
        for row in rows:writer.writerow([round(x,8) if type(x)==float else x for x in row])
write('thresholds.csv','R14_ohm trip_min_V trip_typ_V trip_max_V reset_min_V reset_typ_V reset_max_V',
      [(r,*extreme(r,rise),*extreme(r,fall)) for r in r14s])
write('divider_limits.csv','requirement R14_relation boundary_ohm',
      [('rise_min_above_5.5','>',crossing(rise[0],-1)),
       ('fall_min_above_5.5','>',crossing(fall[0],-1)),
       ('rise_max_at_most_5.5','<=',crossing(rise[2],1))])
# Pure comparator memory. Each step is slow relative to switching and ramp delays.
# The 6.5 V point is mathematical only. Never drive this sequence into a populated board.
samples=[]
for r in r14s:
    for label,i in [('min',0),('typ',1),('max',2)]:
        tr=extreme(r,rise)[i]
        reset=extreme(r,fall)[i]
        enabled=True
        for step,v in enumerate([5,5.25,5.50,6.5,5.50,5.25,5.0,4.7,5.0]):
            if enabled and v>=tr:enabled=False
            elif not enabled and v<reset:enabled=True
            samples.append([r,label,step,v,'ON' if enabled else 'OFF'])
write('state_examples.csv','R14_ohm illustrative_pair step J1_V OVLO_permits_conduction',samples)
print('Wrote thresholds.csv, divider_limits.csv and state_examples.csv')
