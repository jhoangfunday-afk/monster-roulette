"""Every Prehistoric Monster Explained. STORY episode: Gary is lost in time, Mo has ten jumps to get him back."""
import os
os.environ.setdefault('LF_OUT','/home/claude/prehist')
from explain import *
import planets as PL
from planets import stamp,streak,bubbles,sc
from space import gary,g_space,planet
from beasts import *
V='am_fenrir'; SPEED=1.09; TITLE='Every Prehistoric Monster Explained'
CASTS=CASTB; LAB=lambda st:st[2]; MLAB='??? years ago'
STOPS=[('eagle',"HAAST'S EAGLE",'600 years ago','3fb8c8',.8),('sloth','MEGATHERIUM','12,000 years ago','ff9a3a',.8),('shark','MEGALODON','4 million years ago','6a7bff',.7),('boa','TITANOBOA','58 million years ago','ff5da2',.8),('trex','T. REX','66 million years ago','ffb03a',.7),
 ('quetz','QUETZALCOATLUS','68 million years ago','5b4fd8',.72),('deino','DEINOSUCHUS','75 million years ago','2ea89a',.6),('arthro','ARTHROPLEURA','326 million years ago','8fd06a',.62),('dunk','DUNKLEOSTEUS','360 million years ago','b04a7a',.66),('whale','BLUE WHALE','right now','ffd23e',.55)]
TILEKW=dict(shark=dict(jaw=.6),trex=dict(jaw=.7),deino=dict(jaw=.7),dunk=dict(jaw=.6)); TILEOFF=dict(deino=(80,0),quetz=(0,40),trex=(20,0))
PL_={'eagle':b_nz,'sloth':b_pampa,'boa':b_jungle,'trex':b_cret,'quetz':b_sky,'deino':b_swamp,'arthro':b_carb}
HUD0=8; CHIPEND=5
NUM=[('two hundred and seventy-six','276'),('three hundred and twenty-six million','326 million'),('Three hundred and twenty-six million','326 million'),('Three hundred and sixty million','360 million'),('Fifty-eight million','58 million'),('Sixty-six million','66 million'),('Seventy-five million','75 million'),('Six hundred years','600 years'),('Twelve thousand','12,000'),('twenty eighteen','2018'),('two hundred kilos','200 kilos'),('fifty kilos','50 kilos'),('Four million','4 million')]
SAY=[("Haast's","Hahst's"),('Titanoboa','Tie-tan-oh-boa'),('Quetzalcoatlus','Kett-sal-coh-attliss'),('Deinosuchus','Dye-no-soo-kus'),('Dunkleosteus','Dunkel oss-tee-us'),('moa ','mo-ah '),('the moa','the mo-ah'),('T. rex','tee rex')]
def F(G,f,x,y,s=1,flip=0,rot=0,**k):
    c=G.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(-s if flip else s,s); f(c,G.t,**k); c.restore()
def zap(G,x,y,s,e,f=bald,**k):
    """Gary vanishes into a time hole at e=0..0.6"""
    if e>-.25: q=ss((e+.25)/.25)*(1-ss((e-.55)/.25)); swirl(G.c,G.t*1.4,x,y,max(1,330*s*q))
    if e<.55: u=ss(e/.55); F(G,f,x,y,s*(1-u*.97),rot=9*u*u,**k)
    if .5<e<1.1: [line(G.c,[(x+math.cos(a)*300*(e-.4)*1.2,y+math.sin(a)*300*(e-.4)*1.2),(x+math.cos(a)*420*(e-.4)*1.2,y+math.sin(a)*420*(e-.4)*1.2)],LIM+(1-(e-.5)/.6,),13,False) for a in [i*.785 for i in range(8)]]
def bus(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); rrect(c,-300,-120,600,210,26); fs(c,h('e0402f'),9); [rrect(c,-270+i*92,-90,74,74,8) or fs(c,h('bfe8ff'),6) for i in range(6)]; [ell(c,q,92,44,f=h('2a2f42'),lw=8) or ell(c,q,92,18,f=h('c4cad8'),lw=0) for q in (-190,190)]; c.restore()
def car(c,x,y,s,col='ffd23e'): c.save(); c.translate(x,y); c.scale(s,s); path(c,[(-220,40),(-210,-20),(-130,-34),(-70,-110),(70,-110),(130,-34),(214,-16),(222,40)],k=11); fs(c,h(col),9); path(c,[(-104,-36),(-60,-94),(-6,-94),(-6,-36)],k=20); fs(c,h('bfe8ff'),6); path(c,[(12,-36),(12,-94),(60,-94),(104,-36)],k=20); fs(c,h('bfe8ff'),6); [ell(c,q,44,40,f=h('2a2f42'),lw=8) or ell(c,q,44,16,f=h('c4cad8'),lw=0) for q in (-130,130)]; c.restore()
def person(c,x,y,s,col=(.16,.14,.26)): c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,-250,38,f=col,lw=0); path(c,[(-60,-190),(60,-190),(70,-50),(40,-50),(40,0),(6,0),(0,-60),(-6,0),(-40,0),(-40,-50),(-70,-50)],k=12); fs(c,col,0); c.restore()
def DIVE(G,ST,n,t,d,myst):
    c=G.c; G.place('space',g_space,0); r=random.Random(3)
    for i in range(16): u=((i/16+t*.55)%1)**1.8; ell(c,330*(1-u*.4),-40*(1-u*.4),60+1300*u,40+900*u,f=None,lw=4+16*u,ol=h(['c8f542','8f7bff','2fd6c3','ff5da2'][i%4])+(.10+.38*u,))
    for i in range(12): u=((r.random()+t*.4)%1)**1.6; a=r.uniform(0,6.28); q=80+1100*u; txt(c,['XII','3','IX','6','1066','B.C.'][i%6],330+math.cos(a)*q,-40+math.sin(a)*q*.7,20+90*u,(1,1,1,.15+.3*u))
    G.put(wash,-540,70+24*math.sin(t*4),.78,on=1,num=max(0,9-n) if t>.5 else 10-n,inside=lambda c:(c.scale(.62,.62),c.rotate(.3*math.sin(t*5)),mo(c,t,'scared' if myst else ('wow' if t>d*.4 else 'happy'),(.6,0),feet=False)))
    e=t-d*.34
    if e>0:
        k=back(e/.35); c.save(); c.translate(330,-50); c.scale(k,k); ell(c,0,0,300,f=h('0b0818') if myst else rad(0,0,320,mix(h(ST[n][3]),(1,1,1),.5),h(ST[n][3]),mix(h(ST[n][3]),(0,0,0),.4)),lw=14,ol=LIM)
        if myst: txt(c,'?',0,0,320,YEL,'a','m',12)
        else: q=ST[n][4]*.86; c.scale(q,q); c.translate(*TILEOFF.get(ST[n][0],(0,0))); CASTB[ST[n][0]](c,t,**TILEKW.get(ST[n][0],{}))
        c.restore(); s_='LAST JUMP' if myst else ST[n][1]; G.pop(s_,330,322,e-.12,100 if len(s_)>11 else 124,YEL); G.pop(f'JUMP {n+1}',-170,-400,e-.05,96); 0 if myst else G.pop(ST[n][2],400,-430,e-.2,66,LIM)
# ---------- cold open ----------
@sc(b_cret,(1.05,1.25),(120,-30),30)
def h_rex(G,t,d): a=cue('eaten',d); j=.35+.65*abs(math.sin(t*4)); F(G,trex,-260,60,1.25,jaw=j); F(G,bald,420,150+0*t,.72,rot=.12*math.sin(t*22)); G.pop('GARY',620,-60,t-.12,110,YEL); G.shake(t-a,14)
def h_fault(G,t,d): G.burst('6a3fd0'); G.put(mo,0,60,1.65,mood='yuck',look=(-.8,.1)); G.pop('OOPS',520,-250,t-cue('fault',d),150,YEL)
@sc(b_shed,(1.0,1.14),(0,0),0)
def h_wash(G,t,d): a=cue('washing',d); G.put(mo,-470,130,1.0,mood='happy',look=(.8,0),point=(1,-.3)); G.put(wash,230,20,.95*back((t-.1)/.3),on=0); G.pop('TIME MACHINE',230,-380,t-a,100,LIM)
@sc(b_shed,(1.05,1.5),(230,40),0)
def h_press(G,t,d): a=cue('pressed',d); b=cue('checking',d); e=t-a; G.shake(e,24); G.put(wash,230,20,.95,on=ss(e/.2) if e>0 else 0,inside=lambda c:(c.scale(.62,.62),c.rotate(e*6 if e>0 else 0),gary(c,t))); G.put(mo,-470,130,1.0,mood='wow' if t>b else 'happy',look=(.8,0),point=(1,-.5) if t<b else None); G.flash=max(0,.8-e*4) if e>0 else 0
def h_ten(G,t,d):
    a=cue('ten',d); G.place('space',g_space,t*20); swirl(G.c,t,330,-40,330); F(G,gary,330,-40,.6*(1-.3*t/d),rot=t*3)
    G.count(-430,-90,10,'JUMPS LEFT',t-a,YEL,'{:.0f}',360,light=True)
