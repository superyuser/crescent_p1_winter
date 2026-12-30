from verification import *
usb=[]
def test(desc,x=20.1,offset=0,dz=0,w=12.35,h=6.50):
 t=rot(cube(x+7.5,offset,5.22+dz,15,w,h),-20)
 v=gap(t,C);u=gap(t,cases)
 usb.append([desc,round(x,3),round(offset,3),round(dz,3),w,h,u,v,ov(t,C),round(v-.05,5)])
 print('USB',desc,u,v,flush=True)
test('10 x 5.5',w=10,h=5.50)
test('Large flush')
test('Large 0.10 inward',20.0)
test('Large 0.15 inward',19.95)
for x in [-.2,.2]:
 for z in [-.2,.2]:
  test('Large offset and 0.20 inward',19.90,x,z)
test('Large 0.25 inward',19.85,0,.20)
test('Large 0.30 inward',19.80,0,.20)
csvout(checks/'USB_sweep.csv',['Case','Shoulder_X_mm','Y_offset_mm','Z_offset_mm','Width_mm','Height_mm','06C_gap_mm','07B_gap_mm','07B_overlap_mm3','07B_margin_over_0.05_mm'],usb)
assert min(v[7] for v in usb[:8])>=.05
# sweep moving key and retaining ring, switch plunger retracts only after first contact
rows=[]
for i,(x,y) in enumerate(sw,1):
 mkey=obj['Key_'+str(i)]
 keep=obj['Keeper_'+str(i)]
 def checkpose(d):
  key=mkey.translate((0,0,-d));collar=keep.translate((0,0,-d))
  pl=cyl(x,y,deck+1.25,.75,.4-max(0,d-.15))
  tool=cmp([key,collar])
  toolbox=bounds(tool)
  near={k:v for k,v in obj.items() if k not in ['Key_'+str(i),'Keeper_'+str(i),'Plunger_'+str(i)] and bb(boxes[k],toolbox)<.0001}
  inter=sum(ov(tool,v) for v in near.values())+ov(tool,pl)
  rows.append([i,round(d,4),round(max(0.,d-.15),4),gap(pl,key),gap(key,F),gap(collar,F),gap(key,obj['SW'+str(i)]),round(inter,7)])
  assert inter<1.e-5,(i,d,inter)
 for d in [0,.06,.12,.15,.18,.24,.30,.33,.36]:checkpose(d)
 print('Key',rows[-1],flush=True)
 assert ov(mkey.translate((0,0,-.38)),F)>.01
csvout(checks/'Key_sweep.csv',['Switch','Cap_travel_mm','Plunger_compression_mm','Tip_gap_mm','Min_key_lid_mm','Ring_lid_gap_mm','Key_body_gap_mm','Overlap_mm3'],rows)
# Verify planes at both larger and smaller vent / switch envelopes.
for k in [1,2,3]:
 key=obj['Key_'+str(k)]
 print('Head protrusion',k,round(bounds(key)[5]-12.75,4),gap(key,obj['Plunger_'+str(k)]))
assert abs(gap(obj['Key_1'],obj['Plunger_1'])-.15)<1e-5
# Nose and motor gaps under centered stack.
for h in [7.0,7.2]:
 block=cube(-1.55,-6.55,-1.9+h/2,22,10,h)
 print('dummy',h,gap(obj['U8'],block),ov(B,block),flush=True)
 assert ov(B,block)==0
# horizontal approach plus plate registration holds
for face in [F,B]:
 print('nose gap',gap(face,obj['J1']))
for idx in [1,2]:
 h=obj['Screw_'+str(idx)]
 print('H'+str(idx),'board-to-shank clearance',gap(h,board),'thread core minimum',gap(h,B))
 for sign in [-1,1]:
  sh=h.translate((.1*sign,0,0))
  print('shift/check board only',gap(sh,board))
for k in ['M1_VZ3_body','Rotor_keepout','Motor_wire_1','Motor_wire_2']:
 print(k,'to led 1 and 2',gap(obj[k],obj['D1_Rod']),gap(obj[k],obj['D2_Rod']))
print('PASS')
