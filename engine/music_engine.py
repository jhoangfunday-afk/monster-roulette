"""Mood-driven generative score. gen(timeline, dur, seed) -> mono float32 @44100.
timeline = [(start_seconds, mood), ...]; moods: calm warm whimsical tense ominous fight chaos party"""
import numpy as np
from scipy.signal import sosfilt, butter
SR=44100
MODES={'major':[0,2,4,5,7,9,11],'minor':[0,2,3,5,7,8,10],'phryg':[0,1,3,5,7,8,10]}
PM=[[0,4,5,3],[0,5,3,4],[0,3,4,3],[0,2,5,4]]; Pm=[[0,5,2,6],[0,3,4,0],[0,6,5,6],[0,5,3,4]]
def fr(m): return 440*2**((m-69)/12)
def add(buf,snd,t0,g=1.0):
    i=int(t0*SR)
    if i>=len(buf) or i+len(snd)<=0: return
    a=max(0,-i); b=min(len(snd),len(buf)-i); buf[i+a:i+b]+=snd[a:b]*g
def T(d): return np.arange(int(d*SR))/SR
def pluck(f,d=0.5,bright=1.0):
    t=T(d); s=sum(np.sin(2*np.pi*h*f*t)/(h**1.4) for h in range(1,7) if h*f<9000); return s*np.exp(-t*7/ (0.5+d))*np.minimum(1,t/0.003)*0.6
def bass(f,d=0.4):
    t=T(d); return (np.sin(2*np.pi*f*t)+0.35*np.sin(4*np.pi*f*t))*np.exp(-t*5)*np.minimum(1,t/0.004)*0.7
def bell(f,d=1.6):
    t=T(d); return (np.sin(2*np.pi*f*t)+0.5*np.sin(2*np.pi*f*2.76*t)+0.25*np.sin(2*np.pi*f*5.4*t))*np.exp(-t*3.2)*0.4
def saw(f,t,n=10): return sum(np.sin(2*np.pi*h*f*t)/h for h in range(1,n+1) if h*f<10000)
def padn(f,d):
    t=T(d); s=sum(saw(f*(1+dt),t,8) for dt in(-0.006,0,0.006))/3; a=np.minimum(1,t/(min(d*0.4,0.7))); r=np.minimum(1,(d-t)/(min(d*0.4,0.7))); return s*a*r*0.5
def stab(fs,d=0.25):
    t=T(d); return sum(saw(f,t,6) for f in fs)/len(fs)*np.exp(-t*9)*np.minimum(1,t/0.004)*0.8
def kick(d=0.3):
    t=T(d); f=45+90*np.exp(-t*28); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)*1.0
def snare(d=0.2,rng=None):
    t=T(d); n=(rng or np.random).standard_normal(len(t)); return (n*0.5+np.sin(2*np.pi*190*t)*0.5)*np.exp(-t*20)*0.8
def hat(d=0.06,rng=None,g=1.0):
    t=T(d); n=(rng or np.random).standard_normal(len(t)); n=np.diff(n,prepend=0); return n*np.exp(-t*60)*0.5*g
def heart(d=0.25):
    t=T(d); return np.sin(2*np.pi*55*t)*np.exp(-t*14)*0.9
CFG={
 'calm':dict(bpm=70,mode='major',lvl=0.8),
 'warm':dict(bpm=84,mode='major',lvl=0.85),
 'whimsical':dict(bpm=112,mode='major',lvl=0.9),
 'tense':dict(bpm=66,mode='phryg',lvl=0.9),
 'ominous':dict(bpm=50,mode='minor',lvl=0.9),
 'fight':dict(bpm=148,mode='minor',lvl=1.0),
 'chaos':dict(bpm=168,mode='phryg',lvl=1.05),
 'party':dict(bpm=124,mode='major',lvl=1.0)}