def h_mon(G,t,d):
    a,b,e=cue('shark',d),cue('snake',d),cue('millipede',d); G.burst('d9542e' if t<b else '2f7a4a' if t<e else '5b4fd8'); c=G.c
    if t<b: F(G,shark,lerp(-260,60,ss(t/a)),20,lerp(.75,1.55,ss(t/a)),jaw=.6+.4*math.sin(t*12)); 
    elif t<e: F(G,boa,0,10,1.35*back((t-b)/.3),jaw=.7)
    else: F(G,arthro,-20,-20,1.25*back((t-e)/.3)); 
def h_big(G,t,d): G.place('dkw',lambda c:(src(c,rad(0,0,1000,h('123a5a'),h('040814'))),c.paint()),0); c=G.c; [ell(c,lerp(900,500,ss(t/d))+q*30,-40,1100-q*40,620-q*26,f=(.01,.02,.05,.25),lw=0) for q in range(7)]; [F(G,f,x,330,s,jaw=.6) for f,x,s in ((shark,-760,.2),(boa,-600,.2),(arthro,-440,.18))]; G.pop('BIGGER THAN ALL OF THEM',0,-60,t-cue('bigger',d),118,YEL)
@sc(b_shed,(1.0,1.2),(0,0),0)
def h_go(G,t,d): b=cue('Hold',d); G.put(wash,0,20,1.0,on=ss((t-b+.4)/.4),inside=lambda c:(c.scale(.62,.62),mo(c,t,'scared',(0,-.4),feet=False))); G.pop('STUCK FOREVER',0,-400,t-cue('stuck',d),100,RED)
# ---------- 1 eagle
@sc(b_nz,(1.0,1.15),(0,0),20)
def a_meet(G,t,d): F(G,eagle,60,-60+20*math.sin(t*3),1.15); G.pop('BIGGEST EAGLE EVER FOUND',0,330,t-cue('biggest',d),92,YEL)
def a_claw(G,t,d):
    G.paper(); a=cue('tiger',d); c=G.c
    for x,col,e,l in ((-330,'2a2230',t-.05,'EAGLE'),(330,'e8d8b0',t-a,'TIGER')):
        if e>0: k=back(e/.3); c.save(); c.translate(x,-30); c.scale(k,k); path(c,[(-120,-210),(60,-230),(130,-60),(90,130),(-20,260),(10,90),(-40,-40)]); fs(c,h(col),11); path(c,[(-60,-170),(30,-180),(60,-60)],k=6); fs(c,(1,1,1,.25),0); c.restore(); G.pop(l,x,300,e,100,YEL)
    G.pop('=',0,-20,t-a-.2,220,RED)
