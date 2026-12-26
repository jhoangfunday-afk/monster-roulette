"""What the 10 Most Painful Stings Feel Like. Countdown 10 to 1, Mo collects one lump per sting. Voice 5 (george)."""
import os
os.environ.setdefault('LF_OUT','/home/claude/stings')
from deadliest import *
from stings_cast import *
import stings_cast as SC
ENGINE='pocket'; V='george'; SPEED=1; GAP=.22; TITLE='What the 10 Most Painful Stings Feel Like'
def qm(c,t=0,**k): ell(c,0,0,210,f=h('0d0b18'),lw=0)
CASTS=dict(SC.CASTK,qm=qm); LAB=lambda st:st[2]; MLAB='Lasts: ???'
STOPS=[('bee','HONEY BEE','Lasts: minutes','e8a020',.95),('velvet','VELVET ANT','Lasts: half an hour','3a7ac0',.95),('hornet','GIANT HORNET','Lasts: hours','5a9a4a',.9),('hawk','TARANTULA HAWK','Lasts: minutes','8a5ac0',.9),
 ('warrior','WARRIOR WASP','Lasts: up to hours','d05a3a',.9),('bullet','BULLET ANT','Lasts: up to a day','2a9a8a',1.0),('platy','PLATYPUS','Lasts: days or more','3f8fe0',.72),('stone','STONEFISH','Lasts: days','1f7fa0',.9),('iruk','IRUKANDJI','Lasts: hours','2a3a8a',1.05),('gympie','GYMPIE-GYMPIE','Lasts: days to months','b0405a',.9)]
TILEKW=dict(iruk=dict(glow_=0)); TILEOFF=dict(bee=(30,0),velvet=(0,20),hornet=(70,0),hawk=(70,0),warrior=(70,0),bullet=(0,10),platy=(0,-30),stone=(30,-10),iruk=(0,-60),gympie=(0,-20))
OPEN=(0,5,6); HUD0=4; CHIPEND=2; HIDE=()
NUM=[('thirteen spines','13 spines'),('six millimetres','6 millimetres'),('a hundred years','100 years'),('thirty minutes','30 minutes')]
SAY=[('gympie-gympie','gimpy gimpy'),('Gympie-gympie','Gimpy gimpy')]
LUMPS=[(-132,-112),(120,-108),(-8,-150),(154,24),(-156,30),(62,-138),(-126,100),(128,96),(-30,142),(48,140)]
def mos(c,t=0,n=0,**k):
    mo(c,t,**k)
    for i,(x,y) in enumerate(LUMPS[:n]):
        p=1+.07*math.sin(t*7+i); ell(c,x,y,36*p,32*p,f=rad(x-9,y-11,52,h('ffc0c8'),h('ff5a6e'),h('d02a44')),lw=6); line(c,[(x-15,y-4),(x+15,y+8)],h('fff0dc'),14); ell(c,x,y+2,4,f=h('c89a70'),lw=0)
def ouch(mood,word,col,n,sz=170,cw=None,creature=None):
    def f(G,t,d):
        a=cue(cw,d) if cw else .35; e=t-a; G.burst(col); G.shake(e,16); G.cam(lerp(1,1.09,ss(t/d)))
        G.put(mos,-430,90,1.45,n=n,mood=mood,look=(.6,-.1),talk=.5+.5*math.sin(t*15)); G.pop(word,340,-60,e,sz,YEL)
    return f
def show(bg,cr,x=0,y=60,s=1.2,word=None,cw=None,wy=-320,col=YEL,sz=130,z=(1,1.12),kw={},mn=None,pan=12):
    def f(G,t,d):
        G.place(bg.__name__,bg,t*pan); G.cam(lerp(z[0],z[1],ss(t/d))); F(G,cr,x+14*math.sin(t*2),y,s,**kw)
        if mn is not None: F(G,mos,560,200,.85,n=mn,mood='scared',look=(-.8,0))
        if word: G.pop(word,0,wy,t-(cue(cw,d) if cw else .35),sz,col)
    return f
