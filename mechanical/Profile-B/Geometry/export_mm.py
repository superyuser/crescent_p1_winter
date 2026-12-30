from pathlib import Path
import numpy as np, sys
from struct import pack

def write_stl(name, vertices, faces):
    v=vertices[faces].astype('f')
    n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0])
    lens=np.linalg.norm(n,axis=1)
    ok=lens>0
    b=np.zeros(ok.sum(),dtype=[('normal','<3f'),('v','<9f'),('attr','<u2')])
    b['normal']=n[ok]/lens[ok,None]
    b['v']=v[ok].reshape((-1,9))
    with open(name,'wb') as stream:
        stream.write(b'Crescent P1 | Profile B | millimetres | visual review'.ljust(80))
        stream.write(pack('<I',len(b)))
        b.tofile(stream)
    assert name.stat().st_size==84+50*len(b)
    print(name.name,len(b),flush=True)
def stls(p,dest):
    dest.mkdir(exist_ok=True,parents=True)
    for file,caption in [('Blid','Front_cover_B'),('Btray','Rear_tray_B')]:
        t=np.load(p/(file+'.npz'))
        write_stl(dest/(caption+'.stl'),t['v'],t['f'])
if __name__=='__main__':
    from form import make,out
    make('B',.07635)
    stls(out,out/'Meshes_mm')
