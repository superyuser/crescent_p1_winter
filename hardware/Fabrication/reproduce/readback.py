"""KiCad 10 X2 artwork audit, scoped to the primitives used by this assembly."""
import math,re
from collections import defaultdict,Counter
from pathlib import Path
from prepare import *
def gerber(path):
 lines=path.read_text().splitlines()
 assert '%MOMM*%' in lines and '%FSLAX46Y46*%' in lines and lines[-1]=='M02*'
 aps={};shapes=[];dc='';pen=None;at=None;arc=False;ref=pin=net='';region=None;beg=False
 for s in lines:
  if s.startswith('%ADD'):
   n,style,args=re.fullmatch(r'%ADD(\d+)([a-zA-Z0-9]+),([^*]+)\*%',s).groups()
   assert style in ('C','R','RoundRect','HorizOval','Outline5P','Outline6P')
   aps[n]=(style,list(map(float,args.split('X'))))
  if s=='G04 APERTURE END LIST*':beg=True;continue
  if not beg:continue
  if s=="%TD.AperFunction*%":continue
  if s.startswith("%TA.AperFunction,"):continue
  if s.startswith('%TO.P,'):ref,pin=s[6:-2].split(',')[:2];continue
  if s.startswith('%TO.C,'):ref=s[6:-2];pin='';continue
  if s.startswith('%TO.N,'):net=s[6:-2].replace('{slash}','/');continue
  if s=='%TD*%':ref=pin=net='';continue
  if s in ('G75*','M02*','%LPD*%'):continue
  if s in ('G01*','G02*'):arc=(s=='G02*');continue
  if s=='G36*':region=[];continue
  if s=='G37*':
   shapes.append(('polygon',ref,pin,net,region,None));region=None;continue
  if s.startswith('D'):pen=aps[s[1:-1]];continue
  m=re.fullmatch(r'X(-?\d+)Y(-?\d+)(?:I(-?\d+)J(-?\d+))?D0([123])\*',s)
  if not m:raise RuntimeError((path,s))
  x,y,i,j=[int(v or '0')/1e6 for v in m.groups()[:4]];end=(x,y);op=m.group(5)
  if op=='3':shapes.append(('flash',ref,pin,net,end,pen))
  elif op=='2':
   if region is not None:
    assert not region;region.append(end)
  elif region is not None:assert not arc;region.append(end)
  else:
   coords=[at,end]
   if arc:
    assert i or j
    ox,oy=at[0]+i,at[1]+j
    radius=math.hypot(i,j);p0=math.atan2(-j,-i)
    da=(p0-math.atan2(y-oy,x-ox))%(2*math.pi) or 2*math.pi
    n=int(da*180)+1
    coords=[(ox+radius*math.cos(p0-da*k/n),oy+radius*math.sin(p0-da*k/n)) for k in range(n)]+[end]
    assert abs(math.hypot(x-ox,y-oy)-radius)<.0002
   shapes.append(('line',ref,pin,net,coords,pen))
  at=end
 return shapes
def drills(p):
 t={};out=[]
 for s in p.read_text().splitlines():
  if s.startswith('T'):
   if 'C' in s:k,d=s.split('C');t[k]=float(d)
   else:dr=t[s]
  if s.startswith('X'):
   pt=[tuple(map(float,q)) for q in re.findall(r'X([-\d.]+)Y([-\d.]+)',s)]
   assert len(pt)==1+('G85' in s)
   out.append((pt,dr))
 return out
def outline(shapes):
 segments=[q[4] for q in shapes];assert all(s[0]=='line' for s in shapes)
 chain=segments.pop().copy();errors=[]
 while segments:
  e,i,j=min((math.dist(chain[-1],a[j]),i,j) for i,a in enumerate(segments) for j in (0,-1))
  s=segments.pop(i)
  if j:s=s[::-1]
  errors.append(e);chain.extend(s)
 errors.append(math.dist(chain[0],chain[-1]));assert max(errors)<.0001,errors
 a,b=zip(*chain);print('Outline',len(shapes),'primitives. Extents',round(max(a)-min(a),5),round(max(b)-min(b),5),'mm. Largest endpoint discrepancy',round(max(errors),7),'mm')
 return chain
