from lead import route
from scipy.spatial.distance import cdist
import csv, itertools
from pathlib import Path
root=Path(__file__).resolve().parent.parent/'Fit'
with open(root/'J2_lengths_mm.csv','w') as f,open(root/'J2_mixed_lengths_mm.csv','w') as g:
 w=csv.writer(f);v=csv.writer(g)
 w.writerow(['Pack','Exit_y','J2_pin','Free_length','Straight_at_plug','Plan_radius','Radial_gap_outer','Radial_gap_inner','Max_Y'])
 v.writerow(['Pack','P1','P2','P3','Min_sampled_wire_to_wire_gap'])
 for pack,py in [('601020',-1.55),('601120',-1.05)]:
  groups={}; L=[-.5,0,.5]
  for i in [1,2,3]:
   for e in L:
    p,_,m=route(i,False,e,py,n=600)
    assert abs(m['sum']-m['length'])<.0002
    groups[i,e]=p
    w.writerow([pack,py,i,*[round(float(m[k]),4) for k in ('length','straight','arc','outerGap','innerGap','maxY')]])
  gaps={(i,a,j,b):cdist(groups[i,a],groups[j,b]).min()-.55 for i,j in [(1,2),(2,3),(1,3)] for a,b in itertools.product(L,repeat=2)}
  for a,b,c in itertools.product(L,repeat=3):
   z=min(gaps[1,a,2,b],gaps[1,a,3,c],gaps[2,b,3,c])
   v.writerow([pack,23+a,21+b,19+c,round(z,5)])
  print(pack,'min wire gap',min(gaps.values()))