@sc(b_nz,(1.0,1.1),(0,0),16)
def a_moa(G,t,d): F(G,moa,-120,40,1.35); person(G.c,430,330,1.0); G.pop('MOA',-420,-250,t-cue('moa',d),120,YEL); G.pop('YOU',430,-10,t-cue('taller',d),84); G.pop('200 KG',-540,60,t-cue('two hundred',d),100,LIM)
@sc(b_nz,(1.0,1.25),(0,40),0)
def a_drop(G,t,d): a=cue('onto',d); e=t-a; y=lerp(-900,-190,ss((e+.5)/.5)); F(G,moa,60,110,1.1,rot=.25*ss(e/.2)); streak(G.c,t,1.57,2600,30,(1,1,1,.5),200,7) if e<0 else 0; F(G,eagle,100,y,.95,talon=1.4,sp=9); G.shake(e,26); G.pop('10x ITS WEIGHT',-560,80,t-cue('ten times',d),96,YEL)
@sc(b_nz,(1.05,1.15),(0,0),10)
def a_gone(G,t,d): a=cue('moa',d); b=cue('so did',d); c=G.c; [F(G,moa,-520+i*260,130,.62) if t<a+.25*i+.2 else G.pop('X',-520+i*260,110,t-a-.25*i-.2,130,RED) for i in range(5)]; F(G,eagle,0,-250-500*ss((t-b)/1.2),.6,sp=4)
def nest(c,t=0,**k): [line(c,[(-250+i*14,120+30*math.sin(i*2)),(-160+i*14,60+40*math.cos(i*3))],h(('7a5230','9a6a3e','5a3a22')[i%3]),15) for i in range(30)]; path(c,[(-270,60),(0,130),(270,60),(210,210),(-210,210)]); fs(c,h('7a5230'),9); [line(c,[(-230+i*32,90+18*math.sin(i)),(-180+i*32,190)],h(('9a6a3e','5a3a22')[i%2]),11) for i in range(14)]
@sc(b_nz,(1.05,1.35),(60,60),0)
def a_hat(G,t,d): a=cue('hat',d); F(G,hat,60,60-20*abs(math.sin(t*3)),.95); G.put(nest,60,90,1.25); G.pop('HIS HAT!',60,-260,t-a,130,YEL); G.put(mo,-560,170,.8,mood='wow',look=(.8,0))
def a_rule(G,t,d): G.burst('2ea89a'); a=cue('further',d); G.put(mo,-430,90,1.2,mood='scared',look=(.8,0)); G.put(hat,-430,-190,.7); zap(G,330,0,1.0,t-a); G.pop('FURTHER BACK',330,-330,t-a,96,RED)
# ---------- 2 sloth
def s_know(G,t,d): G.place('b_jungle',b_jungle,t*14); F(G,sloth,0,40,.62,rot=.05*math.sin(t)); [G.pop(w.upper()+'.',x,y,t-cue(w,d),100,q) for w,x,y,q in (('small',-520,-220,YEL),('slow',520,-220,LIM),('sweet',-520,60,PNK))]
@sc(b_pampa,(1.0,1.08),(0,0),10)
def s_big(G,t,d): a=cue('elephant',d); F(G,sloth,120,-10,lerp(.6,1.28,back((t-.3)/.4))); person(G.c,-330,330,.95); G.pop('YOU',-330,-20,t-.4,80); G.pop('ELEPHANT-SIZED',-470,-330,t-a,104,YEL)
@sc(b_pampa,(1.0,1.12),(0,-20),10)
def s_wt(G,t,d): F(G,sloth,0,20,1.25); G.pop('4 TONNES',-560,-200,t-cue('four',d),110,YEL); G.pop('TWICE YOUR HEIGHT',560,-330,t-cue('twice',d),76,LIM)
def s_claw(G,t,d): G.burst('ffb03a'); a=cue('vegetarian',d); c=G.c; F(G,sloth,-60,170,1.75); G.pop('CLAWS!',560,-330,t-cue('claws',d),110,RED); G.pop('...VEGETARIAN',480,-60,t-a,84,LIM); (line(c,[(-60,-40),(20,-90),(60,-150)],h('3f8a3f'),16),[ell(c,-20+i*24,-70-i*26,26,12,f=h('5fbf4a'),lw=5,rot=-.6) for i in range(4)]) if t>a else 0
@sc(b_pampa,(1.0,1.05),(0,0),40)
def s_run(G,t,d): F(G,sloth,-420+20*t,60,.95); F(G,mo,lerp(-60,520,t/d),170-30*abs(math.sin(t*9)),.7,mood='smug',look=(-.8,0)); G.pop("CAN'T RUN",-420,-330,t-cue("couldn't",d),104,YEL)
@sc(b_pampa,(1.05,1.3),(0,30),0)
def s_hug(G,t,d): a=cue('hug',d); F(G,sloth,0,10,1.2,hug=1); F(G,bald,0,130,.55); [G.pop('♥',0,0,0)]; stamp(G,'HUGGED',470,-200,t-a,PNK)
@sc(b_pampa,(1.25,1.3),(0,30),0)
def s_zap(G,t,d): F(G,sloth,0,10,1.2,hug=1); zap(G,0,130,.55,t-.35); G.pop('NOOO!',470,-200,t-.9,130,RED)
# ---------- 3 meg
def sea(G,t,d,z=.12,pan=30): G.bg(420,0,t*pan); G.cam(1+z*t/d)
def m_meet(G,t,d): sea(G,t,d); F(G,shark,lerp(-1200,0,eo(t/.9)),0,1.5,jaw=.3+.4*abs(math.sin(t*3))); G.pop('BIGGEST SHARK EVER',0,330,t-cue('biggest',d),100,YEL)
def m_fin(G,t,d): sea(G,t,d); a=cue('taller',d); F(G,shark,-60,170,1.6,jaw=.2); person(G.c,240,-30,1.0,(.95,.95,1)); G.pop('AROUND 50 FEET',-520,-330,t-cue('fifty',d),92,YEL); G.pop('YOU',240,-370,t-a,84,LIM)
def m_teeth(G,t,d):
    G.burst('1f5fa0'); a,b=cue('two hundred',d),cue('hand',d); c=G.c; r=random.Random(2)
    n=int(110*ss((t-a+.3)/1.0)); [ (c.save(),c.translate(-860+(i%22)*82,-420+(i//22)*150),c.scale(.5,.5),path(c,[(-40,-50),(40,-50),(0,60)],k=20),fs(c,(1,1,.92,.45),6),c.restore()) for i in range(n)]
    if t<b-.7: G.count(0,-60,276*ss((t-a)/.8),'TEETH',t-a+.1,YEL,'{:.0f}',320,light=True)
    else:
        path(c,[(-520,-230),(-60,-230),(-130,60),(-290,270),(-450,60)],k=9); fs(c,(1,1,.92),12); path(c,[(-520,-230),(-60,-230),(-90,-130),(-290,-170),(-490,-130)],k=10); fs(c,h('b8a890'),10)
        path(c,[(230,270),(210,40),(180,-60),(214,-76),(250,10),(246,-190),(286,-196),(300,-10),(316,-230),(358,-228),(352,-6),(388,-200),(426,-192),(404,20),(446,-90),(480,-76),(440,100),(410,270)],k=9); fs(c,h('f1c39b'),11); G.pop('SAME LENGTH',40,-370,t-b,104,YEL)
def m_ate(G,t,d): sea(G,t,d); a=cue('whales',d); G.c.push_group(); F(G,whale,430+40*t,60,.7); G.c.set_operator(C.OPERATOR_ATOP); src(G.c,(.32,.3,.36,.72)); G.c.paint(); G.c.set_operator(C.OPERATOR_OVER); G.c.pop_group_to_source(); G.c.paint(); F(G,shark,lerp(-900,-250,ss(t/d)),20,1.4,jaw=.4+.6*ss((t-a+.3)/.3)); G.pop('ATE WHALES',0,-330,t-a,120,RED)
def m_gone(G,t,d): G.burst('3a4a7a'); a=cue("isn't",d); G.put(mo,-420,90,1.2,mood='smug' if t>a else 'wow',look=(.8,0)); G.cross("STILL OUT THERE",330,-160,t-.4) if t>a else G.pop('STILL OUT THERE?',330,-160,t-.4,100); G.pop('GONE 3.6 MILLION YEARS',260,70,t-cue('million',d) if 'million' in CUR['t'] else 0,76,YEL)
def m_surf(G,t,d):
    G.place('b_sea',b_sea,t*50); a=cue('surfing',d); y=16*math.sin(t*4); path(G.c,[(-200,130+y),(-80,-150+y),(20,-160+y),(60,130+y)],k=9); fs(G.c,h('5a6a80'),10); F(G,bald,120,-40+y,.8,rot=.12*math.sin(t*4)); path(G.c,[(-420,130+y),(-100,60+y),(220,64+y),(480,130+y),(480,180+y),(-420,180+y)]); fs(G.c,h('7f92aa'),9); [line(G.c,[(x+30*math.sin(t*3+x),210),(x+90+30*math.sin(t*3+x),204)],(1,1,1,.7),10) for x in range(-900,900,190)]; stamp(G,'SURFING',500,-250,t-a,h('2f8fe0'))
def m_zap(G,t,d): G.place('b_sea',b_sea,0); G.cam(1.15); F(G,shark,-60,210,1.2,jaw=.2); zap(G,120,-40,.8,t-.3); G.pop('GARY!',-420,-250,t-.05,130,YEL)
# ---------- 4 boa
@sc(b_jungle,(1.0,1.1),(0,0),20)
def b_meet(G,t,d): a=cue('moved',d); F(G,boa,0,60,1.3*back((t-a+.4)/.4) if t>a-.4 else .01,jaw=.5); G.pop('NO MORE DINOSAURS',0,-330,t-cue('dinosaurs',d) if t<a else 0,96)
def b_bus(G,t,d):
    G.paper(); a,b=cue('bus',d),cue('car',d); c=G.c; P=[(-820+i*41,-190+34*math.sin(i*.6-t*4)) for i in range(int(40*ss(t/.9))+2)]; line(c,P,OL,92); line(c,P,h('7a8a3f'),74); [ell(c,x,y,15,11,f=h('2f3a1a'),lw=0) for x,y in P[1:-1:3]]; x,y=P[-1]; ell(c,x+20,y,58,46,f=h('8a9a4a'),lw=9); eye(c,x+36,y-14,14,h('ffcf3a'),(.3,0),.2,.5,4,slit=True)
    if t>a-.1: bus(c,-330,130,.98*back((t-a+.1)/.3)); G.pop('LONGER',-330,-20,t-a,90,YEL)
    if t>b-.1: car(c,470,150,1.0*back((t-b+.1)/.3)); G.pop('HEAVIER',470,-20,t-b,90,YEL)
@sc(b_jungle,(1.0,1.15),(0,0),10)
def b_heat(G,t,d): a=cue('hotter',d); src(G.c,(1,.4,.1,.22*ss((t-a+.5)/.6))); G.c.paint(); F(G,boa,-260,60,.9+.35*ss((t-.5)/2),jaw=.3); PL.thermo(G,430,20,.35+.6*ss((t-a+.5)/.8),t-.1); G.pop('WARM = BIG',130,-430,t-cue('warmth',d),100,YEL)
def b_mine(G,t,d):
    G.place('mine',lambda c:(src(c,h('2a2630')),c.paint(),[rocks(c,('3a3642','1c1a22'),y,s_,26) for y,s_ in ((-560,1),(-300,2),(0,3),(200,4))]),t*20); a=cue('coal',d); c=G.c
    for i in range(12): e=t-.4-i*.07; k=back(e/.25) if e>0 else 0; (c.save(),c.translate(-560+i*100,30+90*math.sin(i*.7)),c.scale(k,k),c.rotate(.5*math.sin(i)),ell(c,0,0,38,46,f=h('efe6d2'),lw=8),path(c,[(-14,-40),(0,-96),(16,-40)]),fs(c,h('efe6d2'),7),[line(c,[(s*34,10),(s*74,50),(s*66,90)],h('efe6d2'),11) for s in (-1,1)],c.restore()) if k>.02 else 0
    G.pop('COAL MINE',0,-300,t-a,120,YEL)
def bell_(c): path(c,[(-90,60),(-70,-40),(-40,-90),(0,-104),(40,-90),(70,-40),(90,60)]); fs(c,YEL,10); line(c,[(-104,62),(104,62)],OL,18); ell(c,0,84,22,f=YEL,lw=8); ell(c,0,-112,15,f=YEL,lw=8)
def subbtn(G,x,y,e,press,s=1.):
    if e<=0: return
    c=G.c; k=s*back(e/.3)*(1-.12*math.sin(math.pi*cl(press/.25)) if press>0 else 1); c.save(); c.translate(x,y); c.scale(k,k); on=press>.12; rrect(c,-330,-78,660,156,78); fs(c,h('6a6f80') if on else h('ff3b3b'),12); txt(c,'SUBSCRIBED' if on else 'SUBSCRIBE',0,0,96); c.restore()
    if press>0: F(G,lambda c,t:(c.rotate(.3*math.sin(t*26)*max(0,1-press)),bell_(c)),x+430*s,y,.9*s); [ell(c,x+math.cos(i*.7)*420*eo(press/.5)*s,y+math.sin(i*.7)*220*eo(press/.5)*s,13*max(.01,1-press),f=[YEL,LIM,PNK,h('5bd0ff')][i%4],lw=0) for i in range(9)] if press<1 else 0
def b_cta(G,t,d): a=cue('subscribe',d); b=cue('reach',d); G.burst('5b4fd8'); F(G,bald,-520,110,1.05,look=(1,0)); subbtn(G,260,-60,t-.25,t-a-.15,1.0); G.pop("HE CAN'T REACH",240,170,t-b,92,YEL)
@sc(b_jungle,(1.05,1.3),(60,40),0)
def b_log(G,t,d): a=cue('log',d); F(G,boa,60,120,1.3,jaw=.2+.6*ss((t-a)/.4)); F(G,bald,-190,190,.6); G.pop('NOT A LOG',-380,-220,t-a,110,RED)
def b_zap(G,t,d): G.place('b_jungle',b_jungle,0); G.cam(1.3,60,40); F(G,boa,60,120,1.3,jaw=1-.6*ss((t-.6)/.3)); zap(G,-190,190,.6,t-.25); G.pop('MISSED',-380,-200,t-.9,110,YEL)
# ---------- 5 trex
@sc(b_cret,(1.05,1.25),(120,-30),30)
def r_back(G,t,d): F(G,trex,-260,60,1.25,jaw=.35+.65*abs(math.sin(t*4))); F(G,bald,420,150,.72,rot=.12*math.sin(t*22)); G.pop('YOU ARE HERE',420,-150,t-cue('came',d),100,YEL)
def r_eye(G,t,d):
    G.burst('4f8a3c'); a,b=cue('foot',d),cue('oranges',d); c=G.c
    if t<b-.5: path(c,[(-150,-300),(110,-300),(90,-40),(0,270),(-90,80)],k=8); fs(c,(1,1,.88),13); line(c,[(230,-300),(230,270)],OL,14,False); [line(c,[(200,y),(260,y)],OL,14,False) for y in (-300,270)]; G.pop('1 FOOT',470,-20,t-a,130,YEL)
    else: eye(c,-300,-20,220,h('ffb020'),(.4*math.sin(t*3),0),.1,.42,14,skin=h('7fae5a'),slit=True); ell(c,330,0,205,f=rad(260,-70,300,h('ffd28a'),h('ff9a2e'),h('d9661a')),lw=13); path(c,[(330,-200),(400,-280),(460,-250),(400,-200)]); fs(c,h('5fbf4a'),9); G.pop('=',15,-20,t-b+.4,180); 
@sc(b_cret,(1.0,1.15),(0,0),10)
def r_bite(G,t,d): a=cue('three',d); F(G,trex,-330,90,1.1,jaw=.2+.5*abs(math.sin(t*5))); [car(G.c,430,250-i*175-700*(1-eo((t-a-i*.18+.2)/.25)),.95,('ffd23e','ff5da2','3fb8c8')[i]) for i in range(3) if t>a+i*.18-.2]; G.shake(t-a-.5,12); G.pop('BITE FORCE',-560,-370,t-.3,92,YEL)
def r_arm(G,t,d): G.burst('ffb03a'); b=cue('clap',d); G.cam(lerp(1,1.6,ss(t/(d*.5))),110*ss(t/(d*.5)),20*ss(t/(d*.5))); F(G,trex,-80,120,1.35,jaw=.1); G.pop('NO CLAPPING',360,-60 if 0 else 190,t-b,110,RED); G.pop('*clap*',470,-330,t-b-.3 if 0 else 0,90)
@sc(b_cret,(1.0,1.15),(0,0),20)
def r_smell(G,t,d): a=cue('garden',d); F(G,trex,-420,70,1.05,jaw=.15); F(G,bald,500,170,.7); [line(G.c,[(470-u*430+14*math.sin(t*4+i+j),40-90*i+16*math.sin(j*1.1-t*5)-60*u) for j,u in enumerate([k/8 for k in range(9)])],h('8fd06a')+(.8,),13) for i in range(3)]; G.pop('SMELLS OF GARDEN',330,-330,t-a,92,LIM)
@sc(b_cret,(1.3,2.0),(150,-150),0)
def r_mouth(G,t,d):
    a=cue('in its',d) if 'in its' in CUR['t'] else d*.5; F(G,trex,-120,90,1.4,jaw=1.15); F(G,bald,345,-160,.5,rot=1.4+.15*math.sin(t*20)); G.pop('GARY!',-240,-330,t-.1,90,YEL)
def r_crunch(G,t,d): b=cue('concrete',d); G.place('b_cret',b_cret,0); G.cam(1.1,60,0); e=t-.35; G.shake(e,30); F(G,trex,-240,80,1.2,jaw=.05 if e>0 and t<b-.9 else .9,ouch=t>b-.7); q=t-b+.6; (F(G,bald,min(520,150+800*q),min(170,-150-500*q+1500*q*q),.6,rot=min(6.28,q*9)) if q>0 else 0); G.pop('CRUNCH',330,-330,e if t<b-.6 else 0,150,YEL); stamp(G,'CONCRETE',480,-230,t-b,h('5a6378'))
def r_zap(G,t,d): G.place('b_cret',b_cret,0); G.cam(1.1,60,0); F(G,trex,-240,80,1.2,jaw=.3,ouch=1); zap(G,520,170,.6,t-.3); G.pop('SO CLOSE',400,-280,t-.8,120,RED)
# ---------- 6 quetz
def q_up(G,t,d): G.place('b_sky',b_sky,t*30); a=cue('up',d); F(G,quetzfly,0,lerp(-700,-20,eo((t-a+.1)/.5)),lerp(.4,1.45,ss(t/d))); 
@sc(b_sky,(1.0,1.1),(0,0),16)
def q_size(G,t,d):
    a,b=cue('giraffe',d),cue('plane',d); c=G.c; ground(c,330,'8a9a4a','4a5426',6); F(G,quetz,-330,70,1.05); 
    if t>a-.1: k=back((t-a+.1)/.3); c.save(); c.translate(120,310); c.scale(k,k); [line(c,[(x,-190),(x,0)],h('f2c14a'),22,False) for x in (-70,-40,50,80)]; ell(c,0,-220,120,62,f=h('f2c14a'),lw=8); tent(c,80,-240,-1.35,330,58,38,t,0,0,.04,h('f2c14a'),8); ell(c,170,-570,54,34,f=h('f2c14a'),lw=8); eye(c,180,-580,11,h('3a2a1a'),(0,0),0,.6,4); r=random.Random(3); [ell(c,r.uniform(-90,90),r.uniform(-255,-185),15,12,f=h('a8642a'),lw=0) for _ in range(9)]; c.restore()
    if t>b-.1: k=back((t-b+.1)/.3); c.save(); c.translate(590,60); c.scale(.85*k,.85*k); rrect(c,-300,-20,600,34,16); fs(c,(1,1,1),8); ell(c,0,20,62,64,f=h('ff5d5d'),lw=8); rrect(c,-36,-10,72,30,8); fs(c,h('bfe8ff'),5); line(c,[(-70,24),(70,24+0*t)],OL,9,False); c.restore()
@sc(b_cret,(1.0,1.12),(0,0),16)
def q_walk(G,t,d): a=cue('baby',d); x=-260+40*math.sin(t); F(G,quetz,x,40,1.15,rot=.42*ss((t-a+.3)/.3)*(1-ss((t-a-.4)/.4)),jaw=1 if t>a-.3 else .2); [F(G,trex,330+i*230,260,.24,jaw=.6) for i in range(3) if not(i==0 and t>a+.3)]; G.pop('BABY DINOSAURS',300,-330,t-a,92,YEL)
@sc(b_cret,(1.0,1.05),(0,0),0)
def q_jump(G,t,d): a=cue('jump',d); e=t-a; F(G,quetz,0,90+50*ss((e+.4)/.35),1.1) if e<0 else F(G,quetzfly,0,40-330*e,1.05*max(.3,1-.35*e)); [ell(G.c,(i-6)*70*(1+e*2),330,40*(1+e),20,f=(.8,.7,.5,max(0,.8-e)),lw=0) for i in range(13)] if 0<e<.8 else 0; G.pop('JUMP!',-520,-250,t-a+.1,130,YEL)
@sc(b_cret,(1.1,1.2),(0,0),0)
def q_snack(G,t,d): F(G,quetz,-230,40,1.15,jaw=1.3,rot=.25); F(G,bald,420,170,.75); G.put(mo,-690,200,.6,mood='happy',look=(.8,0)); G.pop('THERE HE IS',420,-170,t-.4,104,LIM)
def q_off(G,t,d): G.place('b_sky',b_sky,t*40); u=ss(t/d); F(G,quetzfly,lerp(-100,500,u),lerp(40,-250,u),lerp(1.1,.5,u)); F(G,bald,lerp(-100,500,u),lerp(40,-250,u)+300*lerp(1.1,.5,u),lerp(.6,.27,u),rot=.3*math.sin(t*6)); G.put(mo,-560,230,.8,mood='scared',look=(.8,-.8)); stamp(G,'TAKEAWAY',-180,-300,t-.6,h('d0352a'))
# ---------- 7 deino
@sc(b_swamp,(1.0,1.1),(0,0),14)
def d_rule(G,t,d): a=cue('nobody',d); F(G,trex,-420,40,.6,jaw=.3); F(G,trex,420,40,.5,flip=1,jaw=.3); y=lerp(500,240,eo((t-a+.2)/.6)); F(G,deino,-60,y,1.15,jaw=.1); c=G.c; c.rectangle(-1400,330,2800,400); src(c,h('3f6152')+(.88,)); c.fill(); G.pop('DINOSAURS RULE!',0,-360,t-.3 if t<a else 0,96,YEL)
@sc(b_swamp,(1.0,1.15),(0,0),14)
def d_name(G,t,d): F(G,deino,-60,100,1.35,jaw=.4+.5*abs(math.sin(t*3))); G.pop('TERROR CROCODILE',0,-330,t-cue('terror',d),112,RED)
def d_ban(G,t,d):
    G.burst('2ea89a'); a=cue('bananas',d); c=G.c; G.pop('OVER 30 FEET',0,-400,t-cue('thirty',d),92,YEL)
    if t<cue('teeth',d)-.1: F(G,deino,0,-10,1.15,jaw=.3+.4*abs(math.sin(t*4))); [line(c,q,YEL,14,False) for q in ([(-640,210),(-640+1180*ss(t/.9),210)],[(-640,180),(-640,240)])]
    for x,col,e in ((-330,(1,1,.88),t-cue('teeth',d)),(330,YEL,t-a)):
        if e>0: k=back(e/.3); c.save(); c.translate(x,0); c.scale(k,k); path(c,[(-110,-230),(20,-240),(110,-80),(90,110),(-60,250),(-20,60),(-50,-90)]); fs(c,col,13); (line(c,[(-60,-236),(-40,-280)],h('7a5230'),26,False),line(c,[(50,-150),(70,10),(20,160)],h('c99a1f'),8)) if x>0 else 0; c.restore()
    G.pop('=',0,-20,t-a-.2,200)
def d_bone(G,t,d):
    G.paper(); c=G.c; a=cue('bite',d); c.save(); c.translate(0,-20); c.rotate(-.12); rrect(c,-480,-70,960,140,60); fs(c,h('efe0c0'),12); [ell(c,s*500,q*70,96,f=h('efe0c0'),lw=12) for s in (-1,1) for q in (-1,1)]; rrect(c,-486,-64,972,128,50); fs(c,h('efe0c0'),0)
    [ell(c,-260+i*100,-20+26*(i%2),30*k,38*k,f=h('5a4030'),lw=7) for i in range(6) for k in [back((t-a-i*.07)/.2)] if t>a+i*.07]; c.restore(); G.pop('DINOSAUR BONE',0,270,t-cue('dinosaur',d),104,YEL)
@sc(b_swamp,(1.0,1.2),(0,30),0)
def d_wait(G,t,d): a=cue('drink',d); F(G,trex,430,30,.75,flip=1,jaw=.1,rot=-.12*ss((t-a+.5)/.4)); c=G.c; c.rectangle(-1400,300,2800,400); src(c,h('3f6152')); c.fill(); [ (ell(c,-260+s*70,292,34,30,f=h('6a8a5a'),lw=8),eye(c,-260+s*70,284,20,YEL,(1,0),.3,.4,5,skin=h('6a8a5a'),slit=True)) for s in (-1,1)]; ell(c,-20,300,40,18,f=h('6a8a5a'),lw=7)
@sc(b_swamp,(1.05,1.25),(0,30),0)
def d_no(G,t,d): F(G,bald,330,190,.7,rot=.3*ss((t-.5)/.5)); a=max(0,t-d*.62); F(G,deino,-560+500*ss(a/.35),260-90*ss(a/.35),1.2,jaw=.9*ss(a/.2)); c=G.c; c.rectangle(-1400,340,2800,400); src(c,h('3f6152')+(.85,)); c.fill(); G.pop('NO NO NO',330,-200,t-.5,120,RED)
def d_snap(G,t,d): G.place('b_swamp',b_swamp,0); G.cam(1.2,0,30); zap(G,330,190,.7,t-.1); F(G,deino,-60,170,1.2,jaw=.9*(1-ss((t-.45)/.1))); G.shake(t-.55,22); G.pop('SNAP!',330,-240,t-.55,150,YEL)
# ---------- 8 arthro
@sc(b_carb,(1.0,1.1),(0,0),24)
def g_eng(G,t,d): a=cue('England',d); G.put(mo,0,120,1.1,mood='happy',look=(.5,-.4),arms=True); G.pop('ENGLAND?!',0,-280,t-a,130,YEL)
@sc(b_carb,(1.0,1.1),(0,0),24)
def g_meet(G,t,d): a=cue('car',d); F(G,arthro,-60+40*math.sin(t),-40,1.35); car(G.c,-60,300,1.35*back((t-a+.1)/.3),'ff5d5d') if t>a-.1 else 0
def g_wt(G,t,d):
    G.burst('8a9a3f'); b=cue('legs',d); c=G.c; F(G,arthro,-40,170,1.2); G.pop('50 KG',-430,-230,t-cue('fifty',d),130,YEL); a=cue('dog',d)
    if t>a-.1: k=back((t-a+.1)/.3); c.save(); c.translate(300,-130); c.scale(k,k); [line(c,[(x,40),(x,150)],h('c98f56'),28,False) for x in (-100,-60,80,120)]; ell(c,0,10,160,72,f=h('c98f56'),lw=9); tent(c,-140,-20,-2.4,100,24,10,t*3,0,0,.5,h('c98f56'),7); ell(c,170,-70,72,64,f=h('c98f56'),lw=9); ell(c,230,-50,40,28,f=h('e8c090'),lw=7); ell(c,254,-62,14,f=OL,lw=0); path(c,[(120,-120),(100,-30),(140,-10),(160,-100)]); fs(c,h('8a5a30'),7); eye(c,186,-86,14,h('3a2a1a'),(.3,0),0,.6,4); c.restore()
    G.pop('LEG LEG LEG LEG LEG',0,380 if 0 else 20,t-b,70,LIM)
@sc(b_beach,(1.0,1.15),(0,0),0)
def g_find(G,t,d):
    a=cue('fell',d); b=cue('split',d); G.year(-600,-250,'2018','',t-cue('twenty',d)); c=G.c; y=min(230,-260+1100*max(0,t-a)**2) if t>a else -260; G.shake(t-a-.67,20); q=90*ss((t-b)/.3)
    for s in (-1,1): c.save(); c.translate(230+s*q,y-10); c.rotate(s*.25*ss((t-b)/.3)); path(c,[(0,-150),(s*150,-130),(s*200,20),(s*140,130),(0,140)],k=10); fs(c,h('a88a62'),11); ([rrect(c,min(s*20,s*110),-100+i*44,90,34,12) or fs(c,h('6a3a26'),6) for i in range(5)]) if t>b else 0; c.restore()
    person(c,-260,330,.9); G.pop('?!',-260,0,t-b,120,YEL)
@sc(b_carb,(1.05,1.2),(0,0),50)
def g_ride(G,t,d): F(G,bald,60,-150+22*math.sin(t*6),.6); F(G,arthro,-40,90,1.3); a=cue('riding',d); stamp(G,'YEE-HAW',480,-270,t-a,h('d0352a'))
def g_zap(G,t,d): G.place('b_carb',b_carb,0); G.cam(1.2); b=cue('Two',d); F(G,arthro,-40,90,1.3); zap(G,60,-150,.6,t-.4); G.pop('2 JUMPS LEFT',0,-280 if 0 else 300,t-b,110,RED)
# ---------- 9 dunk
def deep(G,t,d,z=.15): G.bg(1000,1,t*26); G.cam(1+z*t/d)
def k_none(G,t,d): deep(G,t,d); a=cue('this',d); G.put(mo,-430,130,.85,mood='wow' if t<a else 'scared',look=(.8,0)); F(G,dunk,lerp(1300,330,eo((t-a+.1)/.5)),0,1.2,flip=1,jaw=.7*abs(math.sin(t*4))) if t>a-.1 else 0
def k_arm(G,t,d): deep(G,t,d); F(G,dunk,0,20,1.5,jaw=.3); G.pop('ARMOUR MADE OF BONE',0,-370,t-cue('armour',d),100,YEL)
def k_blade(G,t,d): deep(G,t,d,.5); a=cue('blades',d); G.cam(1.1,150,-20); F(G,dunk,0,20,1.5,jaw=.4+.5*abs(math.sin(t*3))); G.cross('TEETH',-260,-250,t-cue('teeth',d)) if t<a else G.pop('BLADES',-240,-250,t-a,140,RED)
def k_suck(G,t,d):
    deep(G,t,d); a=cue('fiftieth',d); b=cue('sucked',d); F(G,dunk,-330,20,1.3,jaw=1.1 if t>b-.2 else .1); r=random.Random(4); c=G.c
    for i in range(12): x,y=r.uniform(150,850),r.uniform(-300,300); u=ss((t-b-i*.03)/.4); x,y=lerp(x,-60,u),lerp(y,50,u); k=1-u*.8; path(c,[(x-50*k,y),(x-10*k,y-28*k),(x+40*k,y),(x+66*k,y-24*k),(x+66*k,y+24*k),(x+40*k,y),(x-10*k,y+28*k)]); fs(c,h(('ffb03a','5fd0e0','ff8fb0')[i%3]),6) if u<.98 else c.new_path()
    G.pop('1/50 OF A SECOND',300,-370,t-a,92,YEL)
def k_half(G,t,d):
    deep(G,t,d); a=cue('half',d); q=170*eo((t-a)/.3) if t>a else 0; c=G.c
    for s in (-1,1): c.save(); c.translate(s*q,30); c.rotate(s*.15*ss((t-a)/.3)); c.rectangle(-900 if s<0 else 20,-500,920 if s<0 else 900,1000); c.clip(); shark(c,t,.2); c.restore()
    F(G,dunk,60,-190+230*0,0.01) if 0 else 0; G.shake(t-a,20); G.pop('IN HALF',0,-330,t-a,140,RED)
def k_grab(G,t,d): deep(G,t,d,.3); u=ss(t/d); F(G,dunk,620,0,1.0,flip=1,jaw=.9); q=-60*u; F(G,bald,150+q,60,.75,rot=.2*math.sin(t*3)); G.put(mo,-470+140*u,90,1.0,mood='scared',look=(.8,0),point=(1,-.05)); G.pop('GRAB ON!',-300,-300,t-cue('Grab',d),110,YEL)
def k_miss(G,t,d): deep(G,t,d,.1); a=cue('missed',d); G.cam(1.15); zap(G,90,60,.75,t-.25); G.put(mo,-330,90,1.0,mood='scared',look=(.8,0),point=(1,-.05) if t<1.1 else None)
def k_one(G,t,d): G.place('dk3',lambda c:(src(c,rad(0,0,1000,h('2a2050'),h('08060f'))),c.paint()),0); G.put(wash,0,50,.95,num='1' if t%.6<.4 else '',inside=lambda c:(c.scale(.62,.62),mo(c,t,'scared',(0,.3),arms=False,feet=False))); G.pop('1 JUMP LEFT',0,-420,t-cue('One',d),110,RED)
# ---------- 10
def dark(G,t): G.place('dkw',lambda c:0,0) if 'dkw' in _P_() else G.place('dkw',lambda c:(src(c,rad(0,0,1000,h('123a5a'),h('040814'))),c.paint()),0)
def _P_(): import explain; return explain._P
def w_none(G,t,d): dark(G,t); bubbles(G.c,t*.6,-500,500,10,200,900); bubbles(G.c,t*.6,500,500,10,200,900); G.put(mo,0,90,.8,mood='scared',look=(math.cos(t*2),0)); G.pop('NO NAME?',0,-260,t-cue('name',d),104,YEL)
def w_heart(G,t,d):
    dark(G,t); b=cue('piano',d); k=1+.09*max(0,math.sin(t*5.5))**3; c=G.c; c.save(); c.translate(-330,-10); c.scale(k*1.25,k*1.25); path(c,[(0,200),(-190,10),(-150,-150),(-50,-160),(0,-80),(50,-160),(150,-150),(190,10)]); fs(c,rad(-50,-60,300,h('ff8a9a'),h('d02a4a'),h('7a1030')),12); c.restore()
    if t>b-.1: q=back((t-b+.1)/.3); c.save(); c.translate(400,20); c.scale(q,q); rrect(c,-230,-210,460,400,18); fs(c,h('5a3222'),12); rrect(c,-250,0,500,70,10); fs(c,(1,1,1),9); [ (c.rectangle(-220+i*46,2,20,40),src(c,OL),c.fill()) for i in range(10)]; c.restore(); G.pop('SAME WEIGHT',400,-300,t-b,84,YEL)
def w_tong(G,t,d):
    dark(G,t); b=cue('elephant',d); c=G.c; path(c,[(-760,-120),(-400,-200),(-120,-90),(-90,60),(-300,170),(-760,150)]); fs(c,rad(-420,-40,500,h('ff9ab0'),h('e0506f')),12); line(c,[(-740,10),(-420,-20),(-200,0)],h('b8304f'),12)
    if t>b-.1: q=back((t-b+.1)/.3); c.save(); c.translate(400,40); c.scale(q,q); E_=h('9aa3b5'); [rrect(c,x,60,80,200,20) or fs(c,E_,9) for x in (-180,-60,60)]; ell(c,-60,0,230,160,f=E_,lw=10); ell(c,170,-60,120,110,f=E_,lw=10); tent(c,250,0,1.3,250,72,34,t,0,-.5,.2,E_,9); ell(c,100,-50,80,110,f=h('8690a4'),lw=9); eye(c,206,-80,17,h('3a2a1a'),(0,0),.2,.6,5,skin=E_); c.restore()
def w_voice(G,t,d): dark(G,t); [ell(G.c,-960,0,150+((t*420+i*230)%1600),None,f=None,lw=14,ol=(.5,.85,1,.75*(1-((t*420+i*230)%1600)/1600))) for i in range(7)]; G.pop('HUNDREDS OF MILES',120,-20,t-cue('hundreds',d),124,YEL)
def w_size(G,t,d):
    G.place('dk4',lambda c:(src(c,h('0d2238')),c.paint()),0); a,b,e=cue('rex',d),cue('megalodon',d),cue('biggest',d); c=G.c
    [ell(c,0,-190,1050-q*30,400-q*16,f=(.01,.02,.05,.3*ss((t-e+.6)/.5)),lw=0) for q in range(6)]; F(G,trex,-560,270,.42*back((t-a)/.3)) if t>a else 0; F(G,shark,60,280,.58*back((t-b)/.3)) if t>b else 0; G.pop('BIGGEST ANIMAL EVER',0,-150,t-e,124,YEL)
def w_date(G,t,d): G.place('dk3',lambda c:0,0) if 'dk3' in _P_() else G.burst('2a2050'); G.put(wash,0,50,1.0,num='...',inside=lambda c:(c.scale(.62,.62),mo(c,t,'wow',(0,-.8),arms=False,feet=False))); G.pop('WHAT YEAR IS IT?',0,-425,t-cue('date',d),92,YEL)
def w_rev(G,t,d):
    a=cue('today',d); e=t-a
    if e<0: G.place('dk4',lambda c:(src(c,h('0d2238')),c.paint()),0); G.pop('IT SAYS...',0,-40,t-.05,130)
    else:
        G.bg(120,0,e*40); G.rays(t); G.flash=max(0,1-e/.35); F(G,whale,lerp(-300,60,ss(e/2.5)),20,1.45); G.pop('TODAY',0,-400,e-.05,140,LIM)
def w_blue(G,t,d): G.bg(120,0,t*40); G.rays(t); G.cam(1+.08*t/d); F(G,whale,lerp(60,180,t/d),20,1.45); a=cue('blue',d); G.pop('BLUE WHALE',-500 if 0 else 0,-400,t-a,130,YEL); b=cue('shrimp',d); r=random.Random(3); [ (lambda x,y:(line(G.c,[(x-18,y),(x,y-13),(x+18,y)],h('ff8a6a'),12),ell(G.c,x+18,y-3,4,f=OL,lw=0)))(r.uniform(-900,900),r.uniform(180,380)) for i in range(30)] if t>b-.2 else 0
def w_hunt(G,t,d):
    G.paper(); a=cue('hardly',d); b=cue('going up',d); c=G.c; P=[(-640,-250),(-380,-190),(-160,190),(60,240),(320,180),(620,20)]; u=ss(t/a)*.6+.4*ss((t-b+.4)/.9); n=max(2,int(len(P)*6*u)); Q=[]; 
    for i in range(n): v=min(len(P)-1.001,i/6); j=int(v); Q.append((lerp(P[j][0],P[j+1][0],v-j),lerp(P[j][1],P[j+1][1],v-j)))
    line(c,[(-700,-330),(-700,300),(720,300)],OL,12,False); line(c,Q,h('3f8a4a') if u>.66 else RED,20); F(G,whale,Q[-1][0],Q[-1][1]-40,.32); G.pop('HARDLY ANY LEFT',0,-20,t-a,92,RED); G.pop('GOING UP!',440,-230,t-b,110,h('5fbf4a'))
def w_gary(G,t,d):
    G.place('b_sea',b_sea,t*20); a=cue('Gary',d) if 'Gary' in CUR['t'] else .3; y=10*math.sin(t*2); F(G,bald,60,-70+y,.85,wave=1); F(G,whale,0,190+y,1.35,spout=1); c=G.c; c.rectangle(-1400,260,2800,400); src(c,h('2f86b8')+(.75,)); c.fill(); G.pop('GARY!!!',-480,-230,t-a,150,YEL)
def w_hat(G,t,d): G.place('b_sea',b_sea,0); G.cam(1+.2*ss(t/d),0,40); a=cue('hat',d); u=ss((t-a+.5)/.5); F(G,bald if u<1 else gary,120,90,1.0); F(G,hat,lerp(-250,14,u),lerp(20,-141,u)-160*math.sin(math.pi*u),1.0) if u<1 else 0; G.put(mo,-420,120,1.0,mood='love',look=(.8,0),point=(1,-.3)); path(G.c,[(-1400,330),(0,250),(1400,330),(1400,700),(-1400,700)]); fs(G.c,h('3f74b0'),10); G.pop('AWW',470,-260,t-a-.4,120,PNK)
@sc(b_shed,(1.0,1.45),(230,40),0)
def o_door(G,t,d):
    a=cue('left',d) if 'left' in CUR['t'] else 1; G.put(mo,-520,140,.95,mood='happy' if t<a else 'scared',look=(.8,0)); F(G,gary,-260,230,.5); e=t-a; G.put(wash,230,20,.95,on=ss(e/.3) if e>0 else 0,shut=0,num='!!'); c=G.c
    if e>.3: k=ss((e-.3)/.5); c.save(); c.translate(230,80); c.new_path(); c.rectangle(-190,-200,1400,400); c.clip(); F(G,trex,-330+230*k,170,.8,jaw=.5+.4*math.sin(t*8)); c.restore()
    G.shake(e-.3,20)
def o_sub(G,t,d): G.burst('6a3fd0'); a=cue('subscribe',d); G.put(mo,-560,110,1.05,mood='wow',look=(.8,0)); subbtn(G,260,-80,t-.1,t-a-.1,1.05); F(G,trex,330,300,.6,jaw=.6+.4*math.sin(t*9),flip=1) if t>cue('gets out',d)-.3 else 0
def o_end(G,t,d):
    G.burst('123a6a'); c=G.c; G.put(mo,-600,120,1.05,mood='happy',look=(.6,0),talk=(.5+.5*math.sin(t*14)) if t<d-6 else 0); G.put(gary,-300,200,.5); k=back((t-.5)/.4); c.save(); c.translate(330,-40); c.scale(k,k); rrect(c,-440,-250,880,500,26); fs(c,(0,0,0,.35),12,YEL); c.restore(); G.pop('WATCH NEXT',330,-360,t-.8,92,YEL)
D='dive'
Z={'gap':.9,'sfx':[(None,.25,'riser',.8),(None,.7,'pop',1)]}
SCRIPT=[
("Gary is about to be eaten, by a Tyrannosaurus rex.",h_rex,'chaos',{'sfx':[(None,.1,'growl',1),('eaten',0,'boom',.9)]}),
("And it's sort of my fault.",h_fault,'warm',{'gap':.35,'sfx':[('fault',0,'womp',.8)]}),
("Ten minutes ago, I built a time machine, out of my washing machine.",h_wash,'warm',{'sfx':[('washing',0,'bell',.7)]}),
("And I pressed the big red button, without checking who was inside.",h_press,'tense',{'sfx':[('pressed',0,'beep',.8),('pressed',.1,'riser',.9),('checking',0,'womp',.6)]}),
("Now Gary is lost in time. And the machine only has ten jumps left, to find him.",h_ten,'ominous',{'sfx':[('ten',0,'boom',.8)]}),
("I'll have to get past a giant shark, a snake longer than a bus, and a millipede the size of a car.",h_mon,'chaos',{'sfx':[('shark',0,'boom',.7),('snake',0,'boom',.7),('millipede',0,'boom',.7)]}),
("And at jump ten, there's something bigger than all of them.",h_big,'ominous',{'gap':.3,'sfx':[(None,.2,'rumble',.8),('bigger',0,'boom',.9)]}),
("If I run out of jumps, he's stuck there forever. Hold on, Gary.",h_go,'tense',{'gap':.3,'sfx':[('stuck',0,'boom',.6),('Hold',0,'riser',.8)]}),
("Jump one. Six hundred years ago.",D,'tense',{'n':0}),
("This is New Zealand. And that is Haast's eagle. The biggest eagle ever found.",a_meet,'ominous',{'sfx':[('biggest',0,'boom',.7)]}),
("Its claws were as big as a tiger's.",a_claw,'tense',{'sfx':[('tiger',0,'growl',.8)]}),
("It hunted a bird called the moa, which could be taller than you, and weigh two hundred kilos.",a_moa,'warm',{'sfx':[('moa',0,'pop',.8),('taller',0,'pop',.8),('two hundred',0,'boom',.5)]}),
("So this eagle would drop out of the sky, onto something more than ten times its own weight.",a_drop,'chaos',{'gap':.3,'sfx':[('drop',0,'whoosh2',.9),('onto',0,'boom',1)]}),
("Then people arrived, and the moa vanished. And so did the eagle.",a_gone,'calm',{'sfx':[('moa',0,'pop',.7)]}),
("Wait. Look in the nest. That's Gary's hat!",a_hat,'warm',{'gap':.4,'sfx':[('hat',0,'shimmer',1)]}),
("He was here. But every time I get close, the machine throws him further back.",a_rule,'tense',{'gap':.5,'sfx':[('further',0,'riser',.8),('further',.5,'pop',1)]}),
("Jump two. Twelve thousand years ago.",D,'tense',{'n':1}),
("Now, you know sloths. They're small. They're slow. They're sweet.",s_know,'warm',{'sfx':[('small',0,'pop',.8),('slow',0,'pop',.8),('sweet',0,'pop',.8)]}),
("This one was the size of an elephant.",s_big,'chaos',{'sfx':[('elephant',0,'boom',1)]}),
("It weighed around four tonnes. And standing up, it was about twice as tall as you.",s_wt,'ominous',{'sfx':[('four',0,'boom',.7),('twice',0,'pop',.8)]}),
("It had enormous claws. Which it used, on salad. It was a vegetarian.",s_claw,'warm',{'sfx':[('claws',0,'crack',.8),('vegetarian',0,'womp',.7)]}),
("And it couldn't run. So this is the only monster today, that I could beat in a race.",s_run,'warm',{}),
("And there's Gary! He's getting a hug.",s_hug,'warm',{'gap':.6,'sfx':[('hug',0,'boom',.7)]}),
("Gary, wait!",s_zap,'tense',{'gap':1.2,'sfx':[(None,.3,'riser',.8),(None,.85,'pop',1)]}),
("Jump three. Four million years ago.",D,'ominous',{'n':2}),
("Megalodon. The biggest shark that has ever lived.",m_meet,'ominous',{'sfx':[(None,.2,'boom',.9)]}),
("It grew to around fifty feet long. The fin on its back was taller than a person.",m_fin,'tense',{'sfx':[('fifty',0,'boom',.6),('taller',0,'pop',.9)]}),
("It had two hundred and seventy-six teeth. And the biggest ones, were as long as your hand.",m_teeth,'chaos',{'sfx':[('two hundred',0,'riser',.6),('hand',0,'boom',.8)]}),
("It was so big, that it ate whales.",m_ate,'chaos',{'gap':.25,'sfx':[('whales',0,'growl',.8)]}),
("Some people say it's still out there. It isn't. It died out more than three million years ago.",m_gone,'warm',{'sfx':[("isn't",0,'womp',.8)]}),
("Hang on. Is that Gary? Is he, surfing?",m_surf,'warm',{'gap':.8,'sfx':[(None,.1,'splash',.8),('surfing',0,'boom',.7)]}),
("Gary!",m_zap,'tense',{'gap':1.3,'sfx':[(None,.25,'riser',.8),(None,.8,'pop',1)]}),
("Jump four. Fifty-eight million years ago.",D,'ominous',{'n':3}),
("The dinosaurs have only just gone. And look what moved in.",b_meet,'ominous',{'sfx':[('moved',0,'growl',.9)]}),
("Titanoboa. The biggest snake ever found. It was longer than a bus, and heavier than a small car.",b_bus,'tense',{'sfx':[('bus',0,'boom',.7),('car',0,'boom',.7)]}),
("Snakes need warmth to grow big. And this jungle, was even hotter than a jungle today.",b_heat,'tense',{'sfx':[('hotter',0,'sizzle',.8)]}),
("Nobody knew it had ever existed, until its bones turned up in a coal mine.",b_mine,'ominous',{'sfx':[('coal',0,'crack',.8)]}),
("By the way, if you want Gary to make it home, subscribe. He'd do it himself, but he can't reach.",b_cta,'warm',{'gap':.4,'sfx':[('subscribe',.15,'pop',1),('subscribe',.25,'bell',1),('reach',0,'womp',.6)]}),
("And there he is! Gary, that is not a log.",b_log,'tense',{'gap':.4,'sfx':[('log',0,'growl',1)]}),
("And he's gone again.",b_zap,'warm',{'gap':.6,'sfx':[(None,.2,'riser',.8),(None,.75,'pop',1)]}),
("Jump five. Sixty-six million years ago.",D,'chaos',{'n':4}),
("And this, is where you came in.",r_back,'chaos',{'sfx':[(None,.1,'growl',1),('came',0,'boom',.8)]}),
("T. rex had teeth a foot long, and eyes the size of oranges.",r_eye,'tense',{'sfx':[('foot',0,'pop',.9),('oranges',0,'pop',.9)]}),
("When it bit down, it was like being crushed under the weight of three cars.",r_bite,'chaos',{'sfx':[('three',0,'boom',.8),('three',.18,'boom',.8),('three',.36,'boom',.9)]}),
("But its arms were so short, they couldn't touch each other. So it could crush your bones, but it couldn't clap.",r_arm,'warm',{'gap':.35,'sfx':[('clap',0,'womp',.9)]}),
("It also had an amazing sense of smell. And Gary, smells of garden.",r_smell,'tense',{'sfx':[('garden',0,'boom',.5)]}),
("Oh no. Gary!",r_mouth,'chaos',{'gap':.5,'sfx':[(None,.1,'growl',1),(None,.6,'heart',.9)]}),
("And then I remembered. Gary is made of concrete.",r_crunch,'warm',{'gap':1.2,'sfx':[(None,.35,'crack',1),('concrete',0,'boom',.8),('concrete',.4,'womp',.8)]}),
("Nearly had him.",r_zap,'tense',{'gap':1.1,'sfx':[(None,.25,'riser',.8),(None,.8,'pop',1)]}),
("Jump six. A little further back.",D,'tense',{'n':5}),
("Okay. Where is he? Look up.",q_up,'ominous',{'gap':.7,'sfx':[('up',0,'whoosh2',1),('up',.3,'growl',.8)]}),
("Quetzalcoatlus. It was nearly as tall as a giraffe, with wings as wide as a small plane.",q_size,'tense',{'sfx':[('giraffe',0,'pop',.9),('plane',0,'whoosh2',.8)]}),
("It walked around on all fours. And it may have picked up baby dinosaurs, like a heron picks up frogs.",q_walk,'ominous',{'sfx':[('baby',0,'crack',.7)]}),
("It was so heavy, that to take off, it probably had to jump.",q_jump,'warm',{'gap':.6,'sfx':[('jump',0,'boom',.7),('jump',.05,'whoosh2',.9)]}),
("There's Gary! I'm so close.",q_snack,'warm',{'gap':.25,'sfx':[('Gary',0,'shimmer',.7)]}),
("And he's been taken away.",q_off,'warm',{'gap':1.0,'sfx':[(None,.1,'whoosh2',1),(None,.6,'boom',.7)]}),
("Jump seven. Seventy-five million years ago.",D,'ominous',{'n':6}),
("Everyone says the dinosaurs ruled the world. Nobody told this thing.",d_rule,'ominous',{'sfx':[('nobody',0,'splash',.9)]}),
("Deinosuchus. The name means, terror crocodile.",d_name,'chaos',{'sfx':[('terror',0,'growl',1)]}),
("It was over thirty feet long, and its teeth, were the size of bananas.",d_ban,'tense',{'sfx':[('thirty',0,'boom',.6),('bananas',0,'pop',1)]}),
("And we know what it ate. Because we've found its bite marks, in dinosaur bones.",d_bone,'ominous',{'sfx':[('bite',0,'crack',.9)]}),
("It would wait at the edge of the water, for somebody to come and have a drink.",d_wait,'tense',{'gap':.3,'sfx':[(None,.5,'heart',.9),(None,2.2,'heart',.9)]}),
("Gary. Do not have a drink.",d_no,'tense',{'gap':.5,'sfx':[(None,.2,'heart',1)]}),
("Phew.",d_snap,'chaos',{'gap':1.5,'sfx':[(None,.1,'riser',.7),(None,.55,'boom',1.1)]}),
("Jump eight. Three hundred and twenty-six million years ago.",D,'tense',{'n':7}),
("Good news. We're in England!",g_eng,'warm',{'sfx':[('England',0,'bell',.7)]}),
("Bad news. This is a millipede. And it's as long as a car.",g_meet,'chaos',{'sfx':[(None,.2,'boom',.7),('car',0,'boom',.8)]}),
("It weighed about fifty kilos. So that's a big dog. But with a lot more legs.",g_wt,'warm',{'sfx':[('dog',0,'pop',.9),('legs',0,'womp',.6)]}),
("Scientists found it by accident in twenty eighteen, when a chunk of cliff fell onto a beach, and split open.",g_find,'tense',{'sfx':[('fell',.6,'boom',1),('split',0,'crack',1)]}),
("And Gary is riding it. He's having a lovely time, actually.",g_ride,'warm',{'gap':.3,'sfx':[('riding',0,'boom',.7)]}),
("Oh, come on! Two jumps left.",g_zap,'tense',{'gap':.6,'sfx':[(None,.35,'riser',.8),(None,.9,'pop',1),('Two',0,'boom',.6)]}),
("Jump nine. Three hundred and sixty million years ago.",D,'ominous',{'n':8}),
("There are no dinosaurs. No birds. No flowers. There's just, this.",k_none,'ominous',{'sfx':[('this',0,'growl',1)]}),
("Dunkleosteus. A fish, wearing armour made of bone.",k_arm,'ominous',{'sfx':[('armour',0,'clink',.9)]}),
("It didn't have teeth. It had blades, growing straight out of its jaws.",k_blade,'chaos',{'sfx':[('blades',0,'clink',1),('blades',.05,'crack',.7)]}),
("It could open its mouth in a fiftieth of a second. So fast, that its dinner got sucked in.",k_suck,'chaos',{'sfx':[('fiftieth',0,'pop',.8),('sucked',0,'whoosh2',1)]}),
("And scientists think it could bite a shark in half.",k_half,'chaos',{'gap':.3,'sfx':[('half',0,'crack',1),('half',.03,'boom',.9)]}),
("Gary! Grab my hand!",k_grab,'fight',{'gap':.5,'sfx':[('Grab',0,'riser',1)]}),
("I missed.",k_miss,'calm',{'gap':1.2,'sfx':[(None,.2,'riser',.8),(None,.8,'pop',1)]}),
("One jump left. If he isn't there, I've lost him.",k_one,'calm',{'gap':.6,'sfx':[('One',0,'heart',1),(None,1.4,'heart',1)]}),
("Jump ten.",D,'ominous',{'n':9,'mystery':1}),
("There's no name on the screen. It's just, water.",w_none,'ominous',{'gap':.3}),
("Something down here has a heart as heavy as a piano.",w_heart,'ominous',{'sfx':[(None,.3,'heart',1),(None,1.5,'heart',1),('piano',0,'pop',.8)]}),
("Its tongue can weigh as much as an elephant.",w_tong,'tense',{'sfx':[('elephant',0,'boom',.8)]}),
("And its voice can travel for hundreds of miles.",w_voice,'ominous',{'gap':.3,'sfx':[(None,.1,'rumble',1)]}),
("It's bigger than the T. rex. It's bigger than the megalodon. As far as we know, it's the biggest animal that has ever lived.",w_size,'chaos',{'gap':.3,'sfx':[('rex',0,'pop',.8),('megalodon',0,'pop',.8),('biggest',0,'boom',1)]}),
("So I looked at the date, to see how far back I'd come.",w_date,'tense',{'gap':.3,'sfx':[('date',0,'beep',.7)]}),
("It says, today.",w_rev,'warm',{'gap':1.8,'sfx':[('today',0,'boom',1),('today',.1,'shimmer',1)]}),
("The biggest monster of all time, isn't extinct. It's a blue whale. And it eats tiny shrimp things.",w_blue,'warm',{'sfx':[('blue',0,'shimmer',.8),('shrimp',0,'pop',.8)]}),
("We nearly lost them, too. We hunted them, until there were hardly any left. But now, their numbers are going up.",w_hunt,'calm',{'sfx':[('hardly',0,'boom',.6),('going up',0,'bell',.9)]}),
("And sitting on the back of this one, is Gary!",w_gary,'warm',{'gap':.8,'sfx':[('Gary',0,'shimmer',1),('Gary',.05,'bell',.8)]}),
("So I gave him back his hat, and I took him home.",w_hat,'warm',{'gap':.9,'sfx':[('hat',0,'pop',1),('hat',.4,'shimmer',.8)]}),
("There's just one problem. I left the door open.",o_door,'tense',{'gap':1.4,'sfx':[('left',.1,'riser',.8),('left',.45,'growl',1),('left',.5,'boom',.9)]}),
("So subscribe, to see what gets out. And tell me which one you'd least like to find in your kitchen.",o_sub,'fight',{'gap':.2,'sfx':[('subscribe',.1,'pop',1),('subscribe',.2,'bell',1),('gets out',0,'growl',.8)]}),
("Then watch this one. It's where I sent Gary to space. He's forgiven me. I think.",o_end,'warm',{'gap':6.0}),
]
REVEAL=[i for i,x in enumerate(SCRIPT) if x[1] is w_rev][0]+1
if __name__=='__main__': main(globals())
