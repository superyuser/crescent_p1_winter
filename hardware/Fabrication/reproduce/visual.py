from readback import *
from html import escape
def xy(v):return ' '.join(f'{x:.5f},{y:.5f}' for x,y in v)
def stroke(pts,w,c):return f'<polyline points="{xy(pts)}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
def draw(q,color):
 shape,r,p,n,pt,pen=q
 if shape=='polygon':return f'<polygon points="{xy(pt)}" fill="{color}"/>'
 t,a=pen
 if shape=='line':return stroke(pt,a[0],color)
 x,y=pt
 if t=='C':s=f'<circle r="{a[0]/2}"/>'
 elif t=='R':s=f'<rect x="{-a[0]/2}" y="{-a[1]/2}" width="{a[0]}" height="{a[1]}"/>'
 elif t=='RoundRect':
  pts=list(zip(a[1:-1:2],a[2:-1:2]))
  s=f'<polygon points="{xy(pts)}" stroke="{color}" stroke-linejoin="round" stroke-width="{2*a[0]}"/>'
 elif t=='HorizOval':s=stroke([a[1:3],a[3:5]],a[0],color)
 else:
  assert t.startswith('Outline')
  pts=list(zip(a[:-1:2],a[1:-1:2]))
  s=f'<polygon points="{xy(pts)}" transform="rotate({a[-1]})"/>'
 return f'<g transform="translate({x} {y})" fill="{color}">{s}</g>'
def art(layer,c):return ''.join(draw(q,c) for q in layer)
def scene(sign):
 mask,cu,paste,side=('gts','gtl','gtp','top') if sign==1 else ('gbs','gbl','gbp','bottom')
 s=f'<svg viewBox="-21 -15.3 42 36.3"><g transform="matrix({sign} 0 0 -1 {-100*sign} -100)"><polygon points="{xy(board)}" fill="#104546" stroke="#62c2af" stroke-width=".08"/>'
 s+=art(G[mask],'#ffcf75')
 s+=art(G['gto' if sign==1 else 'gbo'],'#fffef5')
 s+='<g class="paste">'+art(G[paste],'#56e7ec')+'</g>'
 for key in holes:
  for v,d in holes[key]:
   c='#0b1a28' if key=='NPTH' or len(v)==2 else '#2d6261'
   s+=stroke(v,d,c) if len(v)==2 else f'<circle cx="{v[0][0]}" cy="{v[0][1]}" r="{d/2}" fill="{c}"/>'
 s+='</g>'
 for r,q in ps.items():
  if side!=q['Side']:continue
  b=bodies[r];w,h,x,y=[float(b[f]) for f in ['local_span_x','local_span_y','fab_center_x','fab_center_y']]
  x,y=sign*(x-100),-100-y
  s+=f'<g id="ref{r}" class="part" data-key="{r}"><title>{r} · {escape(db[r]["Candidate MPN"])}</title>'
  s+=f'<rect class="body" x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx=".07" transform="translate({x} {y}) rotate({-sign*float(q["Rot"])})"/>'
  if r[0] in 'MUQDJ':
   dot=next(f[4] for f in flashes(G[cu]) if f[1]==r and f[2]==('A1' if r=='J1' else '1'))
   s+=f'<circle class="pin" cx="{sign*(dot[0]-100)}" cy="{-100-dot[1]}" r=".136" fill="#ff735d" stroke="#101e2a" stroke-width=".05"/>'
  fs=.77 if r[0] in 'JU' else (.46 if w<1.2 else .56)
  s+=f'<text x="{x}" y="{y+.34*fs}" font-size="{fs}">{r}</text></g>'
 return s+'</svg>'
def fpc():
 return f'<svg viewBox="99.75 -110.25 18.5 10.5"><g transform="translate(0,-210) scale(1,-1)"><polygon points="{xy(flex)}" fill="#713e14"/>'+art(F['gtl'],'#f7b454')+art(flashes(F['gtl']),'#fff3ce')+'</g></svg>'
def entry(k):
 q=ps[k];obj=next(r for r in cpl if r['Designator']==k)
 return f'<option value="{k}">{k} · {escape(q["Val"])}</option>'
keys=sorted(ps,key=lambda s:(re.sub(r'\d','',s),int(re.search(r'\d+',s).group())))
import json
info={r['Designator']:'  ·  '.join([r['Layer'],db[r['Designator']]['Candidate MPN'],db[r['Designator']]['JLC candidate'],r['Mid X']+' / '+r['Mid Y'],r['Rotation']+'°']) for r in cpl}
text=Path('page.txt').read_text().replace('@@TOP@@',scene(1)).replace('@@BOT@@',scene(-1)).replace('@@FLEX@@',fpc()).replace('@@SELECT@@',''.join(map(entry,keys))).replace('@@INFO@@',json.dumps(info))
Path('Crescent_P1_Placement.html').write_text(text)
