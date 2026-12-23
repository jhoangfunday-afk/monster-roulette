"""There's a T. rex in my kitchen. STORY sequel to prehistoric.py. One night, ten ideas. Secret: her baby hides in PEEKS shots."""
import os
os.environ.setdefault('LF_OUT','/home/claude/rex')
from explain import *
import planets as PL
from planets import stamp,streak,bubbles,sc
from space import gary,g_space
from town import *
import bugs
from prehistoric import F,subbtn,zap,car
V='am_fenrir'; SPEED=1.09; TITLE='A T Rex Got Into My Kitchen'
CASTS={}; LAB=lambda st:st[2]; MLAB='7:50 am'; DIVEMIN=2.3
STOPS=[(0,'STAND STILL','1:00 am','3fb8c8',1),(0,'HIDE','1:30 am','ff9a3a',1.5),(0,'LOCK THE DOOR','2:00 am','6a7bff',2),(0,'RUN','2:45 am','ff5da2',2.75),(0,'DRIVE','3:20 am','ffb03a',3.33),(0,'CLIMB','4:00 am','5b4fd8',4),(0,'FEED IT','4:45 am','2ea89a',4.75),(0,'TRIP IT UP','5:30 am','8fd06a',5.5),(0,'GIVE UP','7:30 am','b04a7a',7.5),(0,'GIVE HIM BACK','7:50 am','ffd23e',7.83)]
HUD0=7; CHIPEND=4; PEEKS=8
NUM=[('two hundred kilos','200 kilos'),('two thousand','2,000'),('Twelve metres','12 metres'),('twelve miles','12 miles'),('thirteen times','13 times')]
SAY=[('T. rex','tee rex')]
def peek(G,x,y,s,cut=-10,**k):
    """the baby, only its head above the line y"""
    c=G.c; c.save(); c.translate(x,y+26*s*max(0,math.sin(G.t*1.7))); c.scale(s,s); c.rectangle(-260,-300,520,300+cut); c.clip(); baby(c,G.t,body=0); c.restore()
def duo(G,x,y,s=.8,mood='scared',look=(.8,-.2),gx=190,hat_=1,**k): G.put(mo,x,y,s,mood=mood,look=look,**k); F(G,gary,x+gx*s*1.25,y+22*s,s*.72,hat=hat_)
def DIVE(G,ST,n,t,d,myst):
    G.place('space',g_space,0); c=G.c; r=random.Random(3); [txt(c,'Z' if i%3 else '?',r.uniform(-900,900),((r.uniform(-600,600)-t*80)%1200)-600,r.uniform(40,120),(1,1,1,.10)) for i in range(16)]
    a=ST[n-1][4] if n else .5; b=ST[n][4]; G.put(clock,-590,-190,.95,hr=lerp(a,b,ss(t/.8)),sun=1); G.put(mo,-590,240,.85,mood='scared' if n>6 else 'wow' if n%2 else 'happy',look=(.8,-.2)); k=back((t-.12)/.3)
    if t>.12: c.save(); c.translate(330,-40+0*t); c.scale(k,k); note(c,n+1,ST[n][1].replace('LOCK THE DOOR','LOCK THE|DOOR').replace('STAND STILL','STAND|STILL').replace('TRIP IT UP','TRIP IT|UP').replace('GIVE UP','GIVE|UP').replace('FEED IT','FEED|IT'),myst); c.restore()
def rings(G,x,y,col=(.7,.85,1),n=4,sp=420): [ell(G.c,x,y,60+((G.t*sp+i*900/n)%900),None,f=None,lw=13,ol=tuple(col)+(.7*(1-((G.t*sp+i*900/n)%900)/900),)) for i in range(n)]
@sc(kitchen,(1.0,1.14),(120,-20),0)
def h_kit(G,t,d): a=cue('kitchen',d); G.shake(t-.15,26); F(G,rex,lerp(1500,1010,eo(t/.35)),130,1.85,flip=1,jaw=.25+.75*abs(math.sin(t*3.4))); duo(G,-560,190,.95); G.pop('IN MY KITCHEN',-330,-440,t-a,120,YEL)
def h_size(G,t,d):
    G.paper(); a,b,e=cue('Twelve',d),cue('elephant',d),cue('Gary',d); c=G.c; F(G,rex,-120,-60,1.25,jaw=.2,mood='curious',walk=0)
    if t>a: u=eo((t-a)/.4); line(c,[(-700,290),(-700+870*u,290)],RED,14,False); [line(c,[(x,262),(x,318)],RED,14,False) for x in (-700,)+((170,) if u>.98 else ())]; G.pop('12 METRES',-265,350,t-a-.2,84,YEL)
    if t>b-.1: F(G,eleph,560,140,.66*back((t-b+.1)/.3)); G.pop('SAME WEIGHT',560,-110,t-b,72,YEL)
    G.pop('SMELLS GARY',640,-430,t-e,110,RED)
@sc(b_shed,(1.0,1.18),(200,20),0)
def h_door(G,t,d):
    b=cue('door',d); G.put(wash,230,20,.95,on=.4,shut=0,num='...',inside=lambda c:(c.scale(.5,.5),c.translate(-60,60),src(c,(.1,.12,.25)),c.paint(),baby(c,t,body=0),src(c,(.05,.06,.16,.72)),c.paint())) # PEEK 1
    G.put(mo,-470,130,1.05,mood='yuck' if t>b-.2 else 'happy',look=(.8,0)); G.pop('OPEN!',-60,-330,t-b,120,RED)
