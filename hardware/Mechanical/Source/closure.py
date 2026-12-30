from verification import *
from lead import route
names=[k for k in obj if k.startswith(('Key_','Keeper_','Front_','Mic_Foam','Stop_foam_','Pad_H'))]
inside=[k for k in obj if k not in names and not k.startswith(('Rear_','Screw_'))]
rows=[]
for z in (6,4,2,1,.5,.25,.10,.05,0):
 total=0;num=0
 for k in names:
  sh=obj[k].translate((0,0,z));b=list(boxes[k]);b[4]+=z;b[5]+=z
  for q in inside:
   if bb(b,boxes[q])>1e-4:continue
   vol=ov(sh,obj[q]);total+=vol;num+=1
   if vol>1.e-5:print('cover collision',z,k,q,vol,flush=True)
 print('closure',z,num,total,flush=True)
 rows.append((z,num,round(total,7)))
csvout(checks/'Closure.csv',['Front_lift_mm','Pairs_checked','Overlap_mm3'],rows)
assert not any(t[-1]>1e-5 for t in rows)
rows=[]
for i in [1,2,3]:
 for e in [-.5,0,.5]:
  pts,key,u=route(i,False,e,-1.55,n=600)
  k=[cq.Vector(*v) for v in key]
  w=cq.Wire.assembleEdges([cq.Edge.makeLine(k[0],k[1]),cq.Edge.makeThreePointArc(*k[1:4]),cq.Edge.makeLine(k[3],k[4]),cq.Edge.makeThreePointArc(*k[4:7]),cq.Edge.makeLine(k[6],k[7])])
  solid=cq.Workplane(cq.Plane(origin=k[0],normal=k[1]-k[0])).circle(.275).sweep(w,isFrenet=True).val()
  assert solid.isValid()
  rr,ff=gap(solid,B),gap(solid,F)
  assert min(rr,ff)>.235
  rows.append([i,u['length'],round(u['straight'],6),rr,ff])
  print(rows[-1],flush=True)
csvout(checks/'J2_clearance.csv',['Pin','Lead_length_mm','Plug_straight_mm','Tray_gap_mm','Lid_gap_mm'],rows)
print('PASS')