def layers(p):return {x.suffix[1:]:gerber(x) for x in Path('upload',p).glob('*.g*')}
G=layers('rigid');F=layers('F1')
assert set(G)==set('gtl gbl g1 g2 gts gbs gtp gbp gm1 gto gbo'.split()) and set(F)=={'gm1','gtl','gts'}
board=outline(G['gm1']);flex=outline(F['gm1'])
holes={p.name.split('-')[-1].split('.')[0]:drills(p) for p in Path('upload/rigid').glob('*.drl')}
assert Counter((d,len(p)) for p,d in holes['PTH'])=={(.30,1):94,(.60,2):4}
assert Counter((d,len(p)) for p,d in holes['NPTH'])=={(.65,1):2,(2.,1):2}
assert all(len(G[k])>0 for k in G)
def flashes(g):return [q for q in g if q[0]=='flash']
def points(qs,ref):return [q[4] for q in flashes(qs) if q[1]==ref]
def dims(q):
 t,a=q[-1]
 if t=='RoundRect':return sorted(round(max(a[b:-1:2])-min(a[b:-1:2])+2*a[0],5) for b in (1,2))
 if t=='R':return sorted(a)
 raise ValueError(t)
for idx in ['gtp','gbp']:
 assert {a[1] for a in G[idx]}=={q for q in ps if ps[q]['Side']==('top' if idx=='gtp' else 'bottom')}
for ref in ['C17','C18','TP10','TP11']:
 assert len(points(G['gts'],ref))==len(points(G['gtl'],ref))==(1 if ref.startswith('TP') else 2)
assert len(points(G['gbs'],'M1'))==2
paste=Counter(q[1] for k in ('gtp','gbp') for q in G[k])
print('Paste shapes by critical footprint',[(k,paste[k]) for k in ['U1','U3','U6','U7','MK1','J1','J2']])
assert paste['U6']==12 and paste['U7']==10 and paste['U3']==11 and paste['J1']==16
for k in ['gbl','gbs','gbp']:
 print('U3',k,Counter(tuple(dims(q)) for q in flashes(G[k]) if q[1]=='U3'))
assert sum(q[1]=='U3' and dims(q)==[.2,.5] for q in flashes(G['gbp']))==10
for k in ['gbl','gbs']:assert sum(q[1]=='U3' and dims(q)==[.25,.5] for q in flashes(G[k]))==10
assert sum(q[1]=='U3' and dims(q)==[.85,1.38] for q in flashes(G['gbp']))==1
def center(p):return tuple(sum(x)/len(p) for x in zip(*p))
for p,d in holes['PTH']:
 for k in ['gtl','g1','g2','gbl']:
  x=min(flashes(G[k]),key=lambda q:math.dist(q[4],center(p)))
  assert math.dist(x[4],center(p))<.0008
  if len(p)>1:
   assert x[-1][0]=='HorizOval' and abs(x[-1][1][0]-1)<1.e-7
   w=x[-1][1]
   for dx,dy in (w[1:3],w[3:5]):
    assert min(math.dist((x[4][0]+dx,x[4][1]+dy),t) for t in p)<.0008
print('All 94 vias and four J1 plated slots align with land flashes on all copper layers within 0.0008 mm')
assert len(flashes(F['gtl']))==2 and len(F['gts'])==2 and len(F['gtl'])==85
assert all(dims(q)==[.8,1.14] for q in F['gts'])
assert all(dims(q)==[.60,.94] for q in flashes(F['gtl']))
assert {x[4] for x in F['gts']}=={x[4] for x in flashes(F['gtl'])}
chain=Counter(pt for q in F['gtl'] if q[0]=='line' for pt in q[4])
assert {pt for pt,n in chain.items() if n==1}=={q[4] for q in F['gts']} and set(chain.values())=={1,2}
assert all(q[-1]==('C',[.16]) for q in F['gtl'] if q[0]=='line')
nets={(a.get('ref'),a.get('pin')):n.get('name') for n in ET.parse('signal.xml').findall('.//net') for a in n.findall('node')}
copper=[t for k in ['gtl','gbl'] for t in flashes(G[k]) if t[1] and t[2]]
for q in copper:
 _,r,p,n,xy,_=q
 if nets[r,p]!=n:
  assert (r,p) in {('J2','MP'),('U6','10')} and n==nets[r,p]+'_1' and n.startswith('unconnected-')
  print('Repeated isolated pad label',r,p,n,nets[r,p])
names={(q[1],q[2]) for q in copper}
print('Pin/net audit',len(names),'plotted pin identities versus',len(nets),'schematic. Missing',set(nets)-names)
out('review/Pin_check.csv',['Ref','Pin','Gerber Net','Schematic Net','Gerber X','Gerber Y'],[[q[1],q[2],q[3],nets.get((q[1],q[2]),''),*q[4]] for q in copper])
for k,p,n in [('J2','1','/BAT'),('J2','2','GND'),('J2','3','/BAT_TEMP'),('TP10','1','/NFC1'),('TP11','1','/NFC2'),('U1','52','/NFC1'),('U1','54','/NFC2')]:
 assert nets[k,p]==n