@sc(st_dawn,(1.0,1.12),(0,-40),20)
def h_sun(G,t,d): b=cue('forever',d); G.put(clock,-420,-80,1.25,hr=lerp(.2,8,ss(t/(d*.6))),sun=1); F(G,rex,420,60,.95,flip=1,mood='curious',jaw=0); G.pop('STUCK HERE FOREVER',0,-430,t-b,100,RED)
@sc(st_night,(1.0,1.1),(0,0),40)
def h_night(G,t,d): F(G,rex,lerp(-900,-100,t/d),60,1.15,jaw=.3); peek(G,610,190,.42); bin_(G.c,610,330,1.05); [txt(G.c,'Z',x+20*math.sin(t*2+i),-430-60*((t*.5+i*.3)%1),40+40*((t*.5+i*.3)%1),(1,1,1,1-((t*.5+i*.3)%1))) for i,x in enumerate((-600,-200,200,600))] # PEEK 2
def h_ten(G,t,d):
    G.paper(); a,b=cue('ten',d),cue('Nine',d); c=G.c; rrect(c,-420,-440,840,840,16); fs(c,h('fff6c8'),11)
    for i in range(10): y=-370+i*78; line(c,[(-250,y+6),(-250+[460,300,520,240,320,400,360,480,330,420][i],y+6)],(.25,.25,.4),20); txt(c,str(i+1),-330,y,58,OL); (line(c,[(-370,y+10),(330,y-6)],RED,13) if i<9 and t>b+i*.07 else 0)
    ell(c,-60,336,390,48,f=None,lw=12,ol=h('3fae4a')) if t>b+.8 else 0; G.put(mo,680,170,.9,mood='smug' if t<b else 'yuck',look=(-.8,0))
def h_wrong(G,t,d): G.burst('6a3fd0'); a=cue('wrong',d); G.put(mo,0,110,1.5,mood='happy' if t<a else 'wow',look=(0,0)); G.pop('ALL WRONG',0,-400,t-a,150,RED)
# 1 still
def a_film(G,t,d):
    G.place('cine',lambda c:(src(c,h('14101e')),c.paint(),rrect(c,-640,-440,1280,680,10),fs(c,h('b8c8d8'),16,h('3a3448')),[(ell(c,x,480,110,130,f=h('0a0810'),lw=0)) for x in range(-900,1000,260)]),0); F(G,rex,-240,60,.85,jaw=.2,mood='curious',walk=0); c=G.c; c.save(); c.translate(360,150); [line(c,[(s*14,0),(s*24,80)],OL,16) for s in (-1,1)]; line(c,[(0,-90),(0,0)],OL,18); [line(c,[(0,-70),(s*46,-20)],OL,14) for s in (-1,1)]; ell(c,0,-124,36,f=(1,1,1),lw=11); c.restore(); G.pop("DON'T MOVE",0,-340,t-cue('move',d),110,YEL)
def a_wrong(G,t,d): G.burst('c0304a'); G.pop('NOPE',0,-40,t-.05,330,YEL)
def a_eye(G,t,d):
    G.burst('4f8a3c'); a,b=cue('hawk',d),cue('thirteen',d); c=G.c; eye(c,-380,-60,240,h('ffb020'),(.4*math.sin(t*2.4),.1*math.sin(t*3)),.08,.42,15,skin=h('7fae5a'),slit=True)
    if t<b-.3: (F(G,eagle,430,40,.75*back((t-a+.1)/.3),sp=5) if t>a-.1 else 0); G.pop('BEATS A HAWK',330,330,t-a,96,YEL)
    else: G.pop('13x',420,-90,t-b,280,YEL); G.pop('SHARPER THAN YOU',400,150,t-b-.3,84)
@sc(kitchen,(1.0,1.0),(0,0),0)
def a_stare(G,t,d): b=cue('good',d); F(G,rex,880,190,1.6,flip=1,jaw=0,mood='curious',head=.12); peek(G,-800,-50,.42); duo(G,-440,200,.85,mood='scared',look=(.9,-.3)); G.pop('PROFESSIONAL',-300,-380,t-b,96,YEL) # PEEK 3
# 2 hide
@sc(cupboard,(1.0,1.15),(0,20),0)
def b_cup(G,t,d): q=4*math.sin(t*40); duo(G,-120+q,130,1.15); G.pop('SHHH',0,-330,t-.3,110)
def b_boom(G,t,d):
    G.burst('2a3f8a'); a=cue('roar',d); b=cue('boom',d); rings(G,-140,-100) if t>b-.1 else 0; F(G,rex,-380,190,1.5,jaw=0,mood='curious',walk=0); (G.cross('ROAR',500,-240,t-a) if t<b-.2 else G.pop('BOOOOM',480,-200,t-b,170,YEL))
def b_croc(G,t,d): G.paper(); a=cue('crocodiles',d); rings(G,200,-20,(.25,.5,.9)); F(G,deino,-120,60,1.15,jaw=0); G.pop('MOUTH SHUT',0,-370,t-cue('mouths',d),110,YEL)
@sc(kitchen,(1.0,1.2),(-160,20),0)
def b_smell(G,t,d):
    a=cue('smell',d); c=G.c; peek(G,-330,-368,.42); rrect(c,-560,-370,440,620,10); fs(c,h('8a5a3a'),12); [rrect(c,-540+i*205,-345,192,570,6) or fs(c,h('a06a44'),8) for i in (0,1)]; [ell(c,x,-60,11,f=YEL,lw=5) for x in (-368,-312)]; F(G,rex,640,190,1.45,flip=1,jaw=0,mood='curious',head=.1); [line(c,[(-130+u*330,-120+i*60+14*math.sin(u*9-t*6)) for u in [k/8 for k in range(9)]],h('8fd06a')+(.8,),13) for i in range(3)] if t>a-.2 else 0; G.pop('SNIFF',60,-340,t-a,110,LIM) # PEEK 4
