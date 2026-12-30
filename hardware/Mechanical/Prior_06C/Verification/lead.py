import numpy as np
from math import *
from scipy.spatial.distance import cdist
U = np.array([0.,0.,1.])
def route(idx,alt=False,extra=0,py=-1.55,n=200):
 x,y,a=(13.09,4.35,0) if alt else (11.45,5.55,-23)
 R=1.75
 r=(3.55 if alt else 3.73)+( -0.55 if py==-1.05 else 0.)
 L=0.
 a=radians(a)
 d=np.array([cos(a),sin(a),0]);nvec=np.array([-sin(a),cos(a),0])
 off=2-idx
 j=np.array([x,y,5.3])+d*4.575+off*nvec
 bX=8.10-off
 rr=r+off
 s0=(j[0]-nvec[0]*rr-bX-rr)/d[0]
 cen=j-2*R*U-d*s0-nvec*rr
 t=cen[1]-py
 ln0=pi*R+s0+rr*(pi/2-a)+t
 ln=((22.5+1.5*off) if alt else (21+2*off))+extra
 L=(ln-ln0)/2
 top=j+L*d;bot=top-2*R*U;E=cen+rr*nvec;F=cen-np.array([rr,0,0]);last=F-t*np.array([0,1,0])
 def fold(ang):return top+R*(d*np.sin(ang)+U*(np.cos(ang)-1))
 def bend(ang):return cen+rr*(np.cos(ang)*nvec-np.sin(ang)*d)
 A=pi/2-a
 pts=np.concatenate([np.linspace(j,top,15),fold(np.linspace(0,pi,n)[:,None])[1:],np.linspace(bot,E,65)[1:],bend(np.linspace(0,A,n)[:,None])[1:],np.linspace(F,last,45)[1:]])
 rmin=np.min(np.linalg.norm(pts[:,:2]-[0,8.4],axis=1));rmax=np.max(np.linalg.norm(pts[:,:2],axis=1))
 m={'idx':idx,'length':ln,'straight':L,'arc':rr,'corner':cen,'p':last,'j2':j,'Rmax':rmax,'outerGap':19.95-rmax-.275,'innerGap':rmin-8.15-.275,'minZ':min(pts[:,2]),'minX':min(pts[:,0]),'maxY':max(pts[:,1]),'sum':np.linalg.norm(np.diff(pts,axis=0),axis=1).sum()}
 return pts,[j,top,fold(pi/2),bot,E,bend(A/2),F,last],m
