"""Rebuild the three static portfolio figures from the supplied 21F data."""
from pathlib import Path
import csv
import re
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, FancyBboxPatch
from matplotlib.transforms import Affine2D
from matplotlib.font_manager import FontProperties

out = Path(__file__).resolve().parent
src = out.parents[1] / "hardware"
mpl.rcParams.update({"svg.fonttype":"path","svg.hashsalt":"crescent","axes.unicode_minus":False})
ink, muted, rule = "#221F1D", "#595653", "#DFDCD8"
rust, metal, moss = "#9D4326", "#E5AE80", "#155550"
white = "#FFFFFF"

def csv_rows(file):
    with (src/file).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def page(height):
    global fig, ax
    fig = plt.figure(figsize=(672/72,height/72),dpi=144,facecolor=white)
    ax = fig.add_axes([0,0,1,1], xlim=(0,672), ylim=(height,0))
    ax.set_axis_off()

def txt(x,y,s,size=14,color=ink,align="left",face="ui"):
    face = {"ui":"Segoe UI","semibold":"Segoe UI","title":"Georgia","mono":"Consolas"}[face],face
    prop=FontProperties(family=face[0],weight=600 if face[1]=="semibold" else 400,size=size)
    return ax.text(x,y,s,fontproperties=prop,ha=align,va="center",color=color,zorder=12)

def line(x,y,c=rule,lw=1,**kwargs):
    ax.plot(x,y,color=c,lw=lw,solid_capstyle="round",**kwargs)

def save(stem):
    fig.canvas.draw()
    for t in ax.texts:
        b=t.get_window_extent()
        assert b.x0>=0 and b.y0>=0 and b.x1<=fig.bbox.width and b.y1<=fig.bbox.height,t.get_text()
    fig.savefig(out/(stem+".svg"),metadata={"Date":None})
    fig.savefig(out/(stem+".png"),dpi=180)
    plt.close(fig)

def board():
    # Use the outline vertices and body dimensions from the assembly dataset.
    raw=(src/"Assembly/Placement.html").read_text(encoding="utf-8")
    boundary=raw.split('<polygon points="',1)[1].split('"',1)[0]
    outline=np.array([[float(x)-100,-float(y)-100] for x,y in (p.split(",") for p in boundary.split())])
    pattern=r'<g id="ref(\w+)" class="part".*?<rect class="body".*?width="([^"]+)" height="([^"]+)".*?translate\(([^ ]+) ([^)]+)\) rotate\(([^)]+)\)'
    parts={k:tuple(map(float,v)) for k,*v in re.findall(pattern,raw)}
    placement=csv_rows("Assembly/Placement_mm.csv")
    assert len(parts)==len(placement)==66
    page(616)
    txt(16,26,"Component placement",25,face="title")
    txt(656,28,"P1   /   21F     ·     4 layers",13,muted,"right","mono")
    line([16,656],[52,52])
    scale=7.25
    for side,y0,sgn in (("top",162,1),("bottom",432,-1)):
        names=[v["Ref"] for v in placement if v["Side"]==side]
        body=outline*[sgn,1]*scale+[336,y0]
        ax.add_patch(Polygon(body,closed=True,fc="#E4EFEA",ec=moss,lw=1.1,zorder=1))
        for dx in [-12.5,12.5]:
            ax.add_patch(Circle((336+dx*scale,y0-11.6*scale),scale,fc=white,ec=moss,lw=1))
        txt(336,y0-80,side.capitalize(),20,align="center",face="title")
        txt(336,y0-58,f"{len(names)} placements",13,muted,"center")
        labels = ([
            ("SW1","Record",-1,-65), ("SW2","Bookmark",-1,-6), ("SW3","Battery check",-1,64),
            ("MK1","Microphone",1,-65), ("U6","USB protection",1,62),
            ("U1","Bluetooth LE + MCU",1,116)
        ] if side=="top" else [
            ("J2","Battery connector",-1,-65),("U3","Charger",-1,-8),("J1","USB-C",-1,74),
            ("U7","Haptic driver",1,-65),("D1","Status LEDs",1,14),
            ("U2","64 MiB flash",1,90)
        ])
        selected={a[0] for a in labels}|{"D2"}
        points={}
        for key in names:
            w,h,u,v,angle=parts[key]
            x,y=336+u*scale,y0+v*scale
            points[key]=(x,y)
            w,h=w*scale,h*scale
            fill=(rust if key.startswith(("D","SW")) else moss) if key in selected else "#93ACA2"
            rect=FancyBboxPatch((-w/2,-h/2),w,h,boxstyle="round,pad=0,rounding_size=1.2",
                               fc=fill,ec=white,lw=.48,zorder=3,
                               transform=Affine2D().rotate_deg(angle).translate(x,y)+ax.transData)
            ax.add_patch(rect)
            if key.startswith("SW"):
                ax.add_patch(Circle((x,y),4.4,fc=metal,ec="none",zorder=4))
        for k,label,d,dy in labels:
            x,y=points[k]
            if k=="U1": x+=21; y+=28
            if k=="U2": x+=16; y+=10
            if k=="U3": y-=2
            if k=="D1": x+=2
            anchor=336+165*d
            yy=y0+dy
            # Keep leaders clear of the other labels and route outside the board.
            elbow=336+d*147
            if k=="U3": elbow=336-83
            if k=="U6": elbow=336+137
            if k=="U1": elbow=336+71
            if k=="U2": elbow=336+78
            xpts=[x,elbow,anchor]
            ypts=[y,yy,yy]
            line(xpts,ypts,white,2.6,zorder=6)
            line(xpts,ypts,"#52625B",.92,zorder=7)
            ax.add_patch(Circle((x,y),2.6,fc=white,ec="#52625B",lw=.9,zorder=8))
            if k=="D1":
                x2,y2=points["D2"]
                line([x2,elbow],[y2,yy],white,2.6,zorder=6)
                line([x2,elbow],[y2,yy],"#52625B",.92,zorder=7)
                ax.add_patch(Circle((x2,y2),2.6,fc=white,ec="#52625B",lw=.9,zorder=8))
            align="left" if d==1 else "right"
            txt(anchor+8*d,yy-6,label,14.2,ink,align,"semibold")
            txt(anchor+8*d,yy+12,k if k!="D1" else "D1 / D2",12.2,muted,align,"mono")
    line([16,656],[314,314])
    line([16,656],[582,582])
    txt(16,599,"Each side faces the viewer. Component outlines are simplified.",13,muted)
    save("PCB-placement")

