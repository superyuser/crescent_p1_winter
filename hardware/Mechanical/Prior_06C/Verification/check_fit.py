"""Run with Python and CadQuery, SciPy and NumPy. Linear units are mm. Volumes are mm^3."""
from pathlib import Path
import cadquery as cq, csv, itertools
from lead import route
from scipy.spatial.distance import cdist
D=Path(__file__).resolve().parent.parent
parts=[r['Ref'] for r in csv.DictReader(open(D/'Fit/Component_envelopes_mm.csv'))]+['M1_Solder_1','M1_Solder_2']
def checkshape(t):
 assert t.isValid() and len(t.Solids())==1
 return t.Solids()[0]
def dims(s):
 b=s.BoundingBox()
 return tuple(round(x,4) for x in (b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax))
def cub(x,y,z,l,w,h,a=0):
 return cq.Workplane('XY').box(l,w,h).val().rotate((0,0,0),(0,0,1),a).translate((x,y,z))
def vol(p,q):return round(p.intersect(q).Volume(),5)
def metric(p,q):return round(p.distance(q),4)
def linewire(i,alt,delta=0,y0=-1.55):
 pts,key,m=route(i,alt,delta,y0)
 k=[cq.Vector(*u) for u in key]
 lns=[cq.Edge.makeLine(k[0],k[1]),cq.Edge.makeThreePointArc(*k[1:4]),cq.Edge.makeLine(k[3],k[4]),cq.Edge.makeThreePointArc(*k[4:7]),cq.Edge.makeLine(k[6],k[7])]
 path=cq.Wire.assembleEdges(lns)
 assert abs(path.Length()-m['length'])<1e-4
 piece=cq.Workplane(cq.Plane(origin=k[0],normal=k[1]-k[0])).circle(.275).sweep(path,isFrenet=True).val()
 return checkshape(piece)
keys=['Front','Rear','Board',*parts,'Plug','Stator','Rotor','MotorStub','Wire1','Wire2','Seat','Pack','Growth','Insul','P1','P2','P3']
def combine(g): return cq.Compound.makeCompound(g)
for alt,nm in [(0,'Crescent_A6_3B_Populated')]:
 a=cq.importers.importStep(str(D/(nm+'.step'))).solids().vals()
 assert len(keys)==len(a)==84 and all(i.isValid() for i in a)
 print(nm, '84 valid solids',flush=True)
 kv=dict(zip(keys,a))
 print('case vs case',vol(a[0],a[1]),'vs contents F',vol(a[0],combine(a[2:])),'vs contents B',vol(a[1],combine(a[2:])),flush=True)
 print('checking other pairs',flush=True)
 bounds=[dims(p) for p in a]
 def adj(i,j):
  m,n=bounds[i],bounds[j]
  return all(m[h] <= n[h+1]+.0002 and n[h]<=m[h+1]+.0002 for h in [0,2,4])
 pairs=[(i,j) for i,j in itertools.combinations(range(2,len(a)),2) if adj(i,j)]
 print('near pairs',len(pairs),flush=True)
 hits=[]
 for i,j in pairs:
  v=vol(a[i],a[j])
  if v>1e-5:
   hits.append((keys[i],keys[j],v))
   print('overlap',hits[-1],flush=True)
 print('hits',hits,flush=True)
 for w,py in [(10,-1.55),(11,-1.05)]:
  stack=cub(-1.55,-6.55,1.60,22,w,7.)
  print('stack width',w,'case',vol(combine(a[:2]),stack),'parts',vol(combine(a[2:77]),stack),flush=True)
  for err in [-.5,0,.5]:
   harness=combine([linewire(i,alt,err,py) for i in [1,2,3]])
   print(w,err,'wire overlap case',vol(combine(a[:2]),harness),'parts',vol(combine(a[2:77]+[stack]),harness),flush=True)
 print('Minimum separation (mm), selected pairs')
 for u,vs in [('Insul',['U2','U3','U8','C13','R31']),('Stator',['D1','R31','C13','U7','Rear','M1_Solder_2','Pack']),('Rotor',['Rear','Board']),('Plug',['Front','Rear','Board','J2','C4']),('P1',['Rear','Front','P2','C4']),('P2',['P3','Rear']),('P3',['Rear']),('Wire1',['Stator','Wire2','M1_Solder_1','Pack']),('Wire2',['D1','M1_Solder_1','R17','Stator','M1_Solder_2','Pack','Rear','Rotor'])]:
  for v in vs:
   if v in kv:print(u,v,metric(kv[u],kv[v]))
 print('complete',nm,flush=True)
