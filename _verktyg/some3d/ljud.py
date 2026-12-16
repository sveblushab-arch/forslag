import numpy as np,wave,sys
SR=44100;T=12.0;n=int(SR*T);t=np.arange(n)/SR;rng=np.random.default_rng(7)
out=np.zeros(n)
def env(a,d,r,L):
    e=np.ones(L);A=int(a*SR);R=int(r*SR);e[:A]=np.linspace(0,1,A);e[-R:]*=np.linspace(1,0,R);return e
def add(s,at,g=1):
    i=int(at*SR);j=min(n,i+len(s));out[i:j]+=s[:j-i]*g
# pad: warm chord with slow pulse
for f,g in [(110,.06),(164.8,.04),(220,.035),(277.2,.02)]:
    out+=g*np.sin(2*np.pi*f*t+np.sin(2*np.pi*.2*t))*(0.7+0.3*np.sin(2*np.pi*t/2))
# pulse kick each 0.5 s from 4.9
def kick():
    L=int(.25*SR);x=np.arange(L)/SR;f=55+90*np.exp(-x*30);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*12)
for k in np.arange(4.95,9.0,0.5): add(kick(),k,.35)
def whoosh(dur,up=True):
    L=int(dur*SR);w=rng.standard_normal(L);x=np.linspace(0,1,L)
    from numpy.fft import rfft,irfft
    W=rfft(w);fr=np.fft.rfftfreq(L,1/SR);W*=np.exp(-((fr-2500)/2200)**2);w=irfft(W,L)
    e=np.sin(np.pi*(x if up else 1-x)**0.6)**2;return w/np.abs(w).max()*e
def blip(f,d=.12):
    L=int(d*SR);x=np.arange(L)/SR;return np.sin(2*np.pi*f*x)*np.exp(-x*28)
def click():
    L=int(.04*SR);x=np.arange(L)/SR;return rng.standard_normal(L)*np.exp(-x*160)
def thud():
    L=int(.35*SR);x=np.arange(L)/SR;return np.sin(2*np.pi*70*x)*np.exp(-x*9)+0.3*np.sin(2*np.pi*140*x)*np.exp(-x*14)
add(whoosh(.5),1.7,.35)
add(thud(),2.1,.6);add(blip(330,.25),2.1,.25);add(blip(311,.25),2.25,.22)
add(click(),3.15,.5);add(blip(880,.08),3.15,.2)
add(whoosh(.8),4.2,.6)
for i,f in enumerate([1318,1568,1760,2093]): add(blip(f,.4),4.75+i*.05,.12)
for i in range(4): add(blip([784,988,1175,1319][i],.15),5.25+i*.32+.25,.3);add(click(),5.25+i*.32+.25,.25)
add(whoosh(.6,False),8.95,.35)
for i,f in enumerate([523,659,784,1047]): add(blip(f,.9),9.7+i*.07,.18)
out=np.tanh(out*1.2);out/=np.abs(out).max()/0.85
fade=np.ones(n);fade[:int(.05*SR)]=np.linspace(0,1,int(.05*SR));fade[-int(.4*SR):]=np.linspace(1,0,int(.4*SR));out*=fade
st=np.stack([out,out*0.98],1)
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype(np.int16).tobytes());w.close()