# 3 lock
@sc(hall,(1.0,1.0),(0,0),0)
def c_lock(G,t,d): door(G.c); [(rrect(G.c,150+70*(i%2),-300+i*90,130,60,10),fs(G.c,h('ffc928'),8),ell(G.c,215+70*(i%2),-270+i*90,12,f=OL,lw=0)) for i in range(6) if t>.3+i*.14]; duo(G,-430,170,.95,mood='smug',look=(.8,0)); G.pop('SAFE.',-430,-330,t-1.1,120,LIM)
def c_bite(G,t,d):
    G.burst('8a3a6a'); a=cue('elephant',d); e=t-a-.25; y=lerp(-900,-40,ss((e+.3)/.3)); G.shake(e,26); c=G.c; q=ss(e/.08); c.save(); c.translate(0,330); c.scale(1+.25*q,1-.55*q); rrect(c,-330,-200,660,200,50); fs(c,h('ffb03a'),11); rrect(c,-390,-250,130,250,40); fs(c,h('ff9a2e'),11); rrect(c,260,-250,130,250,40); fs(c,h('ff9a2e'),11); c.restore(); F(G,mo,0,20,.8,mood='happy' if t<a else 'scared') if e<0 else [line(c,[(s*330,300),(s*460,250)],h('8b4fe0'),46) for s in (-1,1)]; F(G,eleph,0,y+60*q,1.0); G.pop('BITE FORCE',-600,-330,t-.3,96,YEL)
@sc(hall,(1.0,1.0),(0,0),0)
def c_crunch(G,t,d): a=cue('second',d); e=t-a; c=G.c; (door(c) if e<0 else ([rrect(c,150+random.Random(i).uniform(-260,460)*min(1,.4+e),260+random.Random(i+9).uniform(-60,120),90,30,5) or fs(c,h('c0503a'),7) for i in range(12)],F(G,rex,560,230,1.35,flip=1,jaw=.6*abs(math.sin(t*5))))); G.shake(e,34); duo(G,-520,170,.95,mood='scared' if e>0 else 'smug'); G.pop('CRUNCH',-240,-330,e,170,YEL)
# 4 run
def d_run(G,t,d): G.place('st_night',st_night,-200+t*220); streak(G.c,t,3.14,1500,14,(1,1,1,.25),200,6); F(G,rex,-420,40,1.2,jaw=.7,head=.05); F(G,mo,430,190-34*abs(math.sin(t*11)),.72,mood='scared',look=(-.8,0)); F(G,gary,430,60-34*abs(math.sin(t*11)),.42,rot=1.5); G.pop('RUN!',430,-250,t-.1,150,RED)
def d_bone(G,t,d):
    G.paper(); a=cue('broken',d); b=cue("couldn't",d) if "couldn't" in CUR['t'] else .5; c=G.c; q=ss((t-a)/.15); G.shake(t-a,18)
    for s in (0,1): c.save(); c.translate(-330+(24*q if s else 0),0); c.rotate((-.22 if s else .16)*q); c.rectangle(-300,-460 if s==0 else 0,600,460); c.clip(); rrect(c,-52,-330,104,660,40); fs(c,h('efe0c0'),12); [ell(c,z*56,y,64,56,f=h('efe0c0'),lw=12) for z in (-1,1) for y in (-340,340)]; rrect(c,-46,-330,92,660,36); fs(c,h('efe0c0'),0); c.restore()
    F(G,rex,330,40,.95,jaw=0,mood='sad' if t>a else 'curious'); G.pop('SNAP',-330,-10,t-a,120,RED)
def d_mph(G,t,d): G.place('st_night',st_night,-200+t*90); a=cue('twelve',d); F(G,rex,-480,60,1.1,jaw=.2,mood='curious'); G.count(400,-90,12*ss((t-a)/.5),'MILES AN HOUR',t-a+.1,YEL,'{:.0f}',330,light=True)
def d_race(G,t,d):
    G.place('track',lambda c:(src(c,h('4f9a44')),c.paint(),c.rectangle(-1300,-260,2600,620),fs(c,h('c8553a'),9),[line(c,[(-1300,y),(1300,y)],(1,1,1),9,False) for y in (-55,150)]),0); a=cue('tired',d); u=t/d; x=lerp(-500,520,ss(t/a)) if t<a else 520; F(G,rex,lerp(-700,150,u),-150,.62,jaw=.4); F(G,mo,x,210-(26*abs(math.sin(t*12)) if t<a else 0),.62,mood='smug' if t<a else 'yuck',look=(-.8,0)); G.pop('YOU MIGHT WIN',0,-430,t-.4 if t<a else 0,96,LIM); G.pop('...FOR A BIT',0,-430,t-a,96,RED)
