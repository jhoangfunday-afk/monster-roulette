"""Every Mind Control Parasite Explained. Hidden last stop: it lives in people."""
import os
os.environ.setdefault('LF_OUT','/home/claude/para')
from explain import *
from bugs import *
V='am_fenrir'; SPEED=1.09; TITLE='Every Mind Control Parasite Explained'
CASTS=BUGS; LAB=lambda st:'Victim: '+st[2]
STOPS=[('ant','THE ZOMBIE ANT FUNGUS','ant','ff7b39',.78),('ant2','THE LANCET LIVER FLUKE','another ant','7ac74f',.78),('spider','THE WEB HIJACKER','spider','8f7bff',1.05),('cricket','THE HORSEHAIR WORM','cricket','2ec4b6',.72),('snail','THE DISCO SNAIL WORM','snail','ff5da2',.78),
 ('cater','THE BODYGUARD MAKER','caterpillar','ffc233',.82),('cicada','THE FLYING SALT SHAKER','cicada','5b8def',.82),('roach','THE JEWEL WASP','cockroach','3fd08a',.72),('crab','THE CRAB HACKER','crab','ff5d5d',.76),('rat','TOXOPLASMA','rat... and?','b985ff',.72)]
TILEKW=dict(ant=dict(hyp=1,stalk=.7,walk=0),ant2=dict(hyp=1,walk=0),spider=dict(hyp=1),cricket=dict(hyp=1),snail=dict(inf=1),cater=dict(hyp=1,rear=1,swing=.3,walk=0),cicada=dict(gone=1,hyp=1,fly=.2),roach=dict(hyp=1,cut=1),crab=dict(sac=1,hyp=1),rat=dict(hyp=1))
TILEOFF=dict(ant=(20,70),ant2=(20,0),spider=(0,40),cater=(20,40),cicada=(90,10),crab=(0,20),rat=(0,0),roach=(20,10),snail=(0,40))
OPEN=(0,3,7); KEEP9=1; HUD0=7; CHIPEND=5
NUM=[('twenty-five centimetres','25 cm'),('twenty-eight minutes','28 minutes'),('ten minutes','10 minutes'),('eighty-one','81'),('eighty eggs','80 eggs'),('seventeen years','17 years')]
SAY=[('Toxoplasma','Toxo-plazma'),('zombie ant fungus','zombie ant, fungus')]
YEL=h('ffd23e'); RED=h('ff5d5d'); LIM=h('c8f542'); PNK=h('ff9ad5')
# ---------- places ----------
def forest(c):
    src(c,lin(0,-540,0,540,h('3f8a5a'),h('1f5a44'),h('0f2f2a'))); c.paint(); src(c,rad(100,-120,760,(.8,1,.6,.5),(.5,.9,.5,0.))); c.paint(); r=random.Random(2)
    for i in range(9): x=-1100+i*280+r.uniform(-40,40); w=r.uniform(40,90); path(c,[(x-w,560),(x-w*.6,0),(x-w*.7,-580),(x+w*.7,-580),(x+w*.6,0),(x+w,560)]); fs(c,(.06,.2,.16,.75),0)
    for i in range(46): x=r.uniform(-1200,1200); y=r.choice([r.uniform(-560,-400),r.uniform(420,560)]); a=r.uniform(-.8,.8)+(1.57 if y<0 else -1.57); L=r.uniform(120,260); leaf(c,x,y,a,L,mix(h('1c5a3c'),h('46a05a'),r.random()))
def leaf(c,x,y,a,L,col,lw=5,ribs=1):
    c.save(); c.translate(x,y); c.rotate(a); path(c,[(0,0),(L*.3,-L*.2),(L*.7,-L*.17),(L,0),(L*.7,L*.17),(L*.3,L*.2)]); fs(c,col,lw,mix(OL,col,.2)); line(c,[(0,0),(L*.95,0)],mix(col,(1,1,1),.3),max(3,L*.02)); 
    if ribs: [line(c,[(L*k,0),(L*(k+.12),s*L*.13)],mix(col,(1,1,1),.2),max(2,L*.01)) for k in (.2,.4,.6) for s in (-1,1)]
    c.restore()
def meadow(sky0,sky1,g0,g1,sun):
    def f(c):
        src(c,lin(0,-540,0,250,h(sky0),h(sky1))); c.paint(); glow(c,sun[0],sun[1],420,(1,.8,.4),.5); ell(c,sun[0],sun[1],90,f=h('fff0a8'),lw=0); path(c,[(-1300,700),(-1300,120),(-700,40),(-100,130),(500,50),(1300,130),(1300,700)]); fs(c,h(g0),0); path(c,[(-1300,700),(-1300,260),(-400,200),(500,270),(1300,210),(1300,700)]); fs(c,h(g1),0); r=random.Random(3)
        for i in range(120): x=r.uniform(-1200,1200); y=r.uniform(380,560); L=r.uniform(70,200); path(c,[(x-9,y),(x+r.uniform(-20,20),y-L),(x+9,y)],k=30); fs(c,mix(h(g1),(.05,.25,.1),r.random()*.6),0)
    return f
EVE=meadow('6a4fa8','ffb27a','5a7a4a','3f6a3c',(-520,60)); HOT=meadow('6fc6ff','d8f2ff','8fd06a','5fae4a',(560,-330))
def night(c):
    src(c,lin(0,-540,0,540,h('1d2358'),h('2f3f7a'),h('141838'))); c.paint(); ell(c,640,-330,96,f=h('f4f0d0'),lw=0); glow(c,640,-330,360,(.7,.75,1),.35); r=random.Random(4); [ell(c,r.uniform(-1150,1150),r.uniform(-520,200),r.uniform(1.5,4),f=(1,1,1,.7),lw=0) for _ in range(90)]
    for x,s in ((-1000,1),(1000,-1)): path(c,[(x-60*s,-600),(x+40*s,-600),(x+90*s,0),(x+40*s,600),(x-90*s,600)]); fs(c,h('241a2e'),0); line(c,[(x+60*s,-160),(x+300*s,-300),(x+520*s,-330)],h('241a2e'),34); line(c,[(x+60*s,240),(x+280*s,330)],h('241a2e'),30)
def pond(c):
    src(c,lin(0,-540,0,0,h('2b2f6a'),h('8a6fc0'))); c.paint(); ell(c,-620,-340,80,f=h('fff4c8'),lw=0); glow(c,-620,-340,300,(.8,.8,1),.35); path(c,[(-1300,60),(-900,-60),(-300,20),(300,-50),(900,10),(1300,-40),(1300,200),(-1300,200)]); fs(c,h('2a3f4f'),0)
    path(c,[(-1300,90),(1300,90),(1300,700),(-1300,700)],k=60); fs(c,lin(0,90,0,540,h('4f8fc8'),h('163a6a')),7,(1,1,1,.6)); r=random.Random(5); [line(c,[(x,y),(x+r.uniform(60,180),y)],(1,1,1,.25),6) for x,y in [(r.uniform(-1100,1000),r.uniform(130,500)) for _ in range(26)]]
    path(c,[(-1300,-60),(-760,-40),(-540,60),(-500,200),(-600,700),(-1300,700)]); fs(c,lin(0,-60,0,500,h('6a9a4a'),h('4a3420')),8)
def deepw(c):
    src(c,lin(0,-540,0,540,h('4f9fd8'),h('12305a'))); c.paint(); r=random.Random(6); [tent(c,x,560,-1.57,r.uniform(200,520),26,6,0,i,0,.5,h('1f6a5a'),0) for i,x in enumerate(range(-1150,1200,130))]
def leafy(c):
    src(c,lin(0,-540,0,540,h('bfe88a'),h('6fbf5a'),h('2f7a44'))); c.paint(); glow(c,-300,-400,900,(1,1,.6),.45); r=random.Random(8)
    for i in range(16): leaf(c,r.uniform(-1200,1000),r.uniform(-500,500),r.uniform(0,6.3),r.uniform(300,560),mix(h('5fae4f'),h('8fd06a'),r.random())+(.5,),0)
    leaf(c,-1150,330,-.06,2400,h('4fa04a'),9)
def branch(c):
    src(c,lin(0,-540,0,540,h('a8dcf0'),h('d8f2c8'))); c.paint(); r=random.Random(9)
    for i in range(20): leaf(c,r.uniform(-1200,1100),r.uniform(-540,540),r.uniform(0,6.3),r.uniform(200,420),h('9fd48a')+(.55,),0)
    path(c,[(-1300,190),(-500,170),(300,190),(1300,150),(1300,260),(300,290),(-500,270),(-1300,300)]); fs(c,lin(0,160,0,300,h('a5743f'),h('5f3d20')),9); [leaf(c,x,185,a,190,h('5fae4a'),6) for x,a in ((-820,-1.9),(-620,-1.2),(760,-1.8),(900,-1.1))]
def sky(c):
    src(c,lin(0,-540,0,540,h('5fb4f4'),h('cfeeff'))); c.paint(); ell(c,680,-360,90,f=h('fff0a0'),lw=0); r=random.Random(3)
    for x,y in ((-820,-300),(-200,-400),(320,-250),(980,-100),(-560,-60)): [ell(c,x+q*70,y-(26 if q==0 else 0),84,50,f=(1,1,1,.9),lw=0) for q in (-1,0,1)]
    for i in range(26): x=-1200+i*100; ell(c,x,560,120,r.uniform(130,240),f=mix(h('2f7a3c'),h('5fae4a'),r.random()),lw=6)
