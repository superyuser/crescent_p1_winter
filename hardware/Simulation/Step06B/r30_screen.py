"""Crescent A6.3B-T / Step 06B. Standalone, Python 3.8+.
Run in a scratch copy. Writes R30_screen.csv in this directory.
Analytical screens only. Does not release an assembly or a pulse rating.
"""
from pathlib import Path
import math, csv
from itertools import product
target=Path(__file__).resolve().parent/'R30_screen.csv'
# Source ramp from TI TPS25947 equation 4. U1 load is set to zero during charge.
# Total series resistance is R30 only, so all modelled RC loss goes to R30.
# For 0<t<tr, i=C*dV/dt*(1-exp(-t/tau)). After tr, i decays with time constant tau.
# Integral of R*i^2 includes the exponential tail. Step is the tr->0 limit.
def charge(v, tr, r, c):
    tau=r*c
    if tr==0:
        return v/r,v*v/r,0.5*c*v*v
    iinf=c*v/tr
    k=-math.expm1(-tr/tau)
    ipk=iinf*k
    return ipk,r*ipk**2,r*iinf**2*(tr-tau*k)
def run():
    r0,c0=3.3,10e-6
    with target.open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['Model','Delta V','Rise us','R30 ohm','C8 effective uF','C12 nF if used','Peak charge mA','R30 peak mW','R30 event uJ','RC us'])
        for r,cu,v in product([r0,3.267,3.333],[10,5,12],[5,4.4,5.5]):
            for source in ['U6 nominal law','100 us ramp sensitivity','10 us ramp sensitivity','ideal step sensitivity']:
                for ct in ([4.7,4.465,4.935] if source=='U6 nominal law' else [None]):
                    tr=v*ct*1e-9/2e-6 if ct else {'100 us ramp sensitivity':100e-6,'10 us ramp sensitivity':10e-6,'ideal step sensitivity':0.0}[source]
                    c=cu*1e-6
                    i,pk,e=charge(v,tr,r,c)
                    assert 0<e<=.500001*c*v**2 and 0<i<=v/r
                    w.writerow([source,v,round(tr*1e6,6),r,cu,ct,*[round(x,8) for x in (i*1e3,pk*1e3,e*1e6,r*cu)]])
    # Steady low-line calculation with J1 at 4.40 V AFTER cable loss.
    # Adopted from 04_A63_low_line.cir. Upstream U6 45m + PCB 28m carry
    # 98mA, U1 and the 94k CE divider. The 32m trace and R30 carry only U1.
    usb=.0024
    rail=(4.4-(.045+.028)*(.098+usb))/(1+(.045+.028)/94000)
    print('Low line steady state, R30 at +1 percent, VBUS at pin 32 = %.6f V'%(rail-(3.333+.032)*usb))
    print('Remaining total path budget incl. cable at R30 +1 percent = %.3f ohm'%(6-3.333))
    print('Nominal working voltage (V), 2.5x short overload test (V)',math.sqrt(.0625*r0),2.5*math.sqrt(.0625*r0))
    print('Nominal 5 V ramp, peak A, peak W, energy J:',charge(5,5*4.7e-9/2e-6,r0,c0))
    print('Instantaneous step, peak A, peak W, energy J:',charge(5,0,r0,c0))
if __name__=='__main__': run()
