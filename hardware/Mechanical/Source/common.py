from pathlib import Path
import cadquery as cq,numpy as np,math,csv,sys
from math import *
p=Path(__file__).resolve().parents[2]
m=p/'Mechanical'/'Prior_06C'
sys.path.insert(0,str(m/'Verification'))
a=cq.Assembly.load(str(m/'Crescent_A6_3B_Populated.step'))
g={o.name:o.obj.moved(o.loc) for o in a.children}
def xyz(v):return tuple(round(d,5) for d in v.toTuple())
def dims(s):
 b=s.BoundingBox()
 return tuple(round(q,5) for q in (b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax))
def center(s):return xyz(s.Center())
def rot(s,ang=20):return s.rotate((0,0,0),(0,0,1),ang)
def cube(x,y,z,dx,dy,dz):return cq.Workplane('XY').box(dx,dy,dz).val().translate((x,y,z))
def cyl(x,y,z,r,h):return cq.Solid.makeCylinder(r,h,(x,y,z))
def cmp(shapes):return cq.Compound.makeCompound(list(shapes))
def fs(s,out):
 with open(out,'w') as f:
  for i,q in enumerate(s.Faces()):
   typ=q.geomType();txt=xyz(q.normalAt()) if typ=='PLANE' else ''
   if typ=='CYLINDER':
    h=q._geomAdaptor().Cylinder()
    txt=str(round(h.Radius(),5))+' '+str(xyz(cq.Vector(h.Location())))+' '+str(xyz(cq.Vector(h.Axis().Direction())))
   print(i,typ,round(q.Area(),3),*dims(q),txt,file=f)
front,rear,board=list(g.values())[:3]
cases=cmp([front,rear])
