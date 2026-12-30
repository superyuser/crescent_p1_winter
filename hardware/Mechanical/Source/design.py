from motor import *
import shutil,json
from pathlib import Path
def circ(x,y,z,r,h):return cyl(x,y,z,r,h)
def ring(x,y,lo,hi,od,id):
 return cyl(x,y,lo,od/2,hi-lo).cut(cyl(x,y,lo-.2,id/2,hi-lo+.4))
def unify(s,*more):
 return s.fuse(*more).clean()
def empty(s,*tools):return s.cut(*tools).clean()
def valid(s,label):
 assert len(s.Solids())==1 and s.isValid(),(label,len(s.Solids()),s.isValid())
 return s.Solids()[0]
def csvout(fn,head,rows):
 with open(fn,'w',newline='') as fp:
  wr=csv.writer(fp);wr.writerow(head);wr.writerows(rows)
def cutUSB():
 # Recess the broad outer shoulder on both halves and radius the outer two entry edges
 cutter=cq.Workplane('XY').box(6,18,8.10).edges('|Y').fillet(.40).val().translate((22.78,0,5.22))
 return rot(cutter,-20)
mic=(13.912,4.360)
tabs=[(-12.50,11.60),(12.50,11.60)]
stops=[(-9.2,-15.94),(9.2,-15.94)]
rest=(-11.45,.04)
sw=[(-13.83,4.41),(-14.91,.81),(-11.55,-9.41)]
deck=8.4602;pt=deck+1.65
def lid():
 s=empty(front,cutUSB())
 s=unify(s,cyl(*mic,10.5302,1.60,1.40),*[cyl(x,y,deck+.20,2.30,3.34) for x,y in tabs],*[cyl(x,y,deck+.30,.875,3.30) for x,y in stops])
 s=empty(s,cyl(*mic,10.3,.75,3),cyl(*mic,10,1.12,.7502),*[cyl(x,y,11.20,1.05,2) for x,y in sw],*[cyl(x,y,8,.92,6) for x,y in tabs],*[cyl(x,y,11.35,1.825,2) for x,y in tabs])
 return valid(s,'lid')
def tray():
 s=empty(rear,cutUSB())
 # remove the frontmost 0.50 of the left boss facing the rotor
 s=empty(s,cube(-12.25,9.25,4.24,3.6,1.2,6.0))
 # restore floor if previous local feature was recessed. Add a blended rear extension for guide seats
 island=cq.Workplane('XY').box(2.75,6.45,3.30).edges('|Z').fillet(.95).val().translate((-14.30,-5.35,-1.00))
 # Finish both H pilots from the top of the boss
 s=unify(s,island,*[cyl(x,y,2.3,.94,4.55) for x,y in tabs])
 s=empty(s,*[cyl(x,y,2.50,.625,4.70) for x,y in tabs])
 # Guide seats end flush with the rear floor to clear M1.
 s=unify(s,*[cyl(x,y,4.4,.90,2.45) for x,y in stops],cyl(*rest,1.,.68,5.85))
 s=empty(s,*[cyl(x,y,-3,.565,5.30) for x,y in led])
 return valid(s,'tray')
def cap(i,stroke=.36):
 x,y=sw[i-1]
 # Bond a loose ring on the inside of the cap after inserting the shaft
 top=12.75+stroke
 head=cq.Workplane('XY').circle(1.54).extrude(.58).edges('>Z').fillet(.12).val().translate((x,y,top))
 k=unify(head,cyl(x,y,11.35,.90,top-11.35+.1),cyl(x,y,pt+.15,.515,11.45-pt-.15))
 dots=[cyl(x+(j-(i-1)/2)*.59,y,top+.43,.16,.30) for j in range(i)]
 return valid(empty(k,*dots),'key')
