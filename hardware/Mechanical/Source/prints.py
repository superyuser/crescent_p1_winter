from verification import *
import struct
def q(n):return round(n,6)
def data(file,headers,rows):csvout(file,headers,rows)
def check_stl(file):
 with open(file,'rb') as fp:
  fp.read(80)
  n=struct.unpack('<I',fp.read(4))[0]
  tri=np.fromfile(fp,dtype=[('norm','<3f'),('vert','<9f'),('att','<H')],count=n)['vert'].astype(float).reshape((n,3,3))
  assert not fp.read()
 bounds=np.array([tri.min(axis=(0,1)),tri.max(axis=(0,1))])
 volume=np.einsum('ij,ij->',tri[:,0],np.cross(tri[:,1],tri[:,2]))/6
 ar=np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)/2
 vtx,idx=np.unique(tri.reshape(-1,3),axis=0,return_inverse=True)
 ix=idx.reshape(-1,3)
 ed=np.column_stack((ix.ravel(),np.roll(ix,-1,axis=1).ravel()))
 _,cnt=np.unique(np.sort(ed,axis=1),axis=0,return_counts=True)
 assert (cnt==2).all() and len(np.unique(ed,axis=0))==len(ed) and ar.min()>0 and volume>0
 return [file.name,n,q(volume),*np.round(bounds[1]-bounds[0],6),'closed, consistently wound']
def make(s,name,step=False):
 if step:
  cq.exporters.export(s,str(cad/(name+'.step')))
  t=cq.importers.importStep(str(cad/(name+'.step'))).val()
  assert t.isValid() and len(t.Solids())==1 and abs(t.Volume()-s.Volume())<.002
 # export in mm
 s.exportStl(str(prints/(name+'.stl')),tolerance=.003,angularTolerance=.065,relative=False)
 res=check_stl(prints/(name+'.stl'))
 print(res,flush=True)
 return res
out=[]
for k in ['Front_07B','Rear_07B']:
 # Reload separate shapes for independent mesh quality
 s=cq.importers.importStep(str(cad/(k+'.step'))).val()
 assert s.isValid() and abs(s.Volume()-obj[k].Volume())<1e-4
 out.append(make(s,k))
for i in (1,2,3):
 x,y=sw[i-1]
 s=obj['Key_'+str(i)].translate((-x,-y,-13.69)).rotate((0,0,0),(1,0,0),180)
 out.append(make(s,['REC','MARK','BAT'][i-1]+'_Key_'+str(i),True))
s=obj['Keeper_1'].translate((-sw[0][0],-sw[0][1],-11.35))
out.append(make(s,'Keeper_x3',True))
# Calibration strip. Test bore, push-key and fit tolerances before committing to the full shells.
blank=cube(0,0,1.,22,5,2)
blank=empty(blank,*[cyl(-9+3.60*i,0,-1,d/2,4) for i,d in enumerate([1.13,1.25,1.50,1.84,2.10,2.24])],cube(-10.85,2.32,1.0,1.6,1.8,4))
out.append(make(valid(blank,'bore coupon'),'Bore_coupon',True))
csvout(checks/'Mesh_QC.csv',['STL mm','Triangles','Volume mm3','X span','Y span','Z span','QC'],out)
