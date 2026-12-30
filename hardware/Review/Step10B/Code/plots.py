"""Generate Step 10B plots and validate the CSV tables. Units are in the headers."""
from pathlib import Path
import csv,math
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.colors import LinearSegmentedColormap as LM,Normalize
from matplotlib.patches import Polygon
R=Path(__file__).resolve().parents[1]
D=R/'Data'
F=R/'Figures'
def read(name):return list(csv.DictReader(open(D/(name+'.csv'))))
s,c,p=map(read,('Sweep','Convergence','Pitch'))
assert len(s)==380 and len(c)==76 and len(p)==56
assert len({(v['case'],v['profile']) for v in s})==380
for v in s+c+p:
    assert max(map(lambda k: float(v[k]),['charge_rel','energy_rel','residual_rel']))<1e-7
    assert abs(float(v['Zdiff_ohm'])-2e12/(299792458*math.sqrt(float(v['Codd_pF_m'])*float(v['Cair_odd_pF_m']))))<1e-8
ink='#153643'
teal='#096960'
rust='#a04710'
mpl.rcParams.update({'font.size':9,'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,'axes.edgecolor':ink,'axes.linewidth':.65,'font.family':'DejaVu Sans'})
cm=LM.from_list('pair',['#306a9a','#75accc','#c7e1ed','#f5f5ed','#f4d8b0','#e9a055','#b75327'])
norm=Normalize(75,105)
W=np.arange(250,351,10)
G=np.arange(140,301,10)
fig=plt.figure(figsize=(8.1,3.85))
profiles=['stack','calculator']
sets=[]
checks=[]
for i,pr in enumerate(profiles):
    ax=fig.add_axes([.08+.425*i,.165,.356,.724])
    grid={(round(float(t['width_mm'])*1000),round(float(t['gap_mm'])*1000)):float(t['Zdiff_ohm']) for t in s if t['profile']==pr and 'grid' in t['study']}
    assert len(grid)==187
    z=np.array([[grid[w,g] for w in W] for g in G])
    assert np.all(np.diff(z,axis=1)<0) and np.all(np.diff(z,axis=0)>0)
    sets.append({k for k,v in grid.items() if 81<=v<=99})
    checks.append(dict(profile=pr,grid_min_ohm=z.min(),grid_max_ohm=z.max(),grid_in_window=len(sets[-1]),dZ_per_10um_width_fixed_gap=(grid[310,200]-grid[290,200])/2,dZ_per_10um_gap_fixed_width=(grid[300,210]-grid[300,190])/2,dZ_per_10um_width_fixed_pitch=(grid[310,190]-grid[290,210])/2))
    ax.pcolormesh(W,G,z,cmap=cm,norm=norm,shading='nearest')
    ax.set_xlim(250,350);ax.set_ylim(140,300)
    curves=ax.contour(W,G,z,[81,90,99],colors=[ink,teal,ink],linewidths=[1,2,1],linestyles=['--','-','--'])
    ax.clabel(curves,levels=[81,90,99],manual=[(339,156),(324,267),(270,278)],inline=True,fmt='%d Ω',fontsize=8)
    ax.set_title(['35 µm  •  stack','40.64 µm  •  calculator'][i],size=10.4,weight='bold',pad=9)
    ax.set_yticks(np.arange(140,301,40))
    ax.set_xlabel('Base width (µm)',labelpad=4)
    ax.set_xticks([250,275,300,325,350])
    ax.tick_params(length=2.3)
    if not i:ax.set_ylabel('Edge gap (µm)',labelpad=5)
    for g,marker,name in [(200,'o','Main'),(251.543289,'D','Diagonal')]:
        ax.scatter([300],[g],color=ink,s=39,edgecolor='white',linewidth=1.1,zorder=6,marker=marker)
        ax.annotate(name,(300,g),xytext=(7,0) if g==200 else (-7,0),textcoords='offset points',fontsize=8.1,ha='left' if g==200 else 'right',va='center',weight='bold',bbox=dict(boxstyle='round,pad=.18',fc='white',ec='none',alpha=.94))
cb=fig.colorbar(mpl.cm.ScalarMappable(norm=norm,cmap=cm),cax=fig.add_axes([.895,.165,.02,.724]),ticks=[75,81,90,99,105])
cb.ax.set_title('Ω',pad=6,fontsize=9)
fig.savefig(F/'Sweep.png',dpi=260)
plt.close(fig)
for row in checks:row['both_in_window']=len(sets[0]&sets[1])
with (D/'Sensitivity.csv').open('w',newline='') as fp:
    wr=csv.DictWriter(fp,fieldnames=checks[0].keys());wr.writeheader();wr.writerows(checks)
for r in checks:print(r)
fig=plt.figure(figsize=(8,2.08))
pal=LM.from_list('voltage',['#275f98','#9ec8e4','#f7fbf7','#f7c497','#be591b'])
ax=fig.add_axes([.062,.16,.835,.78])
data=np.load(D/'stack_P001.npz')
def mirrored(z,sign=1):return np.c_[sign*z[:,:0:-1],z]
X=mirrored(data['X'],-1)
Y=mirrored(data['Y'])
V=mirrored(data['V'],-1)
ax.contourf(X,Y,V,levels=np.linspace(-1,1,81),cmap=pal,vmin=-1,vmax=1)
ax.contour(X,Y,V,levels=np.arange(-.9,.92,.1),colors=ink,alpha=.48,linewidths=.48)
for k in [-1,1]:
    ax.add_patch(Polygon([(k*.1,.2104),(k*.4,.2104),(k*.39111,.2454),(k*.10889,.2454)],fc=ink,ec='none',zorder=6))
    ax.text(k*.25,.228,('−1 V' if k==-1 else '+1 V'),fontsize=8.5,color='white',weight='bold',ha='center',va='center',zorder=7)
    ax.plot([k*.10889,k*.10889,k*.39111,k*.39111],[.2454,.26064,.26064,.2454],lw=.75,color=teal)
    dx=.00889*.03048/.035
    ax.plot([k*(.4-dx),k*.86],[.24088]*2,color=teal,lw=.7)
    ax.plot([0,k*(.10+dx)],[.24088]*2,color=teal,lw=.7)
ax.axhline(.2104,c=teal,lw=.7)
ax.axhline(0,c=ink,lw=4)
for x,y,t in [(-.74,.325,'Air'),(-.68,.118,'7628'),(.65,.049,'L2 ground')]:
    ax.text(x,y,t,ha='center',va='center',size=9,weight='bold')
ax.set_xlim(-.85,.85);ax.set_ylim(0,.408);ax.set_aspect('equal')
ax.set_xticks([-.8,-.4,0,.4,.8]);ax.set_yticks([0,.2,.4]);ax.set_ylabel('mm')
ax.tick_params(length=2)
cb=fig.colorbar(mpl.cm.ScalarMappable(norm=Normalize(-1,1),cmap=pal),cax=fig.add_axes([.921,.18,.015,.74]),ticks=[-1,0,1])
cb.ax.set_yticklabels(['−1 V','0 V','+1 V'])
fig.savefig(F/'Potential.png',dpi=265)
plt.close(fig)
for case in ('P001','P002'):
    for pr in profiles:
        match=[v for v in c if v['profile']==pr and v['case']==case]
        z=lambda r,L:next(float(v['Zdiff_ohm']) for v in match if float(v['r'])==r and int(v['extent_mm'])==L)
        print(case,pr,'mesh delta',z(3.6,6)-z(2.5,6),'domain delta',z(1.8,24)-z(1.8,6))
        assert abs(z(3.6,6)-z(2.5,6))<.011 and abs(z(1.8,24)-z(1.8,6))<.009
print('PASS')
