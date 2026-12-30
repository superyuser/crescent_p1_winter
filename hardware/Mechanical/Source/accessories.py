import ezdxf,csv,math
from pathlib import Path
root=Path('Crescent_07B_Enclosure')
acc=root/'Accessories'
acc.mkdir(parents=True,exist_ok=True)
def book(name,rows):
 with open(acc/(name+'.csv'),'w',newline='',encoding='utf-8-sig') as f:csv.writer(f).writerows(rows)
book('Mechanical_BOM',[
['Part','Qty','Material or type','Dimensions in mm','Assembly note'],
['Front & rear', '1 each','Tough insulating polymer','42 OD / 14.4 opening','Accurate resin or machined trial. Ream critical bores. Tap the tray.'],
['REC / MARK / BAT','1 each','Smooth rigid polymer','3.08 head / 1.80 stem / 1.03 tip','Dots 1 / 2 / 3. Set each stop after testing.'],
['Keeper_x3','3','Rigid polymer','2.95 OD / 1.94 ID / 0.40','File contains one. Bond to stem alone.'],
['H1 H2 screws','2','Cross-recess pan head M1.6 x 0.35','8 under head / max head 3.20 x 1.30','Verify actual fit and usable thread depth.'],
['Mic gasket','1','Soft closed-cell non-shedding acoustic foam with adhesive','OD 2.00 / ID 1.10 / 1.50 free stack','1.24 installed. Use a precision die cut. Verify load, squeeze and recovery.'],
['H1 H2 pads','2','Compliant dielectric foam','OD 3.60 / ID 2.10 / 0.25 free stack','0.20 installed. Locate under front posts.'],
['Lower stop pads','2','Compliant dielectric foam','OD 1.60 / 0.40 free stack','0.30 installed. Locate under front stops.'],
['D1 D2 straight guides','2','Optical-grade PMMA or PC rod','1.00 diameter / 8.15 length','Polish both ends. Flush outside. Confirm light transfer and separation.'],
['M1 mounting strip','1','PSA compatible with motor sleeve and tray','2.80 x 7.00 x 0.20 installed','Stationary sleeve only. Test shear, clocking and vibration.'],
['Adhesives','as needed','Compatible non-blooming adhesive for light guides and polymer keeper bonds','Metered fillets outside moving / optical surfaces','Qualify on scrap. Bond lines outside modeled hardware need separate clearance checks.'],
['Inert stack gauges','1 each','Nonconductive test block','22 x 10 x 7.00 and 7.20','Trial only. Includes seat, pack, growth and film. Use one at a time.'],
['Battery seat and film','1 each','Model allowances pending pack approval','0.25 seat / 0.15 dielectric film','Separate 0.60 reserve is empty volume. See electrical holds.']])
book('Bench_record',[['Test','Check','Observed value / units','Run or sample ID','Pass or rework','Notes']]+[[a,b,'','','',''] for a,b in [
('Process','Check six coupon diameters in order from notch and stem free sliding'),
('H1/H2','Verify full thread, bottom clearance and material on a tapped sample before assembly'),
('PCB','Check post coplanarity and movement during plugging and button presses'),
('Stack','7.00 then 7.20 inert stack. Check for witness transfer, pressure and rocking'),
('Harness','Confirm keyed sample, no strain, pinch marks or rotor contact after reopening'),
('Mic','Inspect ring imprint and open bore. Measure installed seal height and offset'),
*[(sw,'Record rest gap, actual click travel, stop travel, open at rest, return and binding') for sw in ['SW1 REC','SW2 MARK','SW3 BAT']],
('J1','Compare full insertion against bare board with both cable sizes and both orientations'),
('D1 and D2','Inspect separate colors under room light and check leakage'),
('M1','Verify rotor clearance, adhesion and retained wire position during motor test'),
('MK1','Compare open and sealed capture level and spectrum, then repeat with motor running'),
('After test','Inspect for loose keepers, damaged threads, lip cracks or board wear')]])
def start(layers):
 global d,m
 d=ezdxf.new('R2010');d.units=4;m=d.modelspace()
 for n,c in layers:d.layers.add(n,color=c)
def circle(x,y,r,n):m.add_circle((x,y),r,dxfattribs={'layer':n})
def pl(pts,n,closed=True):m.add_lwpolyline(pts,close=closed,dxfattribs={'layer':n})
def save(file):
 f=acc/(file+'.dxf');d.saveas(f);d1=ezdxf.readfile(f);assert d1.units==4 and not d1.audit().has_errors
for key,qty,od,id in [('MK1_free_1p50',1,2,1.1),('H_pads_free_0p25',2,3.6,2.1),('Stop_pads_free_0p40',2,1.60,0),('M1_strip_installed_0p20',1,0,0)]:
 start([('CUT',7)])
 for k in range(qty):
  if od:circle((od+2)*k,0,od/2,'CUT')
  else:pl([(0,0),(2.8,0),(2.8,7),(0,7)],'CUT')
  if id:circle((od+2)*k,0,id/2,'CUT')
 save('Cut_'+key+'_mm')
start([('NOMINAL',8),('SWITCH',2),('MOTOR',5),('LED',3),('HARDWARE',6),('MIC',4),('PLUS',1),('MINUS',7),('PACK',9)])
circle(0,0,21,'NOMINAL');circle(0,8.4,7.20,'NOMINAL')
for x in [-12.5,12.5]:circle(x,11.60,.92,'HARDWARE')
for x,y,r in [(-9.20,-15.94,.90),(9.2,-15.94,.90),(-11.45,.04,.68)]:circle(x,y,r,'HARDWARE')
for x,y in [(-13.83,4.41),(-14.91,.81),(-11.55,-9.41)]:circle(x,y,1.54,'SWITCH')
circle(13.912,4.36,.75,'MIC')
for x,y in [(-14.4,-3.5),(-13.84,-7.2)]:circle(x,y,.50,'LED')
def xy(u,v):
 a=math.radians(10.10);return (-16.57+u*math.cos(a)+v*math.sin(a),.15-u*math.sin(a)+v*math.cos(a))
for r,b,e in [(1.4,-3.5,3.5),(2,-4.35,4.35),(1.8,4.35,9.35)]:pl([xy(-r,b),xy(r,b),xy(r,e),xy(-r,e)],'MOTOR')
pl([(-12.55,-11.55),(9.45,-11.55),(9.45,-1.55),(-12.55,-1.55)],'PACK')
for i,n in [(1,'PLUS'),(2,'MINUS')]:
 with open(root/'Checks'/('Motor_wire_%d_mm.csv'%i)) as f:
  pts=[(float(q['X']),float(q['Y'])) for q in csv.DictReader(f)]
 pl([v for j,v in enumerate(pts) if not j or v!=pts[j-1]],n,False)
save('Placement_reference_mm')
