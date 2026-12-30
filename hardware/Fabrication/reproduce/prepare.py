import csv,os,xml.etree.ElementTree as ET,math,re,shutil,hashlib,collections
from pathlib import Path
P=Path(os.environ["P"])
def read(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
def out(p,cols,rows):
 with open(p,'w',newline='',encoding='utf-8') as f:
  w=csv.writer(f);w.writerow(cols);w.writerows(rows)
def hh(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def req(condition,msg):
 if not condition: raise ValueError(msg)
# Strip only the checkout namespace before the original package checks.
positions = read('raw_pos.csv')
for row in positions:
 row['Package']=row['Package'].removeprefix('crescent_p1_winter_')
ps={q['Ref']:q for q in positions}
db={q['Reference']:q for q in read(P/'Assembly/Design_BOM.csv')}
source=read(P/'Assembly/Sourcing_47.csv')
sch={q.get('ref'):q for q in ET.parse('signal.xml').findall('.//comp')}
assert positions==read(P/'Assembly/Placement_mm.csv')
assert len(ps)==66 and db.keys()-ps.keys()=={'M1','C17','C18'}
parts=[];place=[];look=[];used=[]
bodies={q['ref']:q for q in read('review/Fab_origins.csv')}
assert bodies.keys()==ps.keys() and {ref for ref,v in bodies.items() if math.hypot(float(v['center_minus_origin_x']),float(v['center_minus_origin_y']))>.001}=={'J2'}
assert abs(math.dist((111.45,-94.45),(float(bodies['J2']['fab_center_x']),float(bodies['J2']['fab_center_y'])))-.45)<1e-6
for a in source:
 ids=a['References'].split(',')
 if ids==['M1']:continue
 assert len(ids)==int(a['Per PCB']) and re.fullmatch('C[0-9]+',a['JLCPCB code'])
 for k in ids:
  used.append(k)
  q=ps[k];d=db[k];s=sch[k]
  f={z.get('name'):z.text for z in s.findall('./fields/field')}
  for attr,b in [('JLC candidate','JLCPCB code'),('Candidate MPN','MPN')]:
   req(f[attr]==d[attr]==a[b],(k,attr,f[attr],d[attr],a[b]))
  req(q['Val']==d['Value']==s.findtext('value') and d['Footprint']==s.findtext('footprint').replace(':crescent_p1_winter_',':')==a['Footprint'] and d['Footprint'].endswith(':'+q['Package']),k)
  x,y=(q['PosX'],q['PosY']) if k!='J2' else (bodies[k]['fab_center_x'],bodies[k]['fab_center_y'])
  place.append([k,x+'mm',y+'mm',q['Side'].title(),'%g'%(float(q['Rot'])%360)])
 assert len({ps[k]['Val'] for k in ids})==1 or ids in (['C6','C7','C11'],['SW1','SW2','SW3'])
 comment=a['MPN']
 if ids[0][0] in 'CRD':comment=q['Val']+'  '+comment
 parts.append([comment,','.join(ids),q['Package'],a['JLCPCB code']])
 look.append([a['References'],a['MPN'],a['JLCPCB code'],len(ids),3*len(ids),a['Stock shown'],a['Preorder minimum'],a['Estimate days'],a['Route'],a['Snapshot PT'],a['Listing or motor source']])
assert set(used)==ps.keys() and len(used)==len(ps) and len(set(r[3] for r in parts))==len(parts)==46
out('upload/Crescent_P1_21F_BOM.csv',['Comment','Designator','Footprint','LCSC Part #'],parts)
out('upload/Crescent_P1_21F_CPL.csv',['Designator','Mid X','Mid Y','Layer','Rotation'],place)
out('review/Sourcing.csv',['References','Exact MPN','Code','Per board','3 boards before attrition','Snapshot stock','Preorder minimum','Estimated sourcing days','Route','Snapshot PT','JLCPCB link'],look)
def stage():
 rec=[]
 for src,dst in [('main','rigid'),('f1','F1')]:
  for f in sorted(Path(src).iterdir()):
   if f.suffix=='.gbrjob':continue
   target=Path('upload',dst,f.name)
   data=f.read_bytes()
   if f.suffix=='.gtp':
    data=data.replace(b'\r\n',b'\n')  # Windows KiCad also emits CRLF
    pattern=rb'%TO\.C,C1[78]\*%\n(?:X[0-9]+Y-[0-9]+D03\*\n){2}%TD\*%\n'
    matches=re.findall(pattern,data)
    assert len(matches)==2 and sum(b.count(b'D03') for b in matches)==4
    assert set(re.findall(rb'X([0-9]+)Y-([0-9]+)D03',b''.join(matches)))=={(a,b) for a in (b'89530000',b'88570000') for b in (b'112360000',b'113640000')}
    Path('review/Paste_change.txt').write_text('21F front stencil only. Omitted these DNP blocks from this prototype print. Reapply the exclusion on every replot.\n'+b''.join(matches).decode())
    data=re.sub(pattern,b'',data)
   target.write_bytes(data);rec.append([f.name,hh(f),hh(target),'identical' if hh(f)==hh(target) else 'removed C17 C18 paste only'])
 assert len(rec)==16 and sum(x[-1]!='identical' for x in rec)==1
 out('review/Plot_comparison.csv',['File','Original SHA256','Upload SHA256','Change'],rec)
stage()
print('BOM',len(parts),'CPL',collections.Counter(q[3] for q in place))
