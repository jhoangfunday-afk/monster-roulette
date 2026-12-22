"""Every Deep Sea Monster Explained. Script + shots. See explain.py for the engine."""
from sea import *
from explain import *
V='am_fenrir'; SPEED=1.09; TITLE='Every Deep Sea Monster Explained'
STOPS=[('barreleye','THE BARRELEYE',600,'2ec4b6',.62),('vampire','THE VAMPIRE SQUID',900,'e5446d',.72),('squid','THE COLOSSAL SQUID',1000,'ff7b39',.5),('blobfish','THE BLOBFISH',1200,'f49ac1',.62),
 ('goblin','THE GOBLIN SHARK',1300,'8f5bd6',.5),('isopod','THE GIANT ISOPOD',2000,'5b8def',.62),('gulper','THE GULPER EEL',3000,'ffc233',.55),('angler','THE ANGLERFISH',5000,'1fa3c9',.62),
 ('dumbo','THE DUMBO OCTOPUS',6957,'7ac74f',.85),('snailfish','THE SNAILFISH',8336,'ff5d5d',.58)]
# ---- shots: f(G,lt,d) ----
def follow(name,dep,z=(1,1.12),x=(-900,0),y=0,s=1.,floor=0,kw=None,ent=.9,sub_=None):
    def f(G,t,d):
        G.bg(dep,floor,t*26); u=eo(t/ent); G.cam(lerp(z[0],z[1],ss(t/d)))
        if sub_: G.put(sub,-640,sub_[1]+14*math.sin(t*1.6),.62,mood=sub_[0],light=.8)
        G.put(CAST[name],lerp(x[0],x[1],u)+18*t,y+12*math.sin(t*1.7),s,**(kw(t,d) if kw else {}))
    return f
def close(name,dep,fx,fy,z,kw=None,s=1.,extra=None,floor=0,drift=14):
    def f(G,t,d):
        G.bg(dep,floor,t*18); zz=lerp(z*.94,z*1.1,ss(t/d)); G.c.scale(zz,zz); G.c.translate(-fx-drift*(t/d-.5),-fy); G.put(CAST[name],0,0,s,**(kw(t,d) if kw else {}))
        if extra: extra(G,t,d)
    return f
def react(mood,dep,line=None,at_=0,talk=0,col='6a3fd0'):
    def f(G,t,d):
        G.burst(col); k=back(t/.35); G.c.save(); G.c.scale(k,k); G.put(mo,0 if not line else -380,60,1.75,mood=mood,look=(.35,0),talk=talk); G.c.restore()
        if line: G.pop(line,400,-40,t-at_,150)
    return f
def intro_board(dark=True):
    def f(G,t,d): G.board(STOPS,t,dark)
    return f
def descend(G,t,d): G.bg(lerp(20,2500,ss(t/d)),0,0); G.streaks(t,2.2); G.put(sub,-260,40*math.sin(t*2)-60+90*ss(t/d),1.,mood='happy',talk=0); G.gauge_big(lerp(0,8336,ss(t/d)**1.4),420,-40)
def lastshadow(G,t,d):
    G.bg(8300,1,t*12); G.cam(1+.12*t/d); G.c.push_group(); G.put(snailfish,120,60,1.05); G.c.pop_group_to_source(); G.c.paint_with_alpha(.0)
    G.shadow(snailfish,140,70,1.0); G.put(sub,-600,-40+10*math.sin(t*2),.6,mood='scared'); G.pop('?',160,-190,t-.7,230,h('ffd23e'))
def splash(G,t,d):
    G.surface(t); y=lerp(-420,360,(t/d)**2); G.put(boat,-560,-118,.8); G.put(sub,40,y,.95,mood='wow' if t>d*.4 else 'happy',light=.2)
    if y>-60: G.splash(40,-70,t-d*.52)
# barreleye
def bar_nose(G,t,d):
    close('barreleye',600,205,-40,2.3,lambda t,d:{})(G,t,d); G.arrow(500,120,288,14,t-cue('nostrils',d),'NOSTRILS',world=(262,6))
def bar_eyes(G,t,d):
    close('barreleye',600,170,-80,2.4)(G,t,d); G.arrow(-420,-300,0,0,t-cue('green tubes',d),'ACTUAL EYES',world=(140,-90))
def bar_up(G,t,d):
    G.bg(560,0,t*20); G.cam(1.05); G.put(barreleye,-120,190,.95); x=-120+175*.95
    G.c.save(); G.c.set_operator(C.OPERATOR_ADD); G.c.set_source(lin(0,90,0,-520,(.4,1,.5,.35),(.4,1,.5,0.))); poly(G.c,[(x-50,60),(x+60,60),(x+240,-540),(x-230,-540)]); G.c.fill(); G.c.restore()
    for i in range(3): G.put(jelly,x-170+i*160+60*math.sin(t*.7+i),-330+30*math.sin(t+i*2)-i*24,.9)
def bar_bite(G,t,d):
    a=cue('swing',d); b=cue('bite',d); e=ss((t-a)/.55); G.bg(600,0,t*30); G.cam(1.25+.1*t/d,60,0); u=ss((t-b+.25)/.4)
    if t<b+.12: G.put(shrimp,410-60*u,40+10*math.sin(t*4),1.2)
    G.put(barreleye,-130+120*u,10,1.05,eyes=e,mouth=1 if b-.2<t<b+.12 else 0)
    if t>b+.1: G.pop('CHOMP!',330,-170,t-b-.1,110,h('ffd23e'))
def bar_years(G,t,d):
    G.paper(); G.put(barreleye,240,60,.95,eyes=.0); G.year(-560,-120,'1939','first described',t-.1); a=cue('stuck',d); G.pop('STUCK?',-560,190,t-a,110,h('ff5d5d'))
def bar_nine(G,t,d):
    G.paper(); a=cue('five thousand',d); b=cue('nine',d); G.count(-420,-30,5600*ss((t-a)/1.1),'DIVES',t-a+.2,h('3e6fd8'),'{:,.0f}+'); G.count(420,-30,9,'SIGHTINGS',t-b,h('ff5d5d'),'{:.0f}')
# vampire
def vam_eat(G,t,d): 
    G.bg(900,0,t*16); G.cam(lerp(1.2,1.7,ss(t/d)),0,-20); G.put(vampire,0,20+10*math.sin(t*2),1.05)
    if t>cue('what does',d): G.pop('?',330,-150,t-cue('what does',d),220,h('ffd23e'))