def d_cta(G,t,d): a=cue('subscribe',d); b=cue('quicker',d); G.burst('5b4fd8'); duo(G,-600,140,.95,mood='happy'); subbtn(G,300,-70,t-.15,t-a-.15,.95); G.pop('EASIER THAN RUNNING',260,170,t-b,80,YEL)
# 5 drive
@sc(st_night,(1.0,1.15),(0,40),0)
def e_car(G,t,d): b=cue('lesson',d); q=6*math.sin(t*50) if t<b else 0; c=G.c; F(G,mo,-60+q,90,.5,mood='happy' if t<b else 'yuck',look=(.6,0)); F(G,gary,70+q,110,.3); car(c,q,210,1.9,'ffd23e'); F(G,mo,-60+q,60,.42,mood='happy' if t<b else 'yuck',look=(.6,0),arms=False,feet=False); F(G,gary,90+q,96,.27); G.pop('CAN YOU DRIVE?',0,-300,t-.3 if t<b else 0,100); G.pop('NOPE',0,-300,t-b,150,RED)
@sc(st_night,(1.05,1.35),(60,60),0)
def e_sniff(G,t,d): F(G,rex,620,100,1.35,flip=1,jaw=0,mood='curious',head=.45+.04*math.sin(t*7)); car(G.c,-120,250,1.8,'ffd23e'); F(G,mo,-180,130,.36,mood='scared',look=(.4,-.8),arms=False,feet=False); F(G,gary,-40,150,.25); peek(G,-420,215,.30); G.pop('SNIFF SNIFF',-240,-260,t-cue('sniffed',d),100,LIM) # PEEK 5 behind the boot
@sc(st_night,(1.0,1.1),(0,0),20)
def e_odd(G,t,d): F(G,rex,lerp(250,900,t/d),40,1.05,jaw=0,mood='curious'); car(G.c,-420,280,1.3,'ffd23e'); G.put(mo,-120,200,.8,mood='wow',look=(.8,0)); G.pop('ODD.',-420,-60,t-cue('odd',d),140,YEL)
# 6 climb
@sc(bedroom,(1.0,1.0),(0,0),0)
def f_win(G,t,d):
    a=cue('look',d); c=G.c; c.save(); c.rectangle(-50,-410,800,540); c.clip(); (F(G,rhead,lerp(1500,600,eo((t-a+.5)/.4)),0,2.5,flip=1,mood='curious',look=(.4,.1),jaw=0) if t>a-.5 else 0); c.restore(); line(c,[(350,-420),(350,140)],h('e8e0d0'),18,False); line(c,[(-60,-140),(760,-140)],h('e8e0d0'),18,False); duo(G,-560,90,.75,mood='wow' if t>a-.2 else 'smug',look=(.9,-.1)); G.pop('UPSTAIRS',-500,-330,t-.3 if t<a else 0,96); G.pop('HELLO.',-500,-330,t-a,130,YEL)
@sc(st_night,(1.0,1.15),(0,0),0)
def f_tree(G,t,d): a=cue('snack',d); c=G.c; G.put(tree,330,60,1.15); F(G,mo,290,-330,.5,mood='scared',look=(-.8,.6)); F(G,gary,430,-320,.32); F(G,rex,-300,60,1.15,jaw=.5*abs(math.sin(t*4)),mood='curious',head=-.1); G.pop('SNACK ON A STICK',-300,-400,t-a,96,YEL)
def f_look(G,t,d):
    a=cue('every',d); u=ss((t-.4)/(d-.6)); G.place('st_night',st_night,lerp(-60,60,u)); c=G.c; x=lerp(-700,360,u); peek(G,-684-lerp(-60,60,u)+0,-216,.27,cut=-10); F(G,rex,x,70,1.05,jaw=0,mood='sad' if t>a else 'curious',head=.1*math.sin(t*5)); G.pop('LOOKING FOR WHAT?',250,-430,t-a-.5,92,YEL) # PEEK 6 upstairs window
# 7 feed
def g_burg(G,t,d):
    G.burst('ffb03a'); a=cue('two hundred',d); b=cue('two thousand',d); r=random.Random(2); c=G.c
    if t>b-.2: [ (c.save(),c.translate(r.uniform(-920,920),lerp(-900,r.uniform(-300,430),eo((t-b+.2-i*.012)/.4))),c.scale(.62,.62),path(c,[(-90,-6),(-70,-64),(0,-84),(70,-64),(90,-6)]),fs(c,h('e8a04a'),9),rrect(c,-96,-10,192,20,9),fs(c,h('6fbf4a'),5),rrect(c,-90,8,180,28,12),fs(c,h('7a4028'),7),rrect(c,-88,34,176,32,14),fs(c,h('e8a04a'),8),c.restore()) for i in range(46)]
    if t<a: F(G,rex,-120,90,1.35,jaw=.35+.3*math.sin(t*4),mood='curious',walk=0); G.pop('HUNGRY?',520,-60,t-.25,120,YEL)
    (G.count(0,-60,200*ss((t-a)/.5),'KILOS IN ONE BITE',t-a+.1,YEL,'{:.0f}',320,light=True) if t<b-.2 else G.pop('2,000 BURGERS',0,-60,t-b,170,YEL))
@sc(kitchen,(1.0,1.2),(-260,0),0)
def g_frid(G,t,d): b=cue('empty',d); G.put(fridge,-160,-20,1.05); G.put(mo,-640,150,.95,mood='happy' if t<b else 'wow',look=(.8,0)); G.pop('EMPTY?!',240,-330,t-b,130,RED)
@sc(kitchen,(1.0,1.0),(0,0),0)
def g_who(G,t,d):
    b=cue('Gary',d); c=G.c; peek(G,-740,-52,.52); c.save(); c.translate(-660,-70); c.rotate(.5); c.scale(.6,.6); saus(c,3); c.restore(); duo(G,-280,170,1.05,mood='smug',look=(.8,0),gx=250); G.pop("WASN'T ME",-420,-400,t-.4 if t<b else 0,92); G.pop('SUSPICIOUS',120,-330,t-b,104,YEL) # PEEK 7 with the sausages