def b_meadow(c): sky(c,'8fd8ff','f0fbe8'); hills(c,60,'8ac46a',80,3); hills(c,250,'5aa048',50,8); r=random.Random(4); [ell(c,r.uniform(-1200,1200),r.uniform(230,440),16,f=h(['ff6a8a','ffd23e','ffffff','b07ae0'][i%4]),lw=5) for i in range(60)]
def b_sand(c): b_desnight(c)
def b_river(c): b_pond(c)
def b_reef(c):
    src(c,lin(0,-540,0,540,h('4fc8e0'),h('1a6a98'),h('0a3458'))); c.paint(); r=random.Random(5)
    for i in range(26): x=r.uniform(-1200,1200); tent(c,x,420,-math.pi/2+r.uniform(-.4,.4),r.uniform(90,260),34,12,0,i,0,.6,h(['e8607a','f0a040','5ac08a','a05ad0'][i%4]),6)
    path(c,[(-1400,330)]+[(x,330+26*math.sin(x*.012)) for x in range(-1400,1500,90)]+[(1400,700),(-1400,700)]); fs(c,lin(0,320,0,540,h('e8d29a'),h('b89a66')),9)
    [ell(c,r.uniform(-1100,1100),r.uniform(-520,120),r.uniform(6,20),f=(1,1,1,.16),lw=4,ol=(1,1,1,.4)) for _ in range(30)]
def b_deepblue(c): src(c,rad(0,-200,1300,h('3a7ad0'),h('16306a'),h('070c26'))); c.paint(); r=random.Random(8); [ell(c,r.uniform(-1200,1200),r.uniform(-540,540),r.uniform(3,10),f=(1,1,1,.22),lw=0) for _ in range(120)]
def b_rain(c):
    sky(c,'7ac0a0','d0f0c0'); hills(c,-80,'3a7a4a',150,2); hills(c,150,'2a5a38',90,6); r=random.Random(3)
    for x in (-1050,-780,820,1100): rrect(c,x-40,-560,80,900,30); fs(c,h('6a4a30'),9)
    for _ in range(40): gleaf(c,r.choice([r.uniform(-1200,-650),r.uniform(650,1200)]),r.uniform(-500,420),r.uniform(0,6.3),r.uniform(.4,.7),0,0)
    path(c,[(-1400,360),(0,330),(1400,360),(1400,700),(-1400,700)]); fs(c,h('5a3a24'),9)
# ---------- dive
def DIVE(G,ST,n,t,d,myst):
    c=G.c; col='1a1030' if myst else ST[n][3]; G.burst(col); rk=10-n; a=.75; k=back(t/.25); z=1+.05*math.sin(t*30)*(t<a)
    x=lerp(0,-560,eo((t-a)/.35)); c.save(); c.translate(x,-40); c.scale(k*z,k*z); txt(c,f'#{rk}' if t>.4 or n==0 else f'#{rk+1}',0,0,430 if x>-300 else 400,(1,1,1),'a','m',26); c.restore(); e=t-a-.1
    if e>0:
        k=back(e/.35); c.save(); c.translate(330,-50); c.scale(k,k)
        if myst: rrect(c,-270,-270,540,540,38); fs(c,h('0d0b18'),18,YEL); txt(c,'?',0,0,340,(1,1,1),'a','m',12)
        else: G.tile(n,0,0,540)
        c.restore(); G.pop('NUMBER ONE' if myst else ST[n][1],330,330,e-.14,118 if myst or len(ST[n][1])<12 else 90,YEL)
