"""Test the prescribed paths in both directions. STEP boxes and analytic bounds, mm."""
from paths import *
import csv,json
from scipy.spatial import cKDTree
cdir=P/'Checks'
bounds={n:np.array(q) for n,q in json.loads((cdir/'Bounds.json').read_text()).items()}
step=.025
dh=.05
def moving(n):
    return n.startswith(('Key_','Keeper_','Front_','Mic_Foam','Stop_foam_','Pad_H','Lid_PSA','F1_','Laird_','Joint_A','Stake_A','Stake_Return'))
def dbox(pts,q):
    return np.sqrt((np.maximum(0,np.maximum(q[0]-pts,pts-q[1]))**2).sum(axis=1))
def addbox(lo,hi):return np.array([lo,hi])
# Swept keep-in boxes verified clear of the actual shell in fit.py. Only
# translating wires below need both frames. All other obstacles are enlarged
# to enclosing boxes, including the PCB. Prove each part outside the local
# domain can be culled. Keep the bridge and both complete turns in the screen.
ranges=addbox([-9.20,-13.64,LO],[-3.35,-3.55,11.872+LIFT])
def candidates():
    for n,q in bounds.items():
        if n.startswith(('Front_','Rear_','Screw_','Lead_','Twin_guide','Laird_')): continue
        hi=q[1]+[0,0,LIFT if moving(n) else 0]
        if np.max(np.maximum(q[0]-ranges[1],ranges[0]-hi))>.85:continue
        yield n,q
    # Slotted guide floor and walls. Treat the full soft beads as solid
    # for every wire except where its own fixed tail is deliberately embedded.
    yield 'Guide_floor',addbox([-8.09,-9.995,8.5102],[-5.76,-8.825,8.6102])
    for k,(a,b) in enumerate([(-8.09,-7.81),(-7.19,-6.66),(-6.04,-5.76)]):
        yield 'Rail'+str(k),addbox([a,-9.995,8.6102],[b,-8.825,9.0102])
    # Two rectangular exclusions strictly inside the actual radiused cutouts.
    # Across Y strips, use a box for each remaining patch of backing.
    for j,(a,b,c,d) in enumerate([(-6.50,9.5,-11.3,-9.8),(-8.5,9.5,-9.8,-7.65),(-8.5,-4.25,-7.65,-6.25),(-2.45,9.5,-7.65,-6.25),(-8.5,9.5,-6.25,-1.3)]):
        yield 'Laird_'+str(j),addbox([a,c,11.9895],[b,d,12.0795])
    yield 'BLE1',addbox([-20,-19.6,0],[20,-14.4701,25])
    yield 'BLE2',addbox([.50,-14.4701,0],[2.10,-13.27,25])
obs=list(candidates())
def stat(i,h):
    pts,tags,l,r=sample(i,h,step)
    lid=pts-[0.,0.,h]
    assert np.linalg.norm(np.diff(pts,axis=0),axis=1).max()<step+.000001
    # Each ball is contained in one of these free volumes, or their union
    # across the roof. The broad cavity is open right up to Z 11.7499.
    wall=np.minimum.reduce([lid[:,0]+9.70,-2.70-lid[:,0],lid[:,1]+14.25,-3.05-lid[:,1],lid[:,2]-2.35])
    pocket=np.minimum.reduce([lid[:,0]+8.20,-2.5-lid[:,0],lid[:,1]+11.34,-3.30-lid[:,1],12.14-lid[:,2]])
    roof=np.maximum(11.7499-lid[:,2],pocket)
    floor=np.minimum(pts[:,2]-8.46,18.20-pts[:,2])
    # Front walls in the central window extend above 11.7499 only outside
    # the pocket. Cover the gap between boxes with their 0.0099 mm overlap.
    dyn=np.isin(tags,['roll1','roll2','bridge'])
    gaps={'shell':np.minimum.reduce([wall,roof,floor])}
    for k,q in obs:
        v=lid if moving(k) else pts
        gap=dbox(v,q)
        if k in [('Joint_TP10','Joint_TP11')[i],('Stake_B1','Stake_B2')[i]]:
            gap[pts[:,1]<-8.80]=np.inf # own bonded board tail
        if k in (['Joint_A1','Stake_A1'] if i==0 else ['Joint_A2','Stake_A2','Stake_Return']):
            # Own bonded lid tail, fixed in lid frame. Never skip a free bend.
            region=(tags=='lid') | ((tags=='upper') & (pts[:,1]<(-8.71 if i==0 else -8.36)))
            gap[region]=np.inf
        gaps[k]=gap
    # Nonlocal self clearance apart from the immediate 2 mm of contiguous
    # centerline. Test every candidate inside 0.9 mm and enforce minimum R.
    tree=cKDTree(pts)
    pairs=tree.query_pairs(.90,output_type='ndarray')
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
    assert not np.any(abs(s[pairs[:,1]]-s[pairs[:,0]])>2.)
    gap,k=min((v.min()-R0,k) for k,v in gaps.items())
    roll,j=min((v[dyn].min()-R0,k) for k,v in gaps.items())
    assert gap>0 and r>1.39,(i,h,k,gap)
    return pts,l,r,gap,k,roll,j
