import os,csv,pcbnew as k,math
b=k.LoadBoard(os.environ['P']+'/crescent_p1_winter_21F.kicad_pcb')
ps={p['Ref']:p for p in csv.DictReader(open('raw_pos.csv'))}
rows=[]
for a in b.GetFootprints():
 r=a.GetReference()
 if r not in ps:continue
 angle=a.GetOrientationDegrees()
 cs=math.cos(math.radians(angle));sn=math.sin(math.radians(angle))
 p=a.GetPosition()
 loc=[]
 for t in a.GraphicalItems():
  if t.GetLayer() in (k.F_Fab,k.B_Fab) and isinstance(t,k.PCB_SHAPE):
   for v in (t.GetPolyPoints() if t.GetShape()==4 else (t.GetStart(),t.GetEnd())):
    x,y=k.ToMM(v.x-p.x),k.ToMM(p.y-v.y)
    loc.append((cs*x+sn*y,-sn*x+cs*y))
 if not loc:
  print(r,'no axes'); continue
 x,y=zip(*loc)
 u,v=(max(x)+min(x))/2,(max(y)+min(y))/2
 dx,dy=cs*u-sn*v,sn*u+cs*v
 z=[r,*[round(t,6) for t in [max(x)-min(x),max(y)-min(y),dx,dy,k.ToMM(p.x)+dx,-k.ToMM(p.y)+dy]]]
 rows.append(z)
 if math.hypot(dx,dy)>.005 or r in ('U1','J1','U6','U7','MK1'):print(z)
with open('review/Fab_origins.csv','w') as f:
 w=csv.writer(f);w.writerow(['ref','local_span_x','local_span_y','center_minus_origin_x','center_minus_origin_y','fab_center_x','fab_center_y']);w.writerows(sorted(rows))
