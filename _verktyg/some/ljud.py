# Syntetiska ljudeffekter (inga upphovsrättsskyddade ljud): whoosh, duns, streck, notis-pling, pop.
# Användning: python3 ljud.py ut/sfx.wav 10 "whoosh:0,thud:.05,scratch:.9,thud:1.25,ding:4.35,pop:7.7,whoosh:9.3"
import sys, wave, numpy as np
sr=48000; out_path=sys.argv[1]; D=float(sys.argv[2]); n=int(sr*D); out=np.zeros(n); rng=np.random.default_rng(7)
def whoosh(d=.45):
    m=int(sr*d); y=np.convolve(rng.standard_normal(m),np.ones(20)/20,'same'); return y*np.sin(np.linspace(0,np.pi,m))**2*.5
def thud(d=.25):
    m=int(sr*d); t=np.arange(m)/sr; f=120*np.exp(-t*12)+50
    return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*18)*.9+rng.standard_normal(m)*np.exp(-t*60)*.15
def scratch(d=.35):
    m=int(sr*d); y=np.diff(np.concatenate([[0],rng.standard_normal(m)])); return y*np.minimum(1,np.linspace(0,6,m))*np.exp(-np.linspace(0,3,m))*.18
def ding(d=1.2,f0=1320):
    m=int(sr*d); t=np.arange(m)/sr; return (np.sin(2*np.pi*f0*t)+.5*np.sin(2*np.pi*f0*2.01*t)+.25*np.sin(2*np.pi*f0*3*t))*np.exp(-t*4)*.25
def pop(d=.12):
    m=int(sr*d); t=np.arange(m)/sr; return np.sin(2*np.pi*(600+2000*t)*t)*np.exp(-t*40)*.5
for item in sys.argv[3].split(","):
    k,t=item.split(":"); sig=globals()[k](); i=int(float(t)*sr); j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]
out=out/np.max(np.abs(out))*.8; pcm=(np.stack([out,out],1)*32767).astype('<i2')
w=wave.open(out_path,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes()); w.close()