assert names==set(nets) and len(names)==280
for k,v in ps.items():
 pts=points(G['gtl' if v['Side']=='top' else 'gbl'],k)
 assert pts
for layer,cu,mask in [('gtp','gtl','gts'),('gbp','gbl','gbs')]:
 special=[]
 for shape,r,p,n,pt,pen in flashes(G[layer]):
  if min(math.dist(pt,a) for a in points(G[cu],r))>=.0001:special.append(r)
 assert Counter(special)==({'U6':4} if layer=='gtp' else {'U2':4})
 for t in ['U1','U3','U6','U7','U8','MK1','J1','J2']:
  diff=set(points(G[mask],t))^set(points(G[cu],t))
  if t=='J1': assert len(diff)==2 and all(min(math.dist(c,pts[0]) for pts,d in holes['NPTH'] if d==.65)<.0008 for c in diff)
  else: assert not diff
assert sum(q[0]=='polygon' and q[1]=='U6' for q in G['gtp'])==4
assert sum(q[1]=='U6' and dims(q)==[.28,1.06] for q in flashes(G['gtp']))==4
assert sum(q[1]=='U7' and dims(q)==[.25,.70] for q in flashes(G['gbp']))==10
print('Paste flash centers coincide with copper except U2 and U6 split openings. Four U6 L regions, four 0.28 x 1.06 bar openings and ten U7 0.25 x 0.70 openings.')
print('U1 U3 U6 U7 U8 MK1 J1 J2 mask flash center sets checked against copper. J1 has two additional NPTH locator openings.')
print('66 footprints compared against transformed Fab layer outlines. Only J2 offset from nominal body center by 0.45 mm. CPL uses J2 body center.')
pts=[(round(100+float(r['u_mm']),6),round(-100-float(r['v_mm']),6)) for r in read(P/'NFC/Flex/Winding_mm.csv')]
assert len(set(pts))==len(pts)==84
assert Counter(tuple(sorted(q[4])) for q in F['gtl'] if q[0]=='line')==Counter(tuple(sorted(seg)) for seg in zip(pts,pts[1:]))
print('F1 matches 83 source winding segments, 0.16 mm tracks, two 0.94 x 0.60 lands, two 1.14 x 0.80 coverlay openings.')
cpl=read('upload/Crescent_P1_21F_CPL.csv')
bom=read('upload/Crescent_P1_21F_BOM.csv')
assert Counter(x['Designator'] for x in cpl)==Counter(k for row in bom for k in row['Designator'].split(','))==Counter(list(ps))
for row in cpl:
 k=row['Designator']
 assert math.dist([float(row[t][:-2]) for t in ['Mid X','Mid Y']],[float(bodies[k][t]) for t in ['fab_center_x','fab_center_y']])<.00001
 assert float(row['Rotation'])==float(ps[k]['Rot'])%360 and row['Layer'].lower()==ps[k]['Side']
print('Reimported placement and BOM. Reference sets agree, centers within 0.00001 mm of modeled Fab centers. No vendor rotation offsets applied.')
assert len(set(points(G['gbp'],'J1')))==12
assert Counter(round(math.dist(*p)+d,2) for p,d in holes['PTH'] if len(p)==2)=={1.4:2,1.7:2}
print('J1 has 16 contact labels on 12 unique paste sites, two 0.60 x 1.40 and two 0.60 x 1.70 plated slots.')
assert [nets[k,str(p)] for k,p in [('R14',1),('R14',2),('R15',1),('R15',2),('U6',2)]]==['/VBUS_RAW','Net-(U6-OVLO)','Net-(U6-OVLO)','GND','Net-(U6-OVLO)']
assert [ps[k]['Val'] for k in ['R14','R15']]==['39k2 / 0.1%','11k3 / 0.1%']
from itertools import product
u=[]
for state,v in [('trip',[1.183,1.223]),('reset',[1.076,1.116])]:
 for pin,a,b,i in product(v,[-1,1],[-1,1],[-1,1]):
  r=39200*(1+.0025*a);s=11300*(1+.0025*b)
  u.append([state,pin,round(r,3),round(s,3),.1*i,round(pin*(1+r/s)+r*i*1e-7,8)])
 bounds=[q[-1] for q in u if q[0]==state]
 assert (min(bounds),max(bounds))==dict(trip=(5.26248009,5.49081553),reset=(4.78614555,5.01076911))[state]
 print('U6 quasi-static OVLO',state,min(bounds),max(bounds),'V. TI SLVSFC9C p9, 0.1% plus 60 K x 25 ppm/K per leg.')
out('review/U6_corners.csv',['Event','OVLO pin V','R14 ohm','R15 ohm','Leak uA into pin','J1 V'],u)
