from design import *
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
def bounds(obj):
 b=Bnd_Box()
 BRepBndLib.AddOptimal_s(obj.wrapped,b,False,False)
 x,y,z,r,s,t=b.Get()
 return (x,r,y,s,z,t)
model=cq.Assembly.load(str(cad/'Crescent_07B.step'))
obj={o.name:o.obj.moved(o.loc) for o in model.children}
assert len(obj)==103 and all(v.isValid() and len(v.Solids())==1 for v in obj.values())
boxes={k:bounds(v) for k,v in obj.items()}
F=obj['Front_07B'];B=obj['Rear_07B'];C=cmp([F,B])
def ov(u,v):
 s=u.intersect(v)
 return round(s.Volume(),8) if s.Solids() else 0.0
def gap(u,v):return round(u.distance(v),6)
if __name__=='__main__':
 print(len(obj),'valid solids',flush=True)
 out=[];hits=[]
 for l,r in itertools.combinations(obj,2):
  if bb(boxes[l],boxes[r])>.0001: continue
  v=ov(obj[l],obj[r]);out.append([l,r,v])
  if v>1e-5:
   hits.append((l,r,v));print('CLASH',hits[-1],flush=True)
 print('Pairs',len(out),'clashes',hits,flush=True)
 csvout(checks/'Static_pairs.csv',['A','B','Intersection_mm3'],out)
 rows=[]
 for k,keys in [('D1_Rod',['D1','Motor_wire_1','Motor_wire_2','M1_VZ3_body','Rear_07B','YDL_601020']),('D2_Rod',['D2','Motor_wire_1','Motor_wire_2','M1_VZ3_body','Rear_07B','YDL_601020']),('Rotor_keepout',['Front_07B','Rear_07B','U7','PCB_1p6102']),('M1_VZ3_body',['M1_Solder_2','D1','Rear_07B','Front_07B','U7']),('Motor_wire_1',['YDL_601020','Rear_07B','Motor_wire_2','M1_VZ3_body']),('Motor_wire_2',['YDL_601020','D1','PCB_1p6102','Rear_07B','M1_VZ3_body']),('J1',['Front_07B','Rear_07B']),('Insulation_015',['U8','U3','U2']),('P1_Positive',['Front_07B','Rear_07B']),('P2_Negative',['Front_07B','Rear_07B']),('P3_NTC',['Front_07B','Rear_07B']),('MK1',['Front_07B','Mic_Foam']),('PCB_1p6102',['Front_07B','Rear_07B']),('U1',['Front_07B']),('D3',['Rear_07B']),('C7',['Front_07B']),('R18',['Rear_07B'])]:
  for v in keys:rows.append((k,v,gap(obj[k],obj[v])))
  print(k,rows[-len(keys):],flush=True)
 csvout(checks/'Measured_gaps.csv',['A','B','Gap_mm'],rows)
 for k in ['D1','D2']:
  x,y,z=center(obj[k])
  # 0.50 diameter axial sight column through LED center
  ray=cyl(x,y,-3,.25,8.8)
  ob=[(a,ov(v,ray)) for a,v in obj.items() if a!=k+'_Rod' and a!=k and bb(bounds(ray),boxes[a])<.001]
  print('Optical',k,ob);assert max(q for _,q in ob)<1e-5
 print('Mic path')
 micaxis=cyl(*mic,9.5102,.125,5)
 assert all(ov(micaxis,s)<1e-5 for k,s in obj.items() if bb(bounds(micaxis),boxes[k])<.001)
 assert not hits
 print('PASS')
