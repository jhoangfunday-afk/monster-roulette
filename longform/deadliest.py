"""The 10 Deadliest Animals, Explained. A plain countdown, 10 to 1. Numbers: Our World in Data (2026), WHO, CDC."""
import os
os.environ.setdefault('LF_OUT','/home/claude/deadly')
from explain import *
from killers import *
from space import gary,g_garden
from town import kitchen,bedroom,street,house
from planets import stamp,streak
V='am_fenrir'; SPEED=1.09; TITLE='The 10 Deadliest Animals Explained'
def qm(c,t=0,**k): ell(c,0,0,210,f=h('0d0b18'),lw=0)
CASTS=dict(CASTK,qm=qm); LAB=lambda st:st[2]; MLAB='??? a year'
STOPS=[('tape','TAPEWORM','about 2,000 a year','e2607a',.62),('scorp','SCORPION','about 3,000 a year','3a8fd0',.72),('round','ROUNDWORM','about 4,000 a year','5a9a4a',.66),('sand','SANDFLY','about 5,000 a year','c8783a',1.0),('kiss','KISSING BUG','about 8,000 a year','7a5ad8',.95),
 ('snail','FRESHWATER SNAIL','about 14,000 a year','2ea89a',.86),('dog','DOG','about 40,000 a year','3f8fe0',.95),('cobra','SNAKE','about 100,000 a year','4a9a5a',.9),('guy','HUMAN','about 600,000 a year','ff8a3a',1.0),('mosq','MOSQUITO','about 760,000 a year','d0355a',.78)]
TILEKW=dict(scorp={},cobra=dict(jaw=.6)); TILEOFF=dict(tape=(-10,0),scorp=(-40,70),sand=(0,40),kiss=(0,-10),dog=(-30,40),cobra=(0,20),guy=(0,30),mosq=(30,70),snail=(0,20))
OPEN=(1,5,6); HUD0=7; CHIPEND=3
NUM=[('two hundred thousand eggs','200,000 eggs'),('two thousand, seven hundred','2,700'),('Two thousand people','2,000 people'),('Three thousand','3,000'),('four thousand','4,000'),('Eight thousand','8,000'),('five thousand','5,000'),('fourteen thousand','14,000'),('forty thousand','40,000'),('a hundred thousand','100,000'),('six hundred thousand','600,000'),('Seven hundred and sixty thousand','760,000'),('fourteen million','14 million'),('seven metres','7 metres'),('three millimetres','3 millimetres'),('fifteen minutes','15 minutes'),('three and a half thousand','3,500'),('five minutes','5 minutes'),('two thousand people','2,000 people'),('ninety-nine percent','99%'),('eight hundred million','800 million'),('seven million','7 million')]
SAY=[]
def F(G,f,x,y,s=1.,flip=0,rot=0,**k):
    c=G.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(-s if flip else s,s); f(c,G.t,**k); c.restore()
def sc(place,z=(1,1.1),fx=(0,0),pan=14):
    def dec(f):
        def g(G,t,d): G.place(place.__name__,place,t*pan); G.cam(lerp(z[0],z[1],ss(t/d)),*fx); f(G,t,d)
        return g
    return dec
# ---------- places
def b_pond(c):
    sky(c,'8fd0f0','e8f8f0'); hills(c,-20,'7ab87a',90,4); path(c,[(-1400,120)]+[(x,120+14*math.sin(x*.01)) for x in range(-1400,1500,90)]+[(1400,700),(-1400,700)]); fs(c,lin(0,110,0,540,h('5ac0d0'),h('1f6a8a')),9); r=random.Random(4)
    for x in list(range(-1180,-820,60))+list(range(840,1200,60)): line(c,[(x,190),(x+r.uniform(-14,14),-60-r.uniform(0,90))],h('3a7a3a'),12); ell(c,x,-90,13,40,f=h('8a5a30'),lw=5)
    [line(c,[(x,y),(x+110,y)],(1,1,1,.4),7) for x,y in ((-500,210),(120,180),(480,300),(-150,380))]
