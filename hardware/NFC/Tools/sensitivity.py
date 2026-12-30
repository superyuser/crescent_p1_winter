"""Perturb the free length between stakes without moving the fixed tails. Units mm."""
from motion import stat,cKDTree,bounds,R0,Y0,sample,np
from itertools import product
assert abs(bounds['Guide_PSA'][0,1]+9.995)<1e-5
orig=list(Y0)
try:
    nominal=[sample(i,0)[2] for i in range(2)]
    shifts=[-.20,0.,.20]
    gaps={}; pairs={}
    for h in np.linspace(0,6,25):
        xy={}
        for i,d in product([0,1],shifts):
            Y0[i]=orig[i]+d*.5
            pts,L,r,gap,which,roll,near=stat(i,h)
            assert abs(L-nominal[i]-d)<1e-8
            xy[i,d]=pts
            gaps.setdefault((i,d),[]).append((roll,near,gap,which,h))
        for a,b in product(shifts,repeat=2):
            g=np.min(cKDTree(xy[0,a]).query(xy[1,b])[0])-2*R0
            assert g>0
            pairs.setdefault((a,b),[]).append(g)
    print('Free-length sensitivity only. Fixed tails, same rolling radius, both leads varied independently.')
    print('Three lengths per lead at 25 lift positions from 0 to 6 inclusive, 0.25 steps, mm.')
    print('Extra free length d shifts both tangencies by d/2 in +Y. No change to guide or solder position.')
    for (i,d),v in gaps.items():
        low=min(v)
        print('Lead %d delta %+.2f   rolling min %.5f to %s   min outside own bonded zones %.5f'%(i+1,d,low[0],low[1],min(x[2] for x in v)))
    print('All nine length combinations, smallest sampled wire spacing %.5f'%min(min(a) for a in pairs.values()))
    print('This is an ideal path perturbation, not an approved cutting tolerance. Same sampling limits as Motion.txt.')
finally:
    Y0[:]=orig
