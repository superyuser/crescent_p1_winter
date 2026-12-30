"""Run existing P1 light-load sensitivity deck with a shared ngspice library. No physical test."""
from pathlib import Path
import csv,ctypes as c,re
import subprocess,sys,os
def run(source):
 default = 'libngspice.so.0'
 if sys.platform == 'win32':
  default = str(Path(os.environ.get('ProgramFiles','C:/Program Files')) / 'KiCad/10.0/bin/ngspice.dll')
 elif sys.platform == 'darwin':
  default = 'libngspice.dylib'
 lib=c.CDLL(os.environ.get('NGSPICE_LIBRARY',default))
 messages=[]
 @c.CFUNCTYPE(c.c_int,c.c_char_p,c.c_int,c.c_void_p)
 def capture(b,idx,u):
  messages.append(b.decode(errors='replace'))
  return 0
 assert lib.ngSpice_Init(capture,None,None,None,None,None,None)==0
 def send(word):assert not lib.ngSpice_Command(word.encode('ascii'))
 send('version')
 send('set noaskquit')
 lines=source.splitlines()
 txt=(c.c_char_p*(len(lines)+1))()
 for i,s in enumerate(lines):txt[i]=s.encode()
 assert lib.ngSpice_Circ(txt)==0
 send('run')
 print('\n'.join(messages))
if __name__=='__main__':
 if 'solve' in sys.argv:
  run(sys.stdin.read())
  sys.exit(0)
 p=Path(__file__).resolve().parent
 new=(p/'03_21D_late_055.cir').read_text()
 old=(p/'../Review/Parent_20C/Simulation/03_A63_late_055.cir').read_text()
 out=[]
 for rev,src in [('20C',old),('21D',new)]:
  for pre in ['5.25','late']:
   for delay in ['1.2','2.4']:
    text=src.replace('Tresp=2.4u','Tresp='+delay+'u')
    if pre!='late':text=re.sub(r'Vpre=\S+','Vpre='+pre,text)
    cp=subprocess.run([sys.executable,__file__,'solve'],input=text,capture_output=True,text=True)
    vals=dict(re.findall(r'(?im)^stdout (\w+)\s*=\s*([0-9.e+\-]+)',cp.stdout))
    if 'u1pk' not in vals or cp.returncode or re.search('failed|aborted|fatal error',cp.stdout,re.I):
     print(cp.returncode,cp.stdout[-1500:],cp.stderr[-300:]);sys.exit(1)
    row=[rev,re.search('Vtrip=([.0-9]+)',text)[1],re.search('Vpre=([.0-9]+)',text)[1],delay,0.055,vals['u1pk'],vals['voutpk'],vals['ipk']]
    print(row);out.append(row)
    if rev=='20C' and pre=='late' and delay=='2.4':assert abs(float(vals['u1pk'])-5.506035)<.0001
 with (p/'USB_ramp_check.csv').open('w',newline='') as f:
  w=csv.writer(f)
  w.writerow(['Rev','Trip V','Initial V','Assumed delay us','Slope V per us','U1 VBUS peak V','U6 OUT peak V','Peak switch current A'])
  w.writerows(out)