def vam_snow(G,t,d):
    G.bg(860,0,t*10); G.snow(t,170); G.put(vampire,-330,40,.95)
    for w,x,y in (('Dead',240,-250),('poop',420,-60),('snot',250,130)): G.pop({'Dead':'DEAD PLANKTON','poop':'POOP','snot':'SNOT'}[w],x,y,t-cue(w,d),92)
def vam_line(G,t,d): G.bg(900,0,t*10); G.snow(t,120); G.cam(1.02); G.put(vampire,-470,-60,.9,fil=1.45*ss(t/1.6)); G.pop('8x BODY LENGTH',330,-230,t-cue('eight times',d),90,h('ffd23e'))
def vam_flip(G,t,d):
    a=cue('flips',d); e=ss((t-a)/.45); G.bg(900,0,t*10); G.shake(t-a-.3,18); G.cam(1.25+.25*e,0,-60*e); G.put(vampire,0,40+60*e,1.1,cloak=e)
    if t<a+.3: G.put(sub,lerp(-1100,-620,eo(t/.7)),0,.6,mood='happy')
    else: G.put(sub,lerp(-620,-1200,eo((t-a-.3)/.8)),-30,.6,mood='scared')
def vam_soft(G,t,d): 
    b=cue('bluffing',d); G.bg(900,0,t*10); G.cam(1.5+.1*t/d,0,-60); G.put(vampire,0,100-150*ss((t-b)/.5),1.05-.2*ss((t-b)/.5),cloak=1 if t<b else 1-ss((t-b)/.5)); G.pop('SOFT',360,-150,t-cue('soft',d),110,h('ff9ad5'))
def vam_not(G,t,d):
    G.paper(); G.put(vampire,0,60,1.05); G.cross('VAMPIRE',-600,-150,t-cue('vampire',d)); G.cross('SQUID',600,-150,t-cue('squid',d)); 
    if t>cue('last',d): G.pop('LAST OF ITS FAMILY',0,-385,t-cue('last',d),84,h('ffd23e'))
# colossal
def sq_weight(G,t,d):
    G.paper(); a=cue('horse',d); 
    y=26*math.sin(min(t,1.2)*4)*math.exp(-t*2); line(G.c,[(-620,170+y),(620,170-y)],OL,24); poly(G.c,[(0,176),(-90,330),(90,330)]); fs(G.c,h('ffc928'),8); G.put(squid,-330,70+y,.72); 
    if t>a-.3: G.put(horse,360,170-150*1.02-y-(1-eo((t-a+.3)/.4))*600,1.0)
    G.pop('500 KG',-330,-190,t-cue('five hundred',d),130)
def sq_eye(G,t,d):
    G.bg(1000,0,t*14); G.c.save(); G.cam(2.6+.2*t/d,86,0); G.put(squid,0,0,1); G.c.restore(); b=t-cue('football',d)
    if b>0: k=back(b/.35); G.c.save(); G.c.translate(560,60); G.c.scale(k,k); football(G.c,176); G.c.restore(); G.pop('SAME SIZE',560,-210,b-.3,90,h('ffd23e'))
def sq_hook(G,t,d):
    G.bg(1000,0,t*14); e=t-cue('spin',d); G.c.translate(-60,0)
    w=tent(G.c,-1000,60,0,980,120,80,t,0,-.12,.12,lin(0,-60,0,120,h('f0563c'),h('8e1a24')),12,sp=1.6); x,y=w[-1]; ell(G.c,x+170,y,250,110,f=lin(0,y-110,0,y+110,h('f0563c'),h('8e1a24')),lw=12)
    for k in range(5):
        for s in (-1,1):
            G.c.save(); G.c.translate(x+k*88,y+s*78); G.c.rotate((e*7 if e>0 else 0)*(1 if k%2 else -1)); ell(G.c,0,0,26,f=h('ffd9b0'),lw=7); path(G.c,[(-12,0),(-10,-50),(18,-86),(60,-80),(28,-58),(14,-6)]); fs(G.c,h('fff3d2'),7); G.c.restore()
def sq_whale(G,t,d):
    a=cue('bits',d); b=cue('inside',d); G.bg(1000,0,t*20); G.cam(1.0); e=ss((t-b+.2)/.6); 
    if t<b+.35: G.put(squid,lerp(700,430,e),110+20*math.sin(t*2),.42*(1-.5*e))
    G.put(whale,-240+90*e,0,.95,mouth=e*(1-ss((t-b-.4)/.3))); G.year(-520,-330,'1925','',t-.2)
    if t>a: G.pop('BITS',560,-280,t-a,110,h('ffd23e'))
def sq_100(G,t,d):
    G.paper(); n=1925+100*ss((t-.2)/(d*.72)); G.count(0,-60,n,'STILL NOT FILMED' if n<2024.5 else 'FINALLY',t+.3,h('3e6fd8') if n<2024.5 else h('ff5d5d'),'{:.0f}',300)
def sq_baby(G,t,d):
    a=cue('baby',d); G.bg(600,0,t*10); G.cam(1+.5*ss((t-a)/.8),0,0)
    if t<a: G.shadow(squid,60,0,1.3)
    else: G.put(squid,20,0,.42*back((t-a)/.4),baby=True); glow(G.c,20,0,330,(.3,.7,1),.3)
    G.put(sub,-520,40,.5,mood='scared' if t<a else 'love',light=.6)
    if t>a: G.pop('30 CM',330,-120,t-cue('Thirty',d),80,h('ffd23e'))
# blobfish
def bl_vote(G,t,d):
    G.burst('f49ac1'); G.c.save(); G.c.rotate(-.04); rrect(G.c,-480,-300,960,560,18); fs(G.c,(1,1,1),8); rrect(G.c,-446,-266,892,450,6); fs(G.c,h('9fd0e8'),5); G.c.restore(); G.put(blob,0,20,1.02); a=t-cue('ugliest',d)
    if a>0: G.c.save(); G.c.rotate(.05); G.pop("WORLD'S UGLIEST",0,238,a,120,h('ff5d5d')); G.c.restore()
def bl_press(G,t,d):
    G.bg(1200,1,t*8); G.cam(1.05); s=1; G.put(blobfish,0,90,.95); a=t-cue('holds',d)
    for i in range(12):
        q=i*math.pi/6; r=lerp(560,400,ss(a/.6))+18*math.sin(t*5+i); x,y=math.cos(q)*r,90+math.sin(q)*r*.66; G.c.save(); G.c.translate(x,y); G.c.rotate(q+math.pi); path(G.c,[(-46,-14),(10,-14),(10,-36),(56,0),(10,36),(10,14),(-46,14)],k=60); fs(G.c,(.5,.85,1,.9),6); G.c.restore()
    G.pop('100x PRESSURE',0,-330,t-cue('hundred',d),110,h('ffd23e'))
