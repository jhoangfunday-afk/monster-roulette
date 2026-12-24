"""Vertical 1080x1920 Shorts made with the long-form engine. Captions stay at y=1420 (owner rule)."""
import explain as X
X.W,X.H=1080,1920
from explain import *
from killers import *
W,H=1080,1920
def chunks4(s):
    o=[];cur=[]
    for w in s.split():
        cur.append(w)
        if len(' '.join(cur))>=17 or w[-1] in '.?!,': o.append(' '.join(cur)); cur=[]
    if cur: o.append(' '.join(cur))
    q=[]
    for z in o:
        if q and ' ' not in z and q[-1][-1] not in '.?!,' and len(q[-1])<18: q[-1]+=' '+z
        else: q.append(z)
    return q
X.chunks=chunks4
def hud(s,f,t,i,lt,pap=False):
    A=np.dstack([f,np.full((H,W),255,np.uint8)]); A,sf=surf(W,H,np.ascontiguousarray(A)); c=C.Context(sf); S=s.subs[i]; v=s.V[i]; wt=[sum(3 if ch in '.?!' else 2 if ch==',' else 1 for ch in q) for q in S]; a=0
    for q,z in zip(S,wt):
        e=v*z/sum(wt)
        if a<=lt<a+e or (q is S[-1] and a<=lt<a+e+.35):
            q=q.rstrip(',.').upper(); sz=min(98,98*880/max(1,tw(c,q,98))); c.save(); c.translate(W/2,1420); k=.9+.1*cl((lt-a)/.08); c.scale(k,k); txt(c,q,0,0,sz,(1,1,1),'a','m',15); c.restore(); break
        a+=e
    sf.flush(); return A[...,:3]
X.Film.hud=hud
def F(G,f,x,y,s=1.,flip=0,rot=0,**k):
    c=G.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(-s if flip else s,s); f(c,G.t,**k); c.restore()
def v_pond(c):
    src(c,lin(0,-960,0,100,h('7cc8f0'),h('eafaf4'))); c.paint()
    for x,y in ((-330,-700),(300,-560)): [ell(c,x+q*60,y-(20 if q==0 else 0),70,42,f=(1,1,1,.9),lw=0) for q in (-1,0,1)]
    path(c,[(-900,60)]+[(x,40+50*math.sin(x*.008)) for x in range(-900,901,90)]+[(900,1100),(-900,1100)]); fs(c,h('7ab87a'),9); path(c,[(-900,190)]+[(x,190+12*math.sin(x*.012)) for x in range(-900,901,90)]+[(900,1100),(-900,1100)]); fs(c,lin(0,180,0,960,h('5ac0d0'),h('155a7a')),9)
    r=random.Random(4)
    for x in (-500,-450,-400,430,480,520): line(c,[(x,260),(x+r.uniform(-14,14),-60-r.uniform(0,90))],h('3a7a3a'),12); ell(c,x,-90,13,40,f=h('8a5a30'),lw=5)
    [line(c,[(x,y),(x+110,y)],(1,1,1,.4),7) for x,y in ((-300,560),(120,680),(-90,800),(200,320))]
def v_night(c): src(c,lin(0,-960,0,960,h('141436'),h('4a3a8a'))); c.paint(); r=random.Random(6); [ell(c,r.uniform(-800,800),r.uniform(-960,300),r.uniform(2,6),f=(1,1,1,.8),lw=0) for _ in range(110)]
def v_dark(c): src(c,rad(0,-100,1000,h('5a2a7a'),h('1c1034'),h('08060f'))); c.paint()
def v_deep(c): src(c,lin(0,-960,0,960,h('4fc0e0'),h('0f3a6a'))); c.paint(); r=random.Random(2); [ell(c,r.uniform(-700,700),r.uniform(-900,900),r.uniform(6,22),f=(1,1,1,.2),lw=4,ol=(1,1,1,.4)) for _ in range(40)]
_I={}
def card(G,p,x,y,w):
    if p not in _I: m=cv2.resize(cv2.imread(p),(960,540),interpolation=cv2.INTER_AREA); _I[p]=surf(960,540,np.ascontiguousarray(np.dstack([m,np.full((540,960),255,np.uint8)])))
    c=G.c; k=w/960; c.save(); c.translate(x,y); c.scale(k,k); rrect(c,-480,-270,960,540,30); c.save(); c.clip(); c.set_source_surface(_I[p][1],-480,-270); c.paint(); c.restore(); rrect(c,-480,-270,960,540,30); fs(c,None,16,(1,1,1)); c.restore()
def cta(col,p,word):
    def f(G,t,d):
        G.burst(col); a=cue(word,d); G.pop('FULL VIDEO',0,-520,t-.1,170,YEL); k=back((t-.15)/.3) if t>.15 else .01; card(G,p,0,-130,900*k); y=14*math.sin(t*9)
        for co,w in ((OL,44),(h('ffd23e'),26)): line(G.c,[(-330,590+y),(-330,730+y)],co,w); line(G.c,[(-395,670+y),(-330,740+y),(-265,670+y)],co,w)
    return f
