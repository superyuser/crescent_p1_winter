"""Reimport the released 20C CAD for independent geometric checks."""
from hardware import *
import csv,json,itertools
def read(file):
    a=cq.Assembly.load(str(file))
    return {n.split('/')[-1]:s.moved(loc) for s,n,loc,_ in a}
def bounds(s):
    b=s.BoundingBox()
    return np.array([[getattr(b,c+i) for c in 'xyz'] for i in ('min','max')])
def dist(q,t):
    return np.linalg.norm(np.maximum(0,np.maximum(q[0]-t[1],t[0]-q[1])))
def check():
    allg=read(CAD/'Crescent_20C_fit.step')
    m=read(CAD/'NFC_addon_20C.step')
    g={n:sh for n,sh in allg.items() if n not in m}
    print('20C STEP readback. All dimensions in mm. Rigid 07B base and PCB, shell updated locally.')
    print(len(g),'shell and board parts,',len(m),'NFC parts including joint and potting allowances')
    assert len(g)==103 and len(m)==20
    b={n:bounds(sh) for n,sh in allg.items()}
    print('Outer dimensions',b['Front_20C'][1]-b['Front_20C'][0], 'overall Z including keys',b['Key_1'][1,2]-b['Rear_07B'][0,2])
    for n,v in m.items():
        assert v.isValid() and allg[n].isValid() and np.allclose(bounds(v),b[n],atol=1.e-5) and abs(v.Volume()-allg[n].Volume())<1.e-5,n
    assert g['Front_20C'].isValid() and len(g['Front_20C'].Solids())==1
    for name in ('F1_PI','F1_Cu','F1_Coverlay','Laird_MHLL6060-300','Twin_guide','Lead_1','Lead_2'):
        print(name,*np.round(b[name].ravel(),5))
    pairs=[]
    mating={('Lead_1','Joint_TP10'),('Lead_2','Joint_TP11'),('Lead_1','Joint_A1'),('Lead_2','Joint_A2'),
            ('Lead_1','Stake_A1'),('Lead_2','Stake_A2'),('Lead_2','Stake_Return'),('Lead_1','Stake_B1'),('Lead_2','Stake_B2')}
    def test(n,k):
        q,t=b[n],b[k]
        if np.min(np.minimum(q[1],t[1])-np.maximum(q[0],t[0]))<5.e-7:return
        v=allg[n].intersect(allg[k]).Volume()
        if v>1.e-6:pairs.append((n,k,v))
    for n in m:
        for k in g:test(n,k)
    for n,k in itertools.combinations(m,2):test(n,k)
    actual={frozenset((i,j)) for i,j,_ in pairs}
    print('Designed wire entry volumes into joints and strain relief',len(pairs))
    print('Unintended overlaps > 1e-6 mm3',[(n,k,v) for n,k,v in pairs if (n,k) not in mating and (k,n) not in mating])
    assert actual=={frozenset(t) for t in mating},pairs
    print('Closed',len(g)*len(m),'NFC to parent pairs,',math.comb(len(m),2),'within NFC')
    F='Laird_MHLL6060-300'
    for n,k in [(F,'U1'),('Joint_A1',F),('Joint_A2',F),('Joint_A2','U1'),('Lead_1','C8'),('Lead_2','C8'),('Lead_2','U1'),('Lead_1',F),('Lead_2',F),('Lead_1','Lead_2'),('Twin_guide','U1'),('Lead_1','Twin_guide'),('Lead_2','Twin_guide'),('Lead_1','PCB_1p6102'),('Lead_2','PCB_1p6102')]:
        print(n,'to',k,'%.5f'%allg[n].distance(allg[k]))
    # Prove that the central lead corridor is unobstructed by the housing.
    # Z ranges relative to lid extend down by the maximum opening stroke.
    for nm,zlo,zhi in [('Front_20C',2.35,11.7499),('Rear_07B',8.46,18.2)]:
        corridor=box(-6.20,-8.65,(zlo+zhi)/2,7.,11.2,zhi-zlo)
        cut=corridor.intersect(g[nm]).Volume()
        print(nm,'swept corridor obstruction volume',cut)
        assert cut<1.e-6
    assert g['Front_20C'].intersect(box(-5.35,-7.32,11.94,5.70,8.04,.40)).Volume()<1.e-6
    # Tail space from the pocket ceiling down to the common corridor.
    # Additional moving/static comparisons are done by the motion checker.
    for i,(x0,x1,y0,y1) in enumerate([(-20,20,-19.6,-14.4701),(.5,2.1,-14.4701,-13.27)],1):
        guard=np.array([[x0,y0,-1],[x1,y1,25]])
        v,k=min((dist(guard,b[n]),n) for n in m)
        print('BLE projected keepout',i,'lower bound',round(v,5),k)
        assert v>0
    (P/'Checks/Bounds.json').write_text(json.dumps({n:q.tolist() for n,q in b.items()},indent=1))
    # Travel test with cap, keeper and retracting plunger, plus the new exterior.
    keys=[]
    old=cq.importers.importStep(str(mech/'Baseline_07B/CAD/Front_07B.step')).val()
    new,cap,tool=lid(old)
    assert abs(g['Front_20C'].Volume()-new.Volume())<.0005
    print('Lid material change in mm3',round(new.Volume()-old.Volume(),5))
    for row in csv.DictReader((mech/'Checks/Key_sweep.csv').open()):
        i=row['Switch']
        d=float(row['Cap_travel_mm'])
        for n in ['Key_'+i,'Keeper_'+i,'Plunger_'+i]:
            sh=g[n].translate((0,0,-d))
            if n.startswith('Plunger'):
                xy=(b[n].mean(axis=0))[:2]
                sh=cq.Solid.makeCylinder(.75,.4-float(row['Plunger_compression_mm']),(*xy,9.7102))
            bb=bounds(sh)
            v=float('inf')
            for lower,k in sorted((dist(bb,b[k]),k) for k in m):
                if lower>v:break
                c=sh.distance(m[k])
                if c<v:v,name=c,k
            t=sh.distance(cap)
            assert v>0 and t>0
            keys.append([n,d,name,round(v,6),round(t,6)])
    with (P/'Checks/Key_sweep_NFC.csv').open('w',newline='') as f:
        cw=csv.writer(f)
        cw.writerow(['Item','Travel_mm','Closest_NFC','NFC_gap_mm','Crown_gap_mm'])
        cw.writerows(keys)
    print(len(keys),'moving part samples, minimum to NFC',min(keys,key=lambda r:r[3]),'minimum to raised exterior',min(keys,key=lambda r:r[4]))
    # Newly added cap has zero overlap with the parent fixed contents at every lift via Z separation.
    print('New cap starts at Z 12.60. Two mounting screws removed during lift.')
    opened=read(CAD/'Crescent_20C_open_6mm.step')
    assert set(opened)==set(allg)-{'Screw_1','Screw_2'}
    for k,sh in opened.items():
        if k.startswith('Lead_'):
            assert abs(sh.Volume()-m[k].Volume())<1.e-6 and sh.isValid()
        else:
            assert np.allclose(bounds(sh),b[k]+[0,0,LIFT if moves(k) else 0],rtol=0,atol=1.e-5),k
    print('6 mm open STEP readback verified',len(opened),'parts and two unchanged lead volumes.')
if __name__=='__main__':check()