def bl_sag(G,t,d):
    a=cue('gone',d); u=ss(t/a); 
    if t<a: G.bg(lerp(1200,40,u),0,0); G.streaks(t,-2.4); G.put(blobfish,0,40,.95); line(G.c,[(150,-110),(150,-700)],OL,9)
    else:
        G.surface(t,deck=True); k=1-.35*math.exp(-(t-a)*5)*math.cos((t-a)*16); G.c.save(); G.c.translate(0,280); G.c.scale(1/k,k); G.c.translate(0,-160); G.put(blob,0,0,.98); G.c.restore(); G.pop('SPLAT',420,-260,t-a,130,h('ff5d5d'))
def bl_space(G,t,d):
    G.space(t); a=cue('photo',d); b=cue('ugly',d); G.put(mo,-120,20,1.05*(1+.05*math.sin(t*3)),mood='scared' if t>.8 else 'wow'); G.c.save(); ell(G.c,-120,-10,270,f=(.6,.85,1,.16),lw=8,ol=(.85,.95,1,.8)); G.c.restore()
    G.pop('UGLY.',470,-60,t-b,170,h('ff5d5d')); G.flash=max(0,1-(t-a)/.3) if t>a else 0
# goblin
def go_slow(G,t,d):
    G.bg(1300,0,t*8); G.cam(1.0); G.put(goblin,lerp(-160,20,t/d),30+14*math.sin(t),.92,amp=30)
    for w,x,y in (('pink',-560,-300),('floppy',0,-330),('slow',560,-300)): G.pop(w.upper(),x,y,t-cue(w,d),100,h('ffc9cb'))
    if t>cue('catch',d)-1: G.put(shrimp,560,-60+30*math.sin(t*6),1.1)
def fire(at0,sp=1,z=1.5,label=None):
    def f(G,t,d):
        a=cue(at0,d) if at0 else .5; e=(t-a)/sp; j=eo(e/.13) if e<.5 else 1-ss((e-.5)/.6); j=cl(j) if e>0 else 0; G.bg(1300,0,t*(20 if sp==1 else 5)); G.shake(e-.1 if sp==1 else -1,26); G.cam(z+.1*t/d,250,30)
        x=520 if e<.1 else None
        if x: G.put(shrimp,x-10*math.sin(t*3),50,.95)
        G.put(goblin,0,0,1,jaw=j,amp=8)
        if e>.1 and label: G.c.identity_matrix(); G.c.translate(960,540); G.pop(label,-430,-300,t-a-.1,150,h('ffd23e'))
        if sp>1: G.c.identity_matrix(); G.c.translate(960,540); G.pop('SLOW-MO',620,-380,t-.1,70,(1,1,1))
    return f
def go_speed(G,t,d): fire(None,1,1.25)(G,t,d); G.c.identity_matrix(); G.c.translate(960,540); G.pop('FASTEST JAWS OF ANY SHARK',0,-370,t-.7,96,h('ffd23e'))
def go_you(G,t,d):
    G.burst('8f5bd6'); a=cue('seventeen',d); e=ss((t-a)/.15); G.put(mo,-300,60,1.6,mood='wow' if t>a else 'happy',arms=False)
    if t>a: x=lerp(-300,250,e); G.c.save(); path(G.c,[(-290,170),(x,120),(x+40,170),(x,230),(-290,250)]); fs(G.c,PUD,9); ell(G.c,x+20,180,120,86,f=h('3a0f33'),lw=9); teeth(G.c,[(x-60+k*30,120) for k in range(6)],50,w=24); teeth(G.c,[(x-60+k*30,246) for k in range(6)],46,True,w=24); G.c.restore(); G.pop('17 CM',500,-120,t-a-.1,150,h('ffd23e'))
def go_back(G,t,d): 
    j=1-ss(t/.7); G.bg(1300,0,t*14); G.cam(1.35,120,0); G.put(goblin,0,0,1,jaw=j,amp=10); G.pop('...',480,-160,t-1.1,150) if t>1.1 else 0
# isopod
def iso_louse(G,t,d):
    G.garden(); b=cue('cousin',d); k=lerp(.16,.95,ss((t-b)/.5)); G.put(isopod,lerp(80,0,ss((t-b)/.5)),lerp(120,60,ss((t-b)/.5)),k)
    if t<b: G.c.save(); G.c.translate(-20,20-140*ss(t/.8)); G.c.rotate(-.25*ss(t/.8)); path(G.c,[(-240,90),(-210,-30),(-60,-90),(150,-70),(250,20),(220,100)]); fs(G.c,h('8d8f99'),9); G.c.restore()
def iso_foot(G,t,d):
    G.paper(); a=cue('foot',d); G.put(isopod,0,-90,1.15,walk=.5); 
    if t>a-.2: k=eo((t-a+.2)/.4); G.c.save(); G.c.translate(lerp(-1200,-30,k),230); path(G.c,[(-300,-10),(-280,-70),(-180,-86),(20,-56),(200,-50),(270,-10),(240,40),(-250,46)]); fs(G.c,h('f1c39b'),9); [ell(G.c,262-i*6,-26+i*15,24-i*2,14,f=h('f7d3b4'),lw=5) for i in range(5)]; G.c.restore()
    G.pop('14 LEGS',-560,-300,t-cue('fourteen',d),90,h('ffd23e'))
def iso_whale(G,t,d):
    G.bg(2000,1,t*6); y=lerp(-700,140,ss(t/1.3)); G.c.save(); G.c.translate(140,y); G.c.rotate(.06); G.c.scale(.72,-.72); whale(G.c,0); G.c.restore(); G.shake(t-1.25,20)
    for i in range(6): x0=-900 if i%2 else 1100; u=eo((t-1.2-i*.12)/1.2); G.c.save(); G.c.translate(lerp(x0,-420+i*170,u),330-(i%3)*18); s=.3*(1+.25*ss((t-2.4)/1.5)); G.c.scale(s*(1 if i%2 else -1),s); isopod(G.c,t+i,1 if u<1 else .3); G.c.restore()