# ---------- hook
def h_ask(G,t,d): G.burst('e0485a'); G.cam(lerp(1,1.12,ss(t/d))); G.put(mos,0,90,1.6,n=0 if t<cue('out',d) else 3,mood='wow' if t<cue('out',d) else 'scared',look=(0,0),talk=.5+.5*math.sin(t*15)); G.pop('10 STINGS',0,-360,t-.15,170,YEL); G.pop('OW',560,-40,t-cue('out',d),230,RED)
# ---------- 10 honey bee
a_meet=show(b_meadow,bee,-60,70,1.25,'THE BEE',None,mn=0)
a_barb=show(b_meadow,bee,0,80,1.45,'IT LEAVES THE STING BEHIND','behind',sz=96,z=(1.05,1.2))
a_ow=ouch('scared','OW!','e8a020',1,260,'sharp')
a_two=show(b_meadow,bee,-360,100,.9,'LEVEL 2 OF 4','four',sz=170,kw=dict(sad=0))
# ---------- 9 velvet ant
v_fuzz=show(b_meadow,velvet,-20,80,1.35,'SO FLUFFY','fluffy')
v_wasp=show(b_sand,velvet,0,90,1.35,"IT'S A WASP",'wasp',col=RED,sz=170)
v_cow=show(b_farm,velvet,-430,150,.8,'"COW KILLER"','Cow',sz=160)
def v_cow2(G,t,d): v_cow(G,t,d); F(G,bugs.cow,380,70,.95)
v_ow=ouch('yuck','STABBY','d8402e',2,200,'surprise')
# ---------- 8 giant hornet
g_big=show(b_dark,hornet,0,60,1.5,'THE BIG ONE',None)
def g_size(G,t,d):
    G.burst('b86a10'); c=G.c; F(G,hornet,-20,-40,1.2); e=t-cue('six',d)
    if e>0: c.save(); c.translate(0,270); k=back(e/.3); c.scale(k,k); line(c,[(-420,0),(420,0)],OL,36); line(c,[(-420,0),(420,0)],YEL,18); [line(c,[(x,-60),(x,60)],OL,30) or line(c,[(x,-60),(x,60)],YEL,14) for x in (-420,420)]; c.restore()
    G.pop('6 mm STINGER',0,-360,e,150,YEL)
g_ow=ouch('scared','SEARING!','c85a10',3,160,'Searing')
def g_dog(G,t,d): G.paper(); c=G.c; F(G,mos,-520,90,1.05,n=3,mood='yuck',look=(.6,0),talk=.5+.5*math.sin(t*14)); e=t-cue('hot',d); k=1+.25*ss(e/1.) ; c.save(); c.translate(330,40); c.scale(k,k); rrect(c,-290,-20,580,130,65); fs(c,h('e8b060'),10); rrect(c,-330,-70,660,110,55); fs(c,h('d0503a'),10); line(c,[(-270+i*90,-20+(i%2)*-34) for i in range(7)],YEL,18); c.restore(); G.pop('HOT DOG ARM',330,-300,e,120,h('d0355a'))
# ---------- 7 tarantula hawk
w_eat=show(b_sand,hawk,-60,40,1.3,'TARANTULA HAWK','orange',sz=130)
def w_drag(G,t,d): G.place('b_sand',b_sand,t*12); u=ss(t/d); F(G,hawk,260+120*u,20,1.05); c=G.c; x=-380+120*u; F(G,bugs.spider,x,180,.7); line(c,[(x+70,110),(150+120*u,40)],OL,10); G.pop('BIG ONES',0,-320,t-cue('big',d),150,YEL)
def w_zap(G,t,d):
    G.burst('1a1a4a'); G.shake(t-.3,18); G.put(mos,0,120,1.3,n=4,mood='wow',look=(0,0)); r=random.Random(int(t*16))
    for s in (-1,1): line(G.c,[(s*(560-i*55)+r.uniform(-60,60),-430+i*120) for i in range(7)],YEL,22,False)
    G.pop('ELECTRIC',0,-370,t-cue('hair',d),170,YEL)
