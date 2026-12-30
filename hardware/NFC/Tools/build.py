from hardware import *
from ferrite import generate
def main():
    generate()
    g,palette,cap,tool=populate()
    print('Closed lid, height',g['Front_20C'].BoundingBox().zmax,'valid',g['Front_20C'].isValid(),flush=True)
    m={**layers(),**harness()}
    for name,s in [('Front_20C',g['Front_20C']),('Twin_guide_20C',m['Twin_guide'])]:
        s=s.translate((6.925,9.41,-8.5102)) if name.startswith('Twin') else s
        cq.exporters.export(s,str(mech/'CAD'/(name+'.step')))
        s.exportStl(str(mech/'Print_mm'/(name+'.stl')),tolerance=.0025,angularTolerance=.055,relative=False)
    for lift in (0.,6.):
        a=cq.Assembly(name='Crescent_P1_20C' if not lift else 'Crescent_20C_open_6mm')
        add=cq.Assembly(name='NFC_20C')
        for k,s in g.items():
            if lift and k.startswith('Screw_'):continue
            t=s.translate((0,0,lift)) if moves(k) and lift else s
            a.add(t,name=k,color=palette[k])
        if not lift:a.export(str(mech/'CAD/Crescent_20C_shell_and_board.step'))
        for k,s in m.items():
            t=s.translate((0,0,lift)) if moves(k) and lift else s
            assert t.isValid() and len(t.Solids())==1,k
            add.add(t,name=k,color=colors(k))
        for i in (0,1):
            s=wire(i,lift)
            length=sample(i,lift)[2]
            print('Lift',lift,'wire',i+1,'sweep volume / expected',s.Volume(),math.pi*R0**2*length,flush=True)
            assert s.isValid() and abs(s.Volume()-math.pi*R0**2*length)<1.e-5
            k='Lead_'+str(i+1)
            add.add(s,name=k,color=colors(k))
        if not lift:add.export(str(CAD/'NFC_addon_20C.step'))
        a.add(add)
        a.export(str(CAD/('Crescent_20C_open_6mm.step' if lift else 'Crescent_20C_fit.step')))
        print('Saved',lift,flush=True)
if __name__=='__main__':main()
