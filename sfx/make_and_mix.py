import numpy as np, wave, struct, sys, os
SR=48000
rng=np.random.default_rng(7)
def t(d): return np.arange(int(d*SR))/SR
def env(n,a,r):  # attack/release in seconds, exp decay
    x=np.ones(n); A=int(a*SR)
    if A: x[:A]=np.linspace(0,1,A)
    x[A:]=np.exp(-np.arange(n-A)/(r*SR)); return x
def bp(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X[(f<lo)|(f>hi)]=0; return np.fft.irfft(X,len(x))
def norm(x,peak): return x/np.max(np.abs(x))*peak
def whoosh(d=0.4):
    n=int(d*SR); w=rng.standard_normal(n); out=np.zeros(n); seg=1024
    for i in range(0,n,seg):  # swept band
        p=i/n; c=400+3000*np.sin(np.pi*p)
        out[i:i+seg]=bp(w[i:i+seg] if len(w[i:i+seg])==seg else np.pad(w[i:i+seg],(0,seg-len(w[i:i+seg]))),c*0.5,c*1.6)[:len(out[i:i+seg])]
    e=np.sin(np.pi*np.linspace(0,1,n))**2
    return norm(out*e,0.5)
def pop():
    tt=t(0.09); f=900*np.exp(-tt*40)+250; ph=2*np.pi*np.cumsum(f)/SR
    return norm(np.sin(ph)*env(len(tt),0.002,0.025),0.55)
def ding(f0=1320,d=0.7,amp=0.35):
    tt=t(d); x=np.sin(2*np.pi*f0*tt)+0.4*np.sin(2*np.pi*f0*2.01*tt)+0.15*np.sin(2*np.pi*f0*3.02*tt)
    return norm(x*env(len(tt),0.003,0.18),amp)
def tick():
    tt=t(0.04); x=np.sin(2*np.pi*2200*tt)+0.5*rng.standard_normal(len(tt))
    return norm(x*env(len(tt),0.0005,0.008),0.4)
def thud():
    tt=t(0.4); f=110*np.exp(-tt*6)+45; x=np.sin(2*np.pi*np.cumsum(f)/SR)*env(len(tt),0.002,0.12)
    n=rng.standard_normal(len(tt))*env(len(tt),0.0005,0.02)
    return norm(x+0.6*bp(n,80,2500),0.8)
def clap():
    tt=t(0.08); n=bp(rng.standard_normal(len(tt)),900,7000)*env(len(tt),0.0005,0.015)
    return norm(n,0.5)
def knock():
    tt=t(0.15); x=np.sin(2*np.pi*720*tt)*env(len(tt),0.0005,0.03)+0.4*np.sin(2*np.pi*1350*tt)*env(len(tt),0.0005,0.015)
    return norm(x+0.3*bp(rng.standard_normal(len(tt)),1500,6000)*env(len(tt),0.0003,0.006),0.6)
def coin():
    a=ding(2637,0.5,0.3); b=ding(3951,0.6,0.3); out=np.zeros(len(b)+int(0.07*SR)); out[:len(a)]+=a; out[int(0.07*SR):]+=b
    return norm(out,0.32)
def shimmer():
    out=np.zeros(int(0.9*SR))
    for i,f in enumerate([2093,2637,3136,4186]):
        d=ding(f,0.5,1); s=int(i*0.06*SR); out[s:s+len(d)]+=d
    return norm(out,0.22)
def scratch():
    tt=t(0.35); f=np.interp(tt,[0,0.12,0.2,0.35],[900,180,700,120]); ph=2*np.pi*np.cumsum(f)/SR
    x=np.sign(np.sin(ph))*0.5+bp(rng.standard_normal(len(tt)),300,3000)*0.5
    return norm(bp(x*env(len(tt),0.005,0.15),150,4000),0.45)
def powerdown(d=0.7):
    tt=t(d); f=np.interp(tt,[0,d],[700,90]); x=np.sin(2*np.pi*np.cumsum(f)/SR); x=np.sign(x)*0.3+x*0.7
    return norm(bp(x*np.linspace(1,0.2,len(tt)),80,3000),0.3)
def riseup(d=0.55):
    tt=t(d); f=np.interp(tt,[0,d],[300,1500]); x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.linspace(0.2,1,len(tt))
    return norm(x*np.minimum(1,(d-tt)*30),0.22)

def bloop(f0=600,d=0.16,amp=0.5):
    tt=t(d); f=f0*(1+1.2*np.exp(-tt*30)); x=np.sin(2*np.pi*np.cumsum(f)/SR)
    return norm(x*env(len(tt),0.002,0.05),amp)
def click():
    tt=t(0.03); x=bp(rng.standard_normal(len(tt)),2000,9000)*env(len(tt),0.0002,0.003)+np.sin(2*np.pi*3500*tt)*env(len(tt),0.0002,0.004)
    return norm(x,0.45)
def snap():
    tt=t(0.12); x=bp(rng.standard_normal(len(tt)),1800,8000)*env(len(tt),0.0003,0.012)+0.5*np.sin(2*np.pi*1100*tt)*env(len(tt),0.0003,0.02)
    return norm(x,0.5)
def shutter():
    a=click(); b=bp(rng.standard_normal(int(0.06*SR)),600,5000)*env(int(0.06*SR),0.001,0.015)
    out=np.zeros(int(0.2*SR)); out[:len(a)]+=a; s=int(0.08*SR); out[s:s+len(b)]+=norm(b,0.4); out[int(0.12*SR):int(0.12*SR)+len(a)]+=0.6*a
    return norm(out,0.5)
def boom():
    tt=t(1.0); f=70*np.exp(-tt*3)+35; x=np.sin(2*np.pi*np.cumsum(f)/SR)*env(len(tt),0.003,0.35)
    n=bp(rng.standard_normal(len(tt)),60,1200)*env(len(tt),0.002,0.12)
    return norm(x+0.5*n,0.8)
def boing(f0=220,d=0.45):
    tt=t(d); f=f0*(1+0.35*np.sin(2*np.pi*14*tt)*np.exp(-tt*5))*(1+tt*0.8); x=np.sin(2*np.pi*np.cumsum(f)/SR)
    return norm(x*env(len(tt),0.003,0.18),0.45)
def slide(d=0.6,up=False):
    tt=t(d); f=np.interp(tt,[0,d],[600,1700] if up else [1700,350]); vib=1+0.03*np.sin(2*np.pi*6*tt)
    x=np.sin(2*np.pi*np.cumsum(f*vib)/SR); return norm(x*np.minimum(1,tt*40)*np.minimum(1,(d-tt)*12),0.35)
def glitch():
    out=np.zeros(int(0.3*SR))
    for i,f in enumerate([1800,900,2400,1200,600]):
        tt=t(0.04); s=int(i*0.055*SR); out[s:s+len(tt)]+=np.sign(np.sin(2*np.pi*f*tt))*0.5
    return norm(bp(out,200,6000),0.3)
def buzzer():
    out=np.zeros(int(1.0*SR))
    for i,f in enumerate([392,370,349,311]):
        d=0.22 if i<3 else 0.4; tt=t(d); vib=1+0.02*np.sin(2*np.pi*7*tt)
        x=np.sin(2*np.pi*np.cumsum(f*vib)/SR); x=np.tanh(2*x); s=int(i*0.2*SR); out[s:s+len(tt)]+=x*np.minimum(1,(d-tt)*20)*np.minimum(1,tt*80)
    return norm(bp(out,150,3000),0.4)
def bonk():
    tt=t(0.25); f=300*np.exp(-tt*8)+120; x=np.sin(2*np.pi*np.cumsum(f)/SR)*env(len(tt),0.001,0.07)
    return norm(x,0.5)
def swish():
    n=int(0.18*SR); x=bp(rng.standard_normal(n),2500,9000)*np.sin(np.pi*np.linspace(0,1,n))**3
    return norm(x,0.35)
def whoop():
    tt=t(0.3); f=np.interp(tt,[0,0.3],[400,1100]); x=np.sin(2*np.pi*np.cumsum(f)/SR)
    return norm(x*np.sin(np.pi*tt/0.3),0.35)
def heartpop():
    a=bloop(900,0.12,0.4); b=bloop(1200,0.12,0.4); out=np.zeros(int(0.3*SR)); out[:len(a)]+=a; s=int(0.1*SR); out[s:s+len(b)]+=b; return out
def bullet(i):  # rising note per bullet + soft click: satisfying "check" feel
    notes=[523,659,784,988,1175]; f=notes[i%len(notes)]
    b=bloop(f,0.18,0.5); c=click(); out=np.zeros(len(b)); out+=b; out[:len(c)]+=0.6*c; return out
S=dict(whoosh=whoosh(),whooshL=whoosh(0.6),pop=pop(),ding=ding(),tick=tick(),thud=thud(),clap=clap(),knock=knock(),coin=coin(),shimmer=shimmer(),scratch=scratch(),powerdown=powerdown(),riseup=riseup(),bloop=bloop(),click=click(),snap=snap(),shutter=shutter(),boom=boom(),boing=boing(),boingS=boing(330,0.3),slide=slide(),glitch=glitch(),buzzer=buzzer(),bonk=bonk(),swish=swish(),whoop=whoop(),heartpop=heartpop(),b0=bullet(0),b1=bullet(1),b2=bullet(2),b3=bullet(3),b4=bullet(4),bup=bloop(880,0.2,0.5))
def save(name,x):
    x=np.clip(x,-1,1); w=wave.open(name,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
for k,v in S.items(): save(f'/home/user/edits-/sfx/{k}.wav',v)
CUES=[(0.84,'snap'),(0.95,'shimmer'),(2.20,'swish'),(3.10,'whoosh'),(3.15,'boom'),(3.43,'clap'),
(3.55,'whooshL'),(3.66,'thud'),(3.80,'whoosh'),(3.86,'pop'),(3.93,'clap'),(3.98,'click'),(4.08,'click'),(4.18,'click'),(4.25,'shimmer'),
(5.00,'whoosh'),(6.07,'shimmer'),(6.78,'shutter'),(7.75,'whoop'),(8.70,'tick'),(8.92,'tick'),(9.14,'tick'),(9.35,'whooshL'),
(9.98,'swish'),(10.44,'bup'),(12.11,'bonk'),(13.48,'buzzer'),(14.85,'click'),(16.44,'scratch'),(17.99,'boing'),(18.77,'shimmer'),
(19.81,'snap'),(20.62,'shutter'),(20.85,'heartpop'),(22.10,'powerdown'),(24.16,'swish'),(25.59,'pop'),(26.20,'coin'),(26.30,'coin'),(26.84,'snap'),(28.10,'glitch'),
(29.76,'whoosh'),(30.55,'boingS'),(31.00,'pop'),(32.25,'whoosh'),(33.20,'b0'),(33.93,'b1'),(34.40,'b2'),(35.21,'b3'),(36.49,'slide'),
(38.00,'riseup'),(38.55,'ding'),(39.85,'ding'),(41.45,'shutter'),(43.99,'thud'),(45.50,'knock'),(45.52,'whoosh'),(46.10,'shimmer'),(46.50,'whoosh')]
GAIN=dict(whoosh=0.55,whooshL=0.55,pop=0.5,tick=0.5,shimmer=0.6,thud=0.7,clap=0.6,coin=0.7,ding=0.6,scratch=0.7,powerdown=0.8,riseup=0.8,knock=0.7,bloop=0.6,click=0.6,snap=0.6,shutter=0.7,boom=0.75,boing=0.6,boingS=0.55,slide=0.7,glitch=0.6,buzzer=0.65,bonk=0.7,swish=0.6,whoop=0.6,heartpop=0.55,b0=0.75,b1=0.75,b2=0.75,b3=0.75,b4=0.75,bup=0.75)
w=wave.open(sys.argv[1]) if False else None
import subprocess
raw=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout
v=np.frombuffer(raw,'<f4').reshape(-1,2).copy()
fx=np.zeros(len(v))
for at,k in CUES:
    s=int(at*SR); x=S[k]*GAIN[k]; e=min(len(fx),s+len(x)); fx[s:e]+=x[:e-s]
fx*=10**(-8/20)  # keep effects well under the voice
mix=v+fx[:,None]
mix.astype('<f4').tofile(sys.argv[2])
print('cues',len(CUES),'fx peak dBFS',20*np.log10(np.abs(fx).max()),'voice peak',20*np.log10(np.abs(v).max()))