def w_lie(G,t,d): G.burst('5a3aa0'); c=G.c; rrect(c,-900,260,1800,400,0); fs(c,h('3a2470'),9); c.save(); c.translate(0,130); c.rotate(-math.pi/2); mos(c,t,n=4,mood='scared',look=(0,0),talk=1); c.restore(); G.pop('LIE DOWN',-520,-270,t-cue('lie',d),140,(1,1,1)); G.pop('AND SCREAM',420,-270,t-cue('scream',d),140,YEL)
# ---------- 6 warrior wasp
x_meet=show(b_night,warrior,-20,50,1.4,'WARRIOR WASP',None)
def x_lava(G,t,d):
    G.burst('a02a1a'); c=G.c; G.shake(t-cue('volcano',d),14); poly(c,[(-900,540),(-230,-90),(230,-90),(900,540)]); fs(c,lin(0,-90,0,540,h('5a3a3a'),h('2a1a1c')),10); ell(c,0,-90,230,50,f=h('ffb02a'),lw=9)
    for s in (-1,1): line(c,[(s*70,-80),(s*160,120),(s*120,300),(s*230,540)],h('ff7a1a'),44)
    F(G,mos,0,-150,.8,n=5,mood='scared',talk=1,feet=False); G.pop('TORTURE',-520,-320,t-cue('torture',d),150,YEL); G.pop('VOLCANO',500,-320,t-cue('volcano',d),150,YEL)
def x_why(G,t,d): G.paper(); F(G,guy,-420,170,1.2,shirt='5a9a4a',mood='sad'); G.pop('"WHY DID I',320,-160,t-cue('why',d)+.1,130,h('d0355a')); G.pop('START THIS LIST?"',320,0,t-cue('start',d),100,h('d0355a'))
x_long=ouch('yuck','STILL GOING','7a3a9a',5,130,'couple')
# ---------- subscribe
def m_sub(G,t,d): f_sub(G,t,d); [ell(G.c,-430+x*1.35,100+y*1.35,40,34,f=h('ff5a6e'),lw=6) for x,y in LUMPS[:5]]
# ---------- 5 bullet ant
y_meet=show(b_rain,bullet,0,90,1.45,'BULLET ANT',None,sz=170)
def y_nail(G,t,d):
    G.burst('a8361a'); c=G.c; G.shake(t-cue('nail',d),16)
    for i in range(16): x=-700+i*95; q=44*math.sin(t*8+i*2); path(c,[(x-55,360),(x-30,250-q),(x,300),(x+22,200+q),(x+55,360)]); fs(c,h('ff9a1a'),7)
    rrect(c,-900,350,1800,300,0); fs(c,h('2a1414'),9); F(G,mos,-40,60,1.15,n=6,mood='scared',talk=1); G.pop('HOT COALS',-520,-300,t-cue('charcoal',d),130,YEL); G.pop('+ A NAIL',520,-300,t-cue('nail',d),140,(1,1,1))
def y_day(G,t,d):
    G.burst('1f6a6a'); c=G.c; u=cl((t-.2)/(d-.4)); ell(c,330,0,270,f=(1,1,1),lw=14)
    for i in range(12): a=i*math.pi/6; line(c,[(330+220*math.cos(a),220*math.sin(a)),(330+248*math.cos(a),248*math.sin(a))],OL,12,False)
    for L,w,q in ((200,16,u*24*math.pi),(130,24,u*4*math.pi)): line(c,[(330,0),(330+L*math.sin(q),-L*math.cos(q))],OL,w,False)
    F(G,mos,-520,110,1.15,n=6,mood='yuck',look=(.7,0)); G.pop('UP TO A WHOLE DAY',0,-380,t-cue('day',d),120,YEL)