def b_desnight(c): src(c,lin(0,-540,0,300,h('1a1a4a'),h('5a3a7a'),h('c0607a'))); c.paint(); r=random.Random(2); [ell(c,r.uniform(-1200,1200),r.uniform(-540,-60),r.uniform(2,5),f=(1,1,1,.8),lw=0) for _ in range(90)]; ell(c,640,-330,80,f=h('fff4d0'),lw=0); hills(c,210,'8a4a5a',110,6); hills(c,320,'6a3a4a',60,9)
def b_gut(c):
    src(c,rad(0,0,1200,h('ffb0a8'),h('e8707a'),h('9a2f4a'))); c.paint(); r=random.Random(3)
    for y,q in ((-470,1),(470,-1)): path(c,[(-1400,y*2)]+[(x,y+q*(46 if (x//160)%2 else -16)) for x in range(-1360,1400,160)]+[(1400,y*2)]); fs(c,h('c84a5e'),9)
    [ell(c,r.uniform(-1200,1200),r.uniform(-380,380),r.uniform(16,50),r.uniform(12,34),f=(1,1,1,.13),lw=0) for _ in range(24)]
def b_clinic(c): src(c,h('bfe8e4')); c.paint(); c.rectangle(-1400,260,2800,400); fs(c,h('8fc4c0'),9); [line(c,[(x,-560),(x,260)],h('b0dcd8'),8,False) for x in range(-1300,1400,130)]; [(rrect(c,x-75,-505,150,130,14),fs(c,(1,1,1),8),[rrect(c,x+q[0],*q[1:],6) or fs(c,h('e8404a'),0) for q in ((-15,-488,30,96),(-48,-455,96,30))]) for x in (0,)]
def b_farm(c): sky(c,'8fd0ff','f0f8e0'); hills(c,40,'8ac46a',70,3); c.rectangle(-1400,140,2800,500); fs(c,h('a8763f'),9); [line(c,[(x*1.0,540),(x*.35,140)],h('8a5a2c'),14,False) for x in range(-2400,2500,240)]
def b_night(c): src(c,lin(0,-540,0,540,h('141436'),h('34306a'))); c.paint(); r=random.Random(6); [ell(c,r.uniform(-1200,1200),r.uniform(-540,100),r.uniform(2,5),f=(1,1,1,.8),lw=0) for _ in range(80)]; hills(c,260,'1c2a3a',80,5)
def b_street(c): street(1)(c)
def b_dark(c): src(c,rad(0,-20,1000,h('5a2a7a'),h('1c1034'),h('08060f'))); c.paint()
def b_vill(c):
    sky(c,'ffc88a','fff0d0'); hills(c,90,'c8a05a',80,7); ground_=[c.rectangle(-1400,220,2800,400),fs(c,h('d8a05a'),9)]
    for x in (-900,-480,820): rrect(c,x-120,40,240,200,10); fs(c,h('c07a4a'),9); poly(c,[(x-170,60),(x,-90),(x+170,60)]); fs(c,h('e0b860'),9); rrect(c,x-36,120,72,120,8); fs(c,h('5a3420'),7)
# ---------- bits
def egg(c,x,y,r=18): ell(c,x,y,r,r*.8,f=h('fff0b0'),lw=5); ell(c,x,y,r*.4,r*.35,f=h('d8a050'),lw=0)
def eggs(c,t,n,seed=1,R=(900,400)): r=random.Random(seed); [egg(c,r.uniform(-R[0],R[0])+8*math.sin(t*3+i),r.uniform(-R[1],R[1]*.8)+8*math.cos(t*2+i),r.uniform(12,24)) for i in range(n)]
def bed(c,t=0,who=None,**k):
    rrect(c,-430,-60,60,330,16); fs(c,h('8a5a3a'),9); rrect(c,-400,90,860,120,20); fs(c,(1,1,1),9); rrect(c,-370,20,250,90,36); fs(c,h('e8f0ff'),8)
    S=h('f1c39b'); ell(c,-230,20,96,90,f=S,lw=9); path(c,[(-326,10),(-300,-90),(-210,-108),(-140,-50),(-180,-46),(-280,-30)]); fs(c,h('5a3222'),8); [line(c,[(x-22,24),(x,36),(x+22,24)],OL,8) for x in (-256,-188)]; line(c,[(-240,66),(-206,66)],OL,8)
    path(c,[(-150,60),(40,-20+6*math.sin(t*2)),(300,20),(460,90),(460,210),(-150,210)]); fs(c,h('5a8ae0'),9); [line(c,[(x,20),(x+10,206)],h('4a74c4'),12) for x in (30,190,340)]
def bodymap(c,t=0,u=0.,**k):
    rrect(c,-300,-420,600,820,120); fs(c,h('f1c39b'),11); [ell(c,s*110,-190,84,130,f=h('ff9aa8'),lw=9) for s in (-1,1)]; line(c,[(0,-420),(0,-230),(-60,-190)],OL,34); line(c,[(0,-420),(0,-230),(60,-190)],OL,34); line(c,[(0,-420),(0,-230),(-60,-190)],h('ffd8d0'),20); line(c,[(0,-230),(60,-190)],h('ffd8d0'),20)
    P=[(-150,60),(150,60),(150,130),(-150,130),(-150,200),(150,200),(150,270),(-150,270)]; line(c,P,OL,66); line(c,P,h('e8707a'),48)
    R=[(-150,60),(100,130),(0,200),(-20,60),(-110,-120),(-60,-190),(0,-240),(0,-420),(20,-250),(20,40),(120,130),(0,270)]; k_=cl(u)*(len(R)-1); i=min(int(k_),len(R)-2); x,y=lerp(R[i][0],R[i+1][0],k_-i),lerp(R[i][1],R[i+1][1],k_-i); c.save(); c.translate(x,y); c.scale(.24,.24); round_(c,t*2); c.restore()
def syringe(c,t=0,u=0.,**k): line(c,[(190,0),(330,0)],(.75,.8,.88),10,False); rrect(c,-150,-44,340,88,14); fs(c,(.9,.97,1,.9),9); rrect(c,-140+260*u,-34,320-260*u,68,10); fs(c,h('6fd84a'),0); rrect(c,-290+230*u,-10,150,20,6); fs(c,h('8c94a8'),6); rrect(c,-310+230*u,-50,26,100,8); fs(c,h('8c94a8'),7)
def heart_(c,t=0,**k): k_=1+.08*math.sin(t*7); c.save(); c.scale(k_,k_); path(c,[(0,130),(-140,-10),(-120,-120),(-40,-130),(0,-70),(40,-130),(120,-120),(140,-10)]); fs(c,rad(-40,-60,240,h('ff7a8a'),h('d02a4a')),10); c.restore()
def horse(c,t=0,**k):
    A=h('9a5a30'); [rrect(c,x,60,46,200,14) or fs(c,A,8) for x in (-190,-120,70,140)]; ell(c,-20,20,220,110,f=A,lw=9); path(c,[(110,20),(190,-190),(250,-250),(300,-180),(360,-110),(330,-70),(250,-100),(220,60)]); fs(c,A,9); path(c,[(110,-20),(150,-190),(236,-262),(200,-120),(150,20)]); fs(c,h('3a2014'),7); poly(c,[(232,-244),(250,-300),(272,-236)]); fs(c,A,7); eye(c,272,-176,18,h('3a2010'),(.2,0),.1,.7,5); tent(c,-230,-10,2.2,170,34,14,t,0,.4,.2,h('3a2014'),7)
def net(c,t=0,**k):
    P=[(0,-330),(-330,-60),(-430,250),(430,250),(330,-60)]; poly(c,P); fs(c,(1,1,1,.26),9,(1,1,1)); [line(c,[(0,-330),(x,250)],(1,1,1,.7),4,False) for x in range(-360,400,90)]; [line(c,[(-330-40*i/3,-60+i*80),(330+40*i/3,-60+i*80)],(1,1,1,.6),4,False) for i in range(4)]
def soap(c,t=0,**k): rrect(c,-100,-50,200,100,36); fs(c,h('ff9ad0'),9); txt(c,'SOAP',0,2,56,(1,1,1),'a','m',6); r=random.Random(3); [ell(c,r.uniform(-150,150),-60-((t*90+i*47)%240),r.uniform(12,30),f=(1,1,1,.5),lw=4,ol=(1,1,1,.9)) for i in range(12)]
def larva(c,x,y,t,s=1.): c.save(); c.translate(x,y); c.scale(s,s); w=8*math.sin(t*12+x); line(c,[(0,0),(-40,w),(-74,-w)],OL,13); line(c,[(-74,-w),(-104,-w-16)],OL,8); line(c,[(-74,-w),(-104,-w+16)],OL,8); line(c,[(0,0),(-40,w),(-74,-w)],h('b8f06a'),7); ell(c,8,0,24,17,f=h('b8f06a'),lw=5); ell(c,14,-3,5,f=OL,lw=0); c.restore()
def kid(c,t=0,**k): guy(c,t,shirt='ffb43d',hair='2a1a14',skin='9a6038',**k)
def kid2(c,t=0,**k): guy(c,t,shirt='e8507a',hair='1a1210',skin='7a4a2c',**k)
def grain(c,t=0,**k): ell(c,0,0,90,30,f=h('fffbe8'),lw=8,rot=-.2)
def crew(G,t,xs,mood,y=170,s=.8):
    for i,x in enumerate(xs): F(G,[kid,guy,kid2][i%3],x,y+8*math.sin(t*3+i),s,mood=mood)
def big(G,v,l,e,x=0,y=-250,sz=190,col=YEL): G.pop(v,x,y,e,sz,col); G.pop(l,x,y+sz*.5+62,e-.12,64)
def react(mood,word,col,sz=150,cw=None,dx=0):
    def f(G,t,d): G.burst(col); G.cam(lerp(1,1.08,ss(t/d))); G.put(mo,-430,90,1.35,mood=mood,look=(.6,-.1),talk=.5+.5*math.sin(t*15)); G.pop(word,330+dx,-60,t-(cue(cw,d) if cw else .4),sz,YEL)
    return f
def virus(c,x,y,t): c.save(); c.translate(x,y); c.rotate(.2*math.sin(t*2)); [(line(c,[(120*math.cos(a),120*math.sin(a)),(185*math.cos(a),185*math.sin(a))],OL,17),ell(c,195*math.cos(a),195*math.sin(a),24,f=h('ff5a6a'),lw=7)) for a in [i*math.pi/5 for i in range(10)]]; ell(c,0,0,140,f=rad(-40,-50,220,h('ff9aa0'),h('e03a50'),h('8a1a34')),lw=10); [eye(c,s*48,-14,34,h('ffc928'),(0,.1),.3,.45,6,skin=h('e8505e')) for s in (-1,1)]; brow(c,-96,-66,-22,-40,13); brow(c,96,-66,22,-40,13); line(c,[(-40,52),(0,40),(40,52)],OL,10); c.restore()
# ---------- dive
def DIVE(G,ST,n,t,d,myst):
    c=G.c; col='1a1030' if myst else ST[n][3]; G.burst(col); rk=10-n; a=.75; k=back(t/.25); z=1+.05*math.sin(t*30)*(t<a)
    x=lerp(0,-560,eo((t-a)/.35)); c.save(); c.translate(x,-40); c.scale(k*z,k*z); txt(c,f'#{rk}' if t>.4 or n==0 else f'#{rk+1}',0,0,430 if x>-300 else lerp(430,400,1),(1,1,1),'a','m',26); c.restore(); e=t-a-.1
    if e>0:
        k=back(e/.35); c.save(); c.translate(330,-50); c.scale(k,k)
        if myst or n==8: rrect(c,-270,-270,540,540,38); fs(c,h('0d0b18'),18,YEL); txt(c,'?',0,0,340,(1,1,1),'a','m',12)
        else: G.tile(n,0,0,540)
        c.restore(); G.pop('NUMBER ONE' if myst else '???' if n==8 else ST[n][1],330,330,e-.14,118 if myst or len(ST[n][1])<12 else 96,YEL)
# ---------- hook
def h_snail(G,t,d):
    G.place('b_pond',b_pond,t*20); G.put(snail_,-520,130,1.15+.12*t/d); b=cue('Put',d)
    for i,(w,f,s,oy) in enumerate((('sharks',shark,.3,0),('lions',lion,.62,0),('bears',bear,.68,0),('wolves',wolf,.62,10),('crocodiles',deino,.3,0))):
        e=t-cue(w,d)+.1
        if e<=0: continue
        x,y=(60+i%3*320,-290+i//3*320) if i<3 else (220+(i-3)*320,40); k=back(e/.28); q=ss((t-b)/.25); c=G.c; c.save(); c.translate(lerp(x,370,q*.12),y); c.scale(k*(1-.06*q),k*(1-.06*q)); rrect(c,-148,-138,296,276,26); fs(c,h(['3a9ad0','f0a040','8ac46a','6a7ad0','c0a040'][i]),10); c.save(); rrect(c,-148,-138,296,276,26); c.clip(); c.translate(-30 if f in(shark,deino) else 0,oy); c.scale(s,s); f(c,t); c.restore(); c.restore()
    stamp(G,'PUT TOGETHER',370,-130,t-b)
def snail_(c,t=0,**k): bugs.snail(c,t)
@sc(b_gut,(1,1.12))
def h_worm(G,t,d): F(G,round_,0,60,1.25,rot=-.08); G.pop('THIS WORM TOO',0,-290,t-.15,150,YEL)
@sc(b_street,(1.05,1.25),(0,20))
def h_dog(G,t,d): F(G,dog,-60,120,1.35,mood='happy' if t<cue('Even',d) else 'happy'); G.pop('EVEN WORSE',0,-330,t-cue('Even',d),170,RED)
@sc(b_sea,(1,1.12))
def h_shark(G,t,d): F(G,shark,-60+20*math.sin(t*2),110,.95,jaw=.5+.4*math.sin(t*5)); stamp(G,'NOT ON THE LIST',0,-60,t-cue('make',d)); big(G,'ABOUT 6','PEOPLE A YEAR',t-cue('six',d),0,-380,130)
def h_board(G,t,d): S=G.STOPS; G.STOPS=[(('qm' if i in (8,9) else x[0]),x[1],x[2].replace('about ',''))+x[3:] for i,x in enumerate(S)]; G.board(G.STOPS,t,True); G.STOPS=S
@sc(b_dark,(1,1.3))
def h_one(G,t,d): c=G.c; glow(c,0,-40,560,(1,.25,.35),.35+.2*math.sin(t*6)); ell(c,0,-60,300,f=h('0d0b18'),lw=14,ol=YEL); txt(c,'#1',0,-60,300,(1,1,1),'a','m',14); a=t*6; line(c,[(0+320*math.cos(a),-60+320*math.sin(a)),(270*math.cos(a),-60+270*math.sin(a))],RED,24)
def h_gary(G,t,d): G.burst('2ea89a'); G.put(mo,-420,90,1.3,mood='happy',look=(.7,0),talk=(.5+.5*math.sin(t*15)) if t<cue('Gary',d) else 0); a=cue('Gary',d)-.15; e=t-a; y=lerp(-900,70,cl(e/.3)); G.shake(e-.3,16); G.put(gary,330,y if e>0 else -900,1.35); G.pop('GARY',330,-330,e-.35,130,YEL); G.pop('...PROBABLY',330,330,t-cue('Probably',d),90,RED)
# ---------- 10 tapeworm
@sc(b_street,(1,1.08))
def t_long(G,t,d): c=G.c; c.save(); c.translate(0,130); c.scale(1.7*eo(t/.9)+.05,1.15); tape(c,t); c.restore(); a=cue('seven',d); e=t-a; [line(c,[(-820,-130),(-820+1640*ss(e/.4),-130)],YEL,14,False),line(c,[(-820,-165),(-820,-95)],YEL,14,False)] if e>0 else 0; G.pop('7 METRES',0,-260,e-.2,170,YEL)
@sc(b_gut,(1,1.15))
def t_live(G,t,d): F(G,tape,60,70,1.25); G.pop('RENT FREE',0,-280,t-cue('rent',d),150,YEL)
@sc(b_gut,(1.1,1.25))
def t_eggs(G,t,d): a=cue('eggs',d); F(G,tape,-80,110,1.1); eggs(G.c,t,int(cl((t-a+.2)/.8)*60)) if t>a-.2 else 0; G.pop('THE EGGS',0,-260,t-a,190,YEL)
def t_brain(G,t,d):
    G.burst('6a3a9a'); G.cam(lerp(1,1.12,ss(t/d))); G.put(bugs.brain,-180,0,1.5); a=cue('brain',d); r=random.Random(5)
    for i in range(12):
        q=cl((t-a+.6-i*.05)/.7); 
        if q>0: x,y=-180+r.uniform(-190,190),r.uniform(-120,110); egg(G.c,lerp(-1100,x,eo(q)),lerp(300,y,eo(q)),24)
    G.pop('SEIZURES',480,-140,t-cue('fits',d),130,RED); 
@sc(b_clinic)
def t_wash(G,t,d): F(G,soap,-60,60,1.7); big(G,'WASH HANDS','COOK PORK PROPERLY',t-.4,0,-270,150)
# ---------- 9 scorpion
@sc(b_desnight,(1,1.12))
def s_meet(G,t,d): F(G,scorp,-20,110,1.35); G.pop('2,700 KINDS',330,-330,t-cue('two',d),130,YEL)
def s_few(G,t,d):
    G.place('b_desnight',b_desnight,0); a=cue('hundred',d)
    for i in range(28): x,y=-840+i%7*270,-330+i//7*190; k=back((t-.02*i)/.25); on=i==3; F(G,scorp,x,y,.27*k*(1 if not on or t<a else 1.35)) if t>.02*i else 0; ell(G.c,x-10,y-20,130,f=None,lw=14,ol=RED) if on and t>a else 0
    G.pop('ONLY ABOUT 100',0,-40,t-a,150,RED)
@sc(b_vill,(1,1.14))
def s_sting(G,t,d): a=cue('sting',d) ; b=cue('million',d); F(G,scorp,-330,170,.85); F(G,kid,470,170,.95,mood='shock' if t>a else 'happy'); G.pop('1.2 MILLION STINGS',0,-320,t-b,140,YEL)
@sc(b_clinic)
def s_kids(G,t,d): crew(G,t,(-480,0,480),'sad',190,.95); G.pop('SMALLER BODY = BIGGER DOSE',0,-210,t-cue('smaller',d),104,YEL)
def s_glow(G,t,d):
    a=cue('glow',d); G.place('b_night',b_night,0); src(G.c,(.25,.05,.6,.45*ss((t-a+.2)/.3))); G.c.paint(); G.cam(1.05); F(G,scorp,-40,120,1.35,glow_=t>a-.05); G.pop('GLOW IN THE DARK',0,-350,t-a-.1,130,h('6affd8'))
def s_gary(G,t,d): G.place('b_desnight',b_desnight,0); G.cam(1.05); a=.7; e=t-a; F(G,gary,330,110,1.1); F(G,scorp,lerp(-500,-190,cl(t/.6)),130,1.0); G.pop('CLINK',170,-260,e,140,YEL); G.pop('OW',-420,-330,e-.45,110)
# ---------- 8 roundworm
@sc(b_gut,(1,1.1))
def r_size(G,t,d): F(G,round_,-20,-40,1.0); c=G.c; k=back((t-cue('ruler',d))/.3) if t>cue('ruler',d) else 0; 
def r_ruler(G,t,d):
    r_size(G,t,d); e=t-cue('ruler',d); c=G.c
    if e>0: c.save(); c.translate(0,230); k=back(e/.3); c.scale(k,k); rrect(c,-480,-60,960,120,10); fs(c,h('ffd23e'),9); [line(c,[(-450+i*30,-56),(-450+i*30,-56+(46 if i%5==0 else 24))],OL,5,False) for i in range(31)]; txt(c,'30 CM',0,24,56,OL); c.restore()
@sc(b_vill,(1,1.1))
def r_how(G,t,d): a=cue('eggs',d); eggs(G.c,t,40,3,(900,120)) if 0 else None; c=G.c; r=random.Random(2); [egg(c,r.uniform(-900,900),r.uniform(300,400),17) for _ in range(26)]; F(G,kid,-60,130,1.1,mood='happy'); G.pop('IN THE SOIL',330,-300,t-a,140,YEL)
def r_trip(G,t,d): G.burst('5a9a4a'); u=cl((t-.3)/(d-.5)); F(G,bodymap,-120,0,1.0,u=u); [G.pop(w.upper(),520,y,t-cue(w,d),110,q) for w,y,q in (('lungs',-260,YEL),('cough',-90,(1,1,1)),('swallow',80,RED))]
def r_back(G,t,d): react('scared','WHY?!','c84a5e',210)(G,t,d)
@sc(b_gut,(1,1.12))
def r_lay(G,t,d): a=cue('two',d); eggs(G.c,t,int(170*cl((t-a+.3)/1.4))) if t>a-.3 else 0; F(G,round_,0,60,.95); G.pop('200,000 A DAY',0,-280,t-a,160,YEL)
@sc(b_gut,(1.05,1.2))
def r_block(G,t,d):
    for i in range(5): F(G,round_,(-1)**i*60,-220+i*115,.85,flip=i%2)
    stamp(G,'BLOCKED',0,-20,t-cue('block',d))
@sc(b_clinic)
def r_pill(G,t,d): c=G.c; crew(G,t,(-520,520),'happy',180,.95); c.save(); c.translate(0,60); c.rotate(-.4); k=back((t-.1)/.3); c.scale(k,k); rrect(c,-170,-64,340,128,64); fs(c,lin(-170,0,170,0,h('ff5a6a'),h('ff5a6a'),h('fff4f4'),h('fff4f4')),11); c.restore(); G.pop('CHEAP PILL',0,-140 if 0 else 270,t-cue('cheap',d),120,YEL)
# ---------- 7 sandfly
@sc(b_night,(1,1.1))
def f_size(G,t,d): F(G,sand_,-420,60,1.2); c=G.c; ell(c,330,60,210,f=h('f1c39b'),lw=11); F(G,sand_,330,40,.11); G.pop('REAL SIZE ON A FINGERTIP',330,-240,t-cue('three',d),66,YEL)
sand_=fly_
@sc(b_night,(1,1.12))
def f_quiet(G,t,d): F(G,sand_,lerp(-900,-260,ss(t/d)),-80+60*math.sin(t*4),.75); F(G,guy,430,150,1.0,mood='happy'); a=cue('silent',d); G.pop('SHHH',240,-340,t-a,150,YEL)
def f_par(G,t,d):
    G.burst('a02a4a'); G.cam(lerp(1,1.12,ss(t/d))); r=random.Random(3); c=G.c
    for i in range(14): x=(r.uniform(0,2200)+t*160)%2200-1100; y=r.uniform(-420,360); ell(c,x,y,70,60,f=rad(x,y,70,h('c02a3a'),h('ff6a6a')),lw=8)
    G.put(bugs.toxo,0,30,1.5); G.pop('A TINY PARASITE',0,-310,t-cue('parasite',d),130,YEL)
def f_org(G,t,d): G.burst('7a5ad8'); F(G,guy,-380,150,1.25,mood='sad'); k=1+.7*ss((t-cue('swell',d))/1.); c=G.c; c.save(); c.translate(330,30); c.scale(k,k); path(c,[(-150,-60),(0,-110),(170,-60),(150,40),(20,60),(-110,90)]); fs(c,h('b04a3a'),10); txt(c,'LIVER',10,-16,70,(1,1,1),'a','m',7); c.restore()
@sc(b_clinic)
def f_fatal(G,t,d): crew(G,t,(-430,430),'sad' if t<cue('With',d) else 'happy',180,1.0); a=cue('almost',d); b=cue('With',d); stamp(G,'ALMOST ALWAYS FATAL',0,-90,t-a) if t<b else stamp(G,'MOST SURVIVE',0,-90,t-b-.1,h('2f9a4a'))
def f_sub(G,t,d): G.burst('6a3fd0'); G.put(mo,-430,100,1.35,mood='happy',look=(.7,.1),talk=.5+.5*math.sin(t*15)); e=t-cue('subscribe',d); c=G.c; k=back((t-.2)/.3) if t>.2 else 0; q=1-.1*math.exp(-((e-.1)/.08)**2); c.save(); c.translate(370,0); c.scale(max(.01,k*q),max(.01,k*q)); rrect(c,-330,-95,660,190,95); fs(c,h('e8262e') if e<.1 else h('5a6070'),12); txt(c,'SUBSCRIBE' if e<.1 else 'SUBSCRIBED',0,4,110,(1,1,1),'a','m',0); c.restore()
# ---------- 6 kissing bug
@sc(bedroom,(1,1.1),pan=0)
def k_name(G,t,d): F(G,kiss,0,40,1.35,lips=1); G.pop('MWAH',400,-260,t-cue('cute',d),150,h('ff7aa0'))
@sc(bedroom,(1,1.25),(-150,40),0)
def k_face(G,t,d): F(G,bed,0,100,1.15); a=cue('bites',d); F(G,kiss,lerp(-900,-330,ss(t/max(.6,a))),lerp(-300,60,ss(t/max(.6,a))),.34,rot=2.2); G.pop('ON THE FACE',250,-280,t-cue('face',d),140,RED)
def k_poo(G,t,d): G.burst('ffb43d'); G.cam(lerp(1,1.1,ss(t/d))); F(G,kiss,-300,20,1.3,lips=0); a=cue('poos',d); c=G.c; [ell(c,300+q*56,210-abs(q)*0,60-abs(q)*8,46,f=h('7a4a20'),lw=9) for q in (-1,1,0)] if t>a else 0; ell(c,300,150,52,44,f=h('8a5628'),lw=9) if t>a else 0; ell(c,300,96,30,28,f=h('9a6234'),lw=9) if t>a else 0; G.pop('IT POOS',300,-190,t-a,190,(1,1,1))
def k_rub(G,t,d): react('sick' if 0 else 'scared','NOOO','8a5628',220,'rub')(G,t,d)
def k_heart(G,t,d): G.burst('b02a4a'); F(G,heart_,0,20,2.0); a=cue('years',d); G.pop('YEARS LATER',0,-370,t-a,140,YEL); c=G.c; e=t-cue('heart',d); line(c,[(-60,-200),(20,-80),(-50,0),(30,90),(-20,200)],OL,18,False) if e>0 else 0
@sc(b_vill)
def k_seven(G,t,d): crew(G,t,(-640,-220,220,640),'happy',180,.85); G.pop('7 MILLION PEOPLE',0,-360,t-cue('seven',d),130,YEL); [G.pop('?',x+90,-130,t-cue('know',d),130,YEL) for x in (-640,-220,220,640)]
def k_est(G,t,d): G.paper(); c=G.c; F(G,mo,-500,110,1.1,mood='happy',talk=.5+.5*math.sin(t*14)); a=cue('Eight',d); b=cue('more',d); G.count(300,-190,8000,'a year (Our World in Data)',t-a,h('7a5ad8'),'{:,.0f}',170); G.count(300,130,10000,'a year (World Health Org.)',t-b,h('d0355a'),'{:,.0f}+',170)
# ---------- 5 snail
@sc(b_pond,(1,1.12))
def n_look(G,t,d): F(G,snail_,0,130,1.5); [G.pop(w,x,-330,t-cue(k,d),110,YEL) for w,k,x in (('NO TEETH?','bite',-430),('NO CHASE','chase',430))] if 0 else None; G.cross('BITES',-430,-300,t-cue('bite',d)); G.cross('CHASES',430,-300,t-cue('chase',d))
def n_paddle(G,t,d): G.place('b_pond',b_pond,0); G.cam(lerp(1,1.15,ss(t/d)),0,40); F(G,kid,0,70,1.2,mood='happy'); c=G.c; c.rectangle(-1400,250,2800,500); fs(c,(.2,.6,.72,.72),7); F(G,snail_,-600,330,.5); G.pop('SPLASH',400,-160,t-cue('water',d),130)
def n_larv(G,t,d):
    G.burst('1f6a8a'); F(G,snail_,-520,70,1.15); r=random.Random(8); a=cue('hundreds',d)
    for i in range(46):
        q=(t-a+.4-i*.03)
        if q>0: larva(G.c,lerp(-330,r.uniform(-200,980),eo(q/1.1))+20*math.sin(t*2+i),lerp(60,r.uniform(-400,400),eo(q/1.1)),t,.8)
    G.pop('HUNDREDS A DAY',300,-350,t-a,120,YEL)
def n_skin(G,t,d):
    G.burst('2ea89a'); c=G.c; c.rectangle(100,-600,1200,1300); fs(c,h('f1c39b'),14); c.rectangle(190,-600,1100,1300); fs(c,h('ffb0a8'),0); a=cue('skin',d); txt(c,'SKIN',0,-390,0.1,OL) if 0 else None
    for i in range(7): y=-330+i*110; u=cl((t-.2-i*.1)/max(.5,a)); larva(c,lerp(-900-i*40,60+260*ss((t-a+.2)/1.2)+i%3*60,ss(u)),y,t,1.3)
    G.pop('STRAIGHT THROUGH',-420,-330 if 0 else 0,t-a,96,YEL)
@sc(b_clinic)
def n_dmg(G,t,d): F(G,kid2,-460,170,1.1,mood='sad'); [G.pop(w.upper(),330,y,t-cue(w,d),130,q) for w,y,q in (('liver',-240,YEL),('kidneys',-60,(1,1,1)),('bladder',120,RED))]
def n_vs(G,t,d):
    G.paper(); c=G.c; a=cue('fourteen',d); b=cue('six',d); u=ss((t-a)/.8); rrect(c,-560,300-500*u,320,max(1,500*u),14); fs(c,h('2ea89a'),11); F(G,snail_,-400,250,.55); G.pop('14,000',-400,300-500*u-70,t-a-.2,130,h('2ea89a')); e=t-b; 
    if e>0: rrect(c,240,297,320,4,2); fs(c,RED,8); F(G,shark,370,210,.3); G.pop('ABOUT 6',400,60,e-.1,130,RED)
def n_gary(G,t,d): G.place('b_pond',b_pond,0); G.cam(1.05); F(G,gary,280,60,1.1); F(G,snail_,lerp(-700,-250,t/d),130,1.0); G.pop('MOVE, GARY',-380,-280,t-1.0,110,YEL)
# ---------- 4 dog
@sc(b_street,(1,1.1))
def d_no(G,t,d): F(G,dog,-40,130,1.4,mood='sad'); G.pop('SORRY',330,-320,t-.3,150,YEL)
def d_rab(G,t,d): G.burst('3a5a9a'); F(G,dog,-420,130,1.1,mood='sad',tongue=0); virus(G.c,380,60,t); G.pop('RABIES',380,-250,t-cue('rabies',d),190,RED)
def d_pct(G,t,d): G.paper(); a=cue('ninety',d); u=ss((t-a+.2)/.8); c=G.c; c.new_path(); c.move_to(-300,-20); c.arc(-300,-20,290,-math.pi/2,-math.pi/2+2*math.pi*.99*max(.01,u)); c.close_path(); fs(c,h('3f8fe0'),12); F(G,dog,-320,10,.62); G.count(420,-80,99*u,'of human cases, from dogs',t-a,h('3f8fe0'),'{:.0f}%',260)
@sc(b_night,(1,1.12))
def d_fatal(G,t,d): crew(G,t,(-430,430),'sad',170,1.0); stamp(G,'NEARLY ALWAYS FATAL',0,-270,t-cue('nearly',d))
@sc(b_clinic)
def d_shot(G,t,d): F(G,kid,430,170,1.1,mood='happy'); a=cue('vaccine',d); F(G,syringe,-260,40,1.25,u=ss((t-a)/.9)); G.pop('IN TIME',-260,-260,t-cue('time',d),150,h('6fd84a'))
def d_wash(G,t,d): G.burst('3f8fe0'); F(G,soap,-380,90,1.5); big(G,'15 MINUTES','THEN A DOCTOR. FAST.',t-cue('fifteen',d),300,-130,150)
@sc(b_street,(1,1.12))
def d_ok(G,t,d): F(G,dog,-80,130,1.35,mood='happy'); c=G.c; e=t-cue('biscuit',d); 
def d_bis(G,t,d):
    d_ok(G,t,d); e=t-cue('biscuit',d); c=G.c
    if e>-.2: u=cl((e+.2)/.45); c.save(); c.translate(lerp(1100,300,eo(u)),lerp(-300,10,u)); c.rotate(6*(1-u)); rrect(c,-60,-20,120,40,12); fs(c,h('e0b070'),8); [ell(c,sx*62,sy*22,28,f=h('e0b070'),lw=8) for sx in (-1,1) for sy in (-1,1)]; rrect(c,-58,-16,116,32,8); fs(c,h('e0b070'),0); c.restore()
    G.pop('VACCINATED = GOOD BOY',0,-330,t-cue('vaccinated',d),110,YEL)
# ---------- 3 snake
@sc(b_jungle,(1,1.15))
def c_five(G,t,d): F(G,cobra,-330,110,1.1); big(G,'EVERY 5 MINUTES','ONE PERSON',t-cue('five',d),380,-180,110)
@sc(b_farm,(1,1.12))
def c_want(G,t,d): F(G,cobra,-420,120,.95,jaw=0); F(G,guy,430,140,1.05,mood='happy'); G.pop('TOO BIG TO EAT',0,-320,t-cue('big',d),130,YEL)
@sc(b_farm,(1.05,1.25),(0,60))
def c_step(G,t,d): a=cue('step',d); F(G,guy,lerp(-700,40,ss(t/max(.5,a))),60,1.0,mood='happy' if t<a else 'shock'); F(G,cobra,330,230,.55,jaw=.8); G.pop('WHOOPS',-430,-300,t-a,150,RED)
@sc(b_farm)
def c_far(G,t,d): a=cue('hours',d); c=G.c; F(G,guy,-650,150,.85,mood='sad'); [line(c,[(-480+i*110,240),(-420+i*110,240)],(1,1,1),14) for i in range(int(8*cl(t/1.5)))]; rrect(c,480,-60,300,290,14); fs(c,(1,1,1),11); [rrect(c,*q,6) or fs(c,h('e8404a'),0) for q in ((610,-20,40,130),(565,25,130,40))]; G.pop('HOURS AWAY',0,-300,t-a,150,RED)
def c_horse(G,t,d): G.burst('4a9a5a'); F(G,horse,-330,110,1.1); a=cue('horses',d); G.pop('HORSES',-330,-370,t-a,150,YEL); F(G,syringe,440,-20,.85,u=.2); G.pop('ANTIVENOM',440,170,t-.5,100)
def c_life(G,t,d): G.burst('ffb43d'); F(G,horse,-300,110,1.15); F(G,guy,450,150,1.05,mood='happy'); stamp(G,'HERO',-60,-330,t-cue('horse',d)-.1,h('2f9a4a'))
def c_gary(G,t,d): G.place('b_jungle',b_jungle,0); G.cam(1.05); F(G,cobra,-360,100,1.0,jaw=.9 if t<.8 else .3); F(G,gary,360,80,1.1); G.pop('CHIPPED A FANG',-330,-370 if 0 else 330,t-.9,96,YEL); G.pop('CLINK',100,-250,t-.7,130)
# ---------- 2 human
@sc(b_dark,(1,1.15))
def u_clue(G,t,d): G.cross('VENOM',-520,-230,t-cue('venom',d)); G.cross('CLAWS',0,-60,t-cue('claws',d)); G.cross('BIG TEETH',470,110,t-cue('teeth',d))
@sc(b_street,(1,1.2),(0,20))
def u_near(G,t,d): c=G.c; c.push_group(); [F(G,guy,x,150,.95) for x in (-560,0,560)]; g=c.pop_group(); src(c,h('140f24')); c.mask(g); [G.pop('?',x,20,t-.2-i*.15,150,YEL) for i,x in enumerate((-560,0,560))]
def u_us(G,t,d): a=cue('us',d); G.burst('ff8a3a'); G.shake(t-a,14); crew(G,t,(-560,0,560),'happy',140,1.1); G.pop("IT'S US",0,-340,t-a,230,(1,1,1))
@sc(b_night,(1,1.1))
def u_num(G,t,d): crew(G,t,(-620,620),'sad',170,.95); big(G,'600,000','PEOPLE A YEAR',t-cue('six',d),0,-150,230); 
def u_know(G,t,d): G.burst('5a4a8a'); G.put(mo,0,120,1.4,mood='smug' if t<cue('better',d) else 'scared',look=(0,.3)); G.pop('AWKWARD',0,-370,t-cue('better',d),150,YEL)
# ---------- 1 mosquito
@sc(b_dark,(1,1.2))
def q_rice(G,t,d): F(G,grain,0,0,1.8,rot=.1*math.sin(t*2)); G.pop('LIGHTER THAN RICE',0,-280,t-cue('rice',d),140,YEL)
@sc(bedroom,(1,1.18),(-60,40),0)
def q_bed(G,t,d): src(G.c,(.02,.0,.12,.45)); G.c.paint(); F(G,bed,0,100,1.1); a=cue('bedroom',d); c=G.c; x,y=lerp(700,220,t/d)+60*math.sin(t*5),-200+50*math.cos(t*7); ell(c,x,y,17,f=YEL,lw=6); [ell(c,x+60*(i+1)+20*math.sin(t*5-i),y+22*math.cos(t*7-i),7,f=(1,1,1,.8),lw=0) for i in range(9)]
def q_rev(G,t,d): a=cue('mosquito',d); G.burst('d0355a' if t>a else '1a1030'); G.shake(t-a,18); (F(G,mosq,20,60,1.45*back((t-a)/.3)),G.pop('MOSQUITO',0,-390 if 0 else 330,t-a-.15,150,YEL)) if t>a else txt(G.c,'?',0,-20,460,(1,1,1),'a','m',16)
@sc(b_night,(1,1.1))
def q_num(G,t,d): F(G,mosq,-560,130,.75); a=cue('Seven',d); u=ss((t-a)/1.); G.count(250,-190,760000*u,'PEOPLE A YEAR',t-a+.05,YEL,'{:,.0f}',230,True); G.pop('2,000 A DAY',250,170,t-cue('two',d),140,RED)
@sc(b_night,(1,1.12))
def q_fem(G,t,d): F(G,mosq,-380,150,.8,full=1); F(G,mosq,450,110,.62,flip=1); G.pop('SHE BITES',-380,-370,t-cue('females',d),120,h('ff7aa0')); G.pop('HE EATS NECTAR',450,-300,t-cue('males',d),84,h('8ad0ff'))
def q_eggs(G,t,d): G.burst('b02a4a'); F(G,mosq,-250,60,1.15,full=ss(t/(d*.7))); [egg(G.c,470+(i%5-2)*60,60+i//5*50,24) for i in range(15) if t>cue('eggs',d)-.1+i*.03]; G.pop('FOR HER EGGS',430,-160,t-cue('eggs',d),110,YEL)
def q_carry(G,t,d): G.burst('5a2a6a'); G.cam(lerp(1,1.12,ss(t/d))); F(G,mosq,-330,60,1.05); G.put(bugs.toxo,430,60,1.0); G.pop('MALARIA',430,-240,t-cue('Malaria',d),180,RED)
@sc(b_vill)
def q_kids(G,t,d): crew(G,t,(-520,0,520),'sad',180,.72); G.pop('MOSTLY UNDER FIVE',0,-270,t-cue('five',d),130,YEL)
def q_most(G,t,d):
    G.paper(); a=cue('few',d)
    for i in range(33): x,y=-850+i%11*170,-300+i//11*210; bad=i==16; F(G,mosq,x,y,.19*(1.25 if bad and t>a else 1)); ell(G.c,x,y+4,92,f=None,lw=13,ol=RED) if bad and t>a else 0
    G.pop('3,500 KINDS',0,330,t-cue('three',d),110,YEL)
@sc(b_night,(1,1.15))
def q_breath(G,t,d): F(G,guy,-480,150,1.05,mood='shock'); c=G.c; [ell(c,-370+u*820,60-30*math.sin(u*9+i),26+50*u,20+30*u,f=(1,1,1,.4*(1-u)),lw=0) for i in range(8) for u in [((t*.35+i/8)%1)]]; F(G,mosq,lerp(620,360,t/d),20+30*math.sin(t*4),.7,flip=1); G.pop('YOUR BREATH',0,-330,t-cue('breath',d),150,YEL)
def q_gary(G,t,d):
    G.place('g_garden',g_garden,0); G.cam(1.05); F(G,gary,300,60,1.2); x=lerp(-900,-190,ss(t/.8)); F(G,mosq,x-(30*math.sin(t*22) if .85<t<1.3 else 0),-60,.95); G.pop('BOINK',90,-330,t-.85,150,YEL); G.pop("CAN'T DRINK POTTERY",0,330,t-1.4,90)
@sc(b_night,(1,1.08))
def e_net(G,t,d): F(G,bed,0,130,.72); F(G,net,0,100,1.15); F(G,mosq,640,-120,.42,flip=1); G.pop('A NET',-560,-300,t-cue('nets',d),150,YEL)
@sc(b_vill)
def e_saved(G,t,d): crew(G,t,(-700,-350,0,350,700),'happy',190,.8); a=cue('fourteen',d); big(G,'14 MILLION','LIVES SAVED SINCE 2000',t-a,0,-340,170,h('6fd84a'))
def e_teeth(G,t,d):
    G.burst('ffb43d'); [F(G,f,x,70,s) for f,x,s in ((lion,-620,1.15),(shark,0,.6),(bear,620,1.25))]; G.pop("WE FEAR THESE",0,-350,t-.2,140)
@sc(b_dark,(1,1.25))
def e_small(G,t,d): F(G,mosq,20,60,lerp(.25,1.1,ss(t/d))); G.pop('WE SHOULD FEAR THIS',0,-320,t-cue('swat',d) if 0 else t-.5,120,RED)
def o_board(G,t,d): G.board([(x[0],x[1],x[2].replace('about ',''))+x[3:] for x in STOPS],t+3,False); k=[5,2,8,4,6,1,9][int(max(0,t-.3)/.45)%7]; rrect(G.c,-744+(k%5)*372-150,-285+(k//5)*400-150,300,300,24); fs(G.c,None,20,RED)
def o_end(G,t,d):
    G.burst('123a6a'); c=G.c; G.put(mo,-600,120,1.05,mood='happy',look=(.6,0),talk=(.5+.5*math.sin(t*14)) if t<d-6 else 0); G.put(gary,-300,200,.5); k=back((t-.5)/.4)
    c.save(); c.translate(330,-40); c.scale(k,k); rrect(c,-440,-250,880,500,26); fs(c,(0,0,0,.35),12,YEL); c.restore(); G.pop('WATCH NEXT',330,-360,t-.8,92,YEL)
D='dive'
SCRIPT=[
("This snail kills more people than sharks, lions, bears, wolves, and crocodiles. Put together.",h_snail,'chaos',{'sfx':[(None,.05,'whoosh2',.7),('sharks',0,'pop',.7),('lions',0,'pop',.7),('bears',0,'pop',.7),('wolves',0,'pop',.7),('crocodiles',0,'pop',.7),('Put',0,'boom',1)]}),
("So does this worm.",h_worm,'chaos',{'sfx':[(None,.15,'womp',.6)]}),
("And this very good boy? Even worse.",h_dog,'tense',{'gap':.3,'sfx':[('Even',0,'boom',.9)]}),
("Sharks don't even make the list. They kill about six people a year.",h_shark,'tense',{'sfx':[('make',0,'crack',.8),('six',0,'pop',.8)]}),
("These are the ten deadliest animals on Earth. And every one of them kills thousands of people, every single year.",h_board,'fight',{}),
("As for number one? Before this video ends, it will have killed again.",h_one,'ominous',{'sfx':[('killed',0,'boom',.9),(None,.2,'heart',.6)]}),
("I'm Mo. And I'm bringing Gary. He's a garden gnome, so nothing on this list can hurt him. Probably.",h_gary,'warm',{'gap':.3,'sfx':[('Gary',.12,'boom',.7),('Probably',0,'womp',.7)]}),
("Number ten. The tapeworm.",D,'ominous',{'n':0}),
("The pork tapeworm can grow up to seven metres long. That's longer than most cars.",t_long,'tense',{'sfx':[('seven',0,'riser',.6)]}),
("And it lives inside a person. Completely rent free.",t_live,'warm',{'gap':.3,'sfx':[('rent',0,'womp',.7)]}),
("But the big worm isn't the dangerous part. It's the eggs.",t_eggs,'ominous',{'sfx':[('eggs',0,'boom',.8)]}),
("If you swallow those by accident, the babies can end up in your brain. And that can cause fits, and even death.",t_brain,'tense',{'sfx':[('brain',0,'boom',.8),('fits',0,'crack',.6)]}),
("Two thousand people a year die this way. So wash your hands, and cook your pork.",t_wash,'warm',{'sfx':[('wash',0,'splash',.6)]}),
("Number nine. The scorpion.",D,'tense',{'n':1}),
("There are more than two thousand, seven hundred kinds of scorpion.",s_meet,'tense',{'sfx':[('two',0,'pop',.8)]}),
("Only about a hundred of them can seriously hurt you. The trick is knowing which.",s_few,'warm',{'gap':.3,'sfx':[('hundred',0,'boom',.8)]}),
("They sting more than a million people every year. Three thousand don't survive.",s_sting,'ominous',{'sfx':[('sting',0,'crack',.8),('million',0,'pop',.8)]}),
("Children are in the most danger. A smaller body, means a stronger dose.",s_kids,'calm',{}),
("Oh, and under ultraviolet light, they glow. Scientists still aren't sure why.",s_glow,'warm',{'sfx':[('glow',0,'shimmer',1)]}),
("Try it on Gary.",s_gary,'fight',{'gap':1.2,'sfx':[(None,.7,'clink',1),(None,1.15,'womp',.6)]}),
("Number eight. The roundworm.",D,'ominous',{'n':2}),
("It lives in your gut, and it can grow longer than a school ruler.",r_ruler,'tense',{'sfx':[('ruler',0,'pop',.9)]}),
("People catch it by swallowing eggs, from dirty soil or unwashed food.",r_how,'calm',{'sfx':[('eggs',0,'pop',.7)]}),
("Then it goes on a trip. It hatches in your gut, travels to your lungs, you cough it up, and you swallow it again.",r_trip,'chaos',{'sfx':[('lungs',0,'whoosh2',.6),('cough',0,'pop',.8),('swallow',0,'womp',.8)]}),
("It started in the gut. It just wanted to go on holiday.",r_back,'warm',{'gap':.3,'sfx':[('holiday',0,'bell',.6)]}),
("One female can lay two hundred thousand eggs. In a single day.",r_lay,'tense',{'sfx':[('two',0,'riser',.6),('single',0,'boom',.6)]}),
("If there are too many worms, they can block the gut completely. That's how it kills around four thousand people a year.",r_block,'ominous',{'sfx':[('block',0,'boom',.9)]}),
("And the sad part? One cheap pill can get rid of it.",r_pill,'calm',{'sfx':[('cheap',0,'shimmer',.7)]}),
("Number seven. The sandfly.",D,'tense',{'n':3}),
("It's about three millimetres long. You could lose one on your fingertip.",f_size,'calm',{'sfx':[('three',0,'pop',.7)]}),
("And you won't hear it coming, because it's almost silent.",f_quiet,'ominous',{'gap':.4,'sfx':[]}),
("Its bite can pass on a tiny parasite, that gets into your blood.",f_par,'tense',{'sfx':[('parasite',0,'boom',.6)]}),
("In the worst cases, your liver starts to swell up, and your body slowly stops fighting back.",f_org,'ominous',{'sfx':[('swell',0,'riser',.6)]}),
("Without treatment, that's almost always fatal. With treatment, most people live. But around five thousand a year don't get it in time.",f_fatal,'tense',{'sfx':[('almost',0,'crack',.8),('With',0,'shimmer',.7)]}),
("Quick one. If you like learning weird things like this, subscribe. It's free, and it doesn't bite.",f_sub,'warm',{'gap':.2,'sfx':[('subscribe',0,'bell',.8)]}),
("Number six. The kissing bug.",D,'ominous',{'n':4}),
("It sounds cute. It is not cute.",k_name,'warm',{'gap':.2,'sfx':[('cute',0,'shimmer',.6)]}),
("It comes out at night, and it bites you while you sleep. Often on the face.",k_face,'ominous',{'sfx':[('bites',0,'crack',.6),('face',0,'boom',.8)]}),
("Then, right next to the bite, it poos.",k_poo,'warm',{'gap':.4,'sfx':[('poos',0,'womp',1)]}),
("You wake up itchy, and you rub it in. And the germs in there, get into you.",k_rub,'chaos',{'sfx':[('rub',0,'boom',.8)]}),
("It can hide in your body for years. Then, it can damage your heart.",k_heart,'tense',{'sfx':[('years',0,'heart',.8),('heart',0,'crack',.9)]}),
("About seven million people have it. And lots of them don't know.",k_seven,'ominous',{'sfx':[('seven',0,'pop',.7),('know',0,'boom',.6)]}),
("How many does it kill? Eight thousand a year. Or more than ten. It's really hard to count. So every number in this video, is a best estimate.",k_est,'calm',{'sfx':[('Eight',0,'pop',.7),('more',0,'pop',.7)]}),
("Number five. The freshwater snail.",D,'tense',{'n':5}),
("It doesn't bite. It doesn't chase you. It's a snail.",n_look,'warm',{'gap':.3,'sfx':[('bite',0,'pop',.7),('chase',0,'pop',.7)]}),
("All you have to do, is stand in the water.",n_paddle,'ominous',{'sfx':[('water',0,'splash',.8)]}),
("Because some of these snails are full of baby worms. And hundreds of them swim out, every day.",n_larv,'chaos',{'sfx':[('hundreds',0,'riser',.7)]}),
("They find a person. And they go straight through the skin.",n_skin,'tense',{'gap':.3,'sfx':[('skin',0,'boom',.9)]}),
("Over the years, they can wreck your liver, your kidneys, and your bladder.",n_dmg,'ominous',{'sfx':[('liver',0,'pop',.7),('kidneys',0,'pop',.7),('bladder',0,'pop',.7)]}),
("It kills around fourteen thousand people a year. Sharks? About six.",n_vs,'tense',{'gap':.4,'sfx':[('fourteen',0,'riser',.6),('six',0,'womp',.8)]}),
("Gary. It's right behind you.",n_gary,'calm',{'gap':1.0,'sfx':[(None,1.0,'womp',.6)]}),
("Number four. The dog.",D,'ominous',{'n':6}),
("I know. I'm sorry. I didn't want to say it either.",d_no,'calm',{'gap':.2,'sfx':[('sorry',0,'womp',.6)]}),
("But it's not really the dog. It's a virus called rabies.",d_rab,'tense',{'sfx':[('rabies',0,'boom',.9)]}),
("Up to ninety-nine percent of the people who catch it, get it from a dog.",d_pct,'tense',{'sfx':[('ninety',0,'riser',.5)]}),
("And once you start to feel ill, it's nearly always fatal. That's around forty thousand people a year.",d_fatal,'ominous',{'sfx':[('nearly',0,'crack',.9)]}),
("But here's the good news. If you get the vaccine in time, even after the bite, it can stop it.",d_shot,'warm',{'sfx':[('vaccine',0,'shimmer',.8),('time',0,'bell',.6)]}),
("So if you're ever bitten somewhere with rabies, wash it with soap for fifteen minutes. Then get to a doctor, fast.",d_wash,'tense',{'sfx':[('fifteen',0,'pop',.9)]}),
("And if your dog is vaccinated, he's a very good boy. Give him a biscuit.",d_bis,'warm',{'gap':.7,'sfx':[('vaccinated',0,'shimmer',.7),('biscuit',.2,'pop',.9)]}),
("Number three. The snake.",D,'tense',{'n':7}),
("Snakes kill around a hundred thousand people a year. That's about one, every five minutes.",c_five,'ominous',{'sfx':[('five',0,'boom',.9)]}),
("But a snake doesn't want to eat you. You're far too big. It just wants to be left alone.",c_want,'calm',{'sfx':[('big',0,'pop',.7)]}),
("Most bites happen by accident. Someone's working in a field, and they step in the wrong place.",c_step,'tense',{'sfx':[('step',0,'crack',.9)]}),
("There is a medicine for it. But the nearest hospital can be hours away.",c_far,'ominous',{'sfx':[('hours',0,'boom',.6)]}),
("And do you know how we make that medicine? Horses.",c_horse,'warm',{'gap':.4,'sfx':[('Horses',0,'shimmer',.8)]}),
("You give a horse a tiny, safe bit of venom. Its blood learns to fight it. Then, that can save a person. So thank you, horse.",c_life,'warm',{'gap':.2,'sfx':[]}),
("Gary, be nice.",c_gary,'fight',{'gap':1.2,'sfx':[(None,.7,'clink',1),(None,.95,'womp',.6)]}),
("Number two.",D,'ominous',{'n':8}),
("It has no venom. It has no claws. It doesn't even have big teeth.",u_clue,'tense',{'sfx':[('venom',0,'pop',.7),('claws',0,'pop',.7),('teeth',0,'pop',.7)]}),
("But there are probably some on your street, right now.",u_near,'ominous',{'gap':.3,'sfx':[('street',0,'heart',.7)]}),
("It's us.",u_us,'tense',{'gap':1.1,'sfx':[('us',0,'boom',1.1)]}),
("People kill around six hundred thousand other people a year, in wars and in violence.",u_num,'ominous',{'sfx':[('six',0,'boom',.7)]}),
("And we're the only animal on this list, that knows better.",u_know,'calm',{'gap':.6,'sfx':[('better',0,'womp',.5)]}),
("And now, number one. The deadliest animal on Earth.",D,'ominous',{'n':9,'mystery':1}),
("It weighs less than a grain of rice.",q_rice,'tense',{'sfx':[('rice',0,'pop',.7)]}),
("There's a good chance it's been in your bedroom.",q_bed,'ominous',{'gap':.4,'sfx':[('bedroom',0,'heart',.8)]}),
("And you've probably killed one yourself. It's the mosquito.",q_rev,'tense',{'gap':1.0,'sfx':[(None,.2,'riser',.8),('mosquito',0,'boom',1.1)]}),
("Seven hundred and sixty thousand people a year. That's about two thousand people, every single day.",q_num,'fight',{'sfx':[('Seven',0,'riser',.6),('two',0,'boom',.9)]}),
("Only the females bite. The males just drink nectar, and mind their own business.",q_fem,'warm',{'sfx':[('females',0,'pop',.7),('males',0,'pop',.7)]}),
("She isn't even hungry. She needs your blood to make her eggs.",q_eggs,'tense',{'sfx':[('eggs',0,'pop',.8)]}),
("But the bite isn't what kills. It's what she's carrying. Malaria is the worst of all.",q_carry,'ominous',{'sfx':[('Malaria',0,'boom',1)]}),
("And most of the people it kills, are children under five.",q_kids,'calm',{'gap':.4,'sfx':[]}),
("There are about three and a half thousand kinds of mosquito. And only a few of them spread disease to us.",q_most,'tense',{'sfx':[('few',0,'pop',.9)]}),
("She can find you in the dark, by smelling your breath.",q_breath,'ominous',{'sfx':[('breath',0,'whoosh2',.6)]}),
("She can't find Gary.",q_gary,'warm',{'gap':1.7,'sfx':[(None,.85,'clink',1),(None,.95,'womp',.7)]}),
("But we are fighting back. With nets, sprays, medicines, and now vaccines.",e_net,'warm',{'sfx':[('nets',0,'shimmer',.8)]}),
("Since the year two thousand, that's saved around fourteen million lives.",e_saved,'warm',{'gap':.4,'sfx':[('fourteen',0,'bell',.9)]}),
("So we're scared of teeth, and claws, and fins.",e_teeth,'warm',{}),
("But the deadliest animal in the world, is one you can squash with a newspaper.",e_small,'ominous',{'gap':.5,'sfx':[('squash',0,'crack',.9)]}),
("Which one surprised you the most? Tell me in the comments.",o_board,'warm',{}),
("And if you want to see parasites that take over minds, subscribe, and watch this one next.",o_end,'warm',{'gap':6.0}),
]
REVEAL=next(i for i,x in enumerate(SCRIPT) if x[1] is q_rev)+1
_u=next(i for i,x in enumerate(SCRIPT) if x[1] is u_clue); HIDE=(_u,_u+1)
if __name__=='__main__': main(globals())
