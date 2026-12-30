"""Run with the KiCad 10 Python to screen pad bounds and via annuli against supports."""
import pcbnew as p, math, csv
from pathlib import Path
path=Path(__file__).resolve().parents[2]/'crescent_p1_winter_21F.kicad_pcb'
b=p.LoadBoard(str(path))
out=Path('Crescent_07B_Enclosure/Checks')
out.mkdir(parents=True,exist_ok=True)
with open(out/'Support_land_screen.csv','w',newline='') as f:
 w=csv.writer(f); w.writerow(['Site','Face','Radius_mm','X','Y','Nearest_other_mask_pad','Pad_box_gap_mm','Via_Cu_gap_mm'])
 for tag,x,y,r,side in [('Left',-11.45,.04,.68,'B')]+[('Stop'+str(i),x,-15.94,r,s) for i,x in enumerate([-9.20,9.20],1) for r,s in [(.90,'B'),(.80,'F')]]+[('H'+str(i),x,11.60,1.8,'F') for i,x in enumerate([-12.50,12.50],1)]:
  X,Y=100+x,100-y
  found=[]
  for a in b.GetFootprints():
   if a.GetReference()==tag:continue
   for pad in a.Pads():
    if not pad.IsOnLayer(p.B_Mask if side=='B' else p.F_Mask):continue
    box=pad.GetBoundingBox();l,t,wd,h=[p.ToMM(i) for i in [box.GetLeft(),box.GetTop(),box.GetWidth(),box.GetHeight()]]
    d=math.hypot(max(0,l-X,X-l-wd),max(0,t-Y,Y-t-h))-r
    found.append((round(d,5),a.GetReference()+'-'+pad.GetNumber()))
  vgap=min([round(math.hypot(p.ToMM(v.GetPosition().x)-X,p.ToMM(v.GetPosition().y)-Y)-r-p.ToMM(v.GetWidth(p.B_Cu if side=='B' else p.F_Cu))/2,5) for v in b.GetTracks() if isinstance(v,p.PCB_VIA)])
  d,pad=min(found)
  assert min(d,vgap)>0
  w.writerow([tag,side,r,x,y,pad,d,vgap])