def soil(c):
    src(c,lin(0,-540,0,540,h('7a5236'),h('4a2f20'),h('2a1a14'))); c.paint(); r=random.Random(7)
    for i in range(70): ell(c,r.uniform(-1200,1200),r.uniform(-540,540),r.uniform(8,40),r.uniform(6,26),f=(0,0,0,.16) if i%2 else (1,.8,.6,.1),lw=0)
    path(c,[(-760,-190),(-300,-300),(300,-290),(760,-170),(850,80),(700,270),(100,330),(-500,310),(-820,120)]); fs(c,rad(0,0,900,h('6a4a38'),h('2f1d16')),12)
def floor_(c):
    src(c,lin(0,-540,0,200,h('f2d6a8'),h('e0b880'))); c.paint(); [line(c,[(x,-540),(x,200)],(.6,.4,.2,.2),6,False) for x in range(-1150,1200,190)]; c.rectangle(-1200,190,2400,400); fs(c,lin(0,190,0,540,h('b87a48'),h('7a4a2a')),9); [line(c,[(-1200,250+k*70),(1200,250+k*70)],(.3,.15,.05,.4),5,False) for k in range(4)]; rrect(c,-1200,150,2400,44,4); fs(c,(1,1,1),7)
def room(c):
    src(c,lin(0,-540,0,230,h('5a4a8a'),h('8a6fb0'))); c.paint(); [line(c,[(x,-540),(x,220)],(1,1,1,.07),40,False) for x in range(-1150,1200,160)]; c.rectangle(-1200,220,2400,400); fs(c,lin(0,220,0,540,h('b5764a'),h('6f4228')),9); ell(c,0,400,820,110,f=h('d0506a'),lw=9); ell(c,0,400,700,84,f=h('ff8a9a'),lw=0)
    rrect(c,-900,-420,380,330,16); fs(c,lin(0,-420,0,-90,h('1d2358'),h('4a4f9a')),16,h('f2e0c0')); ell(c,-640,-330,38,f=h('fff4c8'),lw=0); rrect(c,560,-120,360,350,40); fs(c,h('3e8f8a'),9); rrect(c,520,60,440,180,40); fs(c,h('4fb0a8'),9)
def inside(c):
    src(c,rad(0,0,1200,h('f28aa0'),h('b03a5a'),h('5a1630'))); c.paint(); r=random.Random(11)
    for i in range(60): x,y,q=r.uniform(-1200,1200),r.uniform(-540,540),r.uniform(20,70); ell(c,x,y,q,q*.8,f=(1,.7,.75,.22),lw=4,ol=(1,.8,.85,.25))
def lab_(c):
    src(c,lin(0,-540,0,540,h('dfeaf2'),h('a9c2d4'))); c.paint(); c.rectangle(-1200,230,2400,400); fs(c,h('7a93a8'),9); [(rrect(c,x,-330,240,170,12),fs(c,(1,1,1,.8),7)) for x in (-1000,-700,560,860)]
def dark(c): src(c,rad(0,-60,900,h('4a2a7a'),h('120a26'))); c.paint()
SPI={}
def DIVE(G,ST,n,t,d,myst):
    c=G.c; col=h(ST[n][3]); k=('spi',n)
    if k not in SPI:
        A,s=surf(1200,1200); q=C.Context(s); q.scale(.5,.5); q.translate(1200,1200); src(q,mix(h('1a0f33'),(0,0,0),.2)); q.paint()
        for a in range(10):
            P=[(math.cos(a*math.pi/5+u*.2)*(u**1.55)*10,math.sin(a*math.pi/5+u*.2)*(u**1.55)*10) for u in range(0,28)]; Q=[(math.cos(a*math.pi/5+.314+u*.2)*(u**1.55)*10,math.sin(a*math.pi/5+.314+u*.2)*(u**1.55)*10) for u in range(0,28)]; path(q,P+Q[::-1]); src(q,mix(col,h('1a0f33'),.45)); q.fill()
        s.finish(); SPI.clear(); SPI[k]=A
    z=2.05*(1+.10*math.sin(t*2.4)); a=t*95; M=cv2.getRotationMatrix2D((600,600),a,z); M[0,2]+=W/2-600; M[1,2]+=H/2-600; f=cv2.warpAffine(SPI[k],M,(W,H)); G.load(f)
    e0=eo(t/.35); G.put(mo,lerp(-1300,-560,e0),110+10*math.sin(t*5),1.12,mood='scared' if myst else ('wow' if t>d*.4 else 'happy'),look=(.8,-.1)); e=t-d*.36
    if e>0:
        kk=back(e/.35); c.save(); c.translate(330,-40); c.scale(kk,kk); G.tile(n,0,0,560,dark=myst); c.restore(); G.pop('THE LAST VICTIM' if myst else ST[n][1],330,320,e-.12,104 if len(ST[n][1])>18 else 120,YEL); G.pop(f'#{n+1}',40,-330,e-.05,130)
# ---------- shot helpers ----------
def sc(place,z=(1,1.1),fx=(0,0),pan=20):
    def dec(f):
        def g(G,t,d): G.place(place.__name__+str(id(place)),place,t*pan); G.cam(lerp(z[0],z[1],ss(t/d)),*fx); f(G,t,d)
        return g
    return dec
def react(mood,line=None,col='6a3fd0',sz=150,talk=0):
    def f(G,t,d):
        G.burst(col); k=back(t/.35); G.c.save(); G.c.scale(k,k); G.put(mo,0 if not line else -400,60,1.7,mood=mood,look=(.35,0),talk=talk); G.c.restore()
        if line: G.pop(line,390,-40,t-.05,sz)
    return f
def spores(c,t,x,y,n=40,spread=300,seed=1,col=(1,.93,.7)):
    r=random.Random(seed)
    for i in range(n): u=(t*r.uniform(.25,.6)+r.random())%1; ell(c,x+(r.random()-.5)*spread*(.3+u)+20*math.sin(t*3+i),y+u*620,r.uniform(4,10),f=col+(.95*(1-u),),lw=0)
def smack(G,e,x,y,s='POW!',col=YEL): G.pop(s,x,y,e,120,col)
def splashy(G,x,y,e): G.splash(x,y,e)
# --- hook
@sc(forest,(1.25,1.5),(0,-40))
def h_ant(G,t,d): line(G.c,[(-900,300),(0,190),(900,60)],h('3b2a1a'),60); G.c.save(); G.c.rotate(-.13); G.put(ant,lerp(-380,120,t/d),60,.95,hyp=1,wob=1,stalk=.55*ss(t/1.4)); G.c.restore()
@sc(pond,(1.05,1.2),(60,20))
def h_cri(G,t,d):
    a=cue('jumping',d); e=(t-a)/.75
    if e<0: G.put(cricket,-640,-150,.8,hyp=1,walk=.6)
    elif e<1: G.c.save(); G.c.translate(lerp(-640,120,e),-150-330*math.sin(math.pi*e)*.9+240*e*e); G.c.rotate(-.5+1.3*e); G.put(cricket,0,0,.8,hyp=1,air=1); G.c.restore()
    else:
        splashy(G,120,100,t-a-.75); G.put(cricket,120,130,.7,hyp=0,walk=0); L=ss((t-a-1.0)/1.2)
        if L>.02: G.put(hairworm,170,110,.8,L=L)
    G.c.save(); G.c.rectangle(-1300,140,2600,600); src(G.c,(.2,.45,.7,.45)); G.c.fill(); G.c.restore()
@sc(floor_,(1.05,1.2),(0,60))
def h_roa(G,t,d): x=lerp(-160,200,t/d); G.put(wasp,x+390,-10+14*math.sin(t*6),.62,wings=1); line(G.c,[(x+92,70),(x+250,64),(x+330,30)],OL,9); G.put(roach,x-150,120,.95,hyp=1,cut=1)
def h_board(G,t,d): G.board(STOPS,t,True)
def h_real(G,t,d):
    G.place('inside',inside,t*20); G.put(brain,60,10,1.75*(1+.03*math.sin(t*6))); G.put(fluke,lerp(-1300,-40,eo(t/.8)),-20,1.15,drive=1)
def h_last(G,t,d): G.place('dark',dark,0); G.cam(lerp(1,1.35,ss(t/d)),0,-40); G.put(human,0,60,1.15,shadow=1); G.pop('?',0,0,t-cue('last',d),250,YEL)
def h_go(G,t,d): G.burst('6a3fd0'); G.put(mo,-10,70,1.75,mood='scared' if t<d*.55 else 'smug',look=(math.sin(t*5)*.9,0),arms=True)
# --- 1 fungus
@sc(forest,(1.1,1.5),(0,40))
def f_spore(G,t,d):
    a=cue('grow',d); line(G.c,[(-1100,250),(0,220),(1100,240)],h('3b2a1a'),80); spores(G.c,t,0,-420,30,900); G.put(ant,-20,80,1.0,walk=.4,threads=ss((t-a)/1.4))
@sc(forest,(1.0,1.15),(0,60))
def f_stag(G,t,d): a=cue('stagger',d); z=t>a-.6; line(G.c,[(-1100,250),(0,220),(1100,240)],h('3b2a1a'),80); G.put(ant,lerp(-560,300,t/d)+(40*math.sin(t*5) if z else 0),80+(14*math.sin(t*9) if z else 0),.92,hyp=1 if z else 0,wob=2.4 if z else 0)
def f_25(G,t,d):
    G.place('forest'+str(id(forest)),forest,0); c=G.c; line(c,[(-200,520),(-180,100),(-120,-300)],h('4f8a3f'),34); leaf(c,-140,-130,-.12,620,h('5fae4a'),8); y=lerp(420,-60,ss(t/(d*.6))); G.c.save(); G.c.translate(-120,y); G.c.rotate(-1.45 if t<d*.6 else -1.2); G.put(ant,0,0,.5,hyp=1); G.c.restore()
    c.rectangle(-1000,440,2000,200); fs(c,h('3b2a1a'),8); a=t-cue('twenty-five',d); 
    if a>0: u=eo(a/.5); line(c,[(440,430),(440,430-540*u)],OL,20); line(c,[(440,430),(440,430-540*u)],YEL,10); [line(c,[(410,y_),(470,y_)],YEL,10) for y_ in (430,430-540*u)]; G.pop('25 CM',640,150,a-.2,120,YEL)
