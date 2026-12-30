from common import *
import itertools
mx,my,theta=-16.57,.15,10.10
def loc(u,v,z):
 s=sin(radians(theta));c=cos(radians(theta))
 return (mx+u*c+v*s,my-u*s+v*c,z)
def mc(u,v,z,w,l,h):
 return rot(cube(0,0,0,w,l,h),-theta).translate(loc(u,v,z))
def motor():
 return {'M1_VZ3_body':mc(0,0,3.45,4,8.7,4),'Rotor_keepout':mc(0,6.85,3.45,3.6,5,3.6),'Motor_lead_exit':mc(0,-5.25,3.45,1,1.8,3.2),'M1_Seat_PSA':mc(0,0,1.35,2.8,7,.20)}
led=[(-14.40,-3.50),(-13.84,-7.20)]
def lights():
 return {'D%d_Rod'%(i+1):cyl(x,y,-2.65,.50,8.15) for i,(x,y) in enumerate(led)}
def circle(p,c,phi):
 a=np.array(p);b=np.array(c);t=radians(phi)
 return b+np.array([[cos(t),-sin(t),0],[sin(t),cos(t),0],[0,0,1]])@(a-b)
def path(i):
 # radius bends in the XY plane, then a custom rise to each solder land
 z=2.55 if i==1 else 4.35
 pts=[np.array(loc(0,-6.15,z))]
 edges=[]
 def arc(m,e):
  edges.append(cq.Edge.makeThreePointArc(cq.Vector(*pts[-1]),cq.Vector(*m),cq.Vector(*e)))
  pts.append(np.array(e))
 def segment(e):
  if np.linalg.norm(pts[-1]-e)>1e-6:
   edges.append(cq.Edge.makeLine(cq.Vector(*pts[-1]),cq.Vector(*e)));pts.append(np.array(e))
 def turn(c,a):
  arc(circle(pts[-1],c,a/2),circle(pts[-1],c,a))
 # Turn to +X, follow a diagonal to miss the lower guide, then enter the return lane.
 segment(loc(0,-6.28,z))
 r=1.42
 turn(loc(r,-6.28,z),90+theta)
 # two arcs and a diagonal
 q0=pts[-1];ang=46;X=-13.38
 ar=radians(ang);r1=1.24;r2=1.36
 turn(q0+[0,r1,0],ang)
 l=(X-r2*(1-sin(ar))-pts[-1][0])/cos(ar)
 segment(pts[-1]+[l*cos(ar),l*sin(ar),0])
 turn(pts[-1]+[-r2*sin(ar),r2*cos(ar),0],90-ang)
 if i==1:
  segment((X,-1.47,z))
  arc((X,-1.47+sin(pi/4),z+1-cos(pi/4)),(X,-.47,z+1))
  segment((X,-.47,5.65))
 else:
  segment((X,-3.36,z))
  arc((X,-3.36+.95*sin(pi/4),z+.95*(1-cos(pi/4))),(X,-2.41,z+.95))
  arc((X-.95*(1-cos(pi/4)),-2.41,z+.95+.95*sin(pi/4)),(X-.95,-2.41,6.25))
  segment((-14.34,-2.41,6.25))
  turn([-14.34,-1.41,6.25],-90)
  segment((-15.34,-1.38,6.25))
 w=cq.Wire.assembleEdges(edges)
 beam=cq.Workplane(cq.Plane(origin=tuple(pts[0]),normal=tuple(pts[1]-pts[0]))).circle(.275).sweep(w,isFrenet=True).val()
 return beam,w,pts
def bb(a,b):
 return sqrt(sum(max(a[j]-b[j+1],b[j]-a[j+1],0)**2 for j in [0,2,4]))
if __name__=='__main__':
 s={**motor(),**lights()}
 for i in [1,2]:
  v,w,pts=path(i);print(i,round(w.Length(),4),v.isValid(),np.round(pts,3).tolist(),flush=True)
  s['Motor_wire_'+str(i)]=v
 stuff={k:v for k,v in g.items() if k not in s};stuff.update(s)
 for k,t in s.items():
  near=[]
  for name,o in stuff.items():
   if k==name or bb(dims(t),dims(o))>1.:continue
   d=t.distance(o)
   if d<.65:near.append((round(d,4),name,round(t.intersect(o).Volume(),5) if d<.00001 else ''))
  print(k,sorted(near),flush=True)