def iso_wait(G,t,d): G.bg(2000,1,0); G.cam(1.1+.15*t/d,0,60); G.put(isopod,0,250,.8,walk=0); G.pop('. . .',0,-160,t-.8,170)
def iso_no1(G,t,d):
    G.tank(); a=cue('stopped',d); u=ss((t-1.6)/.5); 
    if u<1: G.c.save(); G.c.translate(lerp(520,260,ss(t/1.4)),170); G.c.scale(-.62*(1-u),.62*(1-u)); fish(G.c,t); G.c.restore()
    G.put(isopod,-60,210,.8,walk=.4 if t<a else 0,sad=t>a); G.year(-560,-250,'2009','last meal',t-cue('January',d)); 
    if t>a: G.pop('NOPE',420,-120,t-a,140,h('ff5d5d'))
def iso_years(G,t,d):
    G.tank(); G.put(isopod,0,210,.85,walk=0,sad=True); ks=['One','Two','Three','Four','Five']; n=sum(t>cue(w,d) for w in ks)
    for i in range(n): G.pop(str(i+1),-560+i*280,-190,t-cue(ks[i],d),190,h('ffd23e') if i<4 else h('ff5d5d'))
    G.pop('YEARS WITHOUT FOOD',0,-20,t-cue('Five',d)-.5,84)
def iso_no(G,t,d):
    G.tank(); a=cue('no',d); x=lerp(620,250,abs(math.sin(t*1.7))); G.c.save(); G.c.translate(x,170); G.c.scale(-.5,.5); fish(G.c,t); G.c.restore(); G.put(isopod,-160,210,.85,walk=0,sad=True); G.pop('NO.',-40,-160,t-cue('saying no',d),170,h('ff5d5d'))
def fish(c,t=0):
    P,f=body([(-200,14,14),(-120,40,40),(0,66,60),(120,50,48),(176,10,16)],t,60,amp=10); fan(c,-190,f(-190),math.pi,1.1,90,6,h('5f86a8'),t); path(c,P); fs(c,lin(0,-66,0,60,h('7fb0d4'),h('dfeef8')),7); eye(c,116,-10,15,h('ffcf4a'),lw=5)
# gulper
def gu_mouth(G,t,d):
    G.paper(); G.put(gulper,160,40,1.0,k=.999,light=0); G.arrow(560,-330,0,0,t-cue('mouth',d),'MOUTH',world=(330,-40)); G.arrow(-560,-250,0,0,t-cue('tail',d),'TAIL',world=(-330,20))
def gu_inf(G,t,d):
    a=cue('opens',d); G.bg(3000,0,t*10); e=(t-a)/.55; G.shake(t-a,16); G.cam(1.15); G.put(gulper,60,0,1.05,k=cl(e)); G.put(sub,-640,250,.42,mood='happy' if t<a else 'wow',light=.4)
def gu_scoop(G,t,d):
    a=cue('scoop',d); u=ss((t-a)/.7); G.bg(3000,0,t*18); G.cam(1.02); 
    for i in range(7): x=620-i%3*50; y=-60+i*34; k=ss(cl(u*1.5-i*.06)); G.put(shrimp,lerp(x+30*math.sin(t*3+i),210,k),lerp(y-60,60,k),.75*(1-.8*k)) if k<.98 else 0
    G.put(gulper,lerp(-160,60,u),0,1.0,k=.999)
def gu_team(G,t,d):
    G.control(); G.put(gulper,120,-150,.62,k=cl((t-1.1)/.5)); 
    for i,m in enumerate(('wow','laugh','wow')): G.put(mo,-520+i*520,300+8*math.sin(t*8+i),.62,mood='happy' if t<1.2 else 'laugh' if t>cue('laughing',d)-.3 else m,look=(0,-.8),arms=t>1.2)
def gu_tail(G,t,d): 
    G.bg(3000,0,t*8); G.cam(2.0,-560,30); G.put(gulper,0,0,1,light=1.7); b=cue('bait',d); G.put(shrimp,lerp(-300,-520,ss(t/d)),120,.6)
# angler
def an_lure(G,t,d):
    a=cue('light',d); e=ss((t-a+.2)/.4); b=cue('teeth',d)-1.0; G.bg(5000,0,t*6); G.cam(lerp(1.7,1.1,ss((t-b)/.8)),lerp(330,60,ss((t-b)/.8)),lerp(-190,-20,ss((t-b)/.8)))
    if t<b: glow(G.c,322,-186,520*e,(.25,.85,1),.8); ell(G.c,322,-186,27,f=h('a5f6ff'),lw=5)
    else: G.put(angler,0,0,1,mouth=.4+.4*ss((t-b)/.6))
    G.put(shrimp,520-60*t/d,-150,.55)
def an_size(G,t,d):
    G.paper(); G.put(angler,-250,10,1.15,mouth=.4,lure=.0); b=cue(' male',d); G.pop('SHE',-250,-400,t-cue('female',d),100,h('ff5da2'))
    if t>b: G.put(male,520,60,.3); G.pop('HE',520,-60,t-b,100,h('3e6fd8')); G.pop('UP TO 60x SMALLER',520,220,t-cue('sixty',d),80,OL_)
OL_=(1,1,1)
def an_bite(G,t,d):
    a=cue('bites',d); u=ss(t/a); G.bg(5000,0,t*8); G.cam(1.45,-40,130); G.put(angler,0,0,1,mouth=.25,males=1 if t>=a else 0,look=(-.4,.6) if t>a else (.3,0))
    if t<a: G.c.save(); G.c.translate(lerp(-520,-30,u),lerp(330,262,u)); G.c.rotate(-1.1*u*u); G.c.scale(.62,.62); male(G.c,t*1.6); G.c.restore()
    else: G.pop('CHOMP',210,270,t-a,80,h('ff5da2'))
