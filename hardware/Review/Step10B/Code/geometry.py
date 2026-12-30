"""Crescent P1, top-view mm in KiCad XY, Y increases down. Run from the kit root."""
import csv,json,math,itertools,hashlib
from pathlib import Path
from collections import defaultdict
import numpy as np
from shapely.geometry import Polygon,Point,LineString,box,MultiPolygon
from shapely.ops import unary_union,nearest_points
from shapely import make_valid,get_parts
D=Path('Results');D.mkdir(exist_ok=True)
nets=['/D_P','/D_N','/USB_MCU_P','/USB_MCU_N']
data=json.load(open('Board/Copper.json')); vias=data['vias'];tracks=data['tracks'];pads=data['pads']
def write(name,rows):
 with (D/(name+'.csv')).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def geom(polys):
 return unary_union([Polygon(x[0],x[1:]).buffer(0) for x in polys if len(x[0])>2])
def circle(c,r):return Point(c).buffer(r,quad_segs=64)
def padshape(p):return geom(p[-1])
def drill(p):
 a,b=p[7];x,y=p[4];r=min(a,b)/2
 if a==b:return circle((x,y),r)
 t=math.radians(-p[6]+90*(a<b))
 dx,dy=[abs(a-b)*k/2 for k in (math.cos(t),math.sin(t))]
 return LineString([(x-dx,y-dy),(x+dx,y+dy)]).buffer(r,quad_segs=64)
def trace(t):return LineString(t[2:4]).buffer(t[4]/2,quad_segs=64)
def parts(g):return [p for p in get_parts(g) if p.geom_type=='Polygon']
gvia=[(tuple(c),w,h) for n,c,w,h,_ in vias if n=='GND']
sigvia={n:tuple(c) for n,c,w,h,_ in vias if n in nets}
def pad(r,k):return next(p for p in pads if p[0]==r and p[1]==str(k))
holes=unary_union([circle(c,h/2) for n,c,w,h,_ in vias]+[drill(p) for p in pads if min(p[7])>0])
planes={};foil={};opening={};unrelated={};clip=box(92,98,118.8,111)
for l in [2,3]:
 foil[l]=unary_union([geom(pg) for n,k,pg in data['fills'] if n=='GND' and k==l])
 planes[l]=unary_union([foil[l]]+[circle(c,w/2) for c,w,h in gvia]+[padshape(p) for p in pads if p[2]=='GND' and l in p[3]])-holes
 void=clip-planes[l]
 op=[r for r in parts(void) if all(r.covers(Point(c)) for c in sigvia.values())]
 assert len(op)==1 and 1.35<op[0].area<1.65
 opening[l]=op[0];unrelated[l]=void-op[0]
def conductors(l):
 for i,(n,c,w,h,m) in enumerate(vias):
  yield n,'via '+str(c),circle(c,w/2)
 for i,t in enumerate(tracks):
  if t[1]==l:yield t[0],'trace '+str(t[2]),trace(t)
 for p in pads:
  if l in p[3] and p[5]!=p[7]:yield p[2],p[0]+'.'+p[1],padshape(p)
 for n,k,pg in data['fills']:
  if k==l:yield n,'pour',geom(pg)
cops={k:list(conductors(k)) for k in [1,4]}
def check(n,l,ls,g):
 ref=2 if l==1 else 3
 io=min((g.distance(other),m,k) for m,k,other in cops[l] if m not in nets)
 opp=min((g.distance(other),m,k) for m,k,other in cops[l] if m in nets and m[-1]!=n[-1])
 a,b=nearest_points(g,unrelated[ref])
 return dict(net=n,layer=l,mm=ls.length,launch_unbacked_mm=ls.intersection(opening[ref]).length,other_unbacked_mm=ls.intersection(unrelated[ref]).length,other_unbacked_area_mm2=g.intersection(unrelated[ref]).area,ref_margin_mm=g.distance(unrelated[ref]),ref_closest_xy=(round(a.x,6),round(a.y,6)),pair_min_gap_mm=opp[0],other_gap_mm=io[0],other_net=io[1],other_type=io[2])
def path(net,layer,a,b):
 a,b=tuple(a),tuple(b)
 adj=defaultdict(list)
 for n,k,u,v,w in tracks:
  if n==net and k==layer:
   adj[tuple(u)].append(tuple(v));adj[tuple(v)].append(tuple(u))
 queue=[[a]]
 for q in queue:
  if q[-1]==b:return q
  for x in adj[q[-1]]:
   if x not in q:queue.append(q+[x])
 raise AssertionError((a,b,net,layer))
def segs(n,l):return [t for t in tracks if t[0]==n and t[1]==l]
def unit(a,b):
 d=np.subtract(b,a);return d/np.linalg.norm(d)
