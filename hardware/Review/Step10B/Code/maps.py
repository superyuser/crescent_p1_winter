from geometry import *
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Polygon as Patch
from matplotlib.path import Path as P
from matplotlib.patches import PathPatch
from shapely.geometry.polygon import orient
from matplotlib import patheffects as pe
D=Path('Figures');D.mkdir(exist_ok=True)
green='#007468';plane='#d6e8e4';grey='#84a2a4';ink='#173742';blue='#265e9c';gold='#c15b16';dark='#0f635d';darkgold='#883700';violet='#694d91';red='#ab3345';pale='#f3f8f7'
def col(n):
 if n in nets:return blue if n.endswith('N') else gold
 if n=='GND':return green
 if 'CC1' in n:return violet
 return grey
def draw(ax,geo,color,z=0,edge='none',lw=.3,alpha=1):
 for g in parts(geo):
  if g.is_empty or g.area<1e-10:continue
  p=orient(g)
  ax.add_patch(PathPatch(P.make_compound_path(*[P(np.array(r.coords),closed=True) for r in (p.exterior,*p.interiors)]),fc=color,zorder=z,ec=edge,lw=lw,alpha=alpha))
def show(ax,ext,layer,trial=False,allvias=True):
 x,y,X,Y=ext;lim=box(*ext);ax.set_xlim(x,X);ax.set_ylim(Y,y);ax.set_aspect('equal',adjustable='box');ax.axis('off')
 ref=2 if layer==1 else 3
 draw(ax,lim,'#fdf8f3')
 draw(ax,planes[ref]&lim,plane,1,'#86b9b3',.6)
 draw(ax,opening[ref]&lim,'#fff2e5',1.1,'#d49e79',.7)
 uses=json.load(open('Trial/Copper.json'))['tracks'] if trial else tracks
 for n in nets:
  draw(ax,unary_union([trace(t) for t in uses if t[0]==n and t[1]==layer])&lim,col(n),3)
 for p in pads:
  if layer not in p[3] or (p[2] not in nets and not (p[0] in ('U5','J1') and p[1] in ['2','5','A5','B5'])):continue
  g=padshape(p)
  if g.intersects(lim):
   draw(ax,g&lim,col(p[2]),4,'white',.5)
 for n,xy,w,h,_ in vias:
  if not lim.buffer(.35).contains(Point(xy)):continue
  if not allvias and 'CC1' not in n:continue
  ax.add_patch(Circle(xy,w/2,fc=col(n),ec='white',lw=.55,zorder=4))
  ax.add_patch(Circle(xy,h/2,fc='white',ec='none',zorder=5))
def note(ax,s,x,y,co=ink,sz=9,ha='center',stroke=True,angle=0):
 a=ax.text(x,y,s,ha=ha,va='center',color=co,fontsize=sz,weight=600,rotation=angle,zorder=10)
 if stroke:a.set_path_effects([pe.withStroke(linewidth=2.4,foreground='#f4faf8')])
def pin(ax,s,x,y,xx,yy,co=ink,sz=8.7):
 ax.annotate(s,(xx,yy),(x,y),ha='center',va='center',zorder=12,color=co,weight=600,fontsize=sz,bbox=dict(boxstyle='round,pad=.24',facecolor='#ffffff',edgecolor='none',alpha=.98),arrowprops=dict(arrowstyle='-',color=co,lw=1.0,shrinkA=1,shrinkB=0))
def save(f,n):f.savefig(D/(n+'.png'),dpi=260,facecolor='white');plt.close(f)
if __name__=='__main__':
 fig=plt.figure(figsize=(8,2.74));ax=fig.add_axes([0,0,1,1])
 show(ax,(94.35,101.15,111.55,107.04),1)
 for t,x,y in [('34',95.15,104.37),('35',95.15,105.17)]:note(ax,t,x,y,'white',7.2,stroke=False)
 for k in range(1,7):
  p=pad('U5',k);note(ax,str(k),*p[4],'white',8.6,stroke=False)
 note(ax,'U1',95.1,103.69);note(ax,'U5',107.85,101.5)
 note(ax,'D−',96.11,104.1,blue);note(ax,'D+',96.03,105.55,darkgold)
 pin(ax,'5.34 mm   /   0.200 gap',100.78,104.57,100.78,105.83)
 pin(ax,'0.252 gap',103.47,102.79,104.69,104.72)
 pin(ax,'FLASH_CS_N',101.36,106.72,99.55,106.64)
 pin(ax,'BAT_TEMP',106.79,106.27,105.47,105.83)
 pin(ax,'J1 vias',110.72,104.55,110.6,103.58)
 note(ax,'L2 ground',99.13,102,green)
 ax.plot([94.9,95.9],[106.53]*2,color=ink,lw=2,zorder=14)
 note(ax,'1 mm',95.4,106.25,ink,7.7)
 save(fig,'L1')
 fig=plt.figure(figsize=(8,3.62));ax=fig.add_axes([0,0,.555,1])
 show(ax,(109.24,101.6,114.22,105.66),4,True)
 for t in ['A6','B6','A7','B7']:
  p=pad('J1',t);note(ax,t,*p[4],'white',8,stroke=False,angle=-20)
 pin(ax,'G1',111.83,101.96,111.35,101.95,green)
 pin(ax,'G2',109.78,105.35,109.55,105,green)
 pin(ax,'D+',109.7,103.58,110.4,103.41,darkgold)
 pin(ax,'D−',109.7,102.28,110.39,102.48,blue)
 pin(ax,'CC1',113.48,102.81,113.37,103.4,violet)
 pin(ax,'D+ branch',110.92,105.38,110.9,103.7,ink,8.2)
 note(ax,'L3 ground',110.13,101.87,green,8.2)
 ax.add_patch(Circle((112.75,103.86),.2,fc='none',ec=red,lw=1.2,zorder=12))
 for i in [0,1]:
  xx=fig.add_axes([.587,.526-i*.497,.413,.454])
  show(xx,(112.36,103.46,113.64,104.10),4,i,False)
  note(xx,['Before','10B'][i],112.4,103.535,ink,8.4,'left')
  p=[(112.9,103.9),(112.75,103.86)][i]
  xx.add_patch(Circle(p,.011,color='white',zorder=13))
  color=[red,dark][i]
  pin(xx,['Edge clips void','0.105 mm margin'][i],113.285,104.007,*[(112.985,103.854),(112.882,103.77)][i],color,8.1)
 save(fig,'L4')
