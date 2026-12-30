"""Quasi-TEM odd-mode microstrip pair. All mesh coordinates in mm.
Run python Code/fem.py --jobs 3 from the Step10B folder. No online dependencies.
"""
import os
for env in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:
    os.environ[env]='1'
import numpy as np, csv, math, argparse
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'Data'
eps0=8.8541878128e-12
c=299792458.
profiles={'stack':(.035,.01778),'calculator':(.04064,.01778),'rect':(.035,0.)}
def mesh(w,g,t,taper,r,extent):
    h,base,top=.2104,.03048,.01524
    a,b=g/2,g/2+w
    def span(a,b,n):
        return a+(b-a)*np.sin(np.linspace(0,np.pi/2,round(n*r)+1))**2
    def tail(x,n):
        return x+np.geomspace(.00025/r**2,extent-x,round(n*r))
    def unique(*args):return np.unique(np.concatenate(args).round(12))
    x=unique(span(0,a,18),span(a,b,32),tail(b,36))
    y=unique(span(0,h,30),span(h,h+base,12),span(h+base,h+t,5),span(h+t,h+t+top,9),tail(h+t+top,36))
    X0,Y=np.meshgrid(x,y)
    X=X0+np.interp(X0,[0,a,b,extent],[0,taper/2,-taper/2,0])*np.clip((Y-h)/t,0,1)
    metal=(X0>=a-1e-11)&(X0<=b+1e-11)&(Y>=h-1e-11)&(Y<=h+t+1e-11)
    fixed=metal|(X0==0)|(Y==0)
    xc,yc=np.meshgrid((x[1:]+x[:-1])/2,(y[1:]+y[:-1])/2)
    inleg=(xc>a)&(xc<b)
    mask=((yc>h)&(yc<h+base)&~inleg)|(inleg&(yc>h+t)&(yc<h+t+top))
    er=np.where(yc<h,4.4,np.where(mask,3.8,1.))
    # All nodes of an interior copper element are pinned, so it contributes zero energy.
    i=np.arange(X.size,dtype=np.int32).reshape(X.shape)[:-1,:-1].ravel()
    elem=np.column_stack([i,i+1,i+1+x.size,i+x.size])
    assert np.all(np.diff(X,axis=1)>0) and np.all(np.diff(y)>0)
    assert abs(np.ptp(X[metal & np.isclose(Y,h+t,rtol=0,atol=1e-10)])-(w-taper))<1e-9
    return X,Y,metal,fixed,er.ravel(),elem

def local(X,Y,e):
    # Isoparametric Q1 elements, eta aligned with y. Integrate on unit square.
    xx=X.ravel()[e]
    dy=Y.ravel()[e[:,3]]-Y.ravel()[e[:,0]]
    ke=np.zeros((len(e),4,4))
    q=(.5-.5/math.sqrt(3),.5+.5/math.sqrt(3))
    for u in q:
        for v in q:
            du=np.array([v-1,1-v,v,-v])
            dv=np.array([u-1,-u,u,1-u])
            xu,xv=xx@du,xx@dv
            assert np.min(xu)>0
            gx=du/xu[:,None]
            gy=(dv-xv[:,None]*gx)/dy[:,None]
            ke+=.25*(xu*dy)[:,None,None]*(np.einsum('ei,ej->eij',gx,gx)+np.einsum('ei,ej->eij',gy,gy))
    return ke

def extract(ke,e,metal,fixed):
    K=coo_matrix((ke.ravel(),(np.repeat(e,4,axis=1).ravel(),np.tile(e,(1,4)).ravel())),shape=(fixed.size,)*2).tocsc()
    free=np.flatnonzero(~fixed)
    v=metal.astype(float).ravel()
    rhs=-(K@v)[free]
    v[free]=spsolve(K[free,:][:,free],rhs,permc_spec='MMD_AT_PLUS_A')
    react=K@v
    q=react[metal.ravel()].sum()
    gnd=react[(fixed&~metal).ravel()].sum()
    field=np.einsum('ei,eij,ej->',v[e],ke,v[e])
    checks=[abs(q+gnd)/q,abs(field-q)/q,np.max(np.abs(react[free]))/q]
    assert q>0 and max(checks)<1e-7
    return eps0*q,v.reshape(fixed.shape),checks

def solve(job):
    point,name,r,L,save=job
    w,g=float(point['width_mm']),float(point['gap_mm'])
    t,d=profiles[name]
    X,Y,m,f,k,e=mesh(w,g,t,d,r,L)
    ke=local(X,Y,e)
    C,v,checks=extract(ke*k[:,None,None],e,m,f)
    C0,_,checks0=extract(ke,e,m,f)
    ee=C/C0
    z=2/(c*math.sqrt(C0*C))
    if save:np.savez_compressed(D/(name+'_'+point['case']+'.npz'),X=X,Y=Y,V=v,metal=m)
    return dict(**point,profile=name,copper_um=t*1000,taper_um=d*1000,r=r,extent_mm=L,
        elements=len(e),free_dof=int((~f).sum()),Codd_pF_m=C*1e12,Cair_odd_pF_m=C0*1e12,
        eps_eff=ee,delay_ps_mm=1e9*math.sqrt(ee)/c,Zdiff_ohm=z,delta_90_ohm=z-90,within_81_99=int(81<=z<=99),
        **dict(zip(['charge_rel','energy_rel','residual_rel'],np.maximum(checks,checks0))))
def table(name,rows):
    with (D/name).open('w',newline='') as fh:
        wr=csv.DictWriter(fh,fieldnames=rows[0].keys())
        wr.writeheader()
        wr.writerows(rows)
def main(jobs):
    D.mkdir(exist_ok=True)
    with (ROOT/'Inputs'/'Grid.csv').open() as f: pts=list(csv.DictReader(f))
    assert len(pts)==len(set((p['width_mm'],p['gap_mm']) for p in pts))==190
    profiles2=('stack','calculator')
    sweep=[(p,s,2.5,6,False) for p in pts for s in profiles2]
    # Additional studies on a fixed center pitch through the two nominal sections
    extras=[]
    for region,gap in [('main',.200000000),('diagonal',.251543289)]:
        for width in (.280,.290,.295,.300,.305,.310,.320):
            w=round(width,9)
            for mode,g in [('fixed_pitch',round(gap+.300-w,9)),('fixed_gap',gap)]:
                extras.append(dict(case=f'X{len(extras)+1:03}',width_mm=w,gap_mm=g,pitch_mm=round(w+g,9),study=region+'_'+mode))
    offsets=[(p,s,2.5,6,False) for p in extras for s in profiles2]
    fine=[(p,s,3.6,6,False) for p in pts[:2] for s in profiles2]
    
    audit=[(p,s,r,L,r==2.5 and s!='rect' and p['case'] in ('P001','P002')) for p in pts[:4] for s in profiles for r,L in ((.75,6),(1.25,6),(1.8,6),(2.5,6),(1.8,12),(1.8,24))]
    for name,cases in [('Sweep.csv',sweep),('Convergence.csv',audit+fine),('Pitch.csv',offsets)]:
        rows=[]
        with ProcessPoolExecutor(max_workers=jobs) as pool:
            for n,row in enumerate(pool.map(solve,cases),1):
                if n<=4 or n%25==0:print(name,n,row['case'],row['profile'],row['Zdiff_ohm'],flush=True)
                rows.append(row)
        table(name,rows)
        print(name,'complete',len(rows),flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--jobs',type=int,default=3)
    main(ap.parse_args().jobs)