def an_fuse(G,t,d):
    G.paper(); e=ss(t/d); c=G.c; c.save(); c.translate(0,-70); path(c,[(-1100,-500),(1100,-500),(1100,-60),(500,-30),(120,-40-30*e),(-120,-40-30*e),(-500,-30),(-1100,-60)]); fs(c,h('6d4557'),9)
    c.save(); c.translate(0,60+10*math.sin(t*3)); c.rotate(-math.pi/2); c.scale(2.2,2.2); c.translate(-80,0); fan(c,-84,0,math.pi,1.2,34,5,h('7a5a4e'),t,lw=4); P,f=body([(-90,5,5),(-50,16,15),(10,30,26),(60,26,24),(92,14+16*e,14+16*e)],0,30); path(c,P); fs(c,mix(h('c79a7e'),h('8d5f68'),e),4)
    if t<cue('eyes',d): eye(c,48,-6,15,h('ffcf4a'),lw=3)
    else: line(c,[(36,-14),(60,4)],(1,1,1),5); line(c,[(60,-14),(36,4)],(1,1,1),5)
    c.restore()
    for s in (-1,1):
        p=[(s*26,-330),(s*46,-200),(s*18,-60),(s*30,60),(s*10,170)]; line(c,p,h('b5122e'),13)
        for q in range(4): z=((t*.6+q/4)%1)*4; i=int(min(3,z)); v=z-i; ell(c,lerp(p[i][0],p[i+1][0],v),lerp(p[i][1],p[i+1][1],v),9,f=h('ff6b7d'),lw=0)
    c.restore()
    G.pop('SHARED BLOOD',-560,60,t-cue('blood',d),84,h('ff5d5d')); G.pop('NO EYES',560,0,t-cue('eyes',d),84,h('3e6fd8')); G.pop('ORGANS: GOING',560,170,t-cue('organs',d),74,h('3e6fd8'))
def an_many(G,t,d):
    b=cue('eight',d); n=1+int(cl((t-1.0)/(b-1.0))*7) if t>1 else 1; G.bg(5000,0,t*8); G.cam(1.08,0,20); G.put(angler,-40,20,1,mouth=.6,males=n); G.pop(f'{n} BOYFRIEND'+('S' if n>1 else ''),470,190,1,84,h('ff5da2'))
# dumbo
def du_fly(G,t,d): G.bg(6900,0,t*40); G.cam(1.15); G.put(dumbo,lerp(-500,260,ss(t/d)),-20-70*abs(math.sin(t*1.8)),1.05); G.put(sub,-640,220,.45,mood='love',light=.3)
def du_ruler(G,t,d):
    G.paper(); G.put(dumbo,0,-60,1.3); c=G.c; rrect(c,-300,240,600,76,8); fs(c,h('ffd23e'),8); [line(c,[(-280+i*20,240),(-280+i*20,262 if i%5 else 280)],OL,4) for i in range(29)]; G.pop('CUTEST OCTOPUS ON EARTH',0,-425,t-cue('cutest',d),84,h('ff9ad5'))
def du_worm(G,t,d):
    a=cue('lands',d); b=cue('swallows',d); u=ss((t-a+.3)/.5); G.bg(6950,1,t*5); G.shake(t-a-.2,14); G.cam(1.2,0,90); 
    if t<b: G.put(worm,0,330,1)
    G.put(dumbo,0,lerp(-260,215,u),.95,mood='eat' if t>a-.3 else 'cute',spread=u*(1-ss((t-b)/.5))); G.pop('GULP',330,20,t-b,110,h('ffd23e'))
def du_ink(G,t,d):
    G.paper(); b=cue('This one',d); G.c.save(); G.put(tealocto,-450,40,1.0,ink=ss((t-.7)/.7)); G.c.restore(); G.put(dumbo,450,40,1.0); G.pop('INK',-450,-330,t-.7,100,h('3e6fd8')); G.pop('NO INK',450,-330,t-b,100,h('ff5d5d'))
def tealocto(c,t=0,ink=0):
    if ink>0: [ell(c,130+70*math.cos(i*1.3)*ink*1.6+90*ink,60+60*math.sin(i*2.1)*ink*1.5,90*ink,f=(.07,.05,.13,.85),lw=0) for i in range(8)]
    for i in range(6): tent(c,-90+i*36,70,math.pi/2+(i-2.5)*.16,170,40,10,t,i,(i-2.5)*.35,.4,h('2f9e9a'),6)
    path(c,[(-120,80),(-130,-60),(-70,-150),(0,-170),(70,-150),(130,-60),(120,80),(0,104)]); fs(c,rad(-40,-90,260,h('8fe6dc'),h('41bdb4'),h('237f80')),7)
    for s in (-1,1): eye(c,s*44,-6,28,h('ffcf4a'),(.2,0))
def du_rec(G,t,d): G.bg(6957,1,t*8); G.cam(1.05); G.put(dumbo,-330,60,1.0); G.camrig(520,150); G.pop('6,957 M',150,-280,t-cue('six thousand',d),170,h('ffd23e')); G.pop('DEEPEST OCTOPUS EVER SEEN',150,-130,t-cue('deepest',d),70)
# snailfish
def sn_ev(G,t,d):
    G.surface(t,low=True); c=G.c; k=eo(t/1.0); c.save(); c.translate(0,560+900*(1-k)); P=[(-900,0),(-520,-330),(-400,-300),(-150,-800),(-60,-760),(40,-985),(120,-880),(200,-900),(430,-420),(560,-450),(900,0)]; poly(c,P); fs(c,lin(0,-985,0,0,h('dfe9f2'),h('6b7f95'),h('33475e')),9); poly(c,[(-150,-800),(-60,-760),(40,-985),(120,-880),(200,-900),(236,-830),(120,-790),(60,-840),(-30,-700),(-110,-720)]); fs(c,(1,1,1),6); c.restore()
    c.rectangle(-1000,-380,2000,1000); src(c,(.05,.3,.5,.45)); c.fill(); G.pop('EVEREST',-420,-160,t-cue('Everest',d),110); G.arrow(470,-460,0,0,t-cue('tip',d),'JUST THE TIP',world=(60,-405))
def sn_press(G,t,d): 
    G.bg(8336,1,0); n=800*ss(t/(d*.6)); G.count(0,-120,n,'TIMES THE PRESSURE AT THE BEACH',t+.3,h('ff5d5d'),'{:.0f}x',260,light=True); s=1-.06*math.sin(t*9)*ss(t); G.c.save(); G.c.translate(0,250); G.c.scale(1/s,s); G.put(sub,0,0,.62,mood='scared'); G.c.restore()
def sn_guess(G,t,d):
    G.bg(8336,1,0); G.cam(1+.1*t/d); a=cue('teeth',d); b=cue('armour',d); c=G.c; c.save(); c.translate(0,30); ell(c,0,0,520,330,f=(.02,.02,.05),lw=0)
    for s in (-1,1): glow(c,s*180,-110,150,(1,.15,.1),.8); ell(c,s*180,-110,46,30,f=h('ff4b3a'),lw=0,rot=s*.3)
    if t>a: teeth(c,[(-260+k*58,40) for k in range(10)],150,w=50,col=(.8,.85,.9)); 
    if t>b: [(path(c,[(-60+x,-250),(x,-390),(60+x,-250)],k=40),fs(c,h('3b4250'),7)) for x in range(-360,361,120)]
    c.restore()