@sc(forest,(1.15,1.55),(110,-70),0)
def f_bite(G,t,d):
    a=cue('bites',d); b=cue('locks',d); c=G.c; leaf(c,-900,-190,.02,1900,h('5fae4a'),12); c.save(); c.scale(1,-1); G.shake(t-a,14); c.translate(0,0); G.put(ant,-40,60+(30*(1-ss((t-a)/.15)) if t<a+.2 else 0)-18,1.0,hyp=1,walk=0 if t>a else .4,bite=1 if t>a else 0); c.restore()
    if t>a: G.pop('CHOMP!',430,40,t-a if t<b else 0,110,YEL)
    if t>b: G.pop('LOCKED',430,60,t-b,120,RED)
def f_stalk(G,t,d):
    a=cue('something',d); G.place('night'+str(id(night)),night,0); G.cam(1.05,60,-60); c=G.c; leaf(c,-900,190,-.02,1900,h('2f6a4a'),12); G.put(ant,-60,60,1.05,hyp=1,walk=0,stalk=ss((t-a)/1.9),bite=1)
@sc(forest,(1.0,1.1),(0,0))
def f_rain(G,t,d):
    G.put(ant,-60,-250,.55,hyp=1,walk=0,stalk=1,bite=1); spores(G.c,t,0,-330,70,900); line(G.c,[(-1100,330),(0,300),(1100,320)],h('3b2a1a'),70)
    for i in range(4): G.put(ant,-640+i*400+50*t,205,.42)
def f_scan(G,t,d):
    G.paper(); a=cue('muscles',d); b=cue('brain',d); G.put(ant,-40,60,1.25,walk=0,threads=1.0*ss(t/1.2)); G.pop('MUSCLES: FULL',-430,-280,t-a,84,LIM)
    if t>b-.1: c=G.c; c.save(); c.translate(168,30); c.scale(.24,.24); brain(c); c.restore(); G.pop('BRAIN: EMPTY',480,-280,t-b,84,PNK)
def f_drive(G,t,d):
    G.place('inside',inside,t*10); c=G.c; ell(c,-330,-40,300,260,f=h('b4502e'),lw=14); eye(c,-330,-60,150,h('ffcf4a'),(.3*math.sin(t*3),.1),0,.5,10); rrect(c,-660,120,660,60,10); fs(c,h('4a1a18'),8); [line(c,[(x,-260),(x,180)],OL,26) for x in range(-600,40,120)]; [line(c,[(x,-260),(x,180)],h('9aa3b5'),14) for x in range(-600,40,120)]
    G.put(fun,520,60,1.2)
def fun(c,t=0):
    for i in range(9): a=-math.pi/2+(i-4)*.36; tent(c,0,40,a,230,34,8,t,i,0,.5,h('ffe9b0'),6)
    ell(c,0,60,120,100,f=rad(-30,20,170,h('fff6d8'),h('e8cf96')),lw=8); eye(c,-38,44,30,h('c8401f'),(-.3,0),.4,.5,6,skin=h('f2dfb0')); eye(c,42,44,30,h('c8401f'),(-.3,0),.4,.5,6,skin=h('f2dfb0')); line(c,[(-40,100),(4,116),(50,96)],OL,9); c.new_path(); c.arc(0,210,76,0,6.29); src(c,OL); c.set_line_width(34); c.stroke_preserve(); src(c,h('3b4250')); c.set_line_width(19); c.stroke(); line(c,[(-70,210),(70,210)],h('3b4250'),16)
# --- 2 fluke
def l_prob(G,t,d):
    G.paper(); b=cue('cow',d); G.put(ant2_,-480,60,.75); G.put(fluke,-560,-190,.6,mood='sad'); G.pop('LIVES HERE',-480,260,t-cue('ant',d),76,LIM); 
    if t>b-.1: G.put(cow,430,40,1.0,chew=1); G.pop('NEEDS TO BE HERE',430,315,t-b,76,YEL)