def run():
    rows=[]
    paths=[]
    reference=[sample(i,0)[2] for i in range(2)]
    for direction,hh in [('open',np.linspace(0,LIFT,121)),('close',np.linspace(LIFT,0,121))]:
        for h in hh:
            p,q=[stat(i,h) for i in range(2)]
            ww=np.min(cKDTree(p[0]).query(q[0])[0])-2*R0
            assert ww>.9 and np.allclose([p[1],q[1]],reference,atol=1.e-9,rtol=0)
            rows.append([direction,round(h,5),*p[1:],*q[1:],ww])
            if direction=='open' and abs(h*2-round(h*2))<1.e-6:
                for i in range(2):
                    for idx,pos in enumerate(sample(i,h,.10)[0]):
                        paths.append([h,i+1,idx,*np.round(pos,6)])
    assert [r[1:] for r in rows[:121]]==[r[1:] for r in rows[121:][::-1]] or np.allclose(np.array([r[1:] for r in rows[:121]])[:,[0,1,3,5,7,9,11,13]].astype(float),np.array([r[1:] for r in rows[121:][::-1]])[:,[0,1,3,5,7,9,11,13]].astype(float))
    with (cdir/'Motion.csv').open('w',newline='') as fp:
        w=csv.writer(fp)
        w.writerow(['direction','lift_mm']+[str(i)+'_'+n for i in (1,2) for n in ['length','min_R','wire_gap_floor','to','roll_gap_floor','roll_to']]+['wire_to_wire'])
        for line in rows:w.writerow([round(float(v),6) if type(v)!=str else v for v in line])
    with (P/'CAD/Service_paths_mm.csv').open('w',newline='') as fp:
        w=csv.writer(fp)
        w.writerow(['lift_mm','lead','index_from_TP','x','y','z'])
        w.writerows(paths)
    with (P/'CAD/Leads_mm.csv').open('w',newline='') as fp:
        w=csv.writer(fp)
        w.writerow(['lead','index_from_TP','x','y','z'])
        w.writerows([r[1:] for r in paths if r[0]==0])
    print('Opening and closing, %d poses per direction. Straight, untilted lift 0 to 6 mm. Screws out.'%(len(rows)//2))
    print('Analytic tangent arcs, fixed lengths. Rolling quadrant radius %.4f mm. OD 0.160 maximum.'%R)
    print('No unintended wire interference. Values below are conservative floors for sampled cable points vs enlarged obstacles.')
    for i in range(2):
        base=2+6*i
        print('Lead',i+1,'length %.6f mm, minimum R %.6f, max length variation %.3g mm'%(reference[i],min(r[base+1] for r in rows),np.ptp([r[base] for r in rows])))
        for j,name in [(2,'all'),(4,'rolling part')]:
            a=min(rows,key=lambda r:r[base+j])
            print(' ',name,'%.5f to %s at %.2f mm lift'%(a[base+j],a[base+j+1],a[1]))
    print('Wire-to-wire minimum sampled surface distance %.6f mm'%min(row[-1] for row in rows))
    print('Centerline spacing <= 0.025 mm. A nearest-sample half-step costs at most 0.0125 mm per wire at each pose.')
    print('The return follows the same enforced path. No prediction of elastic equilibrium, buckling, cable set, pull load, adhesive creep or cycle life.')
if __name__=='__main__':run()