def sn_reveal(G,t,d): G.bg(8336,1,t*10); G.cam(1.0+.3*ss(t/d)); glow(G.c,0,40,560,(1,.75,.85),.3); G.put(snailfish,lerp(900,40,eo(t/.7)),40+14*math.sin(t*2),.95); G.put(sub,-660,-170,.42,mood='love',light=.4); G.pop('HELLO',330,-190,t-.8,90,h('ff9ad5'))
def sn_soft(G,t,d):
    G.paper(); G.put(snailfish,0,0,1.15); 
    for w,x,y,s in (('scales',-560,-300,'NO SCALES'),('armour',0,-350,'NO ARMOUR'),('see-through',560,-300,'SEE-THROUGH')): G.pop(s,x,y,t-cue(w,d),82,h('ff9ad5'))
def sn_squish(G,t,d):
    a=cue('squishy',d); G.bg(8336,1,0); k=1+.28*math.sin((t-a)*9)*math.exp(-(t-a)*1.4) if t>a else 1; G.c.save(); G.c.translate(0,60); G.c.scale(k,1/k); G.put(snailfish,0,0,1.0); G.c.restore()
    for i in range(10): q=i*math.pi/5; r=470+24*math.sin(t*5+i); G.c.save(); G.c.translate(math.cos(q)*r*1.25,60+math.sin(q)*r*.62); G.c.rotate(q+math.pi); path(G.c,[(-46,-14),(10,-14),(10,-36),(56,0),(10,36),(10,14),(-46,14)],k=60); fs(G.c,(.5,.85,1,.9),6); G.c.restore()
def sn_rec(G,t,d): G.bg(8336,1,t*8); G.camrig(560,170); G.put(snailfish,lerp(-900,-200,eo(t/1.4)),60,.7); G.pop('8,336 M',120,-290,t-cue('this depth',d),170,h('ffd23e')); G.pop('DEEPEST FISH EVER SEEN',120,-140,t-cue('deepest',d),74); G.pop('(A YOUNGSTER)',-300,270,t-cue('youngster',d),60,h('ff9ad5'))
def sn_none(G,t,d): G.bg(9700,1,0); G.camrig(-420,170,1.2); G.cam(1+.12*t/d); G.pop('NO FISH',300,-90,t-cue('single',d),150,(.7,.78,.9))
def ou_deep(G,t,d): u=ss(t/d); G.bg(lerp(8336,10900,u),0,0); G.streaks(t,2.4); G.put(sub,-300,20*math.sin(t*2),.7,mood='scared'); G.gauge_big(lerp(8336,10900,u),380,-40)
def ou_pct(G,t,d): G.bg(9000,1,0); G.pop('LESS THAN',0,-330,t-.5,90); G.pop('0.001%',0,-80,t-cue('nought',d),300,h('ffd23e')); G.pop('OF THE DEEP SEA FLOOR SEEN',0,150,t-cue('deep sea',d),84)
def ou_eyes(G,t,d):
    G.bg(10000,0,0); r=random.Random(3)
    for i in range(11):
        x,y,s,a=r.uniform(-820,820),r.uniform(-400,300),r.uniform(12,42),r.uniform(0,d*.7)
        if t>a and (t+i)%2.6>.12: [ (glow(G.c,x+k*s*1.6,y,s*2.2,(1,.8,.2) if i%2 else (.3,1,.8),.35),ell(G.c,x+k*s*1.6,y,s,s*.7,f=h('ffe27a') if i%2 else h('9dffe0'),lw=0),ell(G.c,x+k*s*1.6,y,s*.2,s*.6,f=(0,0,0),lw=0)) for k in (-1,1)]
    G.put(sub,0,40,.62,mood='scared',light=.0,beam=False)
def ou_end(G,t,d):
    G.burst('6a3fd0'); G.put(mo,-560,90,1.5,mood='happy',talk=.6*abs(math.sin(t*9))*(t<d-1.2),point=(1,-.25+.1*math.sin(t*4))); c=G.c
    rrect(c,-150,-270,900,506,24); fs(c,(.09,.07,.16,.92),12,h('ffd23e')); G.pop('WATCH NEXT',300,-345,t-.2,74,h('ffd23e')); G.pop('FOLKLORE MONSTERS',300,-20,t-.4,88)
