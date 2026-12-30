from pathlib import Path
import numpy as np, csv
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

M=Path(__file__).resolve().parents[2]/'Mechanical'
with open(M/'Checks/Mesh_20C.csv','w',newline='') as f:
 wr=csv.writer(f)
 wr.writerow(['Name','Triangles','Volume_mm3','Width_mm','Depth_mm','Height_mm','Check'])
 for p in sorted((M/'Print_mm').glob('*.stl')):
    row=check_stl(p)
    print(row)
    wr.writerow(row)
