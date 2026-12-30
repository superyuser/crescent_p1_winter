"""KiCad 10 pcbnew. Compare the guide in the exported 20C STEP and PCB User.5."""
from pathlib import Path
import pcbnew as p, math, json, re
root=Path(__file__).resolve().parents[2]
file=root/'crescent_p1_winter_21F.kicad_pcb'
b=p.LoadBoard(str(file))
bounds=json.loads((root/'NFC/Checks/Bounds.json').read_text())
lo,hi=bounds['Guide_PSA']
l,t,r,btm=[round(z,6) for z in (100+lo[0],100-hi[1],100+hi[0],100-lo[1])]
assert abs(r-l-2.33)<1e-5 and abs(btm-t-1.17)<1e-5
rects=[]
for line in file.read_text().splitlines():
 if 'gr_rect' in line and '"User.5"' in line:
  rects.append([float(f) for pair in re.findall(r'\((?:start|end) ([0-9.]+) ([0-9.]+)\)',line) for f in pair])
assert len(rects)==3 and [l,t,r,btm] in rects
for x in (92.50,93.65):assert [x-.31,t,round(x+.31,6),btm] in rects
print('20C installed guide film and channels agree with the three KiCad User.5 rectangles.')
print('Board XY footprint in mm',l,t,r,btm)
def dist(x,y,w,h): return math.hypot(max(0,x-r,l-x-w),max(0,y-btm,t-y-h))
def gap(box):
 return dist(*[p.ToMM(a) for a in (box.GetLeft(),box.GetTop(),box.GetWidth(),box.GetHeight())])
pd=sorted([(gap(pad.GetBoundingBox()),a.GetReference()+'-'+pad.GetNumber()) for a in b.GetFootprints() for pad in a.Pads() if pad.IsOnLayer(p.F_Mask)])
vias=sorted([(dist(p.ToMM(v.GetPosition().x),p.ToMM(v.GetPosition().y),0,0)-p.ToMM(v.GetWidth(p.F_Cu))/2,v.GetNetname()) for v in b.GetTracks() if isinstance(v,p.PCB_VIA)])
assert min(vias[0][0],pd[0][0])>0
print('Front mask pad box minimum %.5f mm at %s'%pd[0])
for d,name in vias[:2]: print('Via copper gap %.5f mm at %s'%(d,name))
print('This is a nominal XY screen. Check the actual surface finish, silkscreen, adhesive and placement on the trial PCB.')