def usb():
    records=[r for r in csv_rows("Simulation/USB_ramp_check.csv") if r["Rev"]=="21D"]
    assert len(records)==4
    page(352)
    txt(16,25,"Peak USB voltage at U1",25,face="title")
    txt(656,26,"ngspice   /   light load",13,muted,"right","mono")
    line([16,656],[50,50])
    txt(16,77,"Starting voltage",13,muted,face="semibold")
    txt(149,77,"Delay",13,muted,face="semibold")
    pos=lambda v: 220+(v-5.35)*2010
    txt(pos(5.50),77,"5.50 V reference",13,rust,"center","semibold")
    for level in [5.35,5.40,5.45,5.50,5.55]:
        x=pos(level)
        ref=level==5.50
        if ref:
            line([x,x],[95,260],rust,1.25,linestyle=(0,(3,3)))
        else:
            line([x,x],[257,262],rule,.9)
        txt(x,278,f"{level:.2f} V",12.5,rust if ref else muted,"center","mono")
    for i,r in enumerate(records):
        y=[114,153,206,245][i]
        v=float(r["U1 VBUS peak V"])
        p=pos(v)
        col=rust if v>5.5 else moss
        if not i%2:
            txt(16,y+19,"5.25 V" if i==0 else "Near cutoff",15,ink,face="semibold")
        txt(149,y,r["Assumed delay us"]+" µs",14,ink)
        line([pos(5.50),p],[y,y],col,2.6)
        ax.scatter([p],[y],s=63,c=col,marker="D" if v>5.50 else "o",zorder=4)
        txt(p+12 if v>5.5 else p-12,y,f"{v:.3f}",14,col,"left" if v>5.5 else "right","semibold")
    line([16,656],[179,179],rule,.75)
    line([16,656],[297,297])
    txt(16,314,"The simulated fault starts at 5.25 V or 0.1 mV below cutoff and rises at 0.055 V/µs.",13,muted)
    txt(16,334,"The 21D circuit carries over to 21F. Doubling the assumed delay tests sensitivity.",13,muted)
    save("USB-transients")

def nfc():
    data=np.loadtxt(src/"NFC/Checks/tuning_sweep.csv",delimiter=",",skiprows=1)
    coil=np.loadtxt(src/"NFC/Flex/Winding_mm.csv",delimiter=",",skiprows=1)
    assert len(coil)==84
    page(354)
    txt(16,26,"NFC tuning estimate",25,face="title")
    txt(656,27,"F1 flex   /   13.56 MHz",13,muted,"right","mono")
    line([16,656],[50,50])
    txt(17,78,"Ten-turn coil",15,ink,face="semibold")
    txt(295,78,"Capacitance per tuning capacitor (pF)",14,ink,face="semibold")
    ax.add_patch(FancyBboxPatch((17,105),216,120,boxstyle="round,pad=0,rounding_size=7",
        facecolor="#FCF1E2",edgecolor="#C88B52",lw=.8))
    line(17+coil[:,0]*12,105+coil[:,1]*12,rust,1.92,solid_joinstyle="round")
    for p in coil[[0,-1]]:
        ax.add_patch(Circle((17+12*p[0],105+12*p[1]),3.8,fc=rust,ec="none",zorder=5))
    txt(125,248,"18 × 10 mm",15,ink,"center")
    txt(125,270,"Single-sided flex",13,muted,"center")
    fx=lambda v:295+(v-.8)*107
    fy=lambda v:239-(v-50)*.46
    for c in (100,200,300):
        line([fx(.8),fx(4)],[fy(c)]*2,rule,.8)
        txt(286,fy(c),str(c),12.6,muted,"right","mono")
    for u in (.8,1.6,2.4,3.2,4.0):
        txt(fx(u),249,f"{u:.1f}",12.5,muted,"center","mono")
    line(fx(data[:,0]),fy(data[:,2]),moss,2.3)
    for u in (1.4,2.4):
        v=data[np.isclose(data[:,0],u),2][0]
        ax.scatter([fx(u)],[fy(v)],s=38,c=moss,zorder=4)
        txt(fx(u)+10,fy(v)-12,f"{v:.1f} pF",13,moss,face="semibold")
    txt(465,273,"Assembled inductance (µH)",13,muted,"center")
    line([16,656],[295,295])
    txt(16,313,"The calculation assumes 6 pF of pin and stray capacitance per side.",13,muted)
    txt(16,333,"C17 and C18 stay unpopulated until the assembled coil can be measured.",13,muted)
    save("NFC-tuning")

if __name__=="__main__":
    board()
    usb()
    nfc()
