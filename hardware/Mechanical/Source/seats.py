from verification import *
rows=[]
for nm,x,y,r,ri,face in [('Left',*rest,.68,0,'Rear')]+[(f'Stop{i}',x,y,r,0,f) for i,(x,y) in enumerate(stops,1) for r,f in [(.90,'Rear'),(.80,'Front')]]+[(f'H{i}',x,y,1.8,1.05,'Front') for i,(x,y) in enumerate(tabs,1)]:
 test=ring(x,y,7,7.2,2*r,2*ri) if ri else cyl(x,y,7,r,.2)
 contact=ov(test,board)/test.Volume()
 rows.append([nm,x,y,face,r,ri,round(contact,6)]);print(rows[-1],flush=True)
csvout(checks/'Support_overlap.csv',['Support','X','Y','Face','Radius_mm','Inner_radius_mm','Fraction_over_PCB'],rows)
rows=[]
for z in (6,4,2,1,.50,.25,.10,.05,0):
 total=sum(ov(v.translate((0,0,z)),B) for k,v in obj.items() if k.startswith(('Key_','Keeper_','Front_','Mic_Foam','Stop_foam_','Pad_H')) and boxes[k][4]+z<boxes['Rear_07B'][5]+.001)
 print('rim',z,total,flush=True)
 rows.append([z,total])
csvout(checks/'Rim_closure.csv',['Front_lift_mm','Overlap_with_tray_mm3'],rows)
assert max(w[1] for w in rows)<1e-5