def screw(x,y):
 # nominal maximum head envelope. In the tap region show the thread core, no modeled helical threads.
 head=cq.Workplane('XY').circle(1.6).extrude(1.30).edges('>Z').fillet(.36).val().translate((x,y,11.35))
 s=unify(head,cyl(x,y,6.85,.8,4.6),cyl(x,y,3.35,.62,3.6))
 return empty(s,cube(x,y,12.58,1.98,.36,.78),cube(x,y,12.58,.36,1.98,.78))
def package7b(savewire=False):
 s=dict(g)
 del s['Front_trial'],s['Rear_trial']
 s['Front_07B']=lid();print('front ready',flush=True)
 s['Rear_07B']=tray();print('tray ready',flush=True)
 s.update(motor());s.update(lights())
 s['MK1']=empty(cube(13.132,4.36,9.0102,4,3,1),cyl(*mic,9.4102,.125,.35))
 s['Mic_Foam']=ring(*mic,9.5102,10.7502,2.00,1.10)
 for i,(x,y) in enumerate(sw,1):
  s['SW%d'%i]=cube(x,y,deck+.625,3.10,2.60,1.25)
  s['Plunger_%d'%i]=cyl(x,y,deck+1.25,.75,.40)
  s['Key_%d'%i]=cap(i)
  s['Keeper_%d'%i]=ring(x,y,11.35,11.75,2.95,1.94)
 for j,(x,y) in enumerate(tabs,1):
  s['Screw_%d'%j]=screw(x,y)
  s['Pad_H%d'%j]=ring(x,y,deck,deck+.2,3.60,2.10)
 for i,(x,y) in enumerate(stops,1):
  s['Stop_foam_%d'%i]=cyl(x,y,deck,.80,.30)
 for i in [1,2]:
  v,w,pts=path(i)
  print('wire',i,w.Length(),flush=True)
  if savewire:csvout(checks/('Motor_wire_%d_mm.csv'%i),['Distance_mm','X','Y','Z'],[[round(u*w.Length(),5),*xyz(w.positionAt(u))] for u in np.linspace(0,1,501)])
  s['Motor_wire_'+str(i)]=v
 return s
root=Path('Crescent_07B_Enclosure')
cad=root/'CAD';prints=root/'Print_mm';checks=root/'Checks';parts=root/'Accessories';src=root/'Source'
for ff in [cad,prints,checks,parts,src,Path('render')]:ff.mkdir(parents=True,exist_ok=True)
def color(k):
 for pre,h in [('Front','e3dad0'),('Rear','d4c5b7'),('Key','b17642'),('Keeper','856844'),('PCB','107266'),('MK1','d8ae6a'),('Mic_','27373b'),('D1','ef3724'),('D2','58cc79'),('P1_','dc5034'),('P2_','222b37'),('P3_','efa040'),('Motor_wire_1','d14236'),('Motor_wire_2','343435'),('M1_','4c5766'),('Screw','b69367'),('Pad_','47606c'),('Stop_','47606c'),('J1','8d9eae'),('J2','e7dcc9'),('C','c09e7b'),('U8','cc7040'),('U3','cc7040'),('YDL','2b9f91'),('Insulation','2b9f91'),('Swelling','2b8e81'),('Seat_','2b9f91'),('Rotor','758998')]:
  if k.startswith(pre):return h
 return '2f404d'
def assemble(s):
 ass=cq.Assembly(name='Crescent_P1_07B')
 for k,v in s.items():
  col=color(k)
  ass.add(valid(v,k),name=k,color=cq.Color(*(int(col[j:j+2],16)/255 for j in [0,2,4])))
 ass.export(str(cad/'Crescent_07B.step'))
 print('Saved assembly',len(s),flush=True)
if __name__=='__main__':
 s=package7b(True);assemble(s)
 for k,v in s.items():
  if k in ['Front_07B','Rear_07B']:cq.exporters.export(v,str(cad/(k+'.step')))
  v.exportStl('render/'+k+'.stl',tolerance=.004,angularTolerance=.08,relative=False)
 Path('colors.json').write_text(json.dumps({k:color(k) for k in s}))
 print('Source export complete')
