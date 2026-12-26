# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
import subprocess,sys,numpy as np,concurrent.futures as cf,json
# TT motor fitted to Adafruit's bench figures (6 V: 160 mA free, 250 rpm, 1.5 A stall), 1:48 gearbox
R=4.0;L=2e-3;K=5.36/1257;Tf=K*.10;Bv=K*.06/1257;J=4.5e-7;LOAD=4.2e-4
BAT={"alkaline new":(6.4,.6),"alkaline weak":(4.9,1.2),"NiMH full":(5.4,.16),"NiMH low":(4.4,.24)}
RFET=dict(VTO=-1.7,KP=44)
def motor(n,a,b,stall):
    s=f"R{n} {a} {n}1 {R}\nL{n} {n}1 {n}2 {L}\n"
    if stall: return s+f"Vi{n} {n}2 {b} 0\n"
    return s+f"B{n}e {n}2 {n}3 V={K}*V(w{n})\nVi{n} {n}3 {b} 0\nB{n}t 0 w{n} I={K}*I(Vi{n})-({Tf}+{LOAD})*tanh(V(w{n})/5)-{Bv}*V(w{n})\nC{n}w w{n} 0 {J} IC=0\nR{n}w w{n} 0 1e9\n"
def bridge(n,on,o1,o2,rs):
    # forward: IN1 = PWM, IN2 = low. PWM low = coast. Over 0.2 V on the sense resistor: slow decay until the next 50 kHz period (3.75 us blanking)
    s=f"s{n}"
    return f"""S{n}h {'vm'} {o1} h{n} 0 HS
S{n}l {o1} {s} l{n} 0 LS
S{n}m {o2} {s} m{n} 0 LS
D{n}1 {o1} vm DB
D{n}2 {o2} vm DB
D{n}3 0 {o1} DB
D{n}4 0 {o2} DB
R{n}s {s} 0 {rs}
B{n}q 0 q{n} I=(V(clk)>2.5)?(-V(q{n})*20m):((V({s})>0.2&&V(blk)<2.5&&V({on})>1.5)?((5-V(q{n}))*20m):0)
C{n}q q{n} 0 1n IC=0
R{n}q q{n} 0 1e9
B{n}h h{n} 0 V=(V({on})>1.5&&V(q{n})<2.5)?5:0
B{n}l l{n} 0 V=(V({on})>1.5&&V(q{n})>2.5)?5:0
B{n}m m{n} 0 V=(V({on})>1.5)?5:0
"""
def deck(name,bat,stall=False,duty=170/255,t=.25,rev=False,fast=True):
    V,ri=BAT[bat];V=-V if rev else V
    return f"""{name}
Vb b0 0 {V}
Rb b0 b1 {ri}
Rw b1 b2 0.03
Rf b2 b3 0.05
Rsw b3 b4 0.03
M1 b4 gp vm vm PF
* drain is on the battery side, so its body diode points into the board
D1 b4 vm DBQ
Rg gp 0 10k
Ct vm t1 470u IC=0
Rt t1 0 0.15
Cc vm t2 10u IC=0
Rc t2 0 0.01
* ESP32 board: AMS1117 (1.1 V drop typical at full load) and 3.3 V load, 90 mA with 330 mA radio bursts
Vpk pk 0 PULSE(0 1 20m 10u 10u 1m 10m)
Bvm vm 0 I=(0.09+0.24*V(pk))*max(0,min(1,V(vm)/2))
Vclk clk 0 PULSE(0 5 0 .1u .1u .5u 20u)
Vblk blk 0 PULSE(0 5 0 .1u .1u 3.75u 20u)
Vpwm pwm 0 PULSE(0 3.3 40m 1u 1u {duty*1e-3} 1m)
{bridge('A','pwm','a1','a2',.2)}{bridge('Z','pwm','z1','z2',.2)}{motor('ma','a1','a2',stall)}{motor('mz','z1','z2',stall)}
.model HS SW(VT=2.5 VH=.5 RON=.25 ROFF=1meg)
.model LS SW(VT=2.5 VH=.5 RON=.21 ROFF=1meg)
.model DB D(IS=1e-9 N=1.1 RS=.1)
.model DBQ D(IS=1e-9 N=1.1 RS=.05)
.model PF PMOS(VTO={RFET['VTO']} KP={RFET['KP']} LEVEL=1)
.options method=gear reltol=5e-3 abstol=1e-7 vntol=1e-4 itl4=60
.control
tran 4u {t} 0 4u uic
wrdata /tmp/{name}.dat v(vm) v(pk) i(vima) i(vb) v(qa) {'v(a1)' if stall else 'v(wma)'}
quit
.endc
.end
"""
def run(a):
    name,kw=a;open(f"/tmp/{name}.cir","w").write(deck(name,**kw))
    r=subprocess.run(["ngspice","-b",f"/tmp/{name}.cir"],capture_output=True,text=True,timeout=110)
    try:d=np.loadtxt(f"/tmp/{name}.dat")
    except Exception as e:return name,kw,str(e)+r.stderr[-400:]
    t=d[:,0];g=lambda i:d[:,2*i+1];m=t>.018;m2=t>.041;e=t>t[-1]-.03
    av=lambda x,k:np.trapezoid(x[k],t[k])/(t[k][-1]-t[k][0])
    o=dict(vm_min=g(0)[m].min(),v33_min=np.minimum(3.3,g(0)-.9-.4*(.09+.24*g(1)))[m].min(),imot_peak=g(2)[m2].max(),imot_avg=av(g(2),e),ibat_avg=-av(g(3),e),ibat_peak=(-g(3))[m2].max())
    if not kw.get("stall"):o["wheel_rpm"]=av(g(5),e)/48*9.549
    np.savez_compressed(f"/tmp/{name}.npz",t=t,vm=g(0),v33=g(1),im=g(2),ib=-g(3),w=g(5))
    return name,kw,{k:round(float(v),3) for k,v in o.items()}
if __name__=="__main__":
    c=[(f"{'stall' if s else 'start'}_{b.replace(' ','_')}",dict(bat=b,stall=s,t=.12 if s else .3)) for s in(0,1) for b in BAT]
    if len(sys.argv)>1:c=[x for x in c if sys.argv[1] in x[0]]
    with cf.ThreadPoolExecutor(4) as p:
        for r in p.map(run,c):print(r[0],r[2],flush=True)
