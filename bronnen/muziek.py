# Speelt twee rechtenvrije melodieen in als speeldoos met zachte begeleiding.
import numpy as np, subprocess, wave
SR=44100; rng=np.random.default_rng(7)
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def hz(n): 
    k=N[n[0]]+('#' in n)-('b' in n); return 440*2**((k+12*(int(n[-1])+1)-69)/12)
def doos(f,v,d=2.6):   # speeldoosje / celesta
    t=np.arange(int(d*SR))/SR; y=0
    for m,a,k in((1,1,1.7),(2,.34,2.8),(3.01,.13,4.5),(5.4,.07,9)): y=y+a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k*(f/520)**.35)
    return v*y*np.minimum(1,t/.003)*np.minimum(1,(d-t)/.2)
def strijk(f,v,d):     # zacht akkoord
    t=np.arange(int((d+.5)*SR))/SR; y=0
    for c in(-.0025,.0025,0): y=y+sum(np.sin(2*np.pi*f*(1+c)*m*t+c*900*m)/m**2 for m in(1,2,3,4))
    return v*y/3*np.minimum(1,t/.35)*np.clip((d+.5-t)/.5,0,1)
def bas(f,v,d):
    t=np.arange(int(d*SR))/SR; return v*(np.sin(2*np.pi*f*t)+.25*np.sin(4*np.pi*f*t))*np.exp(-t*2.2)*np.minimum(1,t/.008)*np.minimum(1,(d-t)/.05)
def bel(v):            # sleebelletjes
    n=int(.16*SR);t=np.arange(n)/SR; w=np.diff(rng.standard_normal(n+2),2)
    return v*(w*.25+sum(np.sin(2*np.pi*q*t+q) for q in(5200,6700,8300))*.3)*np.exp(-t*32)
AK={'C':('C3','E4','G4','C4'),'F':('F2','F4','A4','C4'),'G':('G2','D4','G4','B3'),'G7':('G2','D4','F4','B3'),'D7':('D3','F#4','A4','C4'),'Am':('A2','E4','A4','C4'),'E7':('E3','E4','G#4','B3'),'Dm':('D3','F4','A4','D4'),
    'Bb':('Bb2','F4','Bb4','D4'),'C7':('C3','E4','Bb4','G4')}
class Stuk:
    def __init__(s,duur): s.L=int(duur*SR); s.b=np.zeros((s.L,2))
    def zet(s,t,y,pan=0):   # wikkelt rond, zodat de lus naadloos is
        i=(int(t*SR)+np.arange(len(y)))%s.L
        np.add.at(s.b[:,0],i,y*np.sqrt((1-pan)/2)); np.add.at(s.b[:,1],i,y*np.sqrt((1+pan)/2))
    def galm(s,nat,rt):
        n=int(rt*SR);t=np.arange(n)/SR
        for c in(0,1):
            ir=rng.standard_normal(n)*np.exp(-t*6/rt); ir=np.convolve(ir,np.ones(6)/6,'same'); ir/=np.sqrt((ir**2).sum()); p=np.zeros(s.L); m=min(n,s.L); p[:m]=ir[:m]
            s.b[:,c]+=nat*np.fft.irfft(np.fft.rfft(s.b[:,c])*np.fft.rfft(p),s.L)
    def schrijf(s,naam,rms):
        b=s.b*rms/np.sqrt((s.b**2).mean()); b=np.tanh(b*1.1)/1.1; v=int(.25*SR); b=np.vstack([b[-v:],b,b[:int(.35*SR)]])
        with wave.open('x.wav','wb') as f: f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((np.clip(b,-1,1)*32767).astype('<i2').tobytes())
        subprocess.run(['ffmpeg','-loglevel','error','-y','-i','x.wav','-b:a','80k','-ar','44100',naam],check=True); print(naam,'lus',round(s.L/SR,4),'s piek',round(abs(b).max(),2))
