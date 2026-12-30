from math import sqrt, cos,sin,pi
import numpy as np, sys, time
from numba import njit,prange,set_num_threads
from skimage.measure import marching_cubes
from pathlib import Path
set_num_threads(7)
out=Path(__file__).resolve().parent
TOP=14.25
BOTTOM=-3.45
RADIUS=5.25
# Matching closed transverse eyelets. The X axis joins the centres.
EYE_X=6.0
EYE_Y=22.80
EYE_Z=2.20
EYE_OUTER=2.60
EYE_INNER=1.60
EYE_HALF_WIDTH=1.05
EDGE_RADIUS=.44
BORE_FILLET=.37
ROOT_BLEND=.82
C=cos(pi/9)
S=sin(pi/9)
@njit(cache=True)
def rnd(x,y,r):
    a=x+r;b=y+r
    if a<=0 or b<=0:return max(x,y)
    return sqrt(a*a+b*b)-r
@njit(cache=True)
def fu(a,b,w):
    return -rnd(-a,-b,w)
@njit(cache=True)
def droop(sd,r):
    if sd<=-r:return 0.
    return r-sqrt(max(0.,r*r-(sd+r)**2))
@njit(cache=True)
def cap(outer,inner,pl,rad,ar):
    if inner<-ar:return rnd(outer,pl,rad)
    if outer<-rad:return rnd(inner,pl,ar)
    if -outer/rad < -inner/ar:return rnd(outer,pl+droop(inner,ar),rad)
    return rnd(inner,pl+droop(outer,rad),ar)
@njit(cache=True)
def field(x,y,z,R,A,front):
    # Distances in assembly coordinates.
    ro=sqrt(x*x+y*y)
    ri=sqrt(x*x+(y-8.4)**2)

    plane=z-TOP if front else BOTTOM-z
    exterior=cap(ro-21.,7.20-ri,plane,R,A)
    side=5.22-z if front else z-5.22
    face=rnd(exterior,side+.029,.078)
    if front:
        # The flat land at 12.20 supports the NFC adhesive up to Y -1.30.
        core=cap(ro-19.81,8.07-ri,z-12.2,3.05,1.35)
        core=rnd(core,exterior+.875,.15)
        shell=rnd(face,-core,.125)
        if x<-8.25 and z>10.12:
            ds=50.
            for xx,yy in ((-13.83,4.41),(-14.91,.81),(-11.55,-9.41)):
                ds=min(ds,sqrt((x-xx)**2+(y-yy)**2))
            post=rnd(ds-1.58,11.75-z,.145)
            shell=max(face,fu(shell,post,.245))
            shell=rnd(shell,1.06-ds,.115)
            shell=rnd(shell,-rnd(ds-1.673,TOP-.45-z,.079),.077)
        if x>10.5 and y>0. and y<10. and z>9.2:
            # Blind boss meets the top-port gasket. A lateral acoustic passage exits at the rim.
            m=sqrt((x-13.912)**2+(y-4.36)**2)
            u=x*.954236+y*.299055
            t=y*.954236-x*.299055
            boss=rnd(m-1.64,10.53-z,.155)
            tube=rnd(rnd(abs(t)-1.22,10.55-z,.68),14.45-u,.63)
            shell=max(face,fu(shell,max(fu(boss,tube,.395),exterior+.42),.37))
            air=rnd(m-.70,z-11.995,.29)
            airway=rnd(sqrt(t*t+(z-11.44)**2)-.488,14.62-u,.20)
            gasket=rnd(m-1.123,z-10.7502,.068)
            air=fu(fu(air,airway,.165),gasket,.063)
            shell=rnd(shell,-air,.072)
        if y<-12.4:
            st=sqrt((abs(x)-9.2)**2+(y+15.94)**2)
            stop=rnd(st-.90-.035*max(z-8.76,0.),8.7602-z,.135)
            shell=max(face,fu(shell,max(stop,exterior+.34),.48))
    else:
        # Rounded tray cavity with an internal seat. Keep the outer surface continuous.
        boundary=cap(ro-19.81,8.07-ri,-.57-z,2.15,2.12)
        battery=rnd(rnd(abs(x+1.55)-11.50,abs(y+6.55)-5.44,.71),-1.90-z,.265)
        cavity=fu(boundary,battery,.47)
        cavity=rnd(cavity,exterior+.692,.09)
        shell=rnd(face,-cavity,.133)
        if x<-12.5 and abs(y)<6.25:
            # Raised cradle for the motor tape.
            u=(x+16.57)*.984503-(y-.15)*.175367
            t=(y-.15)*.984503+(x+16.57)*.175367
            seat=rnd(rnd(abs(u)-1.56,abs(t)-3.69,.56),z-1.25,.15)
            shell=max(exterior,fu(shell,max(seat,exterior+.34),.39))
        if y>7.4 and abs(abs(x)-12.5)<4.22:
            r=sqrt((abs(x)-12.5)**2+(y-11.60)**2)
            # Integral tapered bosses with a radiused base, gusset and counterbore.
            boss=rnd(r-2.065-.048*max(0.,6.85-z),z-6.85,.261)
            boss=max(boss,-.96-z)
            u=abs(x)-12.5;v=y-11.6
            land=rnd(abs(.68*u-.733*v)-1.18,.733*u+.68*v-3.05,.37)
            land=rnd(max(land,-.733*u-.68*v),z-4.58,.42)
            boss=fu(boss,max(land,-.95-z),.58)
            boss=max(boss,exterior+.24,8.08-ri)
            if x<0:
                boss=rnd(boss,9.92-y,.35)
            shell=max(exterior,fu(shell,boss,.68))
            shell=rnd(shell,-rnd(r-.68,2.32-z,.13),.114)
            shell=rnd(shell,-rnd(r-1.043,5.53-z,.111),.105)
        if (y<-12. or x<-9.) and z>-.99:
            rp=sqrt((abs(x)-9.2)**2+(y+15.94)**2)
            rs=sqrt((x+11.45)**2+(y-.04)**2)
            post=rnd(min(rp-.93,rs-.72)-.046*max(0.,6.85-z),z-6.85,.166)
            if y<-13.45:
                v=.5*(abs(x)-9.20)-.8660254*(y+15.94)
                u=.8660254*(abs(x)-9.20)+.5*(y+15.94)
                rib=rnd(rnd(abs(u)-.71,abs(v-.91)-.91,.26),z-4.66,.34)
                post=fu(post,rib,.35)
            post=max(post,exterior+.33,-.944-z)
            shell=max(exterior,fu(shell,post,.445))
        if x<-11 and y<-1.2:
            for lx,ly in ((-14.40,-3.50),(-13.84,-7.20)):
                r=sqrt((x-lx)**2+(y-ly)**2)
                pipe=rnd(r-.924,z-1.035,.16)
                shell=max(exterior,fu(shell,max(pipe,exterior+.18),.296))
                shell=rnd(shell,.554-r,.061)
    if x>11. and y<3. and abs(z-5.22)<4.45:
        # The chamfer follows the curved skin across the joint.
        t=x*S+y*C
        slot=rnd(abs(t)-5.29,abs(z-5.22)-2.36,2.11)
        rim=(exterior-slot+.36)*.707106781
        shell=rnd(rnd(shell,-slot,.064),rim,.055)
    result=max(exterior,shell)
    if not front and y>17.0 and abs(x)<10. and z<5.12 and z>-1.10:
        # Cut the bore after the stem has been fused to the outside of the tray.
        # The root follows the curvature of the rim and never crosses the seam.
        dx=abs(abs(x)-EYE_X)
        dz=abs(z-EYE_Z)
        cyl=sqrt((y-EYE_Y)**2+dz**2)
        outer=rnd(dx-EYE_HALF_WIDTH,cyl-EYE_OUTER,EDGE_RADIUS)
        stem=rnd(rnd(dx-EYE_HALF_WIDTH,dz-1.30,.68),max(20.48-ro,y-(EYE_Y-1.76)),.14)
        positive=fu(outer,stem,.51)
        eye=rnd(positive,EYE_INNER-cyl,BORE_FILLET)
        # The exterior proxy fills the interior while computing the root fillet.
        # Restrict added material to the outermost portion of the sidewall.
        blend=fu(exterior,eye,ROOT_BLEND)
        result=min(result,max(blend,20.43-ro))
    return result