def seg(mood,dur,rng,root,prog_maj,prog_min):
    c=CFG[mood]; bpm=c['bpm']; sd=60/bpm/4; bar=sd*16; n=int(dur*SR)+SR; buf=np.zeros(n); pad=np.zeros(n); sc=MODES[c['mode']]
    prog=prog_maj if c['mode']=='major' else prog_min
    def note(deg,oct_=0): return root+sc[deg%7]+12*(deg//7)+12*oct_
    nb=int(dur/bar)+2
    for b in range(nb):
        t0=b*bar; ch=prog[b%4]; tri=[note(ch),note(ch+2),note(ch+4)]
        P=lambda steps,fn,g: [add(buf,fn(s),t0+s_*sd,g) for s_ in steps for s in [s_]]
        if mood=='calm':
            add(pad,padn(fr(tri[0]),bar+0.4),t0,0.5); add(pad,padn(fr(tri[1]),bar+0.4),t0,0.35); add(pad,padn(fr(tri[2]),bar+0.4),t0,0.35)
            for k,s_ in enumerate([0,3,6,8,11,14]): add(buf,pluck(fr(tri[[0,1,2,1,2,1][k]]+12),0.8),t0+s_*sd,0.28)
        elif mood=='warm':
            for m in tri: add(pad,padn(fr(m),bar+0.4),t0,0.4)
            add(buf,bass(fr(tri[0]-12),0.8),t0,0.5)
            for s_ in [0,6,10]: add(buf,bell(fr(tri[rng.integers(0,3)]+12)),t0+s_*sd,0.18)
        elif mood=='whimsical':
            for k,s_ in enumerate([0,3,6,8,11,14]): add(buf,pluck(fr(tri[(k*2)%3]+12),0.25),t0+s_*sd,0.4)
            for s_ in [0,8]: add(buf,bass(fr(tri[0]-12),0.3),t0+s_*sd,0.55)
            add(buf,bass(fr(tri[2]-12),0.3),t0+12*sd,0.45)
            for s_ in range(2,16,4): add(buf,hat(0.05,rng),t0+s_*sd,0.25)
        elif mood=='tense':
            add(pad,padn(fr(note(0)-12),bar+0.6),t0,0.8)
            for s_ in [0,3]: add(buf,heart(),t0+s_*sd,0.55)
            if rng.random()<0.6: add(buf,bell(fr(note(1)+24),2.0),t0+10*sd,0.14)
        elif mood=='ominous':
            add(pad,padn(fr(note(0)-24),bar+1.0),t0,1.0); add(pad,padn(fr(note(1)-12),bar+1.0),t0,0.45)
            if b%2==0 and rng.random()<0.7: add(buf,bell(fr(note(rng.integers(1,5))+12),2.5),t0+8*sd,0.13)
        elif mood in('fight','chaos'):
            ch_=mood=='chaos'
            ks=[0,3,4,8,10,12] if ch_ else [0,4,8,12]
            for s_ in ks: add(buf,kick(),t0+s_*sd,0.75)
            for s_ in [4,12]: add(buf,snare(rng=rng),t0+s_*sd,0.6)
            if ch_ and b%4==3:
                for s_ in range(8,16): add(buf,snare(0.12,rng),t0+s_*sd,0.25+0.03*(s_-8))
            for s_ in range(0,16,1 if ch_ else 2): add(buf,hat(0.05,rng),t0+s_*sd,0.3)
            for s_ in range(0,16,1 if ch_ else 2): add(buf,bass(fr(tri[0]-12 if s_%8<4 else tri[2]-12),0.18),t0+s_*sd,0.45)
            pat=[0,1,2,1,2,1,0,2] if not ch_ else [0,2,1,2,0,2,1,2]
            for k,s_ in enumerate(range(0,16)): add(buf,pluck(fr(tri[pat[k%8]%3]+12+(12 if ch_ and k%4==3 else 0)),0.16),t0+s_*sd,0.22)
            if b%4==0: add(pad,padn(fr(tri[0]),bar*1.0),t0,0.25)
        elif mood=='party':
            for s_ in [0,4,8,12]: add(buf,kick(),t0+s_*sd,0.7)
            for s_ in [4,12]: add(buf,snare(0.16,rng),t0+s_*sd,0.5)
            for s_ in [2,6,10,14]: add(buf,hat(0.1,rng),t0+s_*sd,0.4); add(buf,bass(fr(tri[0]-12 if s_<8 else tri[2]-12),0.2),t0+s_*sd,0.5)
            for s_ in [0,6,10]: add(buf,stab([fr(m+12) for m in tri],0.2),t0+s_*sd,0.35)
    if len(pad):
        sos=butter(2,1400 if mood!='ominous' else 400,'low',fs=SR,output='sos'); buf+=sosfilt(sos,pad)
    return buf[:int(dur*SR)+SR]*c['lvl']
def gen(timeline,dur,seed=1):
    rng=np.random.default_rng(seed); root=int(rng.choice([45,46,47,48,50,52])); pM=PM[int(rng.integers(0,4))]; pm=Pm[int(rng.integers(0,4))]
    out=np.zeros(int(dur*SR)+2*SR); X=0.6
    for i,(t0,mood) in enumerate(timeline):
        t1=timeline[i+1][0] if i+1<len(timeline) else dur; d=t1-t0
        s=seg(mood,d+X,rng,root,pM,pm)[:int((d+X)*SR)]; n=len(s)
        fi=int(X*SR) if i>0 else int(0.05*SR); fo=int(X*SR)
        s[:fi]*=np.linspace(0,1,fi); s[-fo:]*=np.linspace(1,0,fo)
        st=int((t0-(X/2 if i>0 else 0))*SR); st=max(0,st); out[st:st+n]+=s[:len(out)-st]
    return out[:int(dur*SR)].astype(np.float32)
