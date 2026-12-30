"""Crescent 20C, mm. Piecewise exact lines and circular arcs in assembly axes."""
import numpy as np, math
from math import pi,atan2,sin,cos,sqrt
from pathlib import Path
P=Path(__file__).resolve().parents[1]
R0=.08
X=[-7.50,-6.35]
TPY=[-12.36,-13.64]
LO,HI=8.8102,11.61
R=(HI-LO)/2
Y0=[-5.50,-4.95]
LIFT=6.
def curve(i,h):
    # Separate rigid board and lid tails. Center U is two quadrants joined by
    # a straight of length h. Retraction by h/2 preserves arc length exactly.
    x=X[i]
    T=TPY[i]
    z=HI+h
    y=Y0[i]-h/2
    seg=[]
    p=np.array([-9.2,T,LO])
    def line(end,part):
        nonlocal p
        q=np.array(end)
        if np.linalg.norm(q-p)>1.e-9:
            seg.append((part,p,q,None))
        p=q
    def arc(end,ctr,part):
        nonlocal p
        q,c=np.array(end),np.array(ctr)
        seg.append((part,p,q,c))
        p=q
    rr=1.4
    line((x-rr,T,LO),'board')
    arc((x,T+rr,LO),(x-rr,T+rr,LO),'board')
    line((x,y,LO),'lower')
    arc((x,y+R,LO+R),(x,y,LO+R),'roll1')
    line((x,y+R,z-R),'bridge')
    arc((x,y,z),(x,y,z-R),'roll2')
    # A2 has a fixed 180 degree turn. Nothing crosses the other lead.
    if i:
        yt=-9.56
        line((x,yt,z),'upper')
        arc((-4.85,yt-1.5,z),(-4.85,yt,z),'lid')
        arc((-3.35,yt,z),(-4.85,yt,z),'lid')
    # Tangential two-arc jog into the solder, both ends horizontal.
    ax,ay,sgn=[(-7.5,-10.6,-1),(-3.35,-6.95,1)][i]
    dz=.262
    dy=1.18
    r=(dy*dy+dz*dz)/(4*dz)
    line((ax,ay-sgn*dy,z),'lid' if i else 'upper')
    arc((ax,ay-sgn*dy/2,z+dz/2),(ax,ay-sgn*dy,z+r),'lid')
    arc((ax,ay,z+dz),(ax,ay,z+dz-r),'lid')
    return seg
def param(a,b,c):
    if c is None:
        return np.linalg.norm(b-a),np.inf,lambda t:a+(b-a)*t
    u=a-c
    r=np.linalg.norm(u)
    assert abs(r-np.linalg.norm(b-c))<1.e-7
    v=b-c-u*np.dot(u,b-c)/r**2
    v=v*r/np.linalg.norm(v)
    angle=atan2(np.dot(v,b-c),np.dot(u,b-c))
    return r*angle,r,lambda t:c+u*np.cos(t*angle)+v*np.sin(t*angle)
def sample(i,h,step=.025):
    lengths,pts,tags,radii=[],[],[],[]
    prev=None
    for name,a,b,c in curve(i,h):
        L,r,f=param(a,b,c)
        n=max(2,math.ceil(L/step))
        if prev is not None:
            assert np.linalg.norm(prev-(f(.000001)-a)/(.000001*L))<4e-6
        prev=(b-f(.999999))/(.000001*L)
        pts.extend(f(np.arange(n)[:,None]/n))
        tags.extend([name]*n)
        lengths.append(L)
        radii.append(r)
    return np.array(pts+[b]),np.array(tags+['lid']),sum(lengths),min(radii)
def wire(i,h):
    import cadquery as cq
    es=[]
    for name,a,b,c in curve(i,h):
        mid=param(a,b,c)[2](.5)
        es.append(cq.Edge.makeLine(tuple(a),tuple(b)) if c is None else cq.Edge.makeThreePointArc(tuple(a),tuple(mid),tuple(b)))
    w=cq.Wire.assembleEdges(es)
    assert abs(w.Length()-sample(i,h)[2])<1e-6
    return cq.Workplane(cq.Plane(origin=w.startPoint(),normal=w.tangentAt(0))).circle(R0).sweep(w,isFrenet=True).val()
if __name__=='__main__':
    for i in range(2):
        for h in (0.,3.,6.):
            q=sample(i,h)
            print(i+1,h,q[2:],q[0].min(axis=0),q[0].max(axis=0))
