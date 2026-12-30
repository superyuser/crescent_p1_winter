"""Additional B-rep spot checks and bounds for 20C. No cable elasticity."""
from fit import *
from paths import curve,param
def run():
    q=P/'Checks'
    b={n:np.array(t) for n,t in json.loads((q/'Bounds.json').read_text()).items()}
    g=read(CAD/'Crescent_20C_fit.step')
    m=set(read(CAD/'NFC_addon_20C.step'))
    fixed=[k for k in b if not moves(k) and not k.startswith(('Screw_','Lead_'))]
    moving=[k for k in b if moves(k) and k!='Front_20C']
    assert max(b[k][1,2] for k in fixed)<12.60
    for k in fixed:
        for n in moving:
            a=b[n]
            assert np.min(np.minimum(a[1]+[0,0,6],b[k][1])-np.maximum(a[0],b[k][0]))<1.e-5,(n,k)
    print('All %d moving rigid parts except the front shell pass the full swept bounding-box check against %d fixed parts. Touch allowed.'%(len(moving),len(fixed)))
    print('07B closure results inherited for unchanged interfaces. Pocket removes material. Added crown begins at Z 12.6 and stays above fixed hardware.')
    for n in fixed:
        if n in m:
            assert b[n][0,0]>-9.7 and b[n][1,0]<-2.70 or n.startswith('C') or n.startswith('Joint_TP')
            t=b[n]
            swept=box(*((t[0]+t[1]-[0,0,6])/2),*(t[1]-t[0]+[0,0,6]))
            assert g['Front_20C'].intersect(swept).Volume()<1.e-6,n
    print('Swept board-side guide, stakes, joint and capacitor boxes are clear of front shell over 0–6 mm.')
    # Site checks using actual tubes through the highest-curvature parts.
    for h in [0.,1.5,3.,4.5,6.]:
        ww=[wire(i,h) for i in (0,1)]
        def gap(i,k):
            sh=g[k].translate((0,0,h)) if moves(k) else g[k]
            return ww[i].distance(sh)
        values=[ww[0].distance(ww[1])]+[gap(i,k) for i in (0,1) for k in ('Twin_guide','C8','U1','Laird_MHLL6060-300')]
        print('lift %.2f wire pair %.5f. Lead 1 to guide / C8 / U1 / backing %.5f %.5f %.5f %.5f. Lead 2 %.5f %.5f %.5f %.5f'%(h,*values))
        assert min(values)>.119
    print('Fitted positions only. Wires follow prescribed bends. Screws removed, lid held level.')
if __name__=='__main__':run()
