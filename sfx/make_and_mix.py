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
S=dict(whoosh=whoosh(),whooshL=whoosh(0.6),pop=pop(),ding=ding(),tick=tick(),thud=thud(),clap=clap(),knock=knock(),coin=coin(),shimmer=shimmer(),scratch=scratch(),powerdown=powerdown(),riseup=riseup())
def save(name,x):
    x=np.clip(x,-1,1); w=wave.open(name,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
for k,v in S.items(): save(f'/home/user/edits-/sfx/{k}.wav',v)
CUES=[(0.84,'pop'),(0.95,'shimmer'),(2.20,'pop'),(3.10,'whoosh'),(3.15,'pop'),(3.43,'clap'),
(3.55,'whooshL'),(3.66,'thud'),(3.80,'whoosh'),(3.86,'pop'),(3.93,'clap'),(3.98,'tick'),(4.08,'tick'),(4.18,'tick'),(4.25,'shimmer'),
(5.00,'whoosh'),(6.07,'shimmer'),(6.78,'pop'),(7.75,'pop'),(8.70,'tick'),(8.92,'tick'),(9.14,'tick'),(9.35,'whooshL'),
(9.98,'whoosh'),(10.44,'tick'),(12.11,'tick'),(13.48,'pop'),(14.85,'pop'),(16.44,'scratch'),(17.99,'pop'),(18.77,'shimmer'),
(19.81,'pop'),(20.62,'pop'),(22.10,'powerdown'),(24.16,'pop'),(25.59,'pop'),(26.20,'coin'),(26.30,'coin'),(26.84,'pop'),(28.10,'pop'),
(29.76,'whoosh'),(30.55,'pop'),(31.00,'pop'),(32.25,'whoosh'),(33.20,'tick'),(33.93,'tick'),(34.40,'tick'),(35.21,'tick'),(36.49,'pop'),
(38.00,'riseup'),(38.55,'ding'),(39.85,'ding'),(41.45,'pop'),(43.99,'thud'),(45.50,'knock'),(45.52,'whoosh'),(46.10,'shimmer'),(46.50,'whoosh')]
GAIN=dict(whoosh=0.55,whooshL=0.55,pop=0.5,tick=0.5,shimmer=0.6,thud=0.7,clap=0.6,coin=0.7,ding=0.6,scratch=0.7,powerdown=0.8,riseup=0.8,knock=0.7)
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
