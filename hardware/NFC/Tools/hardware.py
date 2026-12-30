"""Crescent 20C. All solids in the common physical frame, mm."""
from paths import *
from ferrite import backing
import cadquery as cq
root=P.parent
mech=root/'Mechanical'
CAD=P/'CAD'
def box(x,y,z,dx,dy,dz):
    return cq.Workplane('XY',origin=(x,y,z)).box(dx,dy,dz).val()
def rnd(x,y,z,dx,dy,h,r):
    return cq.Workplane('XY',origin=(x,y,z)).rect(dx,dy).extrude(h).edges('|Z').fillet(r)
def lid(old):
    # Keep the screw, microphone, keys, BLE edge and board seats as imported.
    cap=rnd(.5,-6.3,12.60,20.2,12.2,.60,1.5).edges('>Z').fillet(.32).val()
    tool=rnd(.5,-6.3,11.60,18.5,10.5,.60,.65).edges('>Z').fillet(.11).val()
    result=old.fuse(cap).cut(tool).clean()
    assert len(result.Solids())==1 and result.isValid()
    return result.Solids()[0],cap,tool
def guide():
    # Cut through both ends. 0.10 floor, 0.4 high rails and 0.05 transfer film.
    s=box(-6.925,-9.41,8.7602,2.33,1.17,.50)
    for x in X:
        s=s.cut(box(x,-9.41,8.8602,.62,1.6,.50))
    return s.clean().Solids()[0]
def layers():
    def wafer(z,h):
        pts=[(0,.4),(.4,0),(17.6,0),(18,.4),(18,9.6),(17.6,10),(.4,10),(0,9.6)]
        return cq.Workplane('XY',origin=(-8.5,-11.3,z)).polyline(pts).close().extrude(h).val()
    cu=cq.importers.importStep(str(CAD/'F1_Cu_local.step')).val()
    assert len(cu.Solids())==1 and abs(cu.BoundingBox().zlen-.018)<1e-6
    m={'Lid_PSA':wafer(12.15,.05),'F1_PI':wafer(12.125,.025),
       'F1_Cu':cu.rotate((0,0,0),(1,0,0),180).translate((-8.5,-11.3,12.15)),
       'F1_Coverlay':wafer(12.0795,.0275),
       'Laird_MHLL6060-300':backing().rotate((0,0,0),(1,0,0),180).translate((-7.5,-10.6,12.0795))}
    for i,(x,y) in enumerate([(-7.5,-10.60),(-3.35,-6.95)]):
        m['F1_Coverlay']=m['F1_Coverlay'].cut(rnd(x,y,12.06,1.14,.8,.08,.22).val())
        neck=rnd(x,y,12.0795,.94,.6,.0275,.12).val()
        m['Joint_A'+str(i+1)]=box(x,y,11.9295,1.,.65,.30).fuse(neck).clean()
    return m
def harness():
    m={'Twin_guide':guide(),'Guide_PSA':box(-6.925,-9.41,8.4852,2.33,1.17,.05)}
    for i,y in enumerate(TPY):
        m['Joint_TP'+str(10+i)]=box(-9.2,y,8.6602,1.02,.76,.4)
        m['C'+str(17+i)+'_envelope']=box(-10.95,y,8.8102,1.55,.78,.70)
        # Soft, dielectric stake envelope around the fixed part of the insulated lead.
        m['Stake_B'+str(i+1)]=box(X[i],-9.41,8.8152,.54,.85,.41)
    for name,x,y,w in [('A1',X[0],-9.12,.52),('A2',-3.35,-8.50,.60),('Return',X[1],-9.00,.76)]:
        m['Stake_'+name]=box(x,y,(11.9895+11.43)/2,.64,w,11.9895-11.43)
    return m
def moves(k):
    return k.startswith(('Key_','Keeper_','Front_','Mic_Foam','Stop_foam_','Pad_H','Lid_PSA','F1_','Laird_','Joint_A','Stake_A','Stake_Return'))
def colors(k):
    col={'F1_PI':'DB9522','F1_Cu':'CC6022','F1_Coverlay':'EFC737','Laird_MHLL6060-300':'343C48','Lid_PSA':'68B2C4','Lead_1':'EE6448','Lead_2':'359CEF','Twin_guide':'27757D','Guide_PSA':'C5D6C4'}.get(k,'98D9BA' if k.startswith('Stake') else 'C1A477')
    alpha={'F1_PI':.45,'F1_Coverlay':.38,'Lid_PSA':.28}.get(k,.7 if k.startswith('Stake') else 1.)
    return cq.Color(*[int(col[i:i+2],16)/255 for i in [0,2,4]],alpha)
def populate():
    src=cq.Assembly.load(str(mech/'Baseline_07B/CAD/Crescent_07B.step'))
    g={o.name:o.obj.moved(o.loc) for o in src.children}
    assert len(g)==103
    palette={o.name:o.color for o in src.children}
    front,crown,pocket=lid(g.pop('Front_07B'))
    g['Front_20C']=front
    palette['Front_20C']=palette['Front_07B']
    return g,palette,crown,pocket
