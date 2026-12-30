import pcbnew as p,sys,json,glob,collections
src=sys.argv[1] if len(sys.argv)>1 else glob.glob('Board/*.kicad_pcb')[0]
b=p.LoadBoard(src)
def xy(p):return [round(u*1e-6,6) for u in (p.x,p.y)]
def chain(ch):return [xy(ch.CPoint(i)) for i in range(ch.PointCount())]
def poly(g):return [[chain(g.COutline(i))]+[chain(g.CHole(i,j)) for j in range(g.HoleCount(i))] for i in range(g.OutlineCount())]
data={'vias':[],'tracks':[],'pads':[],'fills':[]}
layers=[p.F_Cu,p.In1_Cu,p.In2_Cu,p.B_Cu]
nets=['/D_P','/D_N','/USB_MCU_P','/USB_MCU_N']
for t in b.GetTracks():
 n=t.GetNetname()
 if isinstance(t,p.PCB_VIA):
  data['vias'].append([n,xy(t.GetPosition()),t.GetWidth(p.F_Cu)/1e6,t.GetDrillValue()/1e6,t.GetLayerSet().FmtHex()])
  if n in nets: print(n,'via',xy(t.GetPosition()))
 else:
  l=layers.index(t.GetLayer())+1
  a=[n,l,xy(t.GetStart()),xy(t.GetEnd()),t.GetWidth()/1e6]
  if n in nets:print(*a)
  data['tracks'].append(a)
for f in b.GetFootprints():
 for a in f.Pads():
  lay=[i+1 for i,l in enumerate(layers) if a.IsOnLayer(l)]
  pp=poly(a.GetEffectivePolygon(layers[lay[0]-1])) if lay else []
  u=[f.GetReference(),a.GetNumber(),a.GetNetname(),lay,xy(a.GetPosition()),xy(a.GetSize()),a.GetOrientationDegrees(),xy(a.GetDrillSize()),pp]
  data['pads'].append(u)
  if a.GetNetname() in nets or (a.GetNetname()=='GND' and f.GetReference() in ['J1','U1','U5']):print(*u[:-1])
for z in b.Zones():
 if z.GetIsRuleArea():continue
 for i,l in enumerate(layers):
  if z.HasFilledPolysForLayer(l):
   g=poly(z.GetFilledPolysList(l))
   data['fills'].append([z.GetNetname(),i+1,g])
   print('zone',z.GetNetname(),i+1,'islands',len(g),'paths',sum(len(u) for u in g),'vertices',sum(len(j) for u in g for j in u))
print('track widths',collections.Counter(u[4] for u in data['tracks']))
print('layer,net',collections.Counter(str(u[1])+' '+u[0] for u in data['tracks'] if u[1] in [2,3]))
print('vias',collections.Counter(tuple(u[2:]) for u in data['vias']))
json.dump(data,open(sys.argv[2] if len(sys.argv)>2 else 'Board/Copper.json','w'))