def y_change(G,t,d): G.burst('1a1030'); G.cam(lerp(1,1.12,ss(t/d))); G.put(mos,0,110,1.3,n=6,mood='smug' if t<cue('weirder',d) else 'scared',look=(0,0),talk=.5+.5*math.sin(t*15)); G.pop('NO MORE INSECTS',0,-370,t-cue('insects',d),120,YEL)
# ---------- 4 platypus
p_cute=show(b_river,platypus,0,60,1.3,'AWWW','platypus',col=h('ff7aa0'),sz=190)
p_spur=show(b_river,platypus,200,-20,1.6,'SPUR ON THE BACK LEG','spur',sz=100,z=(1.05,1.2))
p_ow=ouch('wow','NOPE','2a6ab0',7,230,'morphine')
def p_weeks(G,t,d): G.paper(); F(G,mos,-500,100,1.15,n=7,mood='yuck',talk=.5+.5*math.sin(t*14))
def p_cal(G,t,d):
    p_weeks(G,t,d); c=G.c; k=int(cl(t/(d*.8))*28)
    for i in range(28):
        x,y=-40+i%7*110,-200+i//7*120; rrect(c,x,y,96,104,12); fs(c,(1,1,1),7)
        if i<k: line(c,[(x+20,y+24),(x+76,y+80)],h('e8303a'),14); line(c,[(x+76,y+24),(x+20,y+80)],h('e8303a'),14)
    G.pop('DAYS... OR MONTHS',340,-330,t-cue('months',d),100,h('d0355a'))
# ---------- 3 stonefish
def s_rock(G,t,d): G.place('b_reef',b_reef,t*10); G.cam(lerp(1,1.12,ss(t/d))); a=cue('fish',d); F(G,stonefish,0,190,1.25,hide=t<a); G.pop('JUST A ROCK?',0,-300,t-.3,140,YEL) if t<a else G.pop('NOT A ROCK',0,-300,t-a,170,RED)
s_spine=show(b_reef,stonefish,0,150,1.3,'13 SPINES','thirteen',sz=180,z=(1.08,1.22))
def s_step(G,t,d): G.place('b_reef',b_reef,0); a=cue('step',d); e=t-a; G.shake(e,18); F(G,stonefish,0,250,1.05); F(G,mos,0,lerp(-420,-70,cl(t/max(.5,a)))-(120*math.sin(cl(e/.5)*math.pi) if e>0 else 0),.8,n=8 if e>0 else 7,mood='scared' if e>0 else 'happy'); G.pop('CRUNCH',480,-120,e,150,RED)
def s_hot(G,t,d):
    G.burst('1f7fa0'); c=G.c; F(G,mos,-60,0,1.15,n=8,mood='love' if t>cue('helps',d) else 'yuck'); path(c,[(-440,120),(320,120),(270,420),(-390,420)]); fs(c,(.75,.92,1,.88),10)
    [ell(c,-320+i*110,110-((t*90+i*47)%240),26,f=(1,1,1,.4),lw=4,ol=(1,1,1,.8)) for i in range(6)]; G.pop('HOT WATER',520,-200,t-cue('water',d),130,YEL); G.pop('+ HOSPITAL',520,0,t-cue('hospital',d),110,(1,1,1))
# ---------- 2 irukandji
def q_tiny(G,t,d): G.place('b_deepblue',b_deepblue,t*10); c=G.c; F(G,iruk,300,-20,.55); rrect(c,-420,-230,280,900,138); fs(c,h('f1c39b'),11); rrect(c,-368,-200,176,230,84); fs(c,h('ffb0b8'),8); ell(c,-310,-140,18,44,f=(1,1,1,.6),lw=0,rot=.3); [line(c,[(-370,y),(-280,y+22),(-190,y)],h('c8906a'),8) for y in (170,215)]; G.pop('FINGERNAIL SIZE',0,-370,t-cue('fingernail',d),130,YEL)
def q_meh(G,t,d): G.place('b_deepblue',b_deepblue,0); F(G,iruk,520,-30+20*math.sin(t*3),.75); F(G,mos,-200,80,1.35,n=8,mood='smug',look=(.8,0),talk=.5+.5*math.sin(t*14)); G.pop('...THAT WAS IT?',-200,-370,t-cue('nothing',d),120,YEL)
def q_doom(G,t,d):
    G.burst('100a24'); e=t-cue('doom',d); G.shake(e,14); G.put(mos,0,130,1.35+.1*ss(t/d),n=9,mood='scared',look=(0,-.6),talk=.3); c=G.c
    for x,y,s in ((-430,-260,1.2),(0,-380,1.0),(440,-240,1.1)): [ell(c,x+q*90*s+20*math.sin(t*2+q),y+abs(q)*18,100*s,70*s,f=h('4a4268'),lw=0) for q in (-1,1,0)]
    G.pop('IMPENDING DOOM',0,-320,e,140,RED)