def lees(m): return [(x.split(':')[0],float(x.split(':')[1])) for x in m.split()]
# --- kerst: Jingle Bells (1857), daarna We wish you a merry Christmas (traditioneel)
JB="E5:1 E5:1 E5:2 E5:1 E5:1 E5:2 E5:1 G5:1 C5:1.5 D5:.5 E5:4 F5:1 F5:1 F5:1.5 F5:.5 F5:1 E5:1 E5:1 E5:.5 E5:.5 "
J=JB+"E5:1 D5:1 D5:1 E5:1 D5:2 G5:2 "+JB+"G5:1 G5:1 F5:1 D5:1 C5:4"
JA="C C C C F C D7 G7 C C C C F C G7 C".split()
W="G4:1 C5:1 C5:.5 D5:.5 C5:.5 B4:.5 A4:1 A4:1 A4:1 D5:1 D5:.5 E5:.5 D5:.5 C5:.5 B4:1 G4:1 G4:1 E5:1 E5:.5 F5:.5 E5:.5 D5:.5 C5:1 A4:1 G4:.5 G4:.5 A4:1 D5:1 B4:1 C5:2 "
W2="G4:1 C5:1 C5:1 C5:1 B4:2 B4:1 C5:1 B4:1 A4:1 G4:2 D5:1 E5:1 D5:1 C5:1 G5:1 G4:1 G4:.5 G4:.5 A4:1 D5:1 B4:1 C5:2 "
WA="C F D7 G E7 Am F:G7 C C G D7 G C G7 F:G7 C".split()
q1,q2=60/176,60/150; t0=64*q1; duur=t0+(1+48-1+1)*q2
k=Stuk(duur); t=0
for n,d in lees(J): k.zet(t*q1,doos(hz(n),.30),.12); k.zet(t*q1,doos(hz(n)*2,.05,1.2),-.3); t+=d
assert t==64,t
for i,a in enumerate(JA):
    r=AK[a]; b=i*4*q1
    for j,(x,v) in enumerate(((0,.30),(2,.22))): k.zet(b+x*q1,bas(hz(r[0])*(1 if j==0 else 1.4983),v,.8))
    for x in(1,3):
        for c,p in zip(r[1:],(-.45,.45,0)): k.zet(b+x*q1,doos(hz(c),.055,1.1),p)
    for x in range(8): k.zet(b+x*q1/2,bel(.05 if x%2==0 else .028),.35)
t=0
for n,d in lees(W+W2): k.zet(t0+t*q2,doos(hz(n),.30),-.1); k.zet(t0+t*q2,doos(hz(n)*2,.05,1.2),.3); t+=d
assert t==48,t
for i,a in enumerate(WA):
    for h,c in enumerate(a.split(':')):
        r=AK[c]; b=t0+(1+i*3+h*2)*q2; k.zet(b,bas(hz(r[0]),.3,.9))
        for x in((1,2) if ':' not in a else (1,) if h==0 else ()):
            for c2,p in zip(r[1:],(-.45,.45,0)): k.zet(b+x*q2,doos(hz(c2),.055,1.1),p)
    for x in range(3): k.zet(t0+(1+i*3+x)*q2,bel(.045 if x==0 else .028),.35)
k.galm(.22,1.4); k.schrijf('kerst.mp3',.13)
# --- nieuwjaar: Auld Lang Syne (traditioneel), langzaam en warm
A="F4:1.5 F4:.5 F4:1 A4:1 G4:1.5 F4:.5 G4:1 A4:1 F4:1.5 F4:.5 A4:1 C5:1 D5:3 D5:1 C5:1.5 A4:.5 A4:1 F4:1 G4:1.5 F4:.5 G4:1 A4:1 F4:1.5 D4:.5 D4:1 C4:1 F4:3 D5:1 "
B="C5:1.5 A4:.5 A4:1 F4:1 G4:1.5 F4:.5 G4:1 D5:1 C5:1.5 A4:.5 A4:1 C5:1 D5:3 D5:1 C5:1.5 A4:.5 A4:1 F4:1 G4:1.5 F4:.5 G4:1 A4:1 F4:1.5 D4:.5 D4:1 C4:1 F4:3 C4:1"
AA="F C7 F Bb F C7 Dm:C7 F F C7 F Bb F C7 Dm:C7 F".split()
q=60/84; s=Stuk(64*q); t=0
for n,d in lees(A+B): s.zet(t*q,doos(hz(n)*2,.17,3),.1); s.zet(t*q,doos(hz(n),.24,3.2),-.1); s.zet(t*q,strijk(hz(n),.045,d*q*.95),.25); t+=d
assert t==64,t
for i,a in enumerate(AA):
    c=a.split(':'); dd=4/len(c)
    for h,x in enumerate(c):
        r=AK[x]; b=(i*4+h*dd)*q; s.zet(b,bas(hz(r[0]),.26,1.8))
        for c2,p in zip(r[1:],(-.5,.5,0)): s.zet(b,strijk(hz(c2)/(2 if c2[-1]=='4' else 1),.06,dd*q),p)
        for j in range(int(dd*2)): s.zet(b+j*q/2,doos(hz(r[1+j%3]),.035,1.4),(-.5,.5,0)[j%3])
s.galm(.38,2.4); s.schrijf('nieuwjaar.mp3',.12)
