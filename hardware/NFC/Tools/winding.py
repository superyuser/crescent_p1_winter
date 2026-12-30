"""Run with Python 3, NumPy. All lengths in mm unless indicated.
This estimates the loose coil only. The winding CSV starts at A1, ends at A2.
A hypothetical insulated straight return 0.25 mm out of the plane closes
the filament. Include paired leads, shielding and the pack in measurements.
"""
import math,csv
from pathlib import Path
import numpy as np
import re
P=Path(__file__).resolve().parents[1]
a=np.loadtxt(P/'Flex/Winding_mm.csv',delimiter=',',skiprows=1)
w=.16
th=.018
ds=np.linalg.norm(np.diff(a,axis=0),axis=1)
cum=np.r_[0,np.cumsum(ds)]
# Check the KiCad traces against the CSV before using the latter for geometry.
pcb=(P/'Flex/crescent_p1_winter_F1.kicad_pcb').read_text()
def vec(x):return tuple(np.round(np.fromstring(x,sep=' ')-100,6))
def edgekey(a,b):return tuple(sorted((tuple(a),tuple(b))))
def pairs(obj):return re.findall(r'\('+obj+r'\s+\(start ([^)]+)\)\s+\(end ([^)]+)\)',pcb)
seg=pairs('segment')
assert len(seg)==len(ds)==pcb.count('(segment')
assert sorted(edgekey(vec(x),vec(y)) for x,y in seg)==sorted(edgekey(x,y) for x,y in zip(a,a[1:]))
assert len(re.findall(r'\(width 0.16\)\s+\(layer "F.Cu"\)\s+\(net "WINDING"\)',pcb))==len(ds)
assert pcb.count('(layers "F.Cu" "F.Mask")')==2 and pcb.count('(size 0.94 0.6)')==2
assert pcb.count('(roundrect_rratio 0.2)')==2 and '(pad_to_mask_clearance 0.1)' in pcb
assert not any(t in pcb for t in ['(via\n','(zone\n','(solder_mask_margin ','(layer "B.Cu")'])
for i,pos in zip((1,2),a[[0,-1]]):
 m=re.search(r'\(at ([^()]+)\)\s+\(property "Reference" "A'+str(i)+'"',pcb)
 assert m and np.allclose(vec(m[1]),pos)
print('KiCad / CSV agreement on all %d F.Cu segments, 2 terminal lands and winding endpoints.'%len(seg))
def cross(u,v):return u[...,0]*v[...,1]-u[...,1]*v[...,0]
def pt(p,a,b):
 v=b-a
 t=np.clip(((p-a)*v).sum(-1)/(v*v).sum(-1),0,1)
 return np.linalg.norm((p-a)-t[...,None]*v,axis=-1)
def gapmatrix(c,d):
 p,q=c[:-1,None],c[1:,None]
 r,t=d[None,:-1],d[None,1:]
 # Endpoint-to-segment projections plus proper crossings.
 dist=np.minimum.reduce([pt(p,r,t),pt(q,r,t),pt(r,p,q),pt(t,p,q)])
 inside=(cross(q-p,r-p)*cross(q-p,t-p)<0)&(cross(t-r,p-r)*cross(t-r,q-r)<0)
 dist[inside]=0
 return dist
outline=np.array([(0,.4),(.4,0),(17.6,0),(18,.4),(18,9.6),(17.6,10),(.4,10),(0,9.6),(0,.4)])
assert sorted(edgekey(vec(x),vec(y)) for x,y in re.findall(r'\(gr_line\n\s*\(start ([^)]+)\)\s+\(end ([^)]+)\)',pcb))==sorted(edgekey(x,y) for x,y in zip(outline,outline[1:]))
matrix=gapmatrix(a,a)
assert np.all(matrix[np.triu_indices(len(ds),2)]>1e-9)
# Exclude only local changes of direction on the same turn.
matrix[cum[None,:-1]-cum[1:,None]<=1.5]=np.inf
gap=matrix.min()-w
edge=gapmatrix(a,outline).min()-w/2
for name,pos,feed in [('A1',a[0],slice(0,3)),('A2',a[-1],slice(-1,None))]:
 # Roundrect is a 0.70 x 0.36 inner rectangle grown by the corner radius.
 inner=pos+np.array([[-.35,-.18],[.35,-.18],[.35,.18],[-.35,.18],[-.35,-.18]])
 d=gapmatrix(inner,a).min(axis=0)-.12-w/2
 d[feed]=np.inf
 # Ignore the contiguous launch to the outer edge at A1, and the final lead-in at A2.
 gap=min(gap,d.min())
 edge=min(edge,gapmatrix(inner,outline).min()-.12)
 opening=d.min()-.1
 print('%s to nearest other turn, pad %.4f mm, coverlay opening %.4f mm'%(name,d.min(),opening))
 assert opening>=.15-1e-8
print('Planar winding centerline %.3f mm, copper 18 um, nominal DC %.2f ohm at 20 C (no leads)'%(cum[-1],1.724e-5*cum[-1]/(w*th)))
print('Minimum nonlocal copper gap %.4f mm, minimum copper to nominal edge %.4f mm.'%(gap,edge))
assert gap>.14999 and edge>.34999
def estimate(n):
 # Softened Neumann line integral. Rectangular trace GMD approx 0.2235*(w+t).
 # Analytical inner line integration, Gauss-Legendre outer integration.
 radius=.2235*(w+th)
 v=np.column_stack([a,np.zeros(len(a))])
 v=np.vstack((v,v[-1]+[0,0,-.25],v[0]+[0,0,-.25],v[0]))
 lengths=np.linalg.norm(np.diff(v,axis=0),axis=1)
 e=np.diff(v,axis=0)/lengths[:,None]
 ts,ws=np.polynomial.legendre.leggauss(n)
 total=0.
 for k,(pt,dl) in enumerate(zip(v,lengths)):
  delta=pt+.5*dl*(ts[:,None,None]+1)*e[k]-v[None,:-1,:]
  d=(delta*e).sum(axis=2)
  h=np.sqrt(((delta-d[:,:,None]*e)**2).sum(axis=2)+radius**2)
  M=np.arcsinh(d/h)+np.arcsinh((lengths-d)/h)
  total+=.5*dl*np.dot(ws,M@(e@e[k]))
 return total*1e-4 # mu0/(4*pi) x mm converted to microhenries
L1=estimate(64);L=estimate(128)
print('Loose coil approximation %.4f / %.4f uH (64 / 128 points). No metal or ferrite. No RF qualification.'%(L1,L))
assert abs(L1-L)<.01
def cap(L,pf):return 2e12/((2*math.pi*13.56e6)**2*L*1e-6)-pf
print('Assuming 6 pF total pin + stray per side gives %.1f pF per tuning capacitor as an example.'%cap(L,6))
with (P/'Checks/tuning_sweep.csv').open('w') as out:
 cw=csv.writer(out);cw.writerow(['L_assembled_uH']+['C_each_pF_for_%dpF_per_side_stray_and_pin'%cp for cp in (4,6,8,10,12)])
 for u in range(8,41): cw.writerow([u/10]+[round(cap(u/10,cp),2) for cp in (4,6,8,10,12)])