# 8 trip
def h_rope(G,t,d): G.place('st_night',st_night,0); c=G.c; F(G,rex,lerp(-800,-430,t/d),50,1.15,jaw=.1,mood='curious'); y=lerp(40,0,ss(t/.5)); line(c,[(0,240+y),(260,226+y+8*math.sin(t*9)),(600,250+y)],h('e8c890'),16); lamp(c,-60,330,1.05); peek(G,190,176,.40); bin_(c,190,340,.95); duo(G,640,190,.72,mood='smug',look=(-.8,0),gx=-150); G.pop('GOTCHA',330,-330,t-cue('work',d),110,LIM) # PEEK 8
def h_arms(G,t,d): G.burst('8fae3a'); a=cue('arms',d); G.cam(lerp(1,1.5,ss(t/1)),90*ss(t),10*ss(t)); F(G,rex,-80,130,1.35,jaw=0,mood='curious',walk=0); G.pop('TINY ARMS',330,170,t-a,100,YEL)
def h_kill(G,t,d): G.place('dkr',lambda c:(src(c,rad(0,0,1000,h('4a1a2a'),h('10060c'))),c.paint()),0); a=cue('kill',d); F(G,rex,0,120,1.1,rot=1.1*ss((t-.5)/(a-.4)),jaw=.3,mood='sad') if t<a else G.pop('IT COULD KILL IT',0,-40,t-a,150,RED)
@sc(st_night,(1.05,1.25),(300,40),0)
def h_drop(G,t,d): b=cue('Nobody',d); c=G.c; line(c,[(120,330),(260,352),(420,338),(520,350)],h('e8c890'),16); G.put(mo,360,170,1.0,mood='yuck' if t<b else 'happy',look=(-.8,.3)); F(G,gary,590,190,.7); G.pop('NOT TONIGHT',330,-250,t-b,110,LIM)
# 9 give up
@sc(st_dawn,(1.0,1.1),(0,0),14)
def i_dawn(G,t,d): a=cue('minutes',d); duo(G,-420,190,1.0,mood='yuck',look=(.6,-.3)); G.put(clock,420,-120,1.1,hr=7.5,sun=1); G.pop('30 MINUTES LEFT',420,190,t-a,84,RED)
@sc(st_dawn,(1.05,1.25),(0,20),0)
def i_sit(G,t,d): b=cue('noise',d); rings(G,150,-160,(.6,.7,1)) if t>b-.1 else 0; F(G,rex,-60,60,1.35,sit=1,jaw=0,mood='sad',head=.18)
@sc(st_dawn,(1.0,1.12),(0,0),0)
def i_ans(G,t,d): a=cue('answered',d); F(G,rex,-300,60,1.35,sit=1,jaw=0,mood='curious' if t>a else 'sad',look=(.9,-.2)); G.pop('squeak?',360,-190,t-a-.15,110,PNK)
@sc(st_dawn,(1.0,1.6),(0,-90),0)
def i_hat(G,t,d):
    a=cue('hat',d); q=.14*math.sin(t*26)*(1 if t>.3 else 0); F(G,bald,0,140,1.5); c=G.c; c.save(); c.translate(0,-10); c.rotate(q); c.translate(21,-196); c.scale(1.5,1.5); hat(c,t); c.restore(); [line(c,[(s*(210+18*i),-300+i*70),(s*(260+18*i),-330+i*70)],YEL,13,False) for s in (-1,1) for i in range(3)] if t>.4 else 0
# 10
@sc(st_dawn,(1.0,1.18),(0,-90),0)
def j_rev(G,t,d):
    a=cue('baby',d); e=t-.15; F(G,bald,0,250,1.25); c=G.c; F(G,baby,0,-30+30*(1-back(e/.35)),1.05,mood='happy',jaw=1 if t>a else 0); c.save(); y=-300*eo(e/.6); c.translate(18-420*eo(e/.8),30+y+500*max(0,e-.5)**2); c.rotate(-2*eo(e)); c.scale(1.25,1.25); hat(c,t) if e<2 else 0; c.restore(); G.flash=max(0,.8-e*4) if e>0 else 0; G.pop("IT'S A BABY",0,-440,t-a,130,YEL)
def j_cat(G,t,d): G.paper(); a=cue('cat',d); F(G,baby,-380,20,1.35*back((t-.1)/.3)); (F(G,bugs.cat,380,40,1.0*back((t-a+.1)/.3)) if t>a-.1 else 0); G.pop('SAME SIZE',0,-370,t-a,110,YEL)
@sc(b_shed,(1.0,1.15),(150,0),0)
def j_first(G,t,d): G.put(wash,230,20,.95,on=.4,shut=0,num='...'); u=ss(t/1.1); F(G,baby,lerp(230,-330,u),lerp(60,220,u)-120*math.sin(math.pi*u),.72); G.pop('OUT FIRST',-330,-200,t-cue('first',d),110,YEL)
def j_mont(G,t,d):
    G.paper(); 
    for w,x,s in (('sausages',-600,'SAUSAGES'),('smell',0,'GARY'),('window',600,'WINDOWS')):
        e=t-cue(w,d)
        if e>0:
            c=G.c; k=back(e/.3); c.save(); c.translate(x,-30); c.scale(k,k); rrect(c,-250,-250,500,500,20); fs(c,h({'S':'ffb03a','G':'8fd06a','W':'5b6ad8'}[s[0]]),13); c.save(); rrect(c,-250,-250,500,500,20); c.clip()
            if s[0]=='S': c.save(); c.translate(-10,40); c.scale(.95,.95); saus(c,3); c.restore(); c.save(); c.translate(120,60); c.scale(-.8,.8); baby(c,t,jaw=1); c.restore()
            elif s[0]=='G': c.save(); c.translate(-60,50); c.scale(.8,.8); gary(c,t); c.restore(); [line(c,[(60+u*180,-60+i*50+12*math.sin(u*9-t*6)) for u in [k_/6 for k_ in range(7)]],h('3f7a3a'),12) for i in range(3)]
            else: c.save(); c.translate(0,350); c.scale(1.1,1.1); house(c,0,1,0,1.); c.restore(); c.save(); c.translate(-92,-46); c.scale(.4,.4); c.rectangle(-250,-300,500,290); c.clip(); baby(c,t,body=0); c.restore()
            c.restore(); rrect(c,-250,-250,500,500,20); fs(c,None,13); c.restore(); G.pop(s,x,290,e,84,YEL)