def ant2_(c,t=0,**k): ant(c,t,col=(h('8a4a6a'),h('3a1a3a')),**k)
def l_no(G,t,d): HOTB(G); G.cam(1.4,150,-20); G.put(cow,0,60,1.2,chew=0); G.put(ant2_,480,200,.3); G.pop('NO THANKS',-330,-260,t-cue("don't",d),120)
def HOTB(G,p=0): G.place('HOT',HOT,p)
def EVEB(G,p=0): G.place('EVE',EVE,p)
def l_brain(G,t,d):
    G.paper(); c=G.c; b=cue('hundreds',d); c.save(); c.scale(1.45,1.45); ant2_(c,t,walk=0); c.save(); ell(c,166,-22,80,68,f=(1,.85,.9,.85),lw=5); c.translate(166,-26); c.scale(.36,.36); brain(c); c.restore(); u=ss(t/1.4); c.save(); c.translate(lerp(-60,166,u),lerp(0,-30,u)); c.scale(.26,.26); fluke(c,t,drive=1 if u>.95 else 0); c.restore()
    if t>b: ell(c,-196,-6,130,80,f=(1,.85,.9,.85),lw=5); [(c.save(),c.translate(-280+(i%5)*42,-40+(i//5)*34),c.scale(.11,.11),fluke(c,t+i),c.restore()) for i in range(15) if t>b+i*.05]
    c.restore(); G.pop('THE DRIVER',420,-330,t-cue('brain',d),84,YEL); G.pop('THE PASSENGERS',-420,-330,t-b,84,PNK)
def blade(c,x,y0,y1,w=34,t=0,col='6fbf4a'): s=14*math.sin(t*1.6); path(c,[(x-w,y0),(x-w*.5+s*.5,(y0+y1)/2),(x+s,y1),(x+w*.6+s*.5,(y0+y1)/2),(x+w,y0)]); fs(c,h(col),8); return x+s
def l_climb(G,t,d):
    EVEB(G,0); G.cam(1.05); a=cue('clamps',d); c=G.c; x=blade(c,0,560,-260,44,t); y=lerp(420,-170,ss(t/a)); c.save(); c.translate(x-10,y); c.rotate(-1.5); G.put(ant2_,0,-10,.6,hyp=1,walk=1 if t<a else 0,bite=1 if t>a else 0); c.restore()
    e=t-cue('eaten',d)+.9
    if e>0: G.put(cow,lerp(1300,560,eo(e/.9)),60,1.1,chew=1) if 0 else None; c.save(); c.translate(lerp(-1500,-560,eo(e/.9)),70); G.put(cow,0,0,1.05,chew=1); c.restore()
def l_hot(G,t,d):
    a=cue('hot',d); b=cue('climbs',d); HOTB(G); G.cam(1.05); c=G.c; x=blade(c,0,560,-260,44,t); y=lerp(-170,460,ss((t-b)/1.4)); c.save(); c.translate(x-10,y); c.rotate(-1.5 if t<b else 1.6); c.scale(1,1 if t<b else -1); G.put(ant2_,0,-10,.6,hyp=1 if t<b-.4 else 0,walk=1 if t>b else 0); c.restore(); G.pop('TOO HOT',480,-170,t-a,120,YEL)
def l_again(G,t,d):
    k=int(t*2.2)%2; (EVEB if k==0 else HOTB)(G); c=G.c; x=blade(c,0,560,-260,44,t); c.save(); c.translate(x-10,-170 if k==0 else 330); c.rotate(-1.5); G.put(ant2_,0,-10,.6,hyp=1-k,walk=k); c.restore(); G.pop('AGAIN',-480,-120,t-.2,110); G.pop('AND AGAIN',480,-120,t-1.0,110)
def l_sac(G,t,d):
    a=cue('dies',d); G.place('inside',inside,0); u=ss((t-a)/1.2); G.c.save(); G.c.translate(-380,60+60*u); G.c.rotate(u*-.3); G.put(fluke,0,0,1.0,mood='sad',drive=1 if t<a else 0); G.c.restore(); 
    for i in range(6): G.put(fluke,180+(i%3)*230+30*math.sin(t*3+i),-150+(i//3)*240-20*abs(math.sin(t*6+i)),.42,mood='evil')
    if t>a: G.pop('HERO',-380,-190,t-a-.2,120,YEL)
# --- 3 web
@sc(night,(1.0,1.15),(0,0),0)
def w_sting(G,t,d):
    web(G.c,440); a=cue('stings',d); b=cue('leaves',d); e=ss((t-a+.5)/.5); G.put(spider,0,20,.8,walk=0 if t>a else 1); x=lerp(900,250,e) if t<b else lerp(250,1300,ss((t-b)/.6)); G.c.save(); G.c.translate(x,-60); G.c.scale(-1 if t<b else 1,1); G.put(wasp,0,0,.6,jewel=0,sting=1 if a<t<a+.5 else 0); G.c.restore()
    if t>cue('egg',d): ell(G.c,46,-90,15,20,f=(1,1,.9),lw=5)
    if a<t<a+.8: smack(G,t-a,-330,-220,'OW!',RED)
@sc(night,(1.3,1.55),(20,-20),0)
def w_on(G,t,d): web(G.c,440); G.put(spider,0,20+6*math.sin(t*5),.95,grubon=.6+.6*ss(t/d))
@sc(night,(1.4,1.9),(0,20),0)
def w_sig(G,t,d):
    a=cue('signal',d); web(G.c,440); G.put(spider,0,10,1.0,hyp=1 if t>a else 0,grubon=1.1,walk=0)
    if t>a: [(G.c.new_path(),G.c.arc(52,-110,40+((t-a)*220+k*90)%270,0,6.29),src(G.c,(.8,1,.3,max(0,.8-(((t-a)*220+k*90)%270)/300))),G.c.set_line_width(9),G.c.stroke()) for k in range(3)]
def w_new(G,t,d):
    G.place('night'+str(id(night)),night,0); a=cue('this',d); 
    if t<a: web(G.c,440*(1-.0*t),1-ss(t/a)*.95); G.put(spider,220*math.sin(t*3),120*math.cos(t*3),.6,hyp=1,grubon=1)
    else: web(G.c,460,ss((t-a)/.8),1); q=min(1,(t-a)/.8); G.put(spider,300*math.sin(q*6)*(1-q),-160*math.sin(q*9)*(1-q)+40,.6,hyp=1,grubon=1)
def w_hang(G,t,d):
    G.place('night'+str(id(night)),night,0); a=cue('perfect',d); web(G.c,460,1,1); G.cam(1.05)
    if t>a: k=back((t-a)/.4); c=G.c; c.save(); c.translate(0,0); c.rotate(.06*math.sin(t*2)); line(c,[(0,0),(0,110)],(1,1,1),6); c.scale(k,k); ell(c,0,220,64,120,f=lin(-60,0,60,0,h('ffe9a8'),h('e0a84a')),lw=8); [line(c,[(-46,150+q*34),(46,166+q*34)],(.6,.4,.1,.5),6) for q in range(5)]; c.restore(); G.pop('PERFECT',430,120,t-a,110,LIM)
    else: G.cross('FLIES',430,-160,t-cue('flies',d))
@sc(night,(1.2,1.6),(0,40),0)
def w_last(G,t,d): web(G.c,460,1,1); G.put(spider,-60,60,.85,hyp=1,grubon=1.35,walk=.3); G.put(grub,330,60,.7) if 0 else 0
def w_pass(G,t,d):
    G.place('dark2',lambda c:(src(c,h('10141f')),c.paint()),0); c=G.c; rrect(c,-560,-260,1120,480,26); fs(c,h('1f2a44'),12,YEL); txt(c,'SPIDER LOGIN',0,-180,76,(1,1,1)); rrect(c,-420,-90,840,120,16); fs(c,(1,1,1),7); n=int(cl(t/(d*.55))*10); txt(c,'*'*n,0,-14,120,OL); a=t-d*.6
    if a>0: G.pop('ACCESS GRANTED',0,120,a,100,LIM)
    G.put(grub,-690,150,.8)
# --- 4 worm
@sc(pond,(1.2,1.4),(-420,-60),0)
def c_no(G,t,d): G.put(cricket,-640,-150,.8,walk=0); G.pop('NOPE',-260,-300,t-cue('do not',d),110)
def c_in(G,t,d):
    G.paper(); b=cue('ten times',d); c=G.c; c.save(); c.scale(1.05,1.05); c.translate(-20,-40); cricket(c,t,wormy=1,walk=0); c.restore()
    if t>b: u=eo((t-b)/.8); P=[(-760+u*k*52,290+16*math.sin(k*.9+t*3)) for k in range(30)]; line(c,P,OL,24); line(c,P,h('ffe0b8'),14); G.pop('10x LONGER',430,-300,t-b,100,YEL)
def c_lift(G,t,d):
    G.burst('2ec4b6'); G.put(hairworm,-640,60,1.0); a=cue('lift',d); c=G.c; k=back((t-a+.2)/.3) if t>a-.2 else 0
    if k>0: c.save(); c.translate(500,0); c.scale(k,k); c.rotate(.05*math.sin(t*4)); rrect(c,-210,-120,420,240,14); fs(c,h('d8b27a'),9); txt(c,'POND',0,-30,120,OL); txt(c,'PLEASE',0,66,80,OL); c.restore()
@sc(pond,(1.0,1.12),(-40,10),0)
def c_jump(G,t,d):
    a=cue('jumps',d); e=(t-a)/.7
    if e<0: G.put(cricket,lerp(-1050,-640,ss(t/a)),-150,.8,hyp=1,walk=1.2)
    elif e<1: G.c.save(); G.c.translate(lerp(-640,180,e),-150-190*math.sin(math.pi*e)+250*e*e); G.c.rotate(-.6+1.6*e); G.put(cricket,0,0,.8,hyp=1,air=1); G.c.restore()
    else: splashy(G,180,110,t-a-.7); G.pop('SPLASH!',180,-160,t-a-.7,130,h('9fe8ff'))
def c_out(G,t,d):
    G.place('deepw',deepw,t*10); L=.1+.95*ss(t/(d*.95)); G.c.save(); G.c.translate(-560,40+10*math.sin(t*2)); G.put(cricket,0,0,.85,walk=.2); G.c.restore(); G.put(hairworm,-420,60,1.45,L=L); G.pop('10 MINUTES',330,-270,t-cue('ten',d),110,YEL)
def c_frog(G,t,d):
    G.place('pondB',pond,0); a=cue('eats',d); G.put(frog,330,-90,1.0,open_=1 if a-.3<t<a+.25 else 0); 
    if t<a: G.put(cricket,-240,130,.6,walk=0); 
    if a-.05<t<a+.25: line(G.c,[(330,-110),(-200,120)],h('ff7a8a'),34); 
    if t>a+.2: G.pop('GULP',330,-340,t-a-.2,120,YEL)
def c_esc(G,t,d):
    G.burst('2ec4b6'); a=.45; L=ss((t-a)/1.6); G.put(frog,-330,60,1.35,open_=min(1,L*4),sick=1); 
    if L>.02: G.put(hairworm,-330,20,1.3,L=L)
def c_28(G,t,d): G.paper(); G.count(-380,-60,28*ss(t/1.2),'MINUTES TO ESCAPE',t+.1,RED,'{:.0f}',300); G.put(frog,480,60,.95,open_=.5+.5*math.sin(t*6),sick=1); G.put(hairworm,480,40,.6,L=.55+.35*math.sin(t*6),face=1)
# --- 5 snail
@sc(forest,(1.1,1.3),(0,80))
def s_norm(G,t,d): line(G.c,[(-1100,300),(0,270),(1100,300)],h('3b2a1a'),90); leaf(G.c,-700,-200,.25,900,h('2f7a44'),8); G.put(snail,lerp(-120,40,t/d),140,.95)
@sc(leafy,(1.1,1.35),(80,40),0)
def s_poo(G,t,d):
    a=cue('mistake',d); G.put(snail,lerp(-260,-120,ss(t/1.2)),130,.95,sad=1 if t>a else 0); c=G.c; [ell(c,300+x,232+y,r_,r_*.7,f=q,lw=5) for x,y,r_,q in ((0,0,56,(1,1,1)),(24,-16,24,h('6a6f5a')),(-24,6,14,h('4a4f3a')))]; G.pop('BIRD POO',330,60,t-cue('poo',d),84); 
def s_grow(G,t,d):
    G.paper(); a=cue('moves',d); c=G.c; G.put(snail,-40,60,1.25,inf=ss((t-a)/1.1)); e=ss(t/a) if t<a else 1
    if t<a+.7: c.save(); c.translate(lerp(-120,220,ss((t-a+.3)/.9)),lerp(0,-40,ss((t-a+.3)/.9))); c.scale(.42*(1-ss((t-a-.2)/.5)),.42*(1-ss((t-a-.2)/.5))); fluke(c,t); c.restore()
def s_disco(G,t,d):
    G.place('dark3',lambda c:(src(c,h('1a0f33')),c.paint()),0); c=G.c; 
    for i in range(6): a=-1.57+(i-2.5)*.42+.25*math.sin(t*2+i); q=[(1,.3,.6),(.3,.9,1),(1,.9,.3),(.5,1,.4),(.8,.4,1),(1,.6,.3)][i]; c.save(); c.set_operator(C.OPERATOR_ADD); c.set_source(rad(0,-480,1200,q+(.5,),q+(0.,))); poly(c,[(0,-480),(math.cos(a+3.14-.09)*1300,-480-math.sin(a+3.14-.09)*-1300*-1),(math.cos(a+3.14+.09)*1300,-480-math.sin(a+3.14+.09)*-1300*-1)]); c.fill(); c.restore()
    ell(c,0,-440,86,f=rad(-24,-466,120,(1,1,1),h('9aa3c8'),h('3b4270')),lw=8); [line(c,[(-80,-440+k*24),(80,-440+k*24)],OL,3) for k in (-2,-1,0,1,2)]; c.rectangle(-1000,320,2000,300); fs(c,h('3a1f6a'),8); [ (c.rectangle(-960+k*160,330,150,60),src(c,(1,.4,.8,.5) if (k+int(t*4))%2 else (.3,.8,1,.5)),c.fill()) for k in range(12)]
    G.put(snail,20*math.sin(t*9),165-abs(20*math.sin(t*9)),1.05,inf=1); G.pop('JUICY',-560,-120,t-cue('juicy',d),100,LIM)
@sc(leafy,(1.0,1.2),(40,20),14)
def s_open(G,t,d): G.put(snail,lerp(-420,60,ss(t/d)),150,.9,inf=1); 
@sc(leafy,(1.15,1.3),(100,-20),0)
def s_bird(G,t,d): c=G.c; G.put(snail,-160,170,.8,inf=1); y=lerp(-800,-40,eo((t-.2)/.7)); c.save(); c.translate(560,y); c.scale(-1,1); G.put(bird,0,0,.95,open_=.6+.4*math.sin(t*10)); c.restore(); G.pop('LUNCH',430,-310,t-cue('lunch',d),110,YEL)
@sc(leafy,(1.05,1.2),(60,0),0)
def s_rip(G,t,d):
    a=cue('rips',d); b=cue('poo',d); c=G.c; G.put(snail,-220,170,.85,inf=1,lost=1 if t>a else 0,sad=1); c.save(); c.translate(lerp(300,520,ss((t-a)/.4)),-30); c.scale(-1,1); G.put(bird,0,0,1.0,peck=.8*(1-abs(ss((t-a+.25)/.5)*2-1)),mouthful=1 if a<t<b-1.2 else 0); c.restore()
    if t>a: G.pop('YOINK',40,-300,t-a if t<b else 0,120,YEL)
    if t>b: e=t-b; ell(c,640,min(330,170+900*e*e),24,18,f=(1,1,1),lw=5); G.pop('REPEAT',-300,-310,e,120,LIM)
@sc(leafy,(1.2,1.4),(60,40),0)
def s_surv(G,t,d): a=cue('grows',d); G.put(snail,0,120,1.05,inf=1,lost=1 if t<a else 0,sad=1); G.pop('OH NO',-430,-240,t-a,120,RED)
# --- 6 caterpillar
@sc(branch,(1.05,1.2),(0,40),0)
def b_inj(G,t,d):
    a=cue('eggs',d); G.put(cater,-60,120,.95,walk=.3); c=G.c; y=lerp(-500,-90,eo(t/.6)); c.save(); c.translate(200,y+10*math.sin(t*20)); c.scale(1,1); c.rotate(-.5); G.put(wasp,0,0,.6,jewel=0,sting=1); c.restore(); G.count(-480,-200,80*ss((t-.5)/1.2),'EGGS',t-.4,YEL,'{:.0f}',170,light=True)
@sc(branch,(1.05,1.15),(0,40),0)
def b_eat(G,t,d): c=G.c; k=1-.75*ss(t/d); leaf(c,330,60,-.2,460*max(.25,k),h('4fa04a'),8); G.put(cater,lerp(-160,0,ss(t/d)),110,.9,fat=1+.35*ss(t/d),walk=.8); G.pop('EATING FOR 81',-300,-270,t-cue('eighty-one',d),110,YEL)
@sc(branch,(1.2,1.35),(0,60),0)
def b_out(G,t,d):
    a=cue('out',d); G.shake(t-a,14); G.put(cater,-60,120,.95,fat=1.25-.25*ss((t-a)/1),walk=0,holes=1 if t>a else 0,hyp=1 if t>a else 0); r=random.Random(2)
    for i in range(16): u=ss((t-a-i*.05)/.9); (G.put(grub,-330+i*32+r.uniform(-60,60)*u,90-math.sin(math.pi*min(1,u))*230+130*u,.42*min(1,u*3)) if u>0 else 0)
@sc(branch,(1.25,1.6),(120,20),0)
def b_alive(G,t,d): G.put(cater,-60,120,.95,walk=0,holes=1,hyp=1); G.pop('STILL ALIVE',-200,-170,t-cue('alive',d),110,LIM)
@sc(branch,(1.0,1.1),(0,40),0)
def b_guard(G,t,d): c=G.c; G.put(cocoons,300,150,.95); G.put(cater,-220,120,.85,walk=0,holes=1,hyp=1,rear=ss((t-1)/.6),swing=.25*math.sin(t*2)); c.save(); c.translate(-520,-190); rrect(c,-210,-62,420,124,16); fs(c,h('1f2a44'),8); txt(c,'SECURITY',0,0,84,YEL); c.restore()
@sc(branch,(1.05,1.15),(40,30),0)
def b_bang(G,t,d):
    a=cue('headbangs',d); e=t-a; c=G.c; G.shake(e,24); G.put(cocoons,-100,170,.8); sw=1.25*(1-abs(cl(e/.3)*2-1)) if 0<e<.3 else (-.3 if e<0 else .1*math.sin(t*8)); G.put(cater,-330,120,.9,walk=0,holes=1,hyp=1,rear=1,swing=sw)
    if e<.12: x,y,q=lerp(1000,215,ss(t/a)),88,0
    else: x,y,q=215+1500*(e-.12),88-900*(e-.12)+900*(e-.12)**2,9*(e-.12)
    c.save(); c.translate(x,y); c.rotate(q); c.scale(-1 if e<.12 else 1,1); G.put(bug,0,0,.75); c.restore()
    if e>.1: smack(G,e-.1,300,-190,'BONK!')
def b_half(G,t,d):
    G.paper(); a=cue('half',d)
    for k,(x,n,lab_t) in enumerate(((-440,10,'NO BODYGUARD'),(440,5,'WITH BODYGUARD'))):
        rrect(G.c,x-330,-330,660,560,20); fs(G.c,(1,1,1,.8),7)
        for i in range(12): c=G.c; c.save(); c.translate(x-225+(i%6)*90,-190+(i//6)*190); dead=i<n-(2 if k==0 else 1) and t>.5+i*.05; ell(c,0,0,32,62,f=h('cfc8bc') if dead else h('fff2c8'),lw=6); (line(c,[(-30,-40),(30,40)],RED,11,False),line(c,[(30,-40),(-30,40)],RED,11,False)) if dead else 0; c.restore()
        G.pop(lab_t,x,170,t-.2,70,YEL if k else (1,1,1))
    G.pop('HALF THE DEATHS',0,-410,t-a,90,LIM)
@sc(branch,(1.0,1.1),(0,20),0)
def b_moth(G,t,d):
    a=cue('dies',d); b=cue('moth',d); G.put(cater,-200,120+0*t,.85,walk=0,holes=1,hyp=0 if t>a else 1); [G.put(wasp,lerp(-100+i*120,900,ss((t-i*.12)/1.6)),lerp(60,-480,ss((t-i*.12)/1.6)),.22,jewel=0) for i in range(6)]
    if t>b-.3: c=G.c; c.save(); c.translate(260,-150); ell(c,0,0,230,160,f=(1,1,1,.92),lw=8); [ell(c,-160-k*50,120+k*46,26-k*8,f=(1,1,1,.92),lw=6) for k in range(2)]; f=.8+.25*math.sin(t*8); [(ell(c,s*66*f,-20,62*f,50,f=h('c9b48a'),lw=6),ell(c,s*50*f,40,40*f,34,f=h('a58f62'),lw=6)) for s in (-1,1)]; ell(c,0,6,15,56,f=h('5a4630'),lw=6); c.restore()
# --- 7 cicada
def k_day(G,t,d):
    a=cue('Today',d); 
    if t<a: G.place('soil',soil,0); G.put(cicada,-40,60,1.0,fly=0); G.count(0,-330,17*ss(t/(a*.8)),'YEARS UNDERGROUND',t,YEL,'{:.0f}',150,light=True)
    else: G.place('sky',sky,40*(t-a)); G.put(cicada,lerp(-600,60,eo((t-a)/1.2)),lerp(300,-40,eo((t-a)/1.2)),1.05); G.pop('BIG DAY!',420,-300,t-a-.3,110,YEL)
def k_off(G,t,d):
    a=cue('fallen',d); G.place('sky',sky,t*40); G.cam(1.15); G.put(cicada,40,-20+10*math.sin(t*5),1.05,gone=1 if t>a else 0)
    if t>a: c=G.c; e=t-a; c.save(); c.translate(-160-60*e,20+700*e*e); c.rotate(-3*e); path(c,[(60,-44),(-60,-40),(-150,0),(-70,42),(60,50)]); fs(c,h('343844'),7); [line(c,[(30-k*46,-38+k*5),(24-k*46,40-k*7)],h('ff9a3c'),6) for k in range(3)]; c.restore(); G.pop('PLOP',-430,-230,e,120,RED)
def k_plug(G,t,d): G.place('sky',sky,t*20); c=G.c; c.scale(2.0+.2*t/d,2.0+.2*t/d); c.translate(110,10); G.put(cicada,0,0,1,gone=1,fly=.15); G.c.identity_matrix(); G.c.translate(W/2,H/2); G.pop('FUNGUS',-480,-300,t-cue('fungus',d),120,LIM)
def k_girl(G,t,d):
    G.place('sky',sky,t*50); G.put(cicada,-260,40+16*math.sin(t*6),.9,gone=1,hyp=1); c=G.c; c.save(); c.translate(lerp(470,560,t/d),-60+12*math.sin(t*5)); G.put(cicada,0,0,.75); c.restore(); a=cue('girlfriend',d)
    for i in range(4): u=((t*.7+i/4)%1); c.save(); c.translate(-60+i*30,-60-240*u); c.scale(.8,.8); path(c,[(0,34),(-36,-4),(-20,-30),(0,-12),(20,-30),(36,-4)]); fs(c,(1,.3,.5,1-u),4); c.restore()
    G.pop('HI LADIES',-360,-290,t-a,100,PNK)
def k_drug(G,t,d):
    G.burst('5b8def'); G.c.translate(random.Random(int(t*30)).uniform(-7,7),0); G.put(cicada,20,20,1.25,gone=1,hyp=1,fly=1); G.c.identity_matrix(); G.c.translate(W/2,H/2)
    for w,s,x,y in (("stop",'NO STOPPING',-520,-330),("rest",'NO REST',500,-330),("eat",'NO FOOD',0,330)): G.pop(s,x,y,t-cue(w,d),86,YEL)
def k_salt(G,t,d):
    G.place('sky',sky,t*70); G.put(cicada,-40,-170+12*math.sin(t*6),.95,gone=1,hyp=1); spores(G.c,t,-150,-130,80,420,3,(1,1,.9)); [G.put(cicada,-560+i*420,330,.4,fly=0) for i in range(4)]; G.pop('FLYING SALT SHAKERS',0,60,t-cue('flying salt',d),110,YEL); G.pop('OF DEATH',0,180,t-cue('death',d),110,RED)
# --- 8 roach
def j_meet(G,t,d):
    G.burst('3fd08a'); G.put(wasp,20,30,1.5); 
    for w,s,x,y in (('tiny','TINY',-620,-280),('gorgeous','GORGEOUS',0,-390),('brain','BRAIN SURGEON',430,310)): G.pop(s,x,y,t-cue(w,d),100,YEL if w!='brain' else RED)
@sc(floor_,(1.1,1.3),(60,40),0)
def j_one(G,t,d):
    a=cue('body',d); G.put(roach,-60,120,1.0,front=0 if t>a else 1,walk=0 if t>a else 1); e=ss((t-a+.4)/.4); c=G.c; c.save(); c.translate(lerp(500,190,e),lerp(-400,-90,e)); c.scale(1,1); c.rotate(-.75); G.put(wasp,0,0,.55,sting=1 if abs(t-a)<.4 else 0); c.restore(); G.pop('STING ONE',-430,-270,t-a,110,YEL)
def j_two(G,t,d):
    a=cue('exactly',d); G.place('inside',inside,0); c=G.c; G.put(brain,60,40,1.7); u=ss(t/a); x=lerp(-60,150,u)+70*math.sin(t*4)*(1-u); y=-10+60*math.cos(t*3)*(1-u); line(c,[(x-90,-620),(x-30,-300),(x,y)],OL,34); line(c,[(x-90,-620),(x-30,-300),(x,y)],h('2fd09a'),20)
    if t>a: [glow(c,x,y,240+40*math.sin(t*9),(.4,1,.5),.8)]; G.pop('THERE.',430,-300,t-a,120,LIM)
def j_want(G,t,d):
    G.place('floor',floor_,0); G.cam(1.15,0,40); a=cue("doesn't",d); G.put(roach,0,110,1.05,hyp=1,walk=0); 
    for w,s,x in (('walk','CAN WALK',-520),('run','CAN RUN',0)): G.pop(s,x,-260,t-cue(w,d),84,LIM)
    G.pop("WON'T",480,-260,t-a,110,RED)
def j_walk(G,t,d):
    a=cue('walks',d); G.place('floor',floor_,t*60); G.cam(1.02,40,30); x=0 if t<a else 60*(t-a); G.put(wasp,x+330,-20,.66,wings=1); line(G.c,[(x+20,56),(x+180,70),(x+262,24)],OL,9); G.put(roach,x-230,120,.95,hyp=1,cut=1 if t>cue('bites',d) else 0,walk=1 if t>a else 0); G.pop('GOOD BOY',-420,-270,t-cue('dog',d),100,YEL)
@sc(soil,(1.0,1.15),(0,40),0)
def j_hole(G,t,d):
    a=cue('egg',d); b=cue('seals',d); G.put(roach,-90,150,.95,hyp=1,cut=1,walk=0); c=G.c
    if t>a: ell(c,20,196,16,26,f=(1,1,.92),lw=6,rot=.5); G.arrow(-300,-200,0,0,t-a,'EGG',world=(20,190)) if t<b else 0
    if t>b: r=random.Random(3); [ell(c,700+r.uniform(-60,60),-160+i*46,56,40,f=h('8a6a52'),lw=7) for i in range(9) if t>b+i*.06]
@sc(soil,(1.15,1.4),(-40,60),0)
def j_sit(G,t,d): G.put(roach,-90,150,.95,hyp=1,cut=1,walk=0); ell(G.c,20,196,16,26,f=(1,1,.92),lw=6,rot=.5); G.pop('. . .',0,-150,t-.6,150)
# --- 9 crab
def r_boat(G,t,d): G.surface(t); G.put(__import__('sea').boat,-60,-110,1.5); c=G.c; [(poly(c,[(-230+i*56,-8+(i%2)*26),(-206+i*56,-52+(i%2)*26),(-186+i*56,-52+(i%2)*26),(-162+i*56,-8+(i%2)*26)]),fs(c,h('e8e4d8'),6),line(c,[(-202+i*56,-48+(i%2)*26),(-190+i*56,-48+(i%2)*26)],OL,7)) for i in range(7)]; G.pop('BORING',430,-280,t-cue('Boring',d),110)
def seab(G,t,f=1,p=10): G.bg(120,f,t*p)
def r_inj(G,t,d):
    a=cue('injects',d); seab(G,t); G.cam(1.15); G.put(crab,0,90,1.0); u=ss(t/a); c=G.c; x,y=lerp(-700,-100,u),lerp(-420,40,u)+20*math.sin(t*5)
    if t<a+.2: c.save(); c.translate(x,y); path(c,[(-54,-20),(20,-40),(60,0),(20,36),(-54,22)]); fs(c,h('ffd98a'),7); eye(c,24,-6,14,lw=4); [line(c,[(-20+k*16,24),(-26+k*16+8*math.sin(t*12+k),58)],OL,6) for k in range(4)]; c.restore()
    else: G.pop("SHE'S IN",430,-260,t-a-.2,120,YEL); glow(c,-60,60,160,(1,.8,.2),.6)
def r_root(G,t,d): G.paper(); G.put(crab,0,60,1.35,roots=ss(t/(d*.8))); G.pop('LIKE ROOTS',-560,-320,t-cue('roots',d),90,YEL)
def r_sac(G,t,d): a=cue('out',d); seab(G,t); G.cam(1.3+.2*t/d,0,90); G.put(crab,0,50,1.0,sac=back((t-a)/.5) if t>a else 0,roots=0); G.pop('EGGS GO HERE',-430,-160,t-cue('Exactly',d),84,YEL)
def r_care(G,t,d): seab(G,t); G.cam(1.2,0,60); G.put(crab,0,50+8*math.sin(t*4),1.0,sac=1+.05*math.sin(t*6),hyp=0,wave=.4); c=G.c; [(c.save(),c.translate(-300+i*200,-190-90*((t*.6+i*.3)%1)),c.scale(.9,.9),path(c,[(0,34),(-36,-4),(-20,-30),(0,-12),(20,-30),(36,-4)]),fs(c,(1,.3,.5,1-((t*.6+i*.3)%1)),4),c.restore()) for i in range(4)]
def r_boy(G,t,d):
    a=cue('changes',d); G.burst('ff5d5d'); w=1+.18*ss((t-a)/1.2); c=G.c; c.save(); c.scale(w,1); G.put(crab,0,70,1.25,sac=1,hyp=1 if t>a else 0); c.restore(); G.pop('DAD',-600,-300,t-cue('boy',d) if t<a else 0,140,h('7fd8ff')); G.pop('MUM',-600,-300,t-cue('mum',d),150,PNK)
def r_wave(G,t,d):
    seab(G,t); a=cue('waves',d); G.put(crab,-120,130,.9,sac=1,wave=1 if t>a-.3 else 0,hyp=1); r=random.Random(5); c=G.c
    if t>a: [ (ell(c,-120+(r.uniform(-900,1000))*ss((t-a)/2.2),220-r.uniform(100,700)*ss((t-a)/2.0)+14*math.sin(t*5+i),11,8,f=h('ffd98a'),lw=4)) for i in range(60)]; G.pop('BYE BABIES!',330,-330,t-a-.3,100,YEL)
def r_sad(G,t,d): seab(G,t,1,0); G.cam(1.3+.25*ss(t/d),0,-30); G.put(crab,0,110,.95,sac=1,mood='sad',hyp=1)
# --- 10 toxo
def t_meet(G,t,d): G.place('inside',inside,t*14); G.cam(1.1+.15*t/d); G.put(toxo,0,0,1.7); G.put(cat,640,250,.42,mood='smug') if t>cue('cat',d) else 0; G.pop('ONE CELL',-540,-320,t-cue('single',d),96,LIM)
def RM(G,p=0): G.place('room',room,p)
def t_cat(G,t,d): RM(G); G.cam(1.2,0,60); G.put(cat,0,90,1.15,mood='smug'); G.put(toxo,-20,190,.3); G.pop('PARTY VENUE',-480,-270,t-cue('only',d),90,LIM)
def t_run(G,t,d):
    RM(G); a=cue('smell',d); G.put(cat,560,60,.95,mood='smug'); x=-140 if t<a else lerp(-140,-1500,ss((t-a)/.8)); c=G.c; c.save(); c.translate(x,200); c.scale(1 if t<a else -1,1); G.put(rat,0,0,.75,mood='scared',walk=0 if t<a else 3); c.restore(); [line(c,[(330-k*90,60+20*math.sin(t*3+k)),(270-k*90,40-20*math.sin(t*3+k)),(210-k*90,60)],(.6,1,.4,.6),12) for k in range(3)]; G.pop('NOPE!',-420,-150,t-a,120,RED)
def t_fade(G,t,d):
    RM(G); G.cam(1.25,-120,90); a=cue('fear',d); G.put(rat,-120,170,1.0,hyp=1 if t>a else 0,walk=.3,mood='love' if t>a+.4 else 'scared'); c=G.c; ell(c,-20,40,60,44,f=(1,.9,.95,.8),lw=5); c.save(); c.translate(-20,40); c.scale(.22,.22); toxo(c,t); c.restore()
def t_eat(G,t,d):
    RM(G); a=cue('nice',d); u=ss(t/a); G.put(cat,430,50,1.05,mood='wow' if t<a else 'happy'); 
    if t<a+.05: G.put(rat,lerp(-900,60,u),210,.75,hyp=1,mood='love')
    else: G.pop('GULP',60,-200,t-a,130,YEL) if t<a+1.6 else G.pop('HOME SWEET HOME',-260,-230,t-a-1.6,96,LIM)
def t_us(G,t,d): G.place('dark',dark,0); a=cue('Rats',d); G.cam(lerp(1,1.2,ss(t/d)),0,-20); G.put(human,0,100,1.1,shadow=1 if t<a+1.0 else 0); G.flash=max(0,1-(t-a-1.0)/.3) if t>a+1.0 else 0
def t_bill(G,t,d):
    G.paper(); a=cue('billions',d); 
    for i in range(27): x=-800+(i%9)*200; y=-250+(i//9)*210; c=G.c; c.save(); c.translate(x,y); c.scale(.34,.34); k=i%3==1; path(c,[(-190,190),(-150,70),(-50,30),(50,30),(150,70),(190,190)]); fs(c,h('7fd84a') if k and t>a else h('3e6fd8'),12); ell(c,0,-70,110,120,f=h('f1c39b') if not(k and t>a) else h('c8f07a'),lw=12); [ell(c,s*40,-76,15,f=OL,lw=0) for s in (-1,1)]; line(c,[(-30,-20),(0,-10),(30,-20)],OL,10); c.restore()
    G.pop('MAYBE 1 IN 3',0,-420,t-a,100,LIM)
def t_how(G,t,d):
    G.paper(); c=G.c
    for w,s,x in (('undercooked','RAW MEAT',-560),('soil','SOIL',0),('litter','CAT LITTER',560)):
        e=t-cue(w,d)
        if e<=0: continue
        k=back(e/.35); c.save(); c.translate(x,-60); c.scale(k,k); rrect(c,-230,-230,460,460,34); fs(c,h({'RAW MEAT':'ff8a8a','SOIL':'c99a6a','CAT LITTER':'b9a0ff'}[s]),9)
        if s=='RAW MEAT': path(c,[(-140,-60),(0,-120),(140,-50),(130,70),(0,120),(-140,60)]); fs(c,h('d0404a'),9); path(c,[(-100,-40),(0,-84),(100,-34),(90,44),(0,80),(-100,40)]); fs(c,h('f07a80'),0); ell(c,30,0,34,26,f=(1,1,1),lw=7)
        elif s=='SOIL': path(c,[(-160,110),(-90,0),(0,-50),(90,0),(160,110)]); fs(c,h('5a3a22'),9); tent(c,0,-40,-1.57,110,16,8,t,0,0,.2,h('5fae4a'),6); leaf(c,0,-110,-.6,90,h('5fae4a'),6); leaf(c,0,-110,-2.5,90,h('5fae4a'),6)
        else: rrect(c,-160,20,320,110,16); fs(c,h('5b8def'),9); ell(c,0,20,150,36,f=h('e8dcc0'),lw=8); c.save(); c.translate(0,-50); c.scale(.42,.42); cat(c,t); c.restore()
        c.restore(); G.pop(s,x,250,e-.15,80,YEL)
def t_safe(G,t,d):
    G.paper(); b=cue('serious',d); G.put(human,-430,20,.78); G.pop('USUALLY FINE',-430,-300,t-cue('never',d),90,LIM); c=G.c
    if t>b: k=back((t-b)/.3); c.save(); c.translate(430,-10); c.scale(k,k); poly(c,[(0,-230),(250,190),(-250,190)]); fs(c,YEL,16); txt(c,'!',0,60,260,OL); c.restore(); G.pop('ASK A DOCTOR',430,265,t-b-.4,84,(1,1,1))
def t_proof(G,t,d):
    G.place('lab',lab_,0); c=G.c; a=cue('Some',d); b=cue('Others',d); e=cue('proved',d); G.put(mo,0,170,1.05,mood='smug' if t<e else 'happy',look=(-.7 if a<t<b else .7,0)); 
    for x,s,q,w in ((-560,'SMALL LINKS',YEL,a),(560,'NOTHING',(1,1,1),b)):
        if t>w: rrect(c,x-250,-190,500,300,18); fs(c,(1,1,1),9); [line(c,[(x-200,-130+k*50),(x+200-(k%2)*70,-130+k*50)],(.6,.65,.75),12,False) for k in range(4)]; G.pop(s,x,30,t-w,84,q)
    G.pop('NOT PROVEN',0,-360,t-e,130,RED)
def o_march(G,t,d):
    HOTB(G,t*20); 
    for i,(f,k,s) in enumerate(((ant,dict(hyp=1,stalk=1),.42),(cricket,dict(hyp=1),.5),(snail,dict(inf=1),.5),(roach,dict(hyp=1,cut=1),.5),(rat,dict(hyp=1),.55))): G.put(f,-1050+i*400+t*70,220-(20 if f is rat else 0),s,**k)
@sc(pond,(1.0,1.1),(0,0),0)
def o_pond(G,t,d): a=cue('maybe',d); G.put(mo,-640,-170,.62,mood='smug' if t<a else 'scared',look=(.8,.6)); G.pop("DON'T",240,-190,t-a,160,RED)
def o_board(G,t,d): G.board(STOPS,t,False)
def o_end(G,t,d):
    G.burst('6a3fd0'); G.put(mo,-560,90,1.5,mood='happy',talk=.6*abs(math.sin(t*9))*(t<d-6),point=(1,-.25+.1*math.sin(t*4))); c=G.c; rrect(c,-150,-270,900,506,24); fs(c,(.09,.07,.16,.92),12,YEL); G.pop('WATCH NEXT',300,-345,t-.2,74,YEL); G.pop('DEEP SEA MONSTERS',300,-20,t-.4,96)
D='dive'
SCRIPT=[
("This ant isn't driving its own body any more.",h_ant,'chaos',{'sfx':[(None,.1,'riser',.6)]}),
("This worm sends a cricket jumping into a pond, so it can climb out of him.",h_cri,'chaos',{'sfx':[('jumping',.75,'splash',1)]}),
("And this wasp takes a cockroach for a walk. On a lead. Straight to its own grave.",h_roa,'chaos',{'sfx':[('grave',0,'boom',.8)]}),
("These are all real parasites. And every one of them has worked out how to hijack its victim.",h_real,'tense',{}),
("There are ten on this list. And the victims, keep getting bigger.",h_board,'tense',{}),
("As for the last one? That victim might be a lot closer than you'd like.",h_last,'ominous',{'sfx':[('last',0,'boom',.8)]}),
("So check behind you. And let's go.",h_go,'fight',{'gap':.3}),
("Number one. The zombie ant fungus.",D,'ominous',{'n':0}),
("A tiny spore lands on an ant, and starts to grow through its body, like roots.",f_spore,'ominous',{}),
("For a while, the ant acts normal. Then one day it wanders away from home, and starts to stagger.",f_stag,'tense',{}),
("It climbs to about twenty-five centimetres off the ground. Which is the perfect height. For a fungus.",f_25,'tense',{'sfx':[('twenty-five',0,'pop',.9)]}),
("Then, around midday, it bites down on the bottom of a leaf. And its jaw locks. For good.",f_bite,'chaos',{'sfx':[('bites',0,'crack',1),('locks',0,'boom',.7)]}),
("A few days later, something comes out of its head.",f_stalk,'ominous',{'gap':1.6,'sfx':[('something',0,'riser',.9)]}),
("That stalk rains spores down on all the other ants below. And it starts again.",f_rain,'ominous',{}),
("But here's the really creepy bit. When scientists looked inside, the fungus was all over the muscles. But it wasn't in the brain.",f_scan,'tense',{'sfx':[('muscles',0,'pop',.9),('brain',0,'pop',.9)]}),
("So the ant might still be in there. It's just not the one driving.",f_drive,'ominous',{'gap':.45,'sfx':[(None,.4,'heart',.9)]}),
("Number two. The lancet liver fluke.",D,'tense',{'n':1}),
("This little worm has a problem. It lives in an ant. But it needs to be in a cow.",l_prob,'warm',{'sfx':[(' cow',0,'pop',.9)]}),
("And cows, don't eat ants.",l_no,'calm',{'gap':.4,'sfx':[("don't",0,'womp',.7)]}),
("So one worm crawls up to the ant's brain, and takes the wheel. While hundreds of others wait in its belly.",l_brain,'tense',{'sfx':[('hundreds',0,'pop',.8)]}),
("When the evening cools down, the ant climbs a blade of grass, clamps on, and waits. To be eaten, by accident.",l_climb,'ominous',{'sfx':[('clamps',0,'crack',.6)]}),
("And if no cow turns up, and it gets too hot? The worm lets go. The ant climbs down, and gets on with its day.",l_hot,'warm',{}),
("Then it does it again. And again.",l_again,'calm',{}),
("And the worm at the wheel? When the cow finally comes, it dies, so the others can make it.",l_sac,'calm',{'gap':.35,'sfx':[('dies',0,'shimmer',.8)]}),
("Number three. The web hijacker.",D,'ominous',{'n':2}),
("In Costa Rica, a wasp stings a spider, sticks an egg to it, and leaves.",w_sting,'chaos',{'sfx':[('stings',0,'crack',.8)]}),
("The spider wakes up, and carries on as normal. With a baby wasp on its back, drinking from it.",w_on,'ominous',{}),
("Then one night, the baby sends a signal.",w_sig,'ominous',{'gap':.5,'sfx':[('signal',0,'shimmer',.9)]}),
("The spider stops making its normal web. And builds this, instead.",w_new,'tense',{'gap':.5,'sfx':[('this',0,'boom',.6)]}),
("It's useless for catching flies. But it's perfect, for hanging up a wasp cocoon.",w_hang,'tense',{'sfx':[('perfect',0,'bell',.8)]}),
("So the spider spends its last night building a nursery. For the thing that's about to eat it.",w_last,'ominous',{}),
("Scientists think the wasp copies one of the spider's own hormones. It basically guessed the password.",w_pass,'warm',{'gap':.35,'sfx':[('password',0,'bell',.9)]}),
("Number four. The horsehair worm.",D,'tense',{'n':3}),
("Crickets do not like swimming.",c_no,'calm',{}),
("But some crickets have a passenger. A worm, about ten times longer than they are, all coiled up inside.",c_in,'ominous',{'sfx':[('ten times',0,'boom',.6)]}),
("It grew up in there. But it can only breed in water. So, it needs a lift.",c_lift,'warm',{'sfx':[('lift',-.1,'pop',.9)]}),
("The cricket starts wandering. It finds a pond. And it jumps.",c_jump,'tense',{'gap':1.1,'sfx':[('jumps',0,'whoosh2',.7),('jumps',.7,'splash',1)]}),
("And out comes the worm. And out. And out. It can take ten minutes.",c_out,'ominous',{}),
("But what if a frog eats the cricket first?",c_frog,'tense',{'gap':.35,'sfx':[('eats',0,'womp',.8)]}),
("Then the worm just climbs out of the frog.",c_esc,'chaos',{'gap':.8,'sfx':[(None,.45,'splash',.7)]}),
("One worm took twenty-eight minutes to escape. Because its attacker kept trying to swallow it again.",c_28,'warm',{'gap':.3}),
("Number five. The disco snail worm.",D,'fight',{'n':4}),
("Snails like it dark, damp, and private.",s_norm,'calm',{}),
("But this snail ate some bird poo. Which was a mistake.",s_poo,'warm',{'sfx':[('mistake',0,'womp',.8)]}),
("Because now there's a flatworm growing inside it. And it moves, into the eyes.",s_grow,'ominous',{'gap':.6,'sfx':[('moves',0,'riser',.7)]}),
("They swell up, turn stripy, and start to throb. Like two juicy caterpillars, at a disco.",s_disco,'fight',{'gap':.5}),
("Then the snail does the worst thing it could do. It climbs up high, and sits in the light.",s_open,'tense',{}),
("And a hungry bird sees lunch.",s_bird,'tense',{'sfx':[('lunch',0,'bell',.7)]}),
("The bird rips off an eyestalk. The worms move into the bird. And its poo starts the whole thing again.",s_rip,'chaos',{'gap':.4,'sfx':[('rips',0,'crack',.9),('poo',.35,'splash',.4)]}),
("The snail usually survives. And then, the worm grows another one.",s_surv,'ominous',{'gap':.6,'sfx':[('grows',0,'womp',.8)]}),
("Number six. The bodyguard maker.",D,'ominous',{'n':5}),
("A wasp injects about eighty eggs into this caterpillar. He doesn't really notice.",b_inj,'tense',{}),
("He keeps eating. He gets bigger. He's eating for eighty-one.",b_eat,'warm',{'sfx':[('eighty-one',0,'pop',.9)]}),
("Then they all come out. At the same time. Through his skin.",b_out,'chaos',{'gap':.5,'sfx':[('out',0,'crack',.8),('out',.05,'boom',.6)]}),
("And somehow, he's still alive.",b_alive,'ominous',{}),
("But he stops eating. He stops walking. And he stands guard, over the things that just ate him.",b_guard,'ominous',{}),
("If a bug gets too close? He headbangs it, right off the branch.",b_bang,'fight',{'gap':.7,'sfx':[('headbangs',.1,'boom',1.1)]}),
("And it works. With a bodyguard, about half as many of the baby wasps get killed.",b_half,'tense',{'sfx':[('half',0,'bell',.7)]}),
("Then they fly away. And he dies. He never even got to be a moth.",b_moth,'calm',{'gap':.6}),
("Number seven. The flying salt shaker.",D,'fight',{'n':6}),
("Some cicadas spend seventeen years underground. Today, is finally his big day out.",k_day,'warm',{'sfx':[('Today',0,'shimmer',.8)]}),
("There's just one small problem. The back end of his body has fallen off.",k_off,'chaos',{'gap':.6,'sfx':[('fallen',0,'womp',.9)]}),
("It's been replaced, by a big plug of fungus.",k_plug,'ominous',{'sfx':[('fungus',0,'pop',.9)]}),
("And he hasn't noticed. He's still flying around, looking for a girlfriend.",k_girl,'warm',{'gap':.4}),
("That's because the fungus is drugging him. So he doesn't stop, he doesn't rest, and he may not even eat.",k_drug,'chaos',{}),
("He just keeps flying, sprinkling spores on everyone below. Scientists actually call them, flying salt shakers of death.",k_salt,'fight',{'gap':.35,'sfx':[('death',0,'boom',.9)]}),
("Number eight. The jewel wasp.",D,'ominous',{'n':7}),
("She's tiny. She's gorgeous. And she's a brain surgeon.",j_meet,'tense',{'sfx':[('brain',0,'boom',.8)]}),
("Sting one goes in the body. The cockroach's front legs stop working.",j_one,'chaos',{'sfx':[('body',0,'crack',.8)]}),
("Sting two goes in the brain. She feels around in there, until she finds exactly the right spot.",j_two,'ominous',{'gap':.45,'sfx':[('exactly',0,'bell',.8)]}),
("Now the cockroach can still walk. It can still run. It just, doesn't want to.",j_want,'ominous',{'sfx':[("doesn't",0,'womp',.7)]}),
("So she bites off the ends of its antennae, grabs what's left, and walks it home. Like a dog.",j_walk,'warm',{'sfx':[('bites',0,'crack',.7)]}),
("She puts it in a hole, sticks an egg on it, and seals the door.",j_hole,'ominous',{'sfx':[('seals',0,'rumble',.9)]}),
("And the cockroach just sits there. It could dig its way out. It never tries.",j_sit,'ominous',{'gap':.5}),
("Then the egg hatches. And I'm going to stop there, because some of you are eating.",react('yuck','NOPE','3f8f5a'),'warm',{'gap':.4,'sfx':[('stop',0,'womp',.8)]}),
("Number nine. The crab hacker.",D,'tense',{'n':8}),
("You've seen barnacles. Boring little things, stuck on a boat.",r_boat,'calm',{}),
("This one's not boring. She finds a crab, and injects herself into it, as a tiny blob.",r_inj,'chaos',{'sfx':[('injects',.2,'crack',.8)]}),
("Then she grows through its whole body, like the roots of a tree.",r_root,'ominous',{}),
("And she pops out underneath, as a squishy yellow sac. Exactly where a crab keeps her eggs.",r_sac,'chaos',{'sfx':[('out',0,'pop',1)]}),
("So the crab cleans it, and protects it, as if it was full of its own babies.",r_care,'warm',{}),
("And if the crab's a boy? Not a problem. She changes his body, until he acts like a mum.",r_boy,'tense',{'sfx':[('changes',0,'riser',.6),('mum',0,'pop',1)]}),
("When her eggs are ready, he even waves them off into the sea. Thousands of new parasites, looking for new crabs.".replace('Thousands','A whole cloud'),r_wave,'ominous',{}),
("He'll never have any babies of his own. But he looks after hers.",r_sad,'calm',{'gap':.6}),
("And now, the last victim. This is the one you might already have.",D,'ominous',{'n':9,'mystery':1}),
("It's called Toxoplasma. It's a single cell, far too small to see. And it really, really wants to be inside a cat.",t_meet,'ominous',{'sfx':[('cat',0,'pop',.9)]}),
("A cat's gut is the only place where it can breed properly.",t_cat,'calm',{}),
("The trouble is, it often ends up in a rat. And rats are terrified of cats. Even the smell makes them run.",t_run,'tense',{'sfx':[('smell',0,'whoosh2',.8)]}),
("Unless they're infected. Then the fear just, fades away. Some rats even seem to like the smell.",t_fade,'ominous',{'sfx':[('fear',0,'shimmer',.8)]}),
("So the rat strolls up to the cat. The cat has a very nice day. And the parasite gets home.",t_eat,'chaos',{'gap':.5,'sfx':[('nice',-.05,'boom',.8)]}),
("But here's the thing. Rats aren't the only ones who catch it.",t_us,'ominous',{'gap':1.0,'sfx':[('only',0,'boom',1)]}),
("Some scientists think billions of people could be carrying it. Right now.",t_bill,'ominous',{'sfx':[('billions',0,'boom',.9)]}),
("You can pick it up from undercooked meat, from soil, or from a cat's litter tray.",t_how,'tense',{'sfx':[(w,0,'pop',.9) for w in ('undercooked','soil','litter')]}),
("Most healthy people never even notice. But it can be serious if you're pregnant, or your immune system is weak.",t_safe,'calm',{}),
("So, is it controlling you? Some studies found small links with how people behave. Others found nothing. So far, nobody has proved it.",t_proof,'tense',{'gap':.4,'sfx':[('proved',0,'boom',.7)]}),
("But every animal in this video kept walking around, as if nothing was wrong.",o_march,'ominous',{'gap':.4}),
("So if you suddenly fancy jumping in a pond, maybe don't.",o_pond,'warm',{'gap':.5,'sfx':[('maybe',0,'womp',.7)]}),
("Which one was the worst? Tell me in the comments.",o_board,'warm',{}),
("And if you want more things that shouldn't exist, the deep sea is full of them. Watch this one next.",o_end,'warm',{'gap':6.0}),
]
if __name__=='__main__': main(globals())