@njit(parallel=True,cache=True)
def sample(org,d,n,k,R,A,front):
    arr=np.empty((n,n,k),dtype=np.float32)
    for ii in prange(n):
        for jj in range(n):
            x=org[0]+ii*d;y=org[1]+jj*d
            for ll in range(k):
                z=org[2]+ll*d
                arr[ii,jj,ll]=field(x,y,z,R,A,front)
    return arr
@njit(parallel=True,cache=True)
def normals(v,R,A,front):
    ns=np.empty_like(v)
    for i in prange(len(v)):
        x,y,z=v[i]
        for j in range(3):
            e=.002 if j<2 else .015
            a=(field(x+e,y,z,R,A,front)-field(x-e,y,z,R,A,front))/(2*e)
            b=(field(x,y+e,z,R,A,front)-field(x,y-e,z,R,A,front))/(2*e)
            c=(field(x,y,z+e,R,A,front)-field(x,y,z-e,R,A,front))/(2*e)
            l=max(.0001,a*a+b*b+c*c)
            s=field(x,y,z,R,A,front)/l
            if j<2 and abs(s)<.07:
                x-=a*s;y-=b*s;z-=c*s
        ns[i,0]=a/sqrt(l);ns[i,1]=b/sqrt(l);ns[i,2]=c/sqrt(l)
        v[i,0]=x;v[i,1]=y;v[i,2]=z
    return ns
def make(letter,d):
    R=A=RADIUS
    for front in [False]:
        st=time.time()
        tag=letter+('lid' if front else 'tray')
        o=np.array([-21.23251,-21.21675,5.00221 if front else BOTTOM-.2617])
        n=int(47.2/d)+1;k=int((TOP-4.79 if front else 7.43-BOTTOM)/d)+1
        a=sample(o,d,n,k,R,A,front)
        v,f,gn,_=marching_cubes(a,0.,gradient_direction='ascent',method='lewiner')
        del a
        v=v.astype(np.float64)*d+o
        f=np.ascontiguousarray(f)
        ns=normals(v,R,A,front)
        avg=(np.cross(v[f[::157,1]]-v[f[::157,0]],v[f[::157,2]]-v[f[::157,0]])*ns[f[::157,0]]).sum()
        if avg<0:f=f[:,::-1]
        v=v.astype('f')
        # Merge coincident isosurface vertices before output.
        _,take,rev=np.unique(v,axis=0,return_index=True,return_inverse=True)
        f=rev.reshape(-1)[f]
        ok=(f[:,0]!=f[:,1])&(f[:,0]!=f[:,2])&(f[:,1]!=f[:,2])
        v=v[take];ns=ns[take];f=f[ok].copy()
        print(tag,len(v),len(f),v.min(0),v.max(0),avg,round(time.time()-st,2),flush=True)
        np.savez(out/(tag+'.npz'),v=v.astype('f'),f=f.astype('i'),ns=ns.astype('f'))
if __name__=='__main__':
    make('Twin',.07635)