@sc(st_dawn,(1.0,1.2),(0,20),0)
def j_never(G,t,d): b=cue('looking',d); F(G,rex,-330,70,1.35,jaw=0,mood='sad' if t<b+.8 else 'curious',look=(.9,.2),head=.12); F(G,baby,430,200,.72,mood='happy',jaw=1 if t>b else 0); (G.cross('HUNTING US',540,-430,t-cue('hunting',d)) if t<b-.4 else G.pop('LOOKING FOR HIM',540,-430,t-b,96,PNK))
def j_know(G,t,d):
    a,b=cue('birds',d),cue('crocodiles',d); G.burst('2ea89a')
    if t<a-.2: F(G,rex,-60,130,1.25,jaw=0,mood='curious'); G.pop('NOT PROVEN',520,-440,t-cue('sure',d),96,YEL)
    else:
        (F(G,eagle,-480,-40,.85*back((t-a+.2)/.3),sp=2),[F(G,baby,-560+i*150,290,.26,mood='sleep') for i in (0,1)][:0]); G.pop('BIRDS',-480,280,t-a,96,YEL)
        if t>b-.1: F(G,deino,430,40,.78*back((t-b+.1)/.3),flip=1,jaw=0); [F(G,deino,300+i*150,190,.17,flip=1,jaw=0) for i in range(3)]; G.pop('CROCODILES',430,280,t-b,96,YEL)
@sc(st_dawn,(1.0,1.25),(60,0),0)
def j_give(G,t,d):
    a=cue('back',d); u=ss((t-.3)/1.1); F(G,rex,-420,60,1.4,jaw=0,mood='love' if t>a+.1 else 'curious',look=(.8,.6),head=.42*u); F(G,baby,lerp(380,130,u),200,.72,mood='happy' if t<a else 'sleep'); G.put(mo,490,180,.8,mood='love',look=(-.8,0)); F(G,bald,650,210,.5)
    if t>a: [(lambda q:(c:=G.c,c.save(),c.translate(60+math.sin(i*2.1+t)*180,40-q*380),c.scale(.24*(1.2-q),.24*(1.2-q)),path(c,[(0,200),(-190,10),(-150,-150),(-50,-160),(0,-80),(50,-160),(150,-150),(190,10)]),fs(c,h('ff5a7a'),16),c.restore()))((t*.5+i*.17)%1) for i in range(6)]
@sc(b_shed,(1.0,1.15),(150,0),0)
def j_wash(G,t,d):
    a=cue('four',d); u=ss((t-.5)/(a-.3)); G.put(wash,230,20,.95,on=1,shut=0,num=str(max(4,int(12-8*u)))); c=G.c
    if u<1: k=1-.93*u; F(G,rex,lerp(-420,230,u),lerp(40,80,u),1.25*k,jaw=0,mood='love',rot=6.28*u*u); F(G,baby,lerp(-300,230,u),lerp(-330,60,u),.5*k,rot=6.28*u*u)
    G.flash=max(0,.7-(t-a)*3) if t>a else 0; G.pop('4 SECONDS LEFT',-420,-330,t-a,104,RED)
@sc(st_day,(1.0,1.1),(0,0),14)
def j_morn(G,t,d): c=G.c; b=cue('believed',d); path(c,[(-60,130),(-40,-60),(-90,-190),(0,-260),(70,-240),(160,-280),(200,-60),(170,130)],k=14); fs(c,h('1a1a2a'),10); [rrect(c,random.Random(i).uniform(-160,260),170+random.Random(i+5).uniform(0,120),80,36,6) or fs(c,h('b86a50'),7) for i in range(12)]; duo(G,-520,190,.95,mood='happy',look=(.3,0)); [line(c,[(q,320),(q+70,300)],(0,0,0,.35),40) for q in (330,560,790)]; G.pop('NOBODY',430,-330,t-b,130,YEL)
def j_count(G,t,d): G.burst('6a3fd0'); a=cue('eight',d); b=cue('spot',d); F(G,baby,-420,60,1.7,jaw=1 if t>b else 0); (G.count(400,-90,8,'TIMES',t-a+.05,YEL,'{:.0f}',380,light=True) if t<b-.1 else G.pop('DID YOU SPOT HIM?',340,-40,t-b,100,YEL))
@sc(b_shed,(1.0,1.6),(230,60),0)
def j_drip(G,t,d):
    a=cue('dripping',d); b=cue('sea',d); G.put(wash,230,20,.95,on=.25,num='...',inside=lambda c:(src(c,lin(0,-60,0,170,h('3fb4e0'),h('0a2a5a'))),c.rectangle(-200,-60+10*math.sin(t*5),400,400),c.fill(),path(c,[(-90+60*math.sin(t*1.4),0),(-10+60*math.sin(t*1.4),-120),(50+60*math.sin(t*1.4),0)]),fs(c,h('5a6a80'),8)) if t>b-.2 else None); [ell(G.c,120+i*70,240+((t*380+i*130)%240),10,16,f=h('6fc6ff'),lw=5) for i in range(4)]; ell(G.c,230,480,330*ss(t/2),40*ss(t/2),f=h('4fa8e0')+(.8,),lw=6); G.pop('UH OH',-230,-250,t-b,130,RED)
