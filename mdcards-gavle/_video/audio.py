import numpy as np, wave
SR=44100;T=29.0;N=int(SR*T)
t=np.arange(N)/SR
rng=np.random.default_rng(7)
def lp(x,a):  # one-pole lowpass, a in (0,1)
    y=np.empty_like(x);s=0.0
    for i in range(len(x)): s+=a*(x[i]-s);y[i]=s
    return y
def note(f): return 440*2**((f-69)/12)
mus=np.zeros((N,2))
# chords (midi), 4 bars of 3.625s repeated
prog=[[48,55,59,64,67],[45,52,55,60,64],[41,48,52,57,60],[43,50,55,59,62]]
bar=T/8
for b in range(8):
    ch=prog[b%4];s0=int(b*bar*SR);L=int((bar+1.2)*SR);tt=np.arange(L)/SR
    env=np.minimum(1,tt/1.2)*np.exp(-np.maximum(0,tt-bar)*3)
    for j,m in enumerate(ch):
        f=note(m)
        for det,pan in [(-0.12,0.3),(0.12,0.7)]:
            w=np.sin(2*np.pi*f*2**(det/12)*tt)+0.25*np.sin(2*np.pi*2*f*tt)
            seg=w*env*0.05
            e=min(N,s0+L);mus[s0:e,0]+=seg[:e-s0]*(1-pan);mus[s0:e,1]+=seg[:e-s0]*pan
    # soft bass
    f=note(ch[0]-12);w=np.sin(2*np.pi*f*tt)*env*0.12;e=min(N,s0+L);mus[s0:e]+=w[:e-s0,None]
    # arpeggio plucks, 8th notes
    step=bar/8
    for k in range(8):
        m=ch[[1,2,3,4,3,2,4,3][k]]+12;s=int((b*bar+k*step)*SR);L2=int(1.0*SR);tt2=np.arange(L2)/SR
        w=(np.sin(2*np.pi*note(m)*tt2)+0.3*np.sin(2*np.pi*note(m)*2*tt2))*np.exp(-tt2*5)*0.035
        pan=0.35 if k%2 else 0.65;e=min(N,s+L2);mus[s:e,0]+=w[:e-s]*(1-pan);mus[s:e,1]+=w[:e-s]*pan
# gentle fade in/out
fade=np.minimum(1,t/1.5)*np.minimum(1,(T-t)/2.0);mus*=fade[:,None]
# simple stereo echo for space
d=int(0.28*SR);mus[d:,0]+=mus[:-d,1]*0.25;mus[d:,1]+=mus[:-d,0]*0.25
mus/=np.max(np.abs(mus));mus*=0.22   # low background level

sfx=np.zeros((N,2))
def add(x,at,g=1.0,pan=0.5):
    s=int(at*SR);e=min(N,s+len(x));sfx[s:e,0]+=x[:e-s]*g*(1-pan)*2*0.5+x[:e-s]*g*0.5*(pan<=0.5);sfx[s:e,1]+=x[:e-s]*g*pan*2*0.5+x[:e-s]*g*0.5*(pan>=0.5)
def whoosh(dur=0.7,rise=True):
    L=int(dur*SR);n=rng.standard_normal(L);tt=np.arange(L)/L
    out=np.zeros(L);s=0.0
    for i in range(L):
        a=(0.02+0.25*(tt[i] if rise else 1-tt[i])**2)
        s+=a*(n[i]-s);out[i]=s
    env=np.sin(np.pi*tt)**1.5;return out*env/np.max(np.abs(out)+1e-9)
def shimmer(dur=1.2):
    L=int(dur*SR);tt=np.arange(L)/SR;x=np.zeros(L)
    for k,f in enumerate([2093,2637,3136,3951,4186,5274]):
        st=k*0.07;m=tt>=st;x[m]+=np.sin(2*np.pi*f*(tt[m]-st))*np.exp(-(tt[m]-st)*4)
    return x/np.max(np.abs(x))
def pop(f=880,dur=0.18):
    L=int(dur*SR);tt=np.arange(L)/SR;fr=f*(1+0.6*np.exp(-tt*40))
    return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-tt*22)
def tick():
    L=int(0.05*SR);tt=np.arange(L)/SR;n=rng.standard_normal(L);return (n*np.exp(-tt*120)+np.sin(2*np.pi*3000*tt)*np.exp(-tt*80))*0.6
def impact():
    L=int(1.4*SR);tt=np.arange(L)/SR;f=70*np.exp(-tt*1.5)+40
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*3.5)
# S1
add(whoosh(0.8),0.05,0.55,0.35);add(whoosh(0.8),0.2,0.5,0.7);add(whoosh(0.9),0.0,0.6,0.5)
add(shimmer(1.4),0.9,0.22,0.5);add(pop(1046),1.25,0.35);add(shimmer(1.2),2.5,0.12,0.6)
# transitions
for at in [3.25,9.25,14.65,20.25,24.45]: add(whoosh(0.9),at,0.6,0.5)
add(whoosh(1.0,False),3.55,0.35,0.5)   # phone lands
add(whoosh(1.0,False),9.45,0.35,0.5)   # window lands
add(tick(),11.3,0.5);add(tick(),13.1,0.5)
# coverflow ticks: c=io(p(a,.3,5.4))*5, crossings of .5,1.5,...
def io(x): return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
a=np.linspace(0,5.8,6000);c=np.array([io(min(1,max(0,(v-.3)/5.1)))*5 for v in a])
for h in [0.5,1.5,2.5,3.5,4.5]:
    i=np.argmax(c>=h);add(tick(),14.8+a[i],0.55,0.5);add(whoosh(0.35),14.8+a[i]-0.12,0.18,0.5)
# features
for i in range(4): add(pop([660,784,880,1046][i]),20.4+0.4+i*0.32+0.28,0.45,0.5)
# outro
add(impact(),24.9,0.7);add(shimmer(1.6),24.95,0.25);add(pop(1318),25.55,0.25)
sfx/=max(1e-9,np.max(np.abs(sfx)));sfx*=0.55
mix=mus+sfx;mix/=max(1,np.max(np.abs(mix))/0.95)
pcm=(mix*32767).astype('<i2')
with wave.open('ljud.wav','wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(pcm.tobytes())
print('ok',np.sqrt(np.mean(mus**2)),np.sqrt(np.mean(sfx**2)))