def routeaudit():
 sums=[];rows=[];turns=[];lands=[];routes=[];masks=[]
 for n,l in itertools.product(nets,[1,4]):
  tt=segs(n,l)
  if not tt:continue
  adj=defaultdict(list)
  for t in tt:
   ls=LineString(t[2:4]);g=trace(t)
   rows.append(dict(x1=t[2][0],y1=t[2][1],x2=t[3][0],y2=t[3][1],width=t[4],**check(n,l,ls,g)))
   for j in [2,3]:adj[tuple(t[j])].append(t[5-j])
  ls=unary_union([LineString(t[2:4]) for t in tt]);g=unary_union(list(map(trace,tt)))
  sums.append(check(n,l,ls,g))
  for pt,nb in adj.items():
   if len(nb)==1:continue
   pnt=Point(pt)
   desc=','.join(p[0]+'.'+p[1] for p in pads if l in p[3] and p[2]==n and padshape(p).covers(pnt))
   for i,j in itertools.combinations(nb,2):
    theta=math.degrees(math.acos(np.clip(np.dot(unit(i,pt),unit(pt,j)),-1.,1.)))
    ref=2 if l==1 else 3
    turns.append(dict(net=n,layer=l,x=pt[0],y=pt[1],vertex='branch' if len(nb)>2 else 'bend',from_xy=i,to_xy=j,deflection_deg=theta,pad=desc,margin_to_other_ref_void_mm=pnt.distance(unrelated[ref])-tt[0][4]/2))
 for p in pads:
  if p[2] not in nets:continue
  g=padshape(p);l=p[3][0];ref=2 if l==1 else 3
  lands.append(dict(pin=p[0]+'.'+p[1],net=p[2],layer=l,x=p[4][0],y=p[4][1],local_width_mm=p[5][0],local_height_mm=p[5][1],area_mm2=g.area,unbacked_mm2=(g-planes[ref]).area,ref_margin_mm=g.distance(unrelated[ref]),parallel_plate_only_pF=8.8541878128e-3*4.4*g.intersection(planes[ref]).area/.2104))
 for a,b,c,d in [('A6',1,6,35),('A7',3,4,34),('B6',1,6,35),('B7',3,4,34)]:
  pin=pad('J1',a);n=pin[2];st=pad('U5',b);out=pad('U5',c)
  assert st[2]==n and out[2]==pad('U1',d)[2]
  q=path(n,4,pin[4],sigvia[n]);r=path(n,1,sigvia[n],st[4]);s=path(out[2],1,out[4],pad('U1',d)[4])
  lens=[LineString(z).length for z in [q,r,s]]
  total=sum(lens)
  routes.append(dict(pin=a,leg=n[-1],L4_mm=lens[0],L1_to_U5_mm=lens[1],L1_after_U5_mm=lens[2],planar_mm=total,with_nominal_stack_mm=total+1.5862))
 for l in [2,3]:
  solid=max(parts(planes[l]),key=lambda s:s.area)
  for n,c in sigvia.items():
   nearest=sorted((math.dist(c,pt),pt) for pt,w,h in gvia if (circle(pt,w/2+.005)-circle(pt,w/2)).intersection(foil[l]).area>0 and solid.intersection(circle(pt,w/2)).area>.08)
   for dist,pt in nearest[:3]:
    direct=LineString((c,pt))-opening[l]-circle(pt,.151)
    masks.append(dict(plane=l,net=n,signal_via=c,ground_via=pt,stitch_distance_mm=dist,plane_clearance_radius_mm=Point(c).distance(planes[l]),common_void_area_mm2=opening[l].area,additional_missing_reference_mm=(direct-planes[l]).length))
  for p in pads:
   if p[0]=='J1' and p[1]=='SH':assert solid.intersection(padshape(p)).area>.08
 for a,rs in [('Segments',rows),('Groups',sums),('Bends',turns),('Lands',lands),('Paths',routes),('Transitions',masks)]:write(a,rs)
 assert len(rows)==39 and len(lands)==10
 assert max(z['other_unbacked_mm'] for z in sums)<1e-6
 print('All four J1 shield slots overlap the main ground polygon on each plane.')
 for n in ['P','N']:
  lines=segs('/USB_MCU_'+n,1)
  print(n,'max bend',max(round(t['deflection_deg'],4) for t in turns if t['layer']==1 and t['net'][-1]==n))
 print('U5.2 ground via length',LineString(path('GND',1,pad('U5',2)[4],(108.03,103.06))).length)
 for name in ['A','B']:
  pair=[z for z in routes if z['pin'].startswith(name)]
  print(name,'D- longer by mm',pair[1]['planar_mm']-pair[0]['planar_mm'])
 print('Whole board data vias',sigvia)
if __name__=='__main__':routeaudit()
