"""Generate Laird cut, A1-relative STEP and the F1 construction layer from common arcs."""
import cadquery as cq, ezdxf, math, re, uuid
from ezdxf import units
from paths import P
# Coordinates of viewed flex, local u right and v DOWN. Third item is signed
# quarter turn following this vertex. DXF and STEP flip v.
outer=[(2.2,0,0),(17.6,0,0),(18,.4,0),(18,9.6,0),(17.6,10,0),(.4,10,0),(0,9.6,0),(0,1.7,0),(1.85,1.7,-1),(2.2,1.35,0)]
inner=[(4.4,3.45,0),(5.9,3.45,1),(6.25,3.8,0),(6.25,4.9,1),(5.9,5.25,0),(4.4,5.25,1),(4.05,4.9,0),(4.05,3.8,1)]
def edges(poly):
    for p,q in zip(poly,poly[1:]+poly[:1]):
        x,y,d=p
        u,v,_=q
        b=d*math.tan(math.pi/8)
        yield (x,y),((x+u+b*(v-y))/2,(y+v-b*(u-x))/2) if d else None,(u,v)
def backing():
    def profile(poly):
        def xyz(p):return (p[0]-1,.7-p[1],0.)
        es=[cq.Edge.makeLine(xyz(p),xyz(q)) if mid is None else cq.Edge.makeThreePointArc(xyz(p),xyz(mid),xyz(q)) for p,mid,q in edges(poly)]
        return cq.Wire.assembleEdges(es)
    return cq.Solid.extrudeLinear(profile(outer),[profile(inner)],(0,0,.09))
def generate():
    doc=ezdxf.new('R2010',units=units.MM)
    doc.header["$MEASUREMENT"]=1
    for nm,poly in [('INNER_CUT',inner),('OUTER_CUT',outer)]:
        doc.layers.add(nm)
        doc.modelspace().add_lwpolyline([(x,10-y,-d*math.tan(math.pi/8)) for x,y,d in poly],format='xyb',close=True,dxfattribs={'layer':nm})
    fn=P/'CAD/Laird_MHLL6060-300_20C.dxf'
    doc.saveas(fn)
    check=ezdxf.readfile(fn)
    assert not check.audit().has_errors and check.units==4
    assert all(e.closed for e in check.modelspace())
    sh=backing()
    assert sh.isValid() and abs(sh.Volume()-172.19144362492*.09)<1e-6
    ass=cq.Assembly(name='Laird')
    ass.add(sh,name='MHLL6060-300',color=cq.Color(.16,.2,.24))
    ass.export(str(P/'CAD/Laird_A1_20C.step'))
    print('Laird backing area %.6f mm2'% (sh.Volume()/.09))
    def xy(p):return '%.7f %.7f'%(100+p[0],100+p[1])
    out=''
    for j,(a,mid,b) in enumerate(list(edges(outer))+list(edges(inner))):
        iden=uuid.uuid5(uuid.NAMESPACE_URL,'Crescent20C-ferrite-'+str(j))
        kind='arc' if mid else 'line'
        m=f'(mid {xy(mid)}) ' if mid else ''
        out+=f'\t(gr_{kind} (start {xy(a)}) {m}(end {xy(b)}) (stroke (width 0.045) (type solid)) (layer "User.1") (uuid "{iden}"))\n'
    fn=P/'Flex/crescent_p1_winter_F1.kicad_pcb'
    s=fn.read_text()
    pos=s.index('\t(gr_',s.index('A2"'))
    s=s[:pos]+out+s[s.index('\t(gr_text',pos):]
    s=s.replace('20B','20C').replace('Two 1.50 x 1.10 windows','A1 notch, A2 2.2 x 1.8').replace('20C     18','20C     18')
    fn.write_text(s)
if __name__=='__main__':generate()