def o_sub(G,t,d): G.burst('1f5fa0'); a=cue('Subscribe',d); G.put(mo,-600,130,1.0,mood='wow',look=(.8,0)); subbtn(G,280,-60,t-.02,t-a-.2,1.0); F(G,shark,lerp(1500,-100,ss((t-1)/(d-1))),330,.8,jaw=.6,flip=1) if t>1 else 0
def o_end(G,t,d):
    G.burst('123a6a'); c=G.c; G.put(mo,-600,120,1.05,mood='happy',look=(.6,0),talk=(.5+.5*math.sin(t*14)) if t<d-6 else 0); G.put(gary,-300,200,.5); k=back((t-.4)/.4); c.save(); c.translate(330,-40); c.scale(k,k); rrect(c,-440,-250,880,500,26); fs(c,(0,0,0,.35),12,YEL); c.restore(); G.pop('WATCH NEXT',330,-360,t-.7,92,YEL)
D='dive'
SCRIPT=[
("There is a Tyrannosaurus rex, in my kitchen.",h_kit,'chaos',{'sfx':[(None,.1,'boom',1.1),('kitchen',0,'growl',.9)]}),
("Twelve metres long. As heavy as an elephant. And it can smell Gary.",h_size,'tense',{'sfx':[('Twelve',.2,'pop',.8),('elephant',0,'boom',.7),('Gary',0,'womp',.7)]}),
("I built a time machine, out of a washing machine. And I left the door open.",h_door,'warm',{'sfx':[('door',0,'womp',.9)]}),
("At sunrise, it switches itself off. And whatever's still out here, stays here. Forever.",h_sun,'ominous',{'sfx':[('forever',0,'boom',.9)]}),
("So I've got one night, to get a T. rex back into a washing machine, while the whole town's asleep.",h_night,'tense',{'sfx':[(None,.6,'boom',.5),(None,1.6,'boom',.5)]}),
("I've got ten ideas. Nine of them are terrible.",h_ten,'warm',{'gap':.7,'sfx':[('Nine',0,'crack',.7)]}),
("And I'm about to find out, I've got this whole thing wrong.",h_wrong,'ominous',{'gap':.3,'sfx':[('wrong',0,'boom',.8)]}),
("Idea one. Stand still.",D,'tense',{'n':0}),
("You've seen the film. If you don't move, it can't see you.",a_film,'tense',{'sfx':[('move',0,'pop',.8)]}),
("Rubbish.",a_wrong,'warm',{'gap':.3,'sfx':[(None,.05,'boom',1)]}),
("T. rex could probably see better than a hawk. One scientist worked out, its eyes may have been up to thirteen times sharper than yours.",a_eye,'ominous',{'sfx':[('hawk',0,'pop',.8),('thirteen',0,'boom',.8)]}),
("So it can definitely see us. Although Gary is very good at this.",a_stare,'tense',{'gap':.7,'sfx':[(None,.3,'heart',.9),('good',0,'womp',.7)]}),
("Idea two. Hide.",D,'tense',{'n':1}),
("Okay. Cupboard. Nobody breathe.",b_cup,'ominous',{'gap':.4,'sfx':[(None,.4,'heart',1),(None,1.5,'heart',1)]}),
("And then we heard it. Not a roar. A boom.",b_boom,'ominous',{'gap':.5,'sfx':[('boom',0,'rumble',1.1),('boom',.05,'boom',.7)]}),
("Scientists think big dinosaurs mostly made noises with their mouths shut. A bit like crocodiles do.",b_croc,'tense',{'sfx':[('crocodiles',0,'rumble',.8)]}),
("And it doesn't matter where you hide. It had one of the best noses of any dinosaur. It could smell us, through the door.",b_smell,'ominous',{'gap':.3,'sfx':[('smell',0,'whoosh2',.7)]}),
("Idea three. Lock the door.",D,'tense',{'n':2}),
("Right. We went next door, and I used every lock they had.",c_lock,'warm',{'sfx':[(None,.3,'clink',.8),(None,.6,'clink',.8),(None,.9,'clink',.8)]}),
("The trouble is, a T. rex could bite down about as hard as an elephant sitting on you.",c_bite,'chaos',{'gap':.6,'sfx':[('elephant',.25,'boom',1.1)]}),
("The door lasted, one second.",c_crunch,'chaos',{'gap':.7,'sfx':[('second',0,'crack',1.1),('second',.05,'boom',1)]}),
("Idea four. Run!",D,'chaos',{'n':3}),
("Go, go, go! Gary doesn't have knees, so I'm carrying him.",d_run,'chaos',{'sfx':[(None,.2,'boom',.6),(None,.9,'boom',.6),(None,1.6,'boom',.6)]}),
("But here's some good news. It was so heavy, that one study found running could have broken its own legs.",d_bone,'warm',{'gap':.3,'sfx':[('broken',0,'crack',1)]}),
("So its top speed, was only around twelve miles an hour.",d_mph,'tense',{'sfx':[('twelve',0,'pop',.9)]}),
("If you sprinted, you could probably beat it. Until you got tired.",d_race,'fight',{'gap':.4,'sfx':[('tired',0,'womp',.9)]}),
("If you want Gary to survive the night, subscribe. It's quicker than running.",d_cta,'warm',{'gap':.2,'sfx':[('subscribe',.15,'pop',1),('subscribe',.25,'bell',1)]}),
("Idea five. Drive.",D,'tense',{'n':4}),
("Get in the car! It can't catch a car. There's just one problem. I've never had a driving lesson.",e_car,'chaos',{'gap':.4,'sfx':[(None,.2,'boom',.5),('lesson',0,'womp',.9)]}),
("It could have bitten straight through the roof. But it didn't. It just, sniffed it.",e_sniff,'ominous',{'gap':.6,'sfx':[(None,.4,'heart',1),(None,1.8,'heart',1),('sniffed',0,'whoosh2',.6)]}),
("And then it walked away. That's odd.",e_odd,'ominous',{'gap':.4,'sfx':[('odd',0,'pop',.8)]}),
("Idea six. Climb.",D,'tense',{'n':5}),
("We'll be safe upstairs. Except its hips alone, were four metres off the ground. So it could look straight in.",f_win,'ominous',{'gap':.4,'sfx':[('look',-.3,'boom',.9)]}),
("And if you climb a tree, you're just a snack on a stick.",f_tree,'warm',{'sfx':[('snack',0,'pop',.9)]}),
("But it didn't eat us. It went down the whole street, looking in every window. One, by one.",f_look,'ominous',{'gap':.4,'sfx':[('every',0,'boom',.5)]}),
("Idea seven. Feed it.",D,'tense',{'n':6}),
("Maybe it's just hungry. A T. rex could eat about two hundred kilos of meat, in one bite. That's around two thousand burgers.",g_burg,'chaos',{'sfx':[('two hundred',0,'boom',.7),('two thousand',0,'pop',1)]}),
("I've got sausages! Wait. The fridge is empty.",g_frid,'warm',{'gap':.4,'sfx':[('empty',0,'boom',.8)]}),
("Somebody's eaten every single one. It wasn't me. And Gary says, it wasn't him.",g_who,'tense',{'gap':.6,'sfx':[('Gary',0,'womp',.7)]}),
("Idea eight. Trip it up.",D,'ominous',{'n':7}),
("Now, this one would actually work.",h_rope,'fight',{'gap':.4,'sfx':[('work',0,'bell',.6)]}),
("Because a T. rex couldn't catch itself, with arms like that.",h_arms,'warm',{'sfx':[('arms',0,'pop',.8)]}),
("And scientists think, that if one fell over at a run, the fall could kill it.",h_kill,'ominous',{'gap':.5,'sfx':[('kill',0,'boom',1)]}),
("So I put the rope down. Nobody's getting hurt tonight.",h_drop,'calm',{'gap':.5}),
("Idea nine. Give up.",D,'calm',{'n':8}),
("That was it. I was out of ideas. The sun was coming up. And we had thirty minutes left.",i_dawn,'calm',{'sfx':[('minutes',0,'heart',1)]}),
("And then the T. rex sat down, in the middle of the road. And it made that noise again. Only this time, it sounded sad.",i_sit,'calm',{'gap':.8,'sfx':[('noise',0,'rumble',1),('sad',.4,'rumble',.8)]}),
("And something answered.",i_ans,'calm',{'gap':1.3,'sfx':[('answered',.15,'beep',.9),('answered',.6,'beep',.7)]}),
("It came from Gary's hat.",i_hat,'tense',{'gap':1.0,'sfx':[('hat',.2,'beep',.9),('hat',.6,'beep',.8)]}),
("Idea ten.",D,'tense',{'n':9,'mystery':1}),
("It's a baby. It's a baby T. rex!",j_rev,'warm',{'gap':1.1,'sfx':[(None,.1,'pop',1.1),('baby',0,'shimmer',1)]}),
("When they hatched, they were only about the size of a small cat.",j_cat,'warm',{'sfx':[('cat',0,'pop',.9)]}),
("He must have come through the door first. And he'd been following us, all night.",j_first,'tense',{'sfx':[('first',0,'pop',.8)]}),
("That's who ate the sausages. That's why Gary smelled so interesting. That's why she checked every window.",j_mont,'tense',{'sfx':[('sausages',0,'pop',1),('smell',0,'pop',1),('window',0,'pop',1)]}),
("She was never hunting us. She was looking for him.",j_never,'calm',{'gap':1.0,'sfx':[('looking',0,'shimmer',.8)]}),
("Nobody knows for sure, if T. rex looked after its babies. But its closest living relatives do. That's birds, and crocodiles.",j_know,'calm',{'sfx':[('birds',0,'pop',.8),('crocodiles',0,'pop',.8)]}),
("So idea ten, was to give him back.",j_give,'warm',{'gap':1.9,'sfx':[('back',0,'shimmer',1),('back',.4,'bell',.7)]}),
("And then, very carefully, she squeezed into my washing machine. With four seconds to go.",j_wash,'fight',{'gap':.7,'sfx':[(None,1.0,'riser',.9),('four',0,'boom',1)]}),
("The sun came up. The whole town woke up. And nobody believed a word of it.",j_morn,'warm',{'gap':.4,'sfx':[('believed',0,'womp',.7)]}),
("By the way. That baby was hiding in this video, eight times, before we found him. Did you spot him?",j_count,'tense',{'gap':.7,'sfx':[('eight',0,'bell',.9),('spot',0,'pop',.9)]}),
("There's just one more thing. The washing machine is dripping. And it's sea water.",j_drip,'ominous',{'gap':1.0,'sfx':[('dripping',0,'splash',.7),('sea',.2,'rumble',1)]}),
("Subscribe, before I open that door. And tell me how many babies you found.",o_sub,'fight',{'gap':.2,'sfx':[('Subscribe',.2,'pop',1),('Subscribe',.3,'bell',1)]}),
("If you missed how this mess started, it's this one. Gary would like you to know, it was all my fault.",o_end,'warm',{'gap':6.0}),
]
REVEAL=[i for i,x in enumerate(SCRIPT) if x[1] is j_give][0]+1
if __name__=='__main__': main(globals())