def q_back(G,t,d): react('scared','BACK PAIN','2a2a6a',140,'back')(G,t,d)
def q_sick(G,t,d): q_tiny(G,t,d)
def q_help(G,t,d): G.paper(); F(G,iruk,-430,20,.9,glow_=0); c=G.c; rrect(c,180,-120,460,300,30); fs(c,(1,1,1),12); [rrect(c,*q,8) or fs(c,h('e8404a'),0) for q in ((370,-80,80,220),(300,-10,220,80))]; G.pop('HOSPITAL. FAST.',300,-280,t-cue('hospital',d),110,h('d0355a'))
# ---------- 1 gympie
def z_plant(G,t,d): G.place('b_rain',b_rain,0); G.cam(lerp(1,1.15,ss(t/d))); a=cue('plant',d); F(G,gympie,0,60,1.2,face=t>a); G.pop("IT'S A PLANT",0,-400,t-a,150,YEL)
z_hairs=show(b_rain,gympie,330,60,1.6,None,z=(1.1,1.3),kw=dict(face=0))
def z_glass(G,t,d): z_hairs(G,t,d); G.pop('TINY NEEDLE HAIRS',-300,-330,t-cue('needles',d),110,YEL)
def z_touch(G,t,d): G.place('b_rain',b_rain,0); a=cue('brush',d); e=t-a; G.shake(e,18); F(G,gympie,330,90,1.05); F(G,mos,lerp(-800,-150,ss(t/max(.6,a)))-(130*ss(e/.3) if e>0 else 0),130,1.05,n=10 if e>0 else 9,mood='scared' if e>0 else 'happy',look=(.7,0)); G.pop('FIRE',-460,-320,e,220,RED)
def z_months(G,t,d): G.burst('b0405a'); F(G,mos,-430,100,1.3,n=10,mood='yuck',talk=.5+.5*math.sin(t*14)); G.pop('MONTHS',350,-120,t-cue('months',d),240,YEL); G.pop('OF THIS',350,90,t-cue('months',d)-.2,120)
def z_old(G,t,d): G.paper(); c=G.c; rrect(c,-430,-330,860,660,30); fs(c,h('e8d8b0'),14); c.save(); c.translate(-230,0); gleaf(c,0,0,0,1.4,t,1); c.restore(); stamp(G,'STILL STINGS',0,230,t-cue('sting',d)); G.pop('100 YEARS OLD',0,-410,t-cue('hundred',d),110,h('d0355a'))
def o_rank(G,t,d): G.board(STOPS,t+3,False); k=[9,4,7,2,8,5][int(max(0,t-.3)/.45)%6]; rrect(G.c,-744+(k%5)*372-150,-285+(k//5)*400-150,300,300,24); fs(G.c,None,20,RED)
def o_bye(G,t,d):
    G.burst('123a6a'); c=G.c; G.put(mos,-600,120,1.05,n=10,mood='happy' if t<cue('right',d) else 'love',look=(.6,0),talk=(.5+.5*math.sin(t*14)) if t<d-6 else 0); k=back((t-.5)/.4)
    c.save(); c.translate(330,-40); c.scale(k,k); rrect(c,-440,-250,880,500,26); fs(c,(0,0,0,.35),12,YEL); c.restore(); G.pop('WATCH NEXT',330,-360,t-.6,110,YEL)
D='dive'
def S(*a): return [(w,0,n,k) for w,n,k in a]
SCRIPT=[
("What do the worst stings on Earth feel like? Let's find out the hard way.",h_ask,'chaos',{'sfx':S(('out','boom',.9))}),
("Number ten.",D,'tense',{'n':0}),
("We start easy with the honey bee. Her sting has tiny hooks on it, so it stays behind in your skin when she leaves.",a_barb,'warm',{'sfx':S(('behind','pop',.8))}),
("It keeps pumping venom in all by itself. You get a sharp hot burn and then an itchy lump.",a_ow,'tense',{'sfx':S(('sharp','crack',.8))}),
("Scientists who study stings give it a two out of four. Remember that number, because it gets so much worse.",a_two,'warm',{'sfx':S(('four','pop',.8))}),
("Number nine.",D,'tense',{'n':1}),
("This is the velvet ant, and it looks so soft and fluffy that you almost want to stroke it.",v_fuzz,'warm',{'sfx':S(('fluffy','shimmer',.8))}),
("Don't. It isn't even an ant. It's a wasp with no wings.",v_wasp,'tense',{'sfx':S(('wasp','boom',.9))}),
("The biggest ones have the nickname Cow Killer. They can't really do that, but the sting makes you wonder.",v_cow2,'chaos',{'sfx':S(('Cow','womp',.8))}),
("One expert said it's like the surprise of being stabbed, and it can throb for half an hour.",v_ow,'tense',{'sfx':S(('surprise','crack',.8))}),
("Number eight.",D,'ominous',{'n':2}),
("The Japanese giant hornet is about as long as your thumb.",g_big,'ominous',{'sfx':S(('thumb','boom',.6))}),
("Its stinger is six millimetres long, and it can use it again and again.",g_size,'tense',{'sfx':S(('six','pop',.8))}),
("A wildlife host who let one sting him could hardly talk. All he managed to say was Searing pain.",g_ow,'fight',{'sfx':S(('Searing','boom',.9))}),
("Hours later his arm had swollen up like a hot dog.",g_dog,'warm',{'gap':.4,'sfx':S(('hot','womp',.9))}),
("Number seven.",D,'tense',{'n':3}),
("The tarantula hawk is a huge blue wasp with orange wings. It's named after its favourite prey.",w_eat,'tense',{'sfx':S(('orange','pop',.7))}),
("It hunts tarantulas, big hairy ones, and drags them home.",w_drag,'tense',{'sfx':S(('drags','whoosh2',.6))}),
("The sting is like dropping a hair dryer into your bubble bath. Pure electricity.",w_zap,'chaos',{'sfx':S(('hair','boom',1),('bubble','splash',.6))}),
("The expert advice is to lie down and scream. It's over in a few minutes, but they are very long minutes.",w_lie,'fight',{'sfx':S(('scream','crack',.8))}),
("Number six.",D,'ominous',{'n':4}),
("Then there's the warrior wasp, which is one of the only insects to score a full four out of four.",x_meet,'ominous',{'sfx':S(('four','boom',.7))}),
("The man who made the scale called it torture, like being chained inside an active volcano.",x_lava,'fight',{'sfx':S(('torture','riser',.6),('volcano','boom',1))}),
("He even asked himself why he'd ever started this list.",x_why,'calm',{'gap':.4,'sfx':S(('why','womp',.8))}),
("And it doesn't stop quickly. It can go on for a couple of hours.",x_long,'tense',{}),
("Quick one. If you want to see me survive this, subscribe. It's free and it doesn't sting.",m_sub,'warm',{'gap':.3,'sfx':S(('subscribe','bell',.8))}),
("Number five.",D,'ominous',{'n':5}),
("The bullet ant lives in the rainforest, and people say it feels like being shot.",y_meet,'ominous',{'sfx':S(('shot','boom',.9))}),
("It's like walking over burning charcoal with a long nail stuck in your heel.",y_nail,'fight',{'sfx':S(('charcoal','riser',.5),('nail','crack',.9))}),
("The wasps let you go after a while. This ant can keep hurting for up to a whole day.",y_day,'tense',{'sfx':S(('day','bell',.8))}),
("That's the end of the insects, and from here it only gets weirder.",y_change,'ominous',{'gap':.5,'sfx':S(('weirder','boom',.7))}),
("Number four.",D,'warm',{'n':6}),
("It's the platypus, that cute one with a beak like a duck.",p_cute,'warm',{'sfx':S(('platypus','shimmer',.8))}),
("The males have a sharp spur on each back leg, and it's full of venom.",p_spur,'tense',{'sfx':S(('spur','crack',.8))}),
("One man said it was much worse than the shrapnel that hit him in a war, and even morphine didn't help.",p_ow,'ominous',{'sfx':S(('morphine','boom',.8))}),
("The pain can hang around for days, and some people still feel it months later.",p_cal,'calm',{'sfx':S(('months','womp',.8))}),
("Number three.",D,'ominous',{'n':7}),
("You're paddling in warm shallow water and you see a lumpy old rock. That rock is a fish.",s_rock,'calm',{'sfx':S(('fish','boom',.9))}),
("The stonefish has thirteen spines along its back, each loaded with venom.",s_spine,'tense',{'sfx':S(('thirteen','pop',.8))}),
("When you step on it, the spines go straight up into your foot. The pain is instant and huge, and your leg swells up.",s_step,'fight',{'sfx':S(('step','crack',1),('swells','womp',.6))}),
("Very hot water helps, but you still need a hospital, and fast.",s_hot,'warm',{'sfx':S(('water','splash',.7))}),
("Number two.",D,'ominous',{'n':8}),
("The Irukandji is a jellyfish that can be as small as your fingernail.",q_tiny,'calm',{'sfx':S(('fingernail','pop',.8))}),
("Its sting is so mild that you might think it was nothing.",q_meh,'warm',{'gap':.5,'sfx':S(('nothing','womp',.6))}),
("About thirty minutes later your back starts to ache, then your whole body, and you can't stop being sick.",q_back,'tense',{'sfx':S(('back','crack',.8))}),
("The strangest symptom is a feeling of doom. People become sure that something terrible is coming.",q_doom,'ominous',{'sfx':S(('doom','boom',1),('terrible','heart',.8))}),
("Most people get better, but it's a hospital job every time.",q_help,'calm',{'sfx':S(('hospital','bell',.6))}),
("Number one.",D,'ominous',{'n':9,'mystery':1}),
("The worst one on my list has no legs and no face. It's a plant.",z_plant,'ominous',{'gap':.7,'sfx':S(('plant','boom',1.1))}),
("It's called the gympie-gympie, and its big soft leaves are covered in hairs that work like tiny glass needles.",z_glass,'tense',{'sfx':S(('needles','shimmer',.9))}),
("You only have to brush past. It starts like fire, and the hairs can stay stuck in your skin.",z_touch,'fight',{'sfx':S(('brush','crack',1),('fire','boom',.8))}),
("So it doesn't just hurt for an afternoon. It can keep coming back for months.",z_months,'ominous',{'sfx':S(('months','womp',.9))}),
("Leaves that were stored for nearly a hundred years could still sting people.",z_old,'tense',{'sfx':S(('sting','bell',.7))}),
("Which one would you least like to meet? Tell me in the comments.",o_rank,'warm',{}),
("And if you want to see the deadliest animals on Earth, they're waiting for you right here.",o_bye,'warm',{'gap':6.0}),
]
REVEAL=next(i for i,x in enumerate(SCRIPT) if x[1] is z_plant)+1
if __name__=='__main__': main(globals())