F=follow; D='dive'
SCRIPT=[
("This fish has a see-through head.",close('barreleye',600,150,-60,1.9),'chaos',{}),
("This shark fires its jaws out of its face.",fire('fires',1,1.45),'chaos',{'sfx':[('fires',0,'boom',1)]}),
("And this one doesn't just find a boyfriend. She absorbs him.",close('angler',5000,10,20,1.25,lambda t,d:dict(males=1,mouth=.3+.5*ss(t/d))),'chaos',{'sfx':[('absorbs',0,'boom',.8)]}),
("None of these are made up. They're all real, and they're all down there right now.",intro_board(True),'tense',{}),
("We're going down more than eight thousand metres. And every stop gets darker, and stranger.",descend,'tense',{'sfx':[(None,.1,'riser',.7)]}),
("The last animal lives so deep, that scientists think almost nothing with a backbone can survive below it.",lastshadow,'ominous',{'sfx':[(None,.7,'boom',.6)]}),
("So take a deep breath. Let's go.",splash,'fight',{'gap':.35,'sfx':[(None,1.15,'splash',1)]}),
("For the first two hundred metres, you've still got sunlight.",F('snailfish',90) if 0 else (lambda G,t,d:(G.bg(90,0,t*20),G.rays(t),[G.put(fish,lerp(-1200,1100,((t*.12+i*.17)%1)),-240+i*90+20*math.sin(t*2+i),.34) for i in range(6)],G.put(sub,-120,30*math.sin(t*1.5),.85,mood='happy',light=.2))),'warm',{}),
("The deepest scuba dive ever was three hundred and thirty-two metres. We're going straight past it.",(lambda G,t,d:(G.bg(332,0,0),G.streaks(t,1.2),G.put(diver,lerp(420,300,t/d),lerp(80,-640,ss((t-d*.55)/(d*.45))),1.0),G.put(sub,-360,lerp(-330,120,ss(t/d)),.8,mood='smug',light=.4),G.pop('332 M',420,-190-0*t,t-cue('three hundred',d),130,h('ffd23e')) if t<d*.68 else 0)),'warm',{}),
("Six hundred metres. The barreleye.",D,'tense',{'n':0}),
("At first it looks like a normal fish, with two sad little eyes.",F('barreleye',600,(1.1,1.5),sub_=None,s=1.1),'calm',{}),
("But those aren't its eyes. Those are its nostrils.",bar_nose,'tense',{'sfx':[('nostrils',0,'pop',1)]}),
("Its real eyes are these two green tubes, inside its head.",bar_eyes,'tense',{'sfx':[('green tubes',0,'pop',1)]}),
("The whole top of its head is a clear shield, filled with fluid. So it can stare straight up, through its own forehead.",bar_up,'ominous',{}),
("When it spots a snack, the eyes swing forward, like a pair of binoculars, and it goes in for the bite.",bar_bite,'tense',{'sfx':[('swing',0,'whoosh',.6),('bite',.1,'crack',.7)]}),
("Scientists have known about this fish since nineteen thirty-nine. But for decades, they thought those eyes were stuck.",bar_years,'calm',{}),
("And it's so rare, that one team did over five thousand dives, and met it just nine times.",bar_nine,'calm',{'gap':.3}),
("Nine hundred metres. The vampire squid.",D,'ominous',{'n':1}),
("Its scientific name means, vampire squid from hell.",F('vampire',900,(1.1,1.35),x=(0,-20),y=20,s=1.1,ent=.01),'ominous',{}),
("It's got a cloak, spikes, and huge glowing blue eyes. So what does this monster actually eat?".replace(' glowing',''),vam_eat,'ominous',{'gap':.3}),
("Poop.",react('yuck',900,'POOP',0,col='7a5a2a'),'calm',{'gap':.75,'sfx':[(None,0,'womp',.8)]}),
("Dead plankton, poop and snot, drifting down from above. Scientists call it marine snow. Which is very polite of them.",vam_snow,'calm',{}),
("It lets out a long thread, up to eight times the length of its body, and just waits for the snow to land.",vam_line,'calm',{}),
("And if something scares it, it flips its cloak inside out, and turns into a ball of spikes.",vam_flip,'chaos',{'sfx':[('flips',.1,'whoosh2',.8),('flips',.3,'boom',.7)]}),
("Except, the spikes are soft. It's completely bluffing.",vam_soft,'calm',{'sfx':[('soft',0,'pop',.9)]}),
("And it's not a vampire. It's not even a squid. It's the last survivor of its own ancient family.",vam_not,'tense',{'gap':.3,'sfx':[('vampire',0,'womp',.5),('squid',0,'womp',.5)]}),
("One thousand metres. The colossal squid.",D,'ominous',{'n':2}),
("From here down, there's no sunlight at all. And something enormous lives in the dark.",(lambda G,t,d:(G.bg(1000,0,t*8),G.shadow(squid,lerp(-900,300,t/d),-60,1.9),G.put(sub,-520,230,.42,mood='scared'))),'ominous',{'sfx':[('enormous',0,'rumble',.9)]}),
("This is the heaviest animal on Earth without a backbone. It can weigh around five hundred kilos. That's a horse.",sq_weight,'tense',{'sfx':[('horse',0,'boom',.7)]}),
("Its eyes are the size of footballs. The biggest eyes of any animal we know of.",sq_eye,'ominous',{'sfx':[('football',0,'pop',1)]}),
("And its tentacles end in hooks. Hooks that can spin.",sq_hook,'chaos',{'sfx':[('spin',0,'whoosh',.8)]}),
("People first found one in nineteen twenty-five. Well, they found bits of one. Inside a sperm whale.",sq_whale,'tense',{'sfx':[('inside',.1,'crack',.7)]}),
("Then it took a hundred years, before anyone filmed one alive in the deep.",sq_100,'tense',{'sfx':[(None,.2,'riser',.6)]}),
("And in twenty twenty-five, after all that waiting, the monster finally appeared. It was a baby. Thirty centimetres long.",sq_baby,'ominous',{'gap':.35,'sfx':[('baby',0,'shimmer',.9)]}),
("Twelve hundred metres. The blobfish.",D,'calm',{'n':3}),
("You know this face. In twenty thirteen, it was voted the world's ugliest animal.",bl_vote,'warm',{'sfx':[('ugliest',0,'womp',.8)]}),
("But that photo is really unfair.",react('smug',1200),'calm',{}),
("Down here, the pressure is over a hundred times what you're feeling right now. And all that water holds its soft body together.",bl_press,'ominous',{}),
("So at home, it looks like this. It's just, a fish.",F('blobfish',1200,(1.15,1.35),y=60,s=1.05,floor=1),'calm',{}),
("But drag it up to the surface, and all that support is gone. So it sags into a puddle.",bl_sag,'chaos',{'sfx':[('gone',0,'splash',1)]}),
("Imagine being dragged into space. Then someone takes your photo, and calls you ugly.",bl_space,'warm',{'gap':.3,'sfx':[('photo',0,'clink',1)]}),
("Thirteen hundred metres. The goblin shark.",D,'ominous',{'n':4}),
("It's pink, it's floppy, and it's slow. It really shouldn't be able to catch anything.",go_slow,'calm',{}),
("So evolution gave it a cheat code.",(lambda G,t,d:(G.burst('8f5bd6'),G.put(goblin,-60,120,.95),G.pop('CHEAT CODE',0,-250,t-cue('cheat',d),190,h('c8f542')))),'tense',{'sfx':[('cheat',0,'bell',.8)]}),
("Its jaws sit on a kind of slingshot. They fire forward, out of its face, at over three metres per second.",fire('fire',1,1.3,'WHAM!'),'chaos',{'sfx':[('fire',.05,'boom',1.1),('fire',.05,'crack',.9)]}),
("Let's see that again. Slowly.",fire('Slowly',5,1.75),'ominous',{'gap':1.5,'sfx':[('Slowly',.1,'rumble',.8)]}),
("Those are the fastest, furthest-flying jaws of any shark we've measured.",go_speed,'fight',{'sfx':[(None,.5,'boom',.9)]}),
("They shoot out by almost a tenth of its body length. If you could do that, your teeth would land seventeen centimetres in front of your face.",go_you,'warm',{'sfx':[('seventeen',.05,'boom',.7)]}),
("And then it all slides back in, like nothing happened.",go_back,'calm',{'gap':.35}),
("Two thousand metres. The giant isopod.",D,'tense',{'n':5}),
("You know those woodlice you find under a rock? Meet their cousin.",iso_louse,'warm',{'sfx':[('cousin',0,'boom',.6)]}),
("Same armour, same fourteen legs. But this one can grow longer than your foot.",iso_foot,'tense',{}),
("Food is so rare down here, that when a dead whale lands, they stuff themselves with as much as they can hold.",iso_whale,'chaos',{'sfx':[(None,1.25,'boom',1)]}),
("Then they wait. And they are very, very good at waiting.",iso_wait,'ominous',{}),
("In Japan, one called Number One, ate a fish in January, two thousand and nine. And then, it just stopped.",iso_no1,'calm',{'sfx':[('stopped',0,'womp',.7)]}),
("One year. Two years. Three. Four. Five years, without a single meal.",iso_years,'ominous',{'sfx':[(w,0,'bell',.6) for w in ('One','Two','Three','Four','Five')]}),
("The keepers kept offering. It kept saying no.",iso_no,'warm',{'gap':.35,'sfx':[('saying no',0,'womp',.6)]}),
("Three thousand metres. The gulper eel.",D,'ominous',{'n':6}),
("This is basically a mouth, with a tail attached.",gu_mouth,'tense',{}),
("Most of the time it looks like this. Thin, black, and a bit miserable. But watch what happens when it opens up.",gu_inf,'ominous',{'gap':.9,'sfx':[('opens',0,'whoosh2',1),('opens',.15,'boom',1)]}),
("In a moment, its whole head blows up like a balloon, so it can scoop up whatever's in front of it.",gu_scoop,'chaos',{'sfx':[('scoop',.1,'whoosh2',.8)]}),
("In twenty eighteen, scientists caught it on camera. And they were so surprised, you can hear them gasping and laughing.",gu_team,'warm',{'sfx':[(None,1.1,'pop',1)]}),
("And on the very tip of its tail, there's a little pink light. Which it probably uses as bait.",gu_tail,'ominous',{'gap':.3}),
("Now we fall past the wreck of the Titanic. And we keep going.",(lambda G,t,d:G.titanic(t,d)),'ominous',{'sfx':[(None,.2,'rumble',.8)]}),
("Five thousand metres. The anglerfish.",D,'ominous',{'n':7}),
("You know about the light. It's full of glowing bacteria, and it hangs right in front of those teeth.",an_lure,'ominous',{'sfx':[('teeth',-.8,'boom',.8)]}),
("But the really strange part, is the boyfriend.",react('wow',5000,col='c93b78'),'warm',{}),
("This is a female. And this, is a male. She can be sixty times his size.",an_size,'tense',{'sfx':[(' male',0,'pop',.9)]}),
("When he finds her in the dark, he bites on. And in some species, he never lets go.",an_bite,'chaos',{'sfx':[('bites',0,'crack',.9)]}),
("His mouth melts into her skin. Then their blood joins up. Then he loses his eyes, and most of his organs.",an_fuse,'ominous',{'sfx':[(None,.1,'heart',.9),('blood',0,'heart',.9),('eyes',0,'pop',.7)]}),
("Until he's just a small lump, whose only job is to be a dad.",close('angler',5000,20,230,2.6,lambda t,d:dict(males=1,mouth=.2)),'calm',{}),
("And she can collect more than one. In some species, up to eight.",an_many,'chaos',{'sfx':[('eight',0,'boom',.6)]}),
("Romantic.",react('love',5000,'ROMANTIC',0,col='c93b78'),'warm',{'gap':.8,'sfx':[(None,0,'shimmer',.8)]}),
("Almost seven thousand metres. The dumbo octopus.",D,'calm',{'n':8}),
("After all those teeth, you've earned this one.",F('dumbo',6900,(1.2,1.6),x=(0,-20),y=10,s=1.15,ent=.01),'warm',{'sfx':[(None,.1,'shimmer',.9)]}),
("It flies through the water, by flapping two fins that look just like ears.",du_fly,'warm',{}),
("It's about as long as a school ruler. And people call it the cutest octopus in the world.",du_ruler,'warm',{}),
("Unless you're a worm. Because it lands on top of you, and swallows you whole.",du_worm,'chaos',{'sfx':[('lands',0,'boom',.8),('swallows',0,'womp',.7)]}),
("Most octopuses squirt ink to hide. This one has no ink at all. It lives in total darkness, so what would be the point?",du_ink,'calm',{'sfx':[(None,.7,'splash',.6)]}),
("In twenty nineteen, one was filmed at six thousand, nine hundred and fifty-seven metres. That's the deepest octopus ever seen.",du_rec,'tense',{'gap':.35}),
("And now, the last stop. Eight thousand, three hundred and thirty-six metres.",D,'ominous',{'n':9,'mystery':1}),
("If you stood Mount Everest here, only the tip would poke out of the water.",sn_ev,'tense',{'sfx':[(None,.1,'rumble',1)]}),
("The pressure is more than eight hundred times what you'd feel at the beach.",sn_press,'ominous',{'sfx':[(None,.1,'riser',.7)]}),
("So what kind of monster could survive that? Giant teeth? Thick armour?",sn_guess,'ominous',{'gap':.45,'sfx':[('teeth',0,'boom',.8),('armour',0,'boom',.8)]}),
("Nope. It's this little guy.",sn_reveal,'warm',{'gap':.7,'sfx':[(None,.05,'shimmer',1),(None,.8,'pop',.8)]}),
("This is a snailfish. It's got no scales, no armour. It's soft, pale, and a bit see-through.",sn_soft,'warm',{}),
("And that's the trick. It doesn't fight the pressure. It's so squishy, there's nothing to crush.",sn_squish,'calm',{}),
("In twenty twenty-two, a camera near Japan filmed one at this depth. It's the deepest fish ever seen. And it was only a youngster.",sn_rec,'tense',{}),
("The same team sent cameras even deeper. They didn't see a single fish.",sn_none,'ominous',{'sfx':[('single',0,'boom',.7)]}),
("But the ocean keeps going, for another two and a half kilometres.",ou_deep,'ominous',{'sfx':[(None,.1,'riser',.7)]}),
("And humans have seen less than nought point nought nought one percent, of the deep sea floor.",ou_pct,'ominous',{'sfx':[('nought',0,'boom',1)]}),
("So the strangest animal on this planet? We probably haven't met it yet.",ou_eyes,'ominous',{'gap':.6,'sfx':[(None,.4,'heart',1)]}),
("Which one would you least like to meet in the dark? Tell me in the comments.",intro_board(False),'warm',{}),
("And if you like monsters that people did make up, watch this one next.",ou_end,'warm',{'gap':6.0}),
]
if __name__=='__main__': main(globals())
