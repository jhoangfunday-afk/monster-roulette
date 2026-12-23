"""Every Deadly Planet Explained. Gary the garden gnome tests each one. Hidden last stop: home."""
import os
os.environ.setdefault('LF_OUT','/home/claude/plan')
from explain import *
from space import *
from sea import football
V='am_fenrir'; SPEED=1.09; TITLE='Every Deadly Planet Explained'
CASTS=CASTS_; LAB=lambda st:st[2]; MLAB='??? away'
STOPS=[('venus','VENUS','25 million miles','ff9a3a',1.02),('mars','MARS','34 million miles','3fb8c8',1.02),('jupiter','JUPITER','365 million miles','6a7bff',1.02),('neptune','NEPTUNE','2.7 billion miles','ffb03a',1.02),('cancri','THE LAVA WORLD','41 light years','5b4fd8',.98),
 ('hd','THE GLASS STORM','64 light years','ff5da2',.98),('wasp','THE IRON RAIN PLANET','640 light years','2ea89a',.98),('tres','THE DARKEST PLANET','750 light years','c9b8ff',.98),('polt','POLTERGEIST','2,300 light years','b04a7a',.98),('earth','PLANET EARTH','you are here','ffd23e',1.02)]
TILEKW=dict(venus=dict(mood='angry'),mars=dict(mood='evil'),jupiter=dict(mood='smug'),cancri=dict(mood='evil'),hd=dict(mood='smug'),wasp=dict(mood='evil'),tres=dict(mood='angry'),polt=dict(mood='evil'),earth=dict(mood='happy'))
REVEAL=82; OPEN=(0,5,8); HUD0=7; CHIPEND=5
NUM=[('four hundred and sixty-five degrees','465 degrees'),('nine hundred metres','900 metres'),('nineteen eighty-two','1982'),('thirty-two minutes','32 minutes'),('a hundred and twenty-seven','127'),('sixty-three','63'),('nineteen ninety-five','1995'),('a hundred and six thousand miles','106,000 miles'),('nineteen eighty-nine','1989'),('eleven hundred miles','1,100 miles'),('fifty-five Cancri e','55 Cancri e'),('eighteen hours','18 hours'),('fifteen hundred degrees','1,500 degrees'),('five thousand, four hundred miles','5,400 miles'),('forty minutes','40 minutes'),('two thousand, four hundred degrees','2,400 degrees'),('Only fifteen hundred','Only 1,500'),('a hundred and sixty times','160 times'),('nineteen ninety-two','1992'),('two hundred and fifty million','250 million'),('a hundred and nine billion','109 billion'),('ninety percent','90%'),('one percent','1%')]
SAY=[('fifty-five Cancri e','fifty-five Kan-cree E')]
# ---------- effects ----------
def stamp(G,s,x,y,e,col=RED):
    if e<=0: return
    c=G.c; k=1+1.6*(1-eo(e/.16)); c.save(); c.translate(x,y); c.rotate(-.12); c.scale(k,k); w=tw(c,s,112)+70; rrect(c,-w/2,-78,w,156,20); fs(c,(1,1,1,.94),14,col); txt(c,s,0,2,112,col); c.restore()
def streak(c,t,ang,sp,n,col,L=80,w=7,seed=1):
    r=random.Random(seed); ca,sa=math.cos(ang),math.sin(ang)
    for i in range(n):
        q=r.uniform(.7,1.3); u=(r.uniform(0,2600)+t*sp*q)%2600-1300; v=r.uniform(-1150,1150); x=ca*u-sa*v; y=sa*u+ca*v; line(c,[(x,y),(x-ca*L*q,y-sa*L*q)],col,w*q,False)
def warp(c,t,sp=1.,n=130):
    r=random.Random(4)
    for i in range(n): a=r.uniform(0,6.283); u=((r.random()+t*sp*r.uniform(.5,.9))%1)**2; q=60+1150*u; line(c,[(math.cos(a)*q,math.sin(a)*q),(math.cos(a)*(q+20+190*u*sp),math.sin(a)*(q+20+190*u*sp))],[(1,1,1),(.7,.85,1),(1,.85,.95)][i%3]+(.25+.7*u,),2+6*u,False)
def bubbles(c,t,x,y,n=16,w=120,h_=300,col=(1,1,1,.8)):
    r=random.Random(6)
    for i in range(n): u=(t*r.uniform(.5,1.1)+r.random())%1; q=r.uniform(8,24)*(1-u*.4); ell(c,x+r.uniform(-w,w)+10*math.sin(t*5+i),y-u*h_,q,f=(1,1,1,.35),lw=4,ol=col)
def thermo(G,x,y,u,e,col=RED):
    if e<=0: return
    c=G.c; k=back(e/.3); c.save(); c.translate(x,y); c.scale(k,k); rrect(c,-34,-270,68,420,34); fs(c,(1,1,1),9); ell(c,0,170,70,f=col,lw=9); rrect(c,-17,lerp(120,-240,u),34,170+lerp(0,240+120-150,u),14); fs(c,col,0); [line(c,[(40,-220+i*62),(66,-220+i*62)],OL,7,False) for i in range(6)]; c.restore()
def bag(G,s,col='6a3fd0'): G.burst(col)
def SP(G,p=0): G.place('space',g_space,p)
def sc(place,z=(1,1.1),fx=(0,0),pan=16):
    def dec(f):
        def g(G,t,d): G.place(place.__name__,place,t*pan); G.cam(lerp(z[0],z[1],ss(t/d)),*fx); f(G,t,d)
        return g
    return dec
def DIVE(G,ST,n,t,d,myst):
    c=G.c; G.place('space',g_space,0); warp(c,t,1.5-1.1*ss((t-d*.3)/(d*.3))); e0=eo(t/.4); G.put(rocket,lerp(-1500,-560,e0),90+16*math.sin(t*4),.86,mood='scared' if myst else ('wow' if t>d*.4 else 'happy'),look=(.8,-.1),flame=1); e=t-d*.34
    if e>0:
        k=back(e/.35); c.save(); c.translate(330,-50); c.scale(k,k); 
        if myst: ell(c,0,0,270,f=h('08060f'),lw=12,ol=YEL); glow(c,0,0,420,(1,.8,.3),.25); txt(c,'?',0,0,300,(1,1,1),'a','m',10)
        else: planet(c,t,ST[n][0],R=270,**CASTKW(ST[n][0]))
        c.restore(); s_='THE LAST PLANET' if myst else ST[n][1]; G.pop(s_,330,318,e-.12,104 if len(s_)>16 else 124,YEL); G.pop(f'#{n+1}',-30,-330,e-.05,130)
def CASTKW(k): return TILEKW.get(k,{'mood':'angry'})
def P(G,k,x,y,R,mood=None,**q): G.c.save(); G.c.translate(x,y); planet(G.c,G.t,k,mood or CASTKW(k)['mood'],R,**q); G.c.restore()
# ---------- hook ----------
@sc(g_hd,(1.1,1.35),(0,0),40)
def h_glass(G,t,d): c=G.c; streak(c,t,.08,2600,70,(.92,1,1,.9),110,8); G.c.save(); G.c.rotate(-.16+.05*math.sin(t*20)); G.put(gary,0,40,1.0,brolly=1,holes=1 if t>cue('sideways',d) else 0); G.c.restore(); G.pop('GLASS',-560,-260,t-.35,130,h('c4f0ff'))
@sc(g_venus,(1.0,1.3),(0,20))
def h_ven(G,t,d):
    a,b,e=cue('crush',d),cue('cook',d),cue('suffocate',d); q=1-.3*ss((t-a)/.15)+.1*ss((t-a-.3)/.3); G.shake(t-a,20); c=G.c; c.save(); c.translate(0,230); c.scale(1.1/q**.5,q*1.1); c.translate(0,-190); gary(c,t,soot=ss((t-b)/.3)); c.restore()
    G.pop('CRUSHED',-560,-200,t-a,96,YEL); G.pop('COOKED',560,-200,t-b,96,h('ffb03a')); G.pop('NO AIR',560,40,t-e,96,h('9fe0ff'))
def pulsar(c,t,r=70,sp=9): 
    a=t*sp
    for q in (0,math.pi):
        c.save(); c.rotate(a*.35+q); c.set_operator(C.OPERATOR_ADD); c.set_source(lin(0,0,1500,0,(.55,.9,1,.85),(.3,.5,1,.05))); poly(c,[(0,-14),(1600,-170),(1600,170),(0,14)]); c.fill(); c.restore()
    glow(c,0,0,r*4,(.6,.85,1),.7); ell(c,0,0,r,f=rad(-r*.3,-r*.3,r*1.4,(1,1,1),h('bfe4ff'),h('5a8ad8')),lw=7); [ell(c,s*r*.36,-r*.1,r*.16,f=OL,lw=0) or line(c,[(s*r*.36-r*.16,-r*.1-r*.16),(s*r*.36+r*.16,-r*.1+r*.16)],OL,6,False) for s in (-1,1)]
def h_pol(G,t,d): SP(G,t*20); G.c.save(); G.c.translate(-560,-140); pulsar(G.c,t,90); G.c.restore(); k=lerp(1,1.2,t/d); P(G,'polt',400,20,300*k,'evil'); G.pop('DEAD STAR',-470,130,t-cue('dead',d),100,h('9fe0ff'))
def h_real(G,t,d):
    SP(G,0); ks=[s[0] for s in STOPS[:9]]
    for i,k in enumerate(ks): a=t*.55+i*6.283/9; P(G,k,math.cos(a)*720,math.sin(a)*250+50,(112+26*math.sin(a))*back((t-i*.05)/.3),'evil')
    G.put(mo,0,70,.85,mood='scared',look=(math.cos(t*4),.2)); G.pop('ALL REAL',0,-430,t-cue('real',d),120,YEL) 
def h_board(G,t,d): G.board(STOPS,t,True)
def h_last(G,t,d):
    SP(G); G.cam(lerp(1,1.12,ss(t/d))); c=G.c; glow(c,0,-90,560,(1,.3,.2),.35); ell(c,0,-90,250,f=h('07050d'),lw=12,ol=h('ff5d5d')); G.pop('?',0,-90,t-.15,280,YEL); G.pop('BODY COUNT: ???',0,265,t-cue('body',d),92,RED)
def h_gary(G,t,d):
    a,b,e=cue('Gary',d),cue('garden',d),cue('volunteer',d); G.burst('6a3fd0')
    if t<a: G.put(mo,0,70,1.6,mood='scared',look=(-.4,0))
    else: k=back((t-a)/.3); G.put(gary,0,120,1.35*k,helmet=1 if t>e-.4 else 0); G.pop('GARY',-560,-60,t-a,170,YEL); G.pop('DID NOT VOLUNTEER',0,-430,t-e,84,RED); G.put(mo,640,190,.62,mood='smug',look=(-.8,0),point=None)
# ---------- gary verdicts ----------
def gend(place,word,col,fx,x=0,y=60,s=1.15,when=.45,**k):
    def f(G,t,d):
        G.place(place.__name__,place,t*10); G.cam(1+.06*t/d); fx(G,t) if fx else 0; G.put(gary,x,y,s,**k); G.shake(t-when,16); stamp(G,word,x+500 if x<200 else x-520,-150,t-when,col)
    return f
# --- 1 venus
def v_pretty(G,t,d):
    G.place('earlynight',lambda c:(src(c,lin(0,-540,0,540,h('141a4a'),h('5a4a9a'),h('e08a6a'))),c.paint(),stars(c,120,9),path(c,[(-1300,330),(-700,260),(-100,330),(500,270),(1300,330),(1300,700),(-1300,700)]),fs(c,h('1a1430'),0)),t*14)
    c=G.c; glow(c,330,-190,340,(1,.95,.7),.7); [line(c,[(330-q*math.cos(a),-190-q*math.sin(a)),(330+q*math.cos(a),-190+q*math.sin(a))],(1,1,.85,.9),w) for a,q,w in ((0,150,9),(1.57,150,9),(.78,70,6),(2.36,70,6))]; ell(c,330,-190,34,f=(1,1,.92),lw=0); G.put(mo,-430,150,.95,mood='love',look=(.8,-.6)); G.pop('VENUS',330,-20,t-cue('Venus',d),92,YEL)
@sc(g_venus,(1.05,1.2),(0,0))
def v_hot(G,t,d): a=cue('four',d); G.put(gary,-430,60,1.0,soot=.8*ss((t-a)/2)); thermo(G,60,20,ss((t-.3)/(a+.6)),t-.1); G.pop('465°C',470,-170,t-a,170,YEL); G.pop('870°F',470,10,t-a-.3,110); G.pop('MELTS LEAD',470,180,t-cue('melt',d),100,h('ff7a5a'))
def v_press(G,t,d):
    a=cue('nine',d); u=ss(t/(a+.4)); c=G.c; src(c,lin(0,-540,0,540,mix(h('4fb4e0'),h('0a1a3a'),u),mix(h('1f6fb0'),h('050a1e'),u))); c.paint(); bubbles(c,t,-700,400,8,150,800); bubbles(c,t,700,500,8,150,900)
    q=1-.22*u; c.save(); c.translate(-240,260); c.scale(1.05/q,1.05*q); c.translate(0,-190); gary(c,t); c.restore(); [line(c,[(-240+x,-430+30*math.sin(t*8)),(-240+x,-300+30*math.sin(t*8))],RED,20) or poly(c,[(-240+x-34,-310+30*math.sin(t*8)),(-240+x+34,-310+30*math.sin(t*8)),(-240+x,-250+30*math.sin(t*8))]) or fs(c,RED,0) for x in (-130,0,130)]; G.count(480,-60,900*u,'METRES UNDER THE SEA',t,YEL,'{:.0f} m',200,light=True)
@sc(g_venus,(1.1,1.2),(0,-20))
def v_acid(G,t,d):
    c=G.c; streak(c,t,1.45,900,50,h('d8ff5a')+(.85,),46,8); [ell(c,x,-400+10*math.sin(t*2+x),180,90,f=h('e8d05a'),lw=8,ol=h('8a7a1a')) for x in (-760,-460,-140,180,480,780)]; G.put(mo,0,140,1.05,mood='yuck',look=(0,-.8)); G.pop('ACID',-500,-60,t-cue('acid',d),150,LIM); G.pop('NICE.',520,-60,t-cue('acid',d)-.5,100)
@sc(g_venus,(1.0,1.15),(0,40))
def v_land(G,t,d):
    a,b,e=cue('touched',d),cue('thirty-two',d),cue('twenty-seven',d) if 0 else cue('hundred',d); y=lerp(-760,110,eo(t/a)) if t<a else 110; G.shake(t-a,16); c=G.c
    if t<a+.4: path(c,[(-330,y-330),(-200,y-470),(-100,y-500),(0,y-470),(130,y-330),(-100,y-370)]) ; fs(c,h('ff7a3a'),8); [line(c,[(x,y-335),(-100,y-190)],OL,5,False) for x in (-330,-100,130)]
    G.put(lander,-100,y,1.05); G.pop('1982',-650,-300,t-.2,110,YEL)
    if b<t<e: G.count(500,-120,32*ss((t-b)/.5),'MINUTES (THE PLAN)',t-b,(1,1,1),light=True)
    if t>=e: G.count(500,-120,32+95*ss((t-e)/1.),'MINUTES (REAL LIFE)',t-e+.3,YEL,light=True)
@sc(g_venus,(1.0,1.12),(0,0))
def v_rec(G,t,d): a=cue('metal',d); G.put(lander,0,100,1.15,dead=1 if t>a else 0); [line(G.c,[(x+10*math.sin(t*3),-180-60*((t+x)%1)),(x+30,-260-60*((t+x)%1)),(x-10,-340-60*((t+x)%1))],(.3,.2,.2,.5),14) for x in (-60,60)] if t>a else 0; G.pop('RECORD: 2 HOURS',0,-330,t-cue('record',d),100,YEL)
v_gary=gend(g_venus,'WELL DONE',h('d0352a'),lambda G,t:streak(G.c,t,1.45,700,26,h('d8ff5a')+(.7,),40,7),-200,soot=1)
# --- 2 mars
@sc(g_mars,(1.0,1.15),(0,20))
def m_norm(G,t,d): G.put(lander,460,150,.62); G.put(gary,lerp(-560,-420,t/d),90,.85,helmet=0); [G.pop(w,x,y,t-cue(w.lower(),d),92,YEL) for w,x,y in (('HILLS',-200,-300),('DESERTS',180,-190),('ROBOT',460,-60))]
@sc(g_mars,(1.0,1.05),(0,0))
def m_thin(G,t,d):
    a=cue('hundred',d); c=G.c; r=random.Random(3)
    for k,(x,n,lb) in enumerate(((-440,100,'EARTH'),(440,1,'MARS'))):
        rrect(c,x-300,-340,600,560,26); fs(c,(.75,.92,1,.88) if k==0 else (1,.86,.76,.9),9); txt(c,lb,x,-290,70,OL)
        for i in range(n): X=x-225+(i%10)*50+7*math.sin(t*3+i); Y=-215+(i//10)*42+7*math.cos(t*4+i); ell(c,X,Y,15,f=h('5b8def'),lw=4) if t>k*(a-.3) else 0
    G.pop('100x THINNER',0,-425,t-a,110,YEL)
@sc(g_mars,(1.1,1.3),(0,20))
def m_boil(G,t,d):
    a=cue('boils',d); c=G.c; path(c,[(-230,-120),(230,-120),(200,220),(-200,220)],k=30); fs(c,(1,1,1,.35),10); path(c,[(-218,-20),(218,-20),(196,212),(-196,212)],k=30); fs(c,lin(0,-20,0,210,h('8fdcff'),h('3f8fe0')),0)
    if t>a: bubbles(c,t*1.8,0,200,30,160,330)
    G.pop('BOILING',-560,-200,t-a,110,h('ff7a5a')); G.pop('FREEZING',560,-200,t-cue('freezing',d),110,h('9fe0ff'))
def m_prob(G,t,d):
    G.paper(); c=G.c; a=cue('water',d); u=.6*ss((t-a+.4)/.8); c.save(); c.translate(-260,30); pts=[(-60,-330),(60,-330),(80,-230),(150,-190),(190,60),(130,70),(110,-60),(100,120),(110,330),(20,330),(0,150),(-20,330),(-110,330),(-100,120),(-110,-60),(-130,70),(-190,60),(-150,-190),(-80,-230)]; c.scale(.88,.88); c.translate(0,50); ell(c,0,-385,68,76,f=(1,1,1),lw=11); [ell(c,s*24,-392,8,f=OL,lw=0) for s in (-1,1)]; path(c,pts); src(c,(1,1,1)); c.fill_preserve(); c.save(); c.clip(); Y=330-700*u; path(c,[(-300,500)]+[(x,Y+10*math.sin(x*.04+t*6)) for x in range(-300,320,50)]+[(300,500)]); fs(c,h('4fb4f0'),0); c.restore(); path(c,pts); fs(c,None,11); c.restore(); G.pop('ABOUT 60% WATER',330,-240,t-a,96,h('4fb4f0')); G.put(mo,480,130,.95,mood='scared' if t>cue('problem',d)-.3 else 'happy',look=(-.8,0))
def m_fizz(G,t,d):
    a=cue('fizz',d); G.burst('d9542e'); c=G.c; q=6*math.sin(t*60) if t<a+1 else 0; b=cue('popping',d); c.save(); c.translate(330+q,90); rrect(c,-120,-210,240,420,34); fs(c,lin(-120,0,120,0,h('ff6a8a'),h('d02a5a'),h('8a1438')),10); rrect(c,-104,-232,208,34,12); fs(c,h('c4cad8'),8); txt(c,'FIZZ',0,0,92,(1,1,1)); c.restore()
    if t>b: r=random.Random(3); [(lambda u,q:ell(c,330+q*230*u**.6+16*math.sin(t*9+i),-140-430*u+260*u*u*abs(q),(18+16*abs(q))*(1.1-u*.6),f=(1,.95,.97),lw=5))((t*1.6+r.random())%1,r.uniform(-1,1)) for i in range(26)]
    G.put(mo,-420,90,1.15,mood='yuck' if t>a else 'wow',look=(.8,0)); G.pop('FIZZ TO DEATH',60,-425,t-a,110,YEL)
@sc(g_mars,(1.05,1.15),(0,20))
def m_both(G,t,d):
    a=cue('freezing',d); b=cue('boiling',d); c=G.c; thermo(G,-560,20,.12,t-.1,h('4fb4f0')); G.pop('-63°C',-560,-330,t-cue('sixty-three',d),110,h('9fe0ff')); c.save(); c.translate(40,70)
    for sd in (0,1): c.save(); c.rectangle(-500 if sd==0 else 0,-500,500,900); c.clip(); gary(c,t,ice=1 if sd==0 and t>a else 0); c.restore()
    c.restore(); bubbles(c,t*1.6,130,200,16,80,420) if t>b else 0; G.pop('FREEZING',-250,-160,t-a,84,h('9fe0ff')); G.pop('BOILING',420,-160,t-b,96,h('ff7a5a'))
m_gary=gend(g_mars,'FIZZY',h('d0352a'),lambda G,t:bubbles(G.c,t*1.7,-200,240,34,190,560),-200,dust=.6)
# --- 3 jupiter
@sc(g_jup,(1.0,1.1),(0,0),26)
def j_none(G,t,d): a=cue('nothing',d); G.c.save(); G.c.rotate(.25+.12*math.sin(t*2)); G.put(rocket,0,-60,.95,mood='happy' if t<a else 'wow',look=(.1,.9)); G.c.restore(); G.pop('LAND HERE?',0,300,t-.4 if t<a else 0,100); G.pop('NO GROUND',0,300,t-a,130,RED)
def fall(G,t,u,**k):
    G.place('g_jup',g_jup,0); c=G.c; streak(c,t,-1.57,1500,60,(1,.95,.85,.4),150,7); src(c,(.06,.01,.03,.82*u)); c.paint(); glow(c,0,560,900,(1,.3,.1),.5*u); c.save(); c.translate(30*math.sin(t*2),0); c.rotate(math.sin(t*1.7)*.6+t*.9); gary(c,t,dark=.45*u,**k); c.restore()
def j_fall(G,t,d): u=ss((t-cue('hotter',d)+1)/2.4); fall(G,t,u); [G.pop(w.upper(),x,y,t-cue(w,d),100,q) for w,x,y,q in (('hotter',-520,-230,h('ffb03a')),('darker',540,-40,h('c9b8ff')),('heavier',-520,170,YEL))]
def probe(c,t=0,hot=0): 
    if hot: glow(c,0,60,330,(1,.6,.2),.8*hot); path(c,[(-190,60),(0,150),(190,60),(120,-360-60*math.sin(t*30)),(0,-240),(-120,-380+50*math.sin(t*26))]); fs(c,h('ff9a2e')+(.8*hot,),0)
    path(c,[(-150,20),(0,130),(150,20),(80,-90),(-80,-90)]); fs(c,lin(-150,0,150,0,h('e8ecf5'),h('8a93a8')),9); path(c,[(-160,24),(0,136),(160,24),(0,70)]); fs(c,h('a5633a'),8); eye(c,0,-30,30,h('3e8fd8'),(0,.6),0,.4,5)
def j_probe(G,t,d):
    b=cue('six',d); G.place('g_jup',g_jup,30*t); c=G.c; streak(c,t,-1.05,2600,70,(1,.95,.85,.55),190,8); c.save(); c.translate(-260+10*math.sin(t*40),20+8*math.cos(t*37)); c.rotate(.45); c.scale(1.3,1.3); probe(c,t,1); c.restore(); G.pop('1995',-650,-320,t-.2,110,YEL); G.count(470,-150,106000*ss((t-b)/.6),'MILES AN HOUR',t-b+.1,YEL,'{:,.0f}',170,light=True)
def j_sil(G,t,d):
    a=cue('silence',d); G.place('scr',lambda c:(src(c,h('10131f')),c.paint(),rrect(c,-760,-400,1520,720,30),fs(c,h('08240f') ,16,h('5b6480'))),0); c=G.c; X=lerp(-700,700,min(1,t/a)); line(c,[(x,-40+(120*math.sin(x*.05+t*6)*math.sin(x*.013) if t<a+.1 else 0)) for x in range(-700,int(X)+1,14)] if t<a else [(-700,-40),(700,-40)],h('5aff8a'),12); G.count(0,-250,58*ss(t/(a*.9)),'',t,(1,1,1),'{:.0f} minutes',110,light=True); G.pop('SIGNAL LOST',0,150,t-a,130,RED)
def j_three(G,t,d):
    G.paper(); 
    for i,(w,x) in enumerate((('crushed',-560),('melted',0),('vapour',560))):
        e=t-cue(w,d)
        if e>0:
            c=G.c; k=back(e/.3); c.save(); c.translate(x,-20); c.scale(k,k); 
            if i==0: c.scale(1.2,.45); probe(c,t)
            elif i==1: ell(c,0,110,220,50,f=h('ff9a3a'),lw=9); c.save(); c.translate(0,60); c.scale(1.2,.55); probe(c,t); c.restore()
            else: [ell(c,q*70,30-abs(q)*30+14*math.sin(t*3+q),96,74,f=(.8,.84,.92),lw=8) for q in (-2,2,-1,1,0)]; eye(c,0,20,30,h('3e8fd8'),(0,0),.5,.4,5)
            c.restore(); G.pop(w.upper()+('IZED' if i==9 else ''),x,230,e,92,YEL)
    G.pop('ALL THREE?',0,-370,t-cue('three',d),120,RED)
def j_spot(G,t,d):
    G.place('g_jup',g_jup,0); a=cue('storm',d); b=cue('Earth',d); c=G.c
    for i in range(7): c.save(); c.rotate(-t*.25*(1+i*.15)); c.scale(1,.62); c.new_path(); c.arc(0,0,600-i*78,0,6.283); src(c,mix(h('b8361f'),h('ffb08a'),i/7)); c.fill_preserve(); src(c,h('7a2414')+(.7,)); c.set_line_width(9); c.set_dash([260,60]); c.stroke(); c.set_dash([]); c.restore()
    if t>b-.2: P(G,'earth',0,0,230*back((t-b+.2)/.35),'wow'); 
    G.pop('WIDER THAN EARTH',0,-370,t-b,110,YEL)
def j_gary(G,t,d): fall(G,t+20,.55); stamp(G,'STILL FALLING',-420,-230,t-1.2,h('d0352a'))
# --- 4 neptune
def n_far(G,t,d):
    SP(G,t*20); P(G,'neptune',470,-20,lerp(200,280,t/d),'angry'); c=G.c; glow(c,-820,-300,160,(1,.9,.5),.9); ell(c,-820,-300,13,f=(1,1,.8),lw=0); G.pop('THE SUN',-640,-380,t-.4,64,YEL); [G.pop(w,-430,y,t-cue(k,d),92,q) for w,k,y,q in (('DARK','dark',-150,h('c9b8ff')),('FREEZING','freezing',0,h('9fe0ff')),('LAST VISIT: 1989','visited',150,YEL))]
@sc(g_nep,(1.05,1.15),(0,0),60)
def n_wind(G,t,d): a=cue('eleven',d); c=G.c; streak(c,t,.03,3000,90,(.85,.95,1,.75),200,8); c.save(); c.translate(-480,40); c.rotate(1.2+.15*math.sin(t*16)); G.put(gary,0,0,.85); c.restore(); line(c,[(-1100,130),(-560,100)],OL,1) ; G.count(400,-80,1100*ss((t-a)/.7),'MILES AN HOUR',t-a+.1,YEL,'{:,.0f}',220,light=True)
def n_son(G,t,d):
    G.burst('3f6fe8'); a=cue('hear',d); c=G.c; G.put(mo,-300,80,1.3,mood='happy' if t<a+.5 else 'scared',look=(.8,0)); 
    if t>a+.2: streak(c,t,3.14,3200,60,(1,1,1,.8),220,9)
    G.pop('FASTER THAN SOUND',230,-430,t-cue('faster',d),110,YEL); G.pop('...whoosh',480,0,t-a-1.1,110)
def gem(c,x,y,s,a=0,col='bff2ff'): c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); poly(c,[(-50,-20),(-26,-50),(26,-50),(50,-20),(0,56)]); fs(c,h(col),8); [line(c,q,(1,1,1,.9),5,False) for q in ([(-50,-20),(50,-20)],[(-18,-20),(0,54)],[(18,-20),(0,54)],[(-18,-20),(-8,-48)],[(18,-20),(8,-48)])]; c.restore()
def gems(c,t,n=26,sp=900,seed=2,s=.8): r=random.Random(seed); [gem(c,r.uniform(-1000,1000),(r.uniform(0,1300)+t*sp*r.uniform(.7,1.2))%1300-650,s*r.uniform(.6,1.4),t*r.uniform(-3,3)+i) for i in range(n)]
@sc(g_nep,(1.0,1.15),(0,0))
def n_dia(G,t,d): src(G.c,(.02,.03,.15,.45)); G.c.paint(); a=cue('raining',d)-.7; gems(G.c,t,34) if t>a else 0; G.pop('DIAMOND RAIN',0,-60,t-cue('diamonds',d),150,h('bff2ff'))
def n_ouch(G,t,d):
    G.burst('1b4a9a'); a=cue('On you',d) if 0 else cue('you.',d); c=G.c; gems(c,t,14,500,3,.6); G.put(mo,0,110,1.45,mood='love' if t<a else 'yuck',look=(0,-.8)); y=lerp(-900,-215,ss((t-a+.45)/.45)); (gem(c,30+500*(t-a if t>a else 0),y-(700*(t-a)-1500*(t-a)**2 if t>a else 0),2.6,3*(t-a) if t>a else 0)); G.pop('BONK!',-480,-200,t-a,140,YEL)
def n_rich(G,t,d):
    G.burst('ffb03a'); c=G.c; r=random.Random(4); [gem(c,-640+i%13*106+r.uniform(-20,20),330-(i//13)*56,1.0,r.uniform(-.6,.6)) for i in range(39)]; G.put(gary,0,40,1.1,ice=1); [G.pop(w.upper(),x,y,t-cue(w,d),100,q) for w,x,y,q in (('cold',-560,-260,h('9fe0ff')),('confused',560,-260,(1,1,1)),('rich',-520,40,LIM))]
def n_gary(G,t,d):
    G.place('g_nep',g_nep,t*40); c=G.c; streak(c,t,.03,3000,90,(.85,.95,1,.75),200,8); e=max(0,t-.45); x=-300+2600*e*e; c.save(); c.translate(x,60-300*e*e); c.rotate(9*e); gary(c,t); c.restore(); stamp(G,'BLOWN AWAY',-80,-60,t-1.15,h('d0352a'))
# --- 5 lava
def l_meet(G,t,d): SP(G,t*24); c=G.c; glow(c,-1000,0,900,(1,.75,.3),.7); ell(c,-1100,0,420,f=h('fff0b0'),lw=0); a=cue('twice',d); P(G,'cancri',300,-20,lerp(240,310,t/d)); 
def l_meet2(G,t,d): l_meet(G,t,d); b=cue('twice',d); (P(G,'earth',760,170,150*back((t-b)/.3),'wow'),G.pop('EARTH',760,350,t-b,64)) if t>b else 0; G.pop('COVERED IN LAVA',-330,-330,t-cue('lava',d),104,YEL)
def l_year(G,t,d):
    SP(G); c=G.c; a=t*2.6; b=cue('eighteen',d); c.save(); c.translate(-300,0); ell(c,0,0,400,230,f=None,lw=6,ol=(1,1,1,.4)); A_=lambda:P(G,'cancri',400*math.cos(a),230*math.sin(a),90,'evil'); A_() if math.sin(a)<0 else 0; glow(c,0,0,420,(1,.8,.3),.7); ell(c,0,0,170,f=rad(-40,-40,200,(1,1,.9),h('ffd23e'),h('ff9a2e')),lw=8); A_() if math.sin(a)>=0 else 0; c.restore(); G.count(520,-60,18*ss((t-b)/.4),'HOURS = 1 YEAR',t-b+.1,YEL,'{:.0f}',260,light=True)
def cake(c,t=0,m=0): c.save(); c.scale(1+.5*m,1-.65*m); rrect(c,-170,-90,340,190,24); fs(c,h('ffb8d0'),9); path(c,[(-176,-90),(176,-90),(170,-20),(110,-46),(60,6),(0,-40),(-60,10),(-110,-40),(-170,-10)]); fs(c,(1,1,1),8); rrect(c,-12,-190,24,100,6); fs(c,h('5b8def'),7); path(c,[(0,-260-8*math.sin(t*20)),(22,-206),(0,-188),(-22,-206)]); fs(c,h('ffb03a'),6); c.restore()
@sc(g_lava,(1.0,1.15),(0,20))
def l_bday(G,t,d): a=cue('only',d); m=ss((t-a)/.9); G.c.save(); G.c.translate(-250,230); cake(G.c,t,m) if 0 else (G.c.translate(0,-100),cake(G.c,t,m)); G.c.restore(); G.put(mo,330,90,1.0,mood='happy' if t<a else 'scared',look=(-.8,.2),arms=True); G.pop('HAPPY BIRTHDAY!',-250,-270,t-cue('birthday',d) if t<a else 0,96,PNK); G.pop('LAST ONE',-250,-150,t-a,120,RED)
@sc(g_lava,(1.05,1.2),(0,20))
def l_hot(G,t,d): thermo(G,-420,10,ss(t/1.2),t-.05); a=cue('fifteen',d); G.pop('1,500°C',230,-190,t-a,170,YEL); G.pop('2,800°F',230,-20,t-a-.25,110); G.pop('MELTS ROCK',230,150,t-cue('melt',d),110,h('ff7a5a'))
@sc(g_lava,(1.05,1.2),(0,40))
def l_floor(G,t,d): a=cue('not',d); q=abs(math.sin(t*5)); rrect(G.c,-230,250,460,60,22); fs(G.c,h('6a4fd0'),9); G.put(mo,0,90-150*q,.95,mood='happy' if t<a else 'scared',look=(0,.8)); G.pop('THE FLOOR',-540,-150,t-cue('floor',d),110,YEL); G.pop('IS LAVA!',540,-150,t-cue('floor',d)-.25,110,YEL)
def l_gary(G,t,d): G.place('g_lava',g_lava,0); G.cam(1.05); G.put(gary,-150,80,1.15,melt=.95*ss((t-.35)/1.3)); bubbles(G.c,t,-150,300,10,260,160,h('ffd23e')); stamp(G,'MELTED',420,-160,t-1.3,h('d0352a'))
# --- 6 glass
def g_blue(G,t,d): SP(G,t*20); P(G,'hd',330,-20,lerp(290,330,t/d),'happy'); G.put(mo,-480,120,1.0,mood='love',look=(.8,-.2)); [G.pop(w.upper(),-170,y,t-cue(w,d),88,h('9fe0ff')) for w,y in (('blue',-360),('bright',-250),('beautiful',-140))]
def g_not(G,t,d):
    G.place('g_hd',g_hd,t*30); a=cue("isn't",d); b=cue('glass',d); c=G.c; r=random.Random(5)
    G.cross('OCEAN',-430,-230,t-cue('ocean',d)+.3)
    if t>b-.6:
        for i in range(34): x,y=r.uniform(-900,900),r.uniform(-300,400); q=r.uniform(16,46)*back((t-b+.6-i*.02)/.3); c.save(); c.translate(x+14*math.sin(t*2+i),y+12*math.cos(t*2+i)); c.rotate(i+t); poly(c,[(-q*.4,-q),(q*.5,-q*.3),(q*.2,q),(-q*.6,q*.4)]); fs(c,(.88,.98,1,.82),5,h('2f6fb0')); c.restore()
    G.pop('TINY BITS OF GLASS',0,40,t-b,120,(1,1,1))
def g_wind(G,t,d): G.place('g_hd',g_hd,t*80); a=cue('five',d); b=cue('seven',d); streak(G.c,t,.05,3600,100,(1,1,1,.85),240,8); G.count(0,-120,5400*ss((t-a)/.8),'MILES AN HOUR',t-a+.1,YEL,'{:,.0f}',290,light=True); G.pop('7x THE SPEED OF SOUND',0,270,t-b,100,(1,1,1))
def g_side(G,t,d):
    G.place('g_hd',g_hd,t*40); a=cue('sideways',d); c=G.c; q=ss((t-a+.35)/.35); streak(c,t,lerp(1.45,.05,q),lerp(900,3400,q),80,(.92,1,1,.9),130,9); G.put(mo,-60,120,1.05,mood='happy' if t<a-.2 else 'scared',look=(0,-.8) if t<a-.2 else (-.9,0)); 
    c.save(); c.translate(150,0); path(c,[(-310,-210),(-150,-330),(0,-370),(150,-330),(310,-210),(0,-250)]) if t<a else 0; (fs(c,LIM,9),line(c,[(0,-250),(0,80)],OL,16)) if t<a else c.new_path(); c.restore(); G.pop('SIDEWAYS',0,-250,t-a,150,YEL)
def g_cuts(G,t,d):
    G.place('dk',lambda c:(src(c,rad(0,0,1000,h('4a1430'),h('14060f'))),c.paint()),0); a=cue('death',d); r=random.Random(3); c=G.c
    for i in range(40): e=t-a-i*.03; (line(c,[(lambda x,y,q:(x-140*eo(e/.1),y-50*q))(*p),(lambda x,y,q:(x+140*eo(e/.1),y+50*q))(*p)],(1,1,1,.85),8,False) if e>0 and (p:=(r.uniform(-900,900),r.uniform(-480,420),r.choice((-1,1)))) else 0)
    G.pop('DEATH BY',0,-130,t-a,130); G.pop('A THOUSAND CUTS',0,50,t-cue('thousand',d),150,RED)
def g_ny(G,t,d):
    G.paper(); c=G.c; a=cue('forty',d); b=cue('pieces',d); path(c,[(-900,-60),(-620,-140),(-520,0),(-640,160),(-900,190)]); fs(c,h('8fd06a'),9); path(c,[(560,-120),(720,-190),(860,-60),(800,120),(620,110)]); fs(c,h('8fd06a'),9); G.pop('NEW YORK',-680,-220,t-cue('New',d),76); G.pop('LONDON',690,-260,t-cue('London',d),76); u=ss((t-cue('blow',d))/2.2); [line(c,[(600-1200*k/14,0-220*math.sin(math.pi*k/14)),(600-1200*(k+.5)/14,-220*math.sin(math.pi*(k+.5)/14))],RED,10,False) for k in range(int(14*u))]
    x,y=600-1200*u,-220*math.sin(math.pi*u)
    if t<b: c.save(); c.translate(x,y); c.rotate(-t*7); c.scale(.42,.42); gary(c,t); c.restore()
    else: r=random.Random(2); [ (c.save(),c.translate(-560+r.uniform(-300,520)*eo((t-b)/.6),60+r.uniform(-220,260)*eo((t-b)/.6)),c.rotate(i),poly(c,[(-24,-20),(20,-26),(26,22),(-18,26)]),fs(c,h(('e0402f','3e6fd8','ffffff','f1c39b')[i%4]),6),c.restore()) for i in range(18)]
    G.pop('40 MINUTES',0,190,t-a,120,YEL)
def g_gary(G,t,d): G.place('g_hd',g_hd,t*60); c=G.c; streak(c,t,.05,3400,80,(.92,1,1,.9),130,9); G.put(gary,-230,90,1.0,brolly=1,holes=1 if t>.9 else 0); stamp(G,'SHREDDED',430,-60,t-1.35,h('d0352a'))
# --- 7 iron
def w_two(G,t,d):
    SP(G); c=G.c; glow(c,-1000,0,900,(1,.75,.3),.8); ell(c,-1120,0,420,f=h('fff0b0'),lw=0); P(G,'wasp',120,-20,320); G.pop('ALWAYS DAY',-330,-350,t-cue('always day',d),96,YEL); G.pop('ALWAYS NIGHT',560,-350,t-cue('always night',d),96,h('c9b8ff'))
def spanner(c,a=0): c.save(); c.rotate(a); rrect(c,-150,-26,300,52,20); fs(c,h('aeb6c6'),9); [ell(c,s*160,0,60,f=h('aeb6c6'),lw=9) for s in (-1,1)]; [ (c.rectangle(s*160-(0 if s>0 else 70),-22,70,44),src(c,h('ff9a3a')),c.fill()) for s in (-1,1)]; c.restore()
@sc(g_wday,(1.05,1.2),(0,0))
def w_day(G,t,d):
    a=cue('gas',d); u=ss((t-a+.9)/1.1); c=G.c; G.pop('2,400°C',-420,-300,t-cue('two thousand',d),150,YEL); c.push_group(); c.save(); c.translate(330,30-60*u); c.scale(1.4+u,1.4-.4*u); spanner(c,-.5+.06*math.sin(t*9)); c.restore(); g=c.pop_group(); c.set_source(g); c.paint_with_alpha(1-u)
    if u>0: [ell(c,330+math.cos(i*2.4)*24*i**.8*(.5+u)+20*math.sin(t*2+i),-30-60*u+math.sin(i*2.4)*14*i**.8*u+16*math.sin(t*3+i),(130-4*i)*u,(80-2*i)*u,f=(.72+.02*(i%5),.76+.02*(i%5),.86,.5),lw=0) for i in range(18)]
    G.pop('METAL GAS',330,280,t-a,110)
def w_blow(G,t,d): G.place('g_wnight',g_wnight,0); c=G.c; r=random.Random(7); [ell(c,((r.uniform(0,2400)+t*700*r.uniform(.6,1.1))%2400)-1200,r.uniform(-300,260),r.uniform(70,150),r.uniform(34,70),f=(.78,.8,.88,.5),lw=0) for _ in range(26)]; G.pop('ONLY 1,500°C',240,-60,t-cue('Only',d),130,h('c9b8ff')); G.pop('LOVELY',240,110,t-cue('Only',d)-.7,84)
def w_rain(G,t,d):
    G.place('g_wnight',g_wnight,0); a=cue('Iron',d); c=G.c; streak(c,t,1.35,1300,70,h('ffb46a')+(.95,),60,12); r=random.Random(9)
    for i in range(12): u=(t*2+r.random())%1; x=r.uniform(-900,900); ell(c,x,330,60*u,14*u,f=None,lw=6,ol=(1,.7,.4,1-u))
    G.shake(t-a,18); G.pop('IRON',0,-60,t-a,280,h('d9dde8'))
def pan_(c,a=0): c.save(); c.rotate(a); rrect(c,90,-16,190,32,14); fs(c,h('2f3442'),7); path(c,[(-110,-60),(110,-60),(96,60),(-96,60)],k=20); fs(c,lin(-110,0,110,0,h('dfe3ee'),h('8c94a8')),8); ell(c,0,-60,112,24,f=h('5a6378'),lw=7); c.restore()
def w_fore(G,t,d):
    a=cue('saucepans',d); G.place('tv',lambda c:(src(c,lin(0,-540,0,540,h('2f4fa8'),h('16234f'))),c.paint(),rrect(c,-250,-420,1080,740,26),fs(c,h('e8f2ff'),14)),0); c=G.c; P(G,'wasp',290,-60,230,'smug'); G.put(mo,-560,120,1.15,mood='happy',look=(.6,0),talk=.5+.5*math.sin(t*14),arms=True); [ell(c,290+q*90,-330-(24 if q==0 else 0),100,56,f=h('8c94a8'),lw=7) for q in (-1,1,0)]
    if t>a-.3: [(c.save(),c.translate(-40+i*165,((t*640+i*190)%760)-330),c.scale(.62,.62),pan_(c,t*3+i),c.restore()) for i in range(5)]
    G.pop('WEATHER',-560,-330,t-.1,100,YEL)
w_gary=None
def w_gary(G,t,d): b=cue('already',d); G.place('g_wnight',g_wnight,0); G.cam(1.05); streak(G.c,t,1.35,1300,50,h('ffb46a')+(.9,),60,11); G.put(gary,-200,70,1.15,metal=ss((t-.2)/.8)); stamp(G,'STATUE',360,-190,t-cue('statue',d),h('d0352a')); stamp(G,'STATUE',400,40,t-b-.5,h('5b8def'))
# --- 8 dark
def d_jup(G,t,d):
    SP(G); c=G.c; a=cue('third',d); glow(c,-1000,-200,700,(1,.9,.5),.8); P(G,'jupiter',240,0,270,'smug')
    for i in range(6): u=(t*.9+i/6)%1; y=-150+i*56; line(c,[(lerp(-900,-60,u),lerp(-250,y,u)),(lerp(-900,-60,min(1,u+.1)),lerp(-250,y,min(1,u+.1)))],YEL,12,False); (line(c,[(-60-700*u,y+300*u),(-60-700*min(1,u+.1),y+300*min(1,u+.1))],(1,1,1,.9),10,False) if i%3==0 else 0)
    G.pop('ABOUT A THIRD BOUNCES BACK',60,-370,t-a,88,YEL)
def d_dark(G,t,d):
    G.place('voidb',lambda c:(src(c,rad(0,0,1100,h('5a4a8a'),h('2a2050'))),c.paint(),stars(c,140,6)),0); a=cue('one percent',d); b=cue('coal',d); e=cue('paint',d); P(G,'tres',0,-60,300,'angry',face=t>.4); G.pop('UNDER 1%',0,-430,t-a,110,YEL); c=G.c
    if t>b: k=back((t-b)/.3); c.save(); c.translate(-640,90); c.scale(k,k); poly(c,[(-130,60),(-100,-60),(-10,-110),(90,-70),(130,40),(60,100),(-60,104)]); fs(c,h('4a4856'),9); line(c,[(-100,-60),(0,0),(90,-70)],h('6a6878'),7,False); c.restore(); G.pop('COAL',-640,260,t-b,76)
    if t>e: k=back((t-e)/.3); c.save(); c.translate(640,70); c.scale(k,k); rrect(c,-100,-90,200,200,14); fs(c,h('c4cad8'),9); ell(c,0,-90,100,28,f=h('2c2a36'),lw=8); path(c,[(-100,-90),(-60,-70),(-66,30),(-90,20)]); fs(c,h('2c2a36'),5); c.restore(); G.pop('BLACK PAINT',640,260,t-e,76)
react=lambda mood,line_,col,sz=130,w=None:(lambda G,t,d:(G.burst(col),G.put(mo,-380,70,1.55,mood=mood,look=(.4,-.1)),G.pop(line_,400,-60,t-(cue(w,d) if w else .1),sz,YEL)))
def d_why(G,t,d): react('scared','NO IDEA','3a2a5a',150,'sure')(G,t,d)
def d_glow(G,t,d): G.place('g_dark',g_dark,0); a=cue('glows',d); c=G.c; glow(c,0,-20,700,(1,.12,.05),.65*ss((t-a+.5)/1)*(.85+.15*math.sin(t*5))); P(G,'tres',0,-20,300,'angry',face=t>a); G.pop('1,000°C',560,-300,t-a-.2,100,h('ff7a5a'))
def d_fall(G,t,d):
    G.place('g_dark',g_dark,0); c=G.c; a=cue("can't",d); b=cue('warmer',d); src(c,(0,0,0,.5)); c.paint(); R=lerp(300,900,ss(t/d)); glow(c,0,560,R*1.2,(1,.1,.05),.35+.4*ss((t-b+1)/1)); y=lerp(-330,-60,ss(t/d)); c.save(); c.translate(0,y); c.rotate(.35*math.sin(t*1.5)); c.scale(.62,.62); gary(c,t,helmet=1); c.restore(); G.pop("CAN'T SEE IT",-520,-120,t-a,96); G.pop('GETTING WARMER',500,80,t-b,96,h('ff7a5a'))
def d_gary(G,t,d):
    G.c.save(); src(G.c,(.012,.008,.02)); G.c.paint(); c=G.c; bl=(t%1.5)<.12
    for s in (-1,1): ell(c,s*46,-40,24,3 if bl else 24,f=(1,1,1),lw=0); (ell(c,s*46+8*math.sin(t*2),-40,10,f=OL,lw=0) if not bl else 0)
    c.restore(); G.pop('...hello?',430,-160,t-1.7,90)
# --- 9 poltergeist
def p_name(G,t,d): SP(G); P(G,'polt',380,-10,lerp(270,310,t/d),'evil'); G.put(mo,-450,110,1.05,mood='scared',look=(.8,-.1)); G.pop('REAL NAME',-430,-300,t-cue('real',d),110,YEL)
def p_star(G,t,d):
    a=cue('blew',d); b=cue('city',d); e=t-a; c=G.c; SP(G); 
    if e<0: glow(c,0,-20,620,(1,.5,.2),.8); ell(c,0,-20,280*(1+.05*math.sin(t*30)),f=rad(-60,-80,340,(1,1,.8),h('ffb03a'),h('ff4a2a')),lw=10)
    else:
        G.flash=max(0,1-e/.35); r=random.Random(4); 
        for i in range(60): q=r.uniform(0,6.283); v=r.uniform(400,1500)*eo(e/1.6); ell(c,math.cos(q)*v,math.sin(q)*v*.7,r.uniform(10,50)*(1-.5*ss(e/2)),f=[h('ff7a3a'),h('ff5da2'),h('8f7bff'),h('ffd23e')][i%4]+(max(.15,.9-e*.2),),lw=0)
        c.save(); c.translate(-260 if t>b-.2 else 0,-10); pulsar(c,t,lerp(70,110,ss((t-b)/.5)),3); c.restore()
        if t>b-.1: k=back((t-b+.1)/.3); c.save(); c.translate(380,90); c.scale(k,k); [ (rrect(c,x,-hh,70,hh,4),fs(c,h(('5b8def','8f7bff','3fb8c8')[i%3]),7),[ (c.rectangle(x+14+q%2*26,-hh+18+q//2*34,14,18),src(c,YEL),c.fill()) for q in range(6)]) for i,(x,hh) in enumerate(((-210,150),(-130,230),(-50,300),(30,190),(110,250),(190,140)))]; c.restore(); G.pop('CITY-SIZED',380,190,t-b,92,YEL)
        G.pop('HEAVIER THAN THE SUN',0,-360,t-cue('heavier',d),100,h('9fe0ff'))
def p_spin(G,t,d): SP(G); a=cue('hundred',d); c=G.c; c.save(); c.translate(-260,10); c.rotate(.2); pulsar(c,t,130,34); c.restore(); G.count(520,-80,160*ss((t-a)/.6),'SPINS A SECOND',t-a+.1,YEL,'{:.0f}',240,light=True)
@sc(g_polt,(1.0,1.15),(0,0),24)
def p_aur(G,t,d):
    c=G.c; b=cue('Briefly',d); c.save(); c.set_operator(C.OPERATOR_ADD)
    for k in range(3): Pt=[(x,-260+k*70+60*math.sin(x*.005+t*1.3+k*2)) for x in range(-1200,1300,80)]; path(c,Pt+[(x,y-240) for x,y in Pt[::-1]]); c.set_source(lin(0,-520,0,-120+k*60,(.2,.3,1,0.),((.2,1,.55),(.4,.6,1),(1,.35,.9))[k]+(.42,))); c.fill()
    c.restore(); G.put(gary,-60,110,.9,rad_=ss((t-b)/.3)); G.pop('GORGEOUS',-560,-60,t-cue('gorgeous',d),100,PNK); G.pop('BRIEFLY',480,-60,t-b,120,LIM)
def p_first(G,t,d):
    G.paper(); c=G.c; G.year(-600,-280,'1992','',t-cue('nineteen',d)); P(G,'polt',-100,10,230*back((t-.2)/.35),'evil'); G.pop('FIRST EVER CONFIRMED',160,-330,t-cue('first',d),88,YEL); b=cue('zombies',d); G.put(mo,560,130,1.0,mood='wow' if t<b else 'scared',look=(-.8,0)); G.pop('ZOMBIES',-100,310,t-b,110,LIM)
p_gary=gend(g_polt,'GLOWING',h('2f9a4a'),None,-200,rad_=1)
# --- 10 home
def clue(place,z=(1.05,1.2)):
    def dec(f): return sc(place,z,(0,10),14)(f)
    return dec
@clue(g_early)
def e_early(G,t,d): G.put(gary,-380,110,.95,helmet=1); G.pop('NO AIR FOR YOU',260,-250,t-cue('oxygen',d),110,RED); bubbles(G.c,t,300,480,12,300,300,(.8,1,.6,.7))
@clue(g_ice)
def e_ice(G,t,d): G.put(gary,-300,110,1.0,ice=ss((t-cue('froze',d))/.5)); r=random.Random(3); [ell(G.c,(r.uniform(0,2200)+t*240*r.uniform(.6,1.2))%2200-1100,(r.uniform(0,1100)+t*300*r.uniform(.6,1.2))%1100-550,r.uniform(5,13),f=(1,1,1),lw=0) for _ in range(90)]; G.pop('FROZEN SOLID',330,-250,t-cue('froze',d),110,h('5fb4f0'))
def e_dying(G,t,d):
    G.place('ash',lambda c:(src(c,lin(0,-540,0,400,h('2a0f14'),h('8a2a1a'),h('d9642e'))),c.paint(),path(c,[(-1300,320),(-700,240),(-420,-120),(-280,-130),(0,250),(600,220),(1300,300),(1300,700),(-1300,700)]),fs(c,h('1a0c10'),0),line(c,[(-350,-120),(-330,40),(-390,240)],h('ff7a1f'),30)),0); a=cue('ninety',d); c=G.c; n=int(18*ss((t-a+.3)/.9))
    for i in range(20): c.save(); c.translate(-60+(i%5)*190,-300+(i//5)*150); dead=i<n; path(c,[(-60,0),(-10,-34),(44,0),(74,-28),(74,28),(44,0),(-10,34)]); fs(c,h('5a4a52') if dead else h('5fd0e0'),7); (line(c,[(-40,-40),(40,40)],RED,12,False),line(c,[(40,-40),(-40,40)],RED,12,False)) if dead else 0; c.restore()
    G.pop('90% OF SEA SPECIES',320,330,t-a,96,YEL)
def e_list(G,t,d):
    G.place('g_early',g_early,0); src(G.c,(.05,.02,.1,.35)); G.c.paint(); a,b,e=cue('lightning',d),cue('volcanoes',d),cue('animals',d); c=G.c
    if t>a: poly(c,[(-600,-540),(-480,-540),(-560,-250),(-470,-250),(-660,180),(-610,-140),(-700,-140)]); fs(c,YEL,9); G.flash=max(0,.8-(t-a)*3)
    if t>b: [ell(c,-20+(i-8)*36*(((t*1.3+i*.17)%1)+.2),-120-460*((t*1.3+i*.17)%1)+500*((t*1.3+i*.17)%1)**2,20,f=h('ff7a1f'),lw=5) for i in range(17)]
    if t>e: x=lerp(1300,560,eo((t-e)/.3)); path(c,[(x-300,-60),(x-120,-250),(x+300,-300),(x+700,-300),(x+700,330),(x+200,330),(x-40,250),(x-280,190),(x-60,120)]); fs(c,h('4a8a5a'),11); teeth(c,[(x-270+i*44,-40-i*2) for i in range(6)],60,w=30,seed=3); teeth(c,[(x-250+i*40,180) for i in range(5)],-50,w=28,seed=4) if 0 else 0; eye(c,x+20,-150,46,h('ffcf4a'),(-.6,0),.3,.4,7,skin=h('4a8a5a'),slit=True); G.pop('HELLO',x-400,-260,t-e-.3,110,RED)
def e_count(G,t,d):
    G.place('dk2',lambda c:(src(c,rad(0,0,1000,h('5a1420'),h('12050a'))),c.paint()),0); a=cue('hundred',d); u=ss((t-a+.2)/1.3); r=random.Random(5); c=G.c
    for i in range(int(130*u)): x=-900+(i%26)*72; y=-440+(i//26)*180; c.save(); c.translate(x,y); c.scale(.34,.34); ell(c,0,-60,60,f=(1,1,1,.16),lw=0); path(c,[(-90,110),(-70,10),(0,-6),(70,10),(90,110)]); fs(c,(1,1,1,.16),0); c.restore()
    G.count(0,-60,109*u,'BILLION PEOPLE',t-a+.3,RED,'{:.0f}',330,light=True)
def e_reveal(G,t,d):
    a=cue('now',d); SP(G); c=G.c; e=t-a
    if e<0: glow(c,0,-30,560,(1,.3,.2),.35); ell(c,0,-30,300,f=h('07050d'),lw=12,ol=RED); txt(c,'?',0,-30,300,YEL,'a','m',12)
    else: G.flash=max(0,1-e/.3); k=back(e/.35); glow(c,0,-30,620,(.4,.8,1),.6); P(G,'earth',0,-30,320*k,'happy'); G.pop('HI!',480,-260,e-.5,150,YEL)
def e_every(G,t,d): SP(G); P(G,'earth',330,-20,290,'smug'); G.put(mo,-470,110,1.1,mood='scared' if t>cue('Earth',d)-.4 else 'wow',look=(.8,0)); G.pop('NEARLY EVERYONE',-300,-350,t-.2,96,RED)
@sc(g_future,(1.0,1.15),(0,0),0)
def e_future(G,t,d): a=cue('dry',d); G.put(gary,-430,90,.9,dust=.5); G.pop('1 BILLION YEARS',250,-330,t-cue('billion',d),104,YEL); G.pop('BYE, OCEANS',330,110,t-a,110,h('4fa0d0'))
def e_breathe(G,t,d):
    a=cue('breathe',d); b=cue('step',d)
    if t<b-.3: SP(G); r=random.Random(5); ks=[s[0] for s in STOPS[:9]]; [P(G,ks[i%9],-840+(i%8)*240,-420+(i//8)*230,86*back((t-i*.02)/.2),'smug') for i in range(32)]; G.pop('6,000+ PLANETS',0,0,t-cue('thousands',d),150,YEL)
    else: G.place('g_garden',g_garden,0); G.cam(1.05); G.put(mo,0,130+8*math.sin(t*3),1.25,mood='happy' if t<a else 'love',look=(0,-.6),arms=True); G.pop('AAAAH',440,-200,t-a,130,(1,1,1))
def e_alive(G,t,d): SP(G); c=G.c; a=cue('only',d); glow(c,0,-20,640,(.5,1,.7),.5*ss((t-a)/.6)); P(G,'earth',0,-20,lerp(300,330,t/d),'smug' if t<a else 'happy'); G.pop('DEADLIEST',-600,-280,t-cue('deadliest',d),96,RED); G.pop('KINDEST',600,-280,t-a,96,LIM)
def o_gary(G,t,d):
    a=cue('fine',d)+1.0; G.place('g_garden',g_garden,0); G.cam(1.05); e=t-a; c=G.c; c.save(); c.translate(-60,290); c.rotate(-1.5*ss(e/.28) if e>0 else 0); c.translate(0,-230); G.shake(e,14); gary(c,t); c.restore(); G.pop('HOME',430,-250,t-cue('home',d) if e<0 else 0,130,YEL)
    q=e/.45 if e<0 else 0
    if -.45<e<0: x,y=lerp(1100,60,1+e/.45),lerp(-420,-30,1+e/.45)
    else: x,y=60+500*e,-30-500*e+1100*e*e
    if e>-.45: c.save(); c.translate(x,min(y,330)); c.rotate(t*8); football(c,64); c.restore()
    stamp(G,'MOSTLY FINE',420,-190,e-.45,h('d0352a'))
def o_board(G,t,d): G.board(STOPS,t+3,False); k=[1,7,2,5,9,3,6,0][int(max(0,t-.3)/.42)%8]; e=(max(0,t-.3)%.42)/.42; G.put(gary,-744+(k%5)*372,-285+(k//5)*400+20-70*math.sin(math.pi*min(1,e*1.6)),.5,helmet=1)
def o_end(G,t,d):
    G.burst('123a6a'); c=G.c; G.put(mo,-600,120,1.05,mood='happy',look=(.6,0),talk=(.5+.5*math.sin(t*14)) if t<d-6 else 0); G.put(gary,-300,200,.5); k=back((t-.5)/.4)
    c.save(); c.translate(330,-40); c.scale(k,k); rrect(c,-440,-250,880,500,26); fs(c,(0,0,0,.35),12,YEL); c.restore(); G.pop('WATCH NEXT',330,-360,t-.8,92,YEL)
D='dive'
SCRIPT=[
("On this planet, it rains glass. Sideways.",h_glass,'chaos',{'sfx':[(None,.1,'whoosh2',.7),('sideways',0,'crack',.9)]}),
("This one would crush you, cook you, and suffocate you. All at the same time.",h_ven,'chaos',{'sfx':[('crush',0,'boom',.9),('cook',0,'sizzle',.9),('suffocate',0,'womp',.6)]}),
("And this one orbits a dead star, that blasts it with radiation, and never stops.",h_pol,'tense',{'sfx':[('dead',0,'boom',.7)]}),
("These are all real places. And every single one of them would kill you.",h_real,'tense',{}),
("There are ten on this list. And each one has its own way of doing it.",h_board,'tense',{}),
("As for the last one? It already has a body count.",h_last,'ominous',{'sfx':[('body',0,'boom',.8)]}),
("I'm not going down there. So we're sending Gary. He's a garden gnome. He did not volunteer.",h_gary,'fight',{'gap':.3,'sfx':[('Gary',0,'shimmer',.8),('volunteer',0,'womp',.7)]}),
("Number one. Venus.",D,'ominous',{'n':0}),
("From far away, Venus is lovely. It's the brightest planet in our night sky.",v_pretty,'warm',{'sfx':[('Venus',0,'shimmer',.7)]}),
("Down on the ground, it's about four hundred and sixty-five degrees. That's hot enough to melt lead.",v_hot,'tense',{'sfx':[('four',0,'sizzle',.8),('melt',0,'pop',.9)]}),
("The air pushes on you as hard as the sea would, if you were nine hundred metres down.",v_press,'ominous',{'sfx':[('nine',0,'boom',.7)]}),
("Oh, and the clouds are made of acid.",v_acid,'warm',{'gap':.4,'sfx':[('acid',0,'splash',.7)]}),
("In nineteen eighty-two, a Soviet lander touched down. It was built to last thirty-two minutes. It lasted a hundred and twenty-seven.",v_land,'tense',{'sfx':[('touched',0,'boom',.8),('hundred',.9,'bell',.8)]}),
("So the record for surviving on Venus, is about two hours. And it's held by a metal ball.",v_rec,'warm',{'sfx':[('metal',0,'womp',.7)]}),
("How are you getting on, Gary?",v_gary,'calm',{'gap':1.1,'sfx':[(None,.45,'boom',.8),(None,.2,'sizzle',.7)]}),
("Number two. Mars.",D,'tense',{'n':1}),
("Mars looks almost normal. It's got hills, it's got deserts, it's got the odd robot.",m_norm,'warm',{'sfx':[('hills',0,'pop',.8),('deserts',0,'pop',.8),('robot',0,'beep',.6)]}),
("But the air is about a hundred times thinner than ours.",m_thin,'tense',{'sfx':[('hundred',0,'boom',.6)]}),
("And with that little pressure, water boils. Even when it's freezing cold.",m_boil,'ominous',{'sfx':[('boils',0,'sizzle',.8),('freezing',0,'shimmer',.7)]}),
("Your body is mostly water. So, you can see the problem.",m_prob,'warm',{'gap':.35,'sfx':[('water',0,'splash',.5),('problem',0,'womp',.6)]}),
("One planetary scientist said you would fizz to death. Like popping open a can of drink.",m_fizz,'chaos',{'sfx':[('fizz',0,'sizzle',.8),('popping',0,'pop',1)]}),
("And the average temperature is about minus sixty-three. So you'd be freezing, and boiling.",m_both,'tense',{'sfx':[('freezing',0,'crack',.6),('boiling',0,'sizzle',.8)]}),
("Looking good, Gary.",m_gary,'calm',{'gap':1.2,'sfx':[(None,.45,'boom',.8)]}),
("Number three. Jupiter.",D,'ominous',{'n':2}),
("The problem with landing on Jupiter, is that there's nothing to land on.",j_none,'warm',{'sfx':[('nothing',0,'womp',.8)]}),
("It's a giant ball of gas. So you'd just keep falling. And it gets hotter, and darker, and heavier.",j_fall,'ominous',{'sfx':[('hotter',0,'boom',.5),('darker',0,'boom',.6),('heavier',0,'boom',.8)]}),
("In nineteen ninety-five, a NASA probe hit the top of the atmosphere, at a hundred and six thousand miles an hour.",j_probe,'chaos',{'sfx':[(None,.1,'riser',.7),('six',0,'boom',.8)]}),
("It sent back data for about an hour. Then, silence.",j_sil,'tense',{'gap':.6,'sfx':[(None,.3,'beep',.5),(None,1.0,'beep',.5),('silence',0,'glitchs',.8)]}),
("It was crushed, or melted, or turned into vapour. Possibly all three.",j_three,'warm',{'sfx':[('crushed',0,'crack',.8),('melted',0,'sizzle',.7),('vapour',0,'whoosh2',.6),('three',0,'womp',.7)]}),
("And that red spot? That's a storm. And it's wider than the whole Earth.",j_spot,'ominous',{'sfx':[('storm',0,'rumble',.8),('Earth',0,'pop',.9)]}),
("As for Gary? He's still falling.",j_gary,'calm',{'gap':1.1,'sfx':[(None,1.2,'boom',.7)]}),
("Number four. Neptune.",D,'tense',{'n':3}),
("It's dark. It's freezing. And nothing's visited since nineteen eighty-nine.",n_far,'calm',{}),
("It has the fastest winds in the solar system. Over eleven hundred miles an hour.",n_wind,'chaos',{'sfx':[(None,.1,'whoosh2',.8),('eleven',0,'boom',.7)]}),
("That's faster than sound. So you wouldn't even hear it coming.",n_son,'tense',{'gap':1.0,'sfx':[('hear',.3,'whoosh2',1)]}),
("And deep down, scientists think it might be raining diamonds.",n_dia,'warm',{'gap':.4,'sfx':[('diamonds',0,'shimmer',1)]}),
("Which sounds amazing. Until you remember where rain lands. On you.",n_ouch,'warm',{'gap':.6,'sfx':[('you.',0,'clink',1),('you.',.02,'boom',.6)]}),
("So you'd die cold, confused, and technically, quite rich.",n_rich,'warm',{'gap':.3,'sfx':[('rich',0,'bell',.9)]}),
("Hold on tight, Gary.",n_gary,'fight',{'gap':1.6,'sfx':[(None,.5,'whoosh2',1),(None,1.15,'boom',.7)]}),
("Number five. The lava world.",D,'chaos',{'n':4}),
("Now we're leaving the solar system. This is fifty-five Cancri e. It's about twice as wide as Earth, and it's probably covered in lava.",l_meet2,'ominous',{'sfx':[('twice',0,'pop',.9),('lava',0,'boom',.7)]}),
("It's so close to its star, that a whole year takes less than eighteen hours.",l_year,'tense',{'sfx':[('eighteen',0,'bell',.8)]}),
("So you'd have a birthday every single day. But you'd only get one.",l_bday,'warm',{'gap':.5,'sfx':[('birthday',0,'shimmer',.8),('only',0,'womp',.9)]}),
("Because it's about fifteen hundred degrees on the day side. That can melt rock.",l_hot,'chaos',{'sfx':[('fifteen',0,'sizzle',.9)]}),
("You know that game, the floor is lava? Here, it's not a game.",l_floor,'tense',{'gap':.35,'sfx':[('not',0,'boom',.8)]}),
("Gary lost the game.",l_gary,'calm',{'gap':1.6,'sfx':[(None,.3,'sizzle',1),(None,1.3,'boom',.8)]}),
("Number six. The glass storm.",D,'ominous',{'n':5}),
("From space, this one looks a bit like Earth. It's blue, it's bright, it's beautiful.",g_blue,'warm',{'sfx':[('beautiful',0,'shimmer',.8)]}),
("But that blue isn't an ocean. Scientists think it's haze, and clouds full of tiny bits of glass.",g_not,'ominous',{'sfx':[('glass',0,'clink',1)]}),
("And the wind can reach five thousand, four hundred miles an hour. That's seven times the speed of sound.",g_wind,'chaos',{'sfx':[('five',0,'whoosh2',1),('seven',0,'boom',.8)]}),
("So when it rains, the glass doesn't fall down. It flies sideways.",g_side,'chaos',{'gap':.4,'sfx':[('sideways',0,'whoosh2',1)]}),
("NASA calls it, death by a thousand cuts.",g_cuts,'ominous',{'gap':.4,'sfx':[('death',0,'crack',.9),('thousand',0,'crack',.9)]}),
("That wind could blow you from London to New York in about forty minutes. In several pieces.",g_ny,'warm',{'gap':.5,'sfx':[('forty',0,'bell',.7),('pieces',0,'crack',.8)]}),
("Don't worry. Gary brought an umbrella.",g_gary,'calm',{'gap':1.0,'sfx':[(None,.9,'crack',.9),(None,1.35,'boom',.8)]}),
("Number seven. The iron rain planet.",D,'tense',{'n':6}),
("One side of this planet always faces its star. So it's always day over here, and always night over there.",w_two,'calm',{'sfx':[('always day',0,'pop',.8),('always night',0,'pop',.8)]}),
("On the day side, it's over two thousand, four hundred degrees. That's so hot, that metal turns into gas.",w_day,'chaos',{'sfx':[('two thousand',0,'sizzle',.9),('gas',0,'whoosh2',.7)]}),
("Then the wind blows it round to the night side, where it's much cooler. Only fifteen hundred.",w_blow,'warm',{'sfx':[('Only',0,'womp',.6)]}),
("And there, scientists think the metal turns back into drops. So in the evening, it rains. Iron.",w_rain,'ominous',{'gap':.5,'sfx':[('Iron',0,'boom',1),('Iron',.05,'clink',.9)]}),
("So that's cloudy, with a chance of saucepans.",w_fore,'warm',{'gap':.35,'sfx':[('saucepans',0,'clink',1)]}),
("Gary is now a statue. Although, he was already a statue.",w_gary,'calm',{'gap':.9,'sfx':[('statue',0,'boom',.7),('already',.5,'womp',.7)]}),
("Number eight. The darkest planet.",D,'ominous',{'n':7}),
("Most planets shine, because they bounce light back from their star. Jupiter bounces about a third of it.",d_jup,'calm',{'sfx':[('third',0,'pop',.8)]}),
("This one bounces back less than one percent. It's darker than coal. It's darker than black paint.",d_dark,'ominous',{'sfx':[('one percent',0,'boom',.8),('coal',0,'pop',.7),('paint',0,'pop',.7)]}),
("And nobody is completely sure why.",d_why,'tense',{}),
("It isn't totally black, though. It's so hot, that it glows a very faint red.",d_glow,'ominous',{'sfx':[('glows',-.3,'rumble',.8)]}),
("So imagine falling towards something enormous. And you can't see it. You can only feel it getting warmer.",d_fall,'ominous',{'gap':.4,'sfx':[(None,.3,'heart',.9),(None,2.4,'heart',.9)]}),
("Gary? Are you there?",d_gary,'calm',{'gap':1.6,'sfx':[(None,1.7,'pop',.7)]}),
("Number nine. Poltergeist.",D,'ominous',{'n':8}),
("Yes, that's its real name. Because the star it goes round is dead.",p_name,'tense',{'sfx':[('dead',0,'boom',.8)]}),
("A long time ago, that star blew up. What's left is a ball about the size of a city. But it's heavier than our sun.",p_star,'chaos',{'sfx':[('blew',0,'boom',1.1),('city',0,'pop',.8),('heavier',0,'boom',.6)]}),
("It spins more than a hundred and sixty times, every second. And it fires out beams of radiation, like a lighthouse.",p_spin,'fight',{'sfx':[('hundred',0,'riser',.7)]}),
("So this planet gets blasted, all day long. The sky probably glows. It would be gorgeous. Briefly.",p_aur,'warm',{'gap':.4,'sfx':[('gorgeous',0,'shimmer',.8),('Briefly',0,'womp',.8)]}),
("And in nineteen ninety-two, it became one of the first planets ever confirmed outside our solar system. The first ones we found, were the zombies.",p_first,'tense',{'sfx':[('zombies',0,'growl',.7)]}),
("You look radiant, Gary.",p_gary,'calm',{'gap':1.3,'sfx':[(None,.45,'boom',.7),(None,.3,'shimmer',.8)]}),
("And now, the last planet. This is the one with the body count.",D,'ominous',{'n':9,'mystery':1}),
("For most of its history, you couldn't breathe here. There just wasn't enough oxygen.",e_early,'ominous',{'sfx':[('oxygen',0,'boom',.7)]}),
("At one point, scientists think nearly the whole planet froze.",e_ice,'tense',{'sfx':[('froze',0,'crack',.8)]}),
("Then, about two hundred and fifty million years ago, something wiped out around ninety percent of the species in its seas.",e_dying,'ominous',{'sfx':[('ninety',0,'boom',.9)]}),
("It has lightning. It has volcanoes. It has animals that would like to eat you.",e_list,'chaos',{'sfx':[('lightning',0,'crack',1),('volcanoes',0,'rumble',.9),('animals',0,'growl',1)]}),
("And so far, about a hundred and nine billion people have died there.",e_count,'ominous',{'gap':.6,'sfx':[('hundred',0,'riser',.6),('billion',0,'boom',1)]}),
("Oh, and you've been there. You're standing on it right now.",e_reveal,'tense',{'gap':1.5,'sfx':[('now',0,'boom',1.1),('now',.1,'shimmer',.9)]}),
("Nearly everyone who has ever died, has died on Earth.",e_every,'ominous',{}),
("And in about a billion years, the sun will be so hot, that the oceans could dry up completely.",e_future,'tense',{'sfx':[('billion',0,'boom',.6),('dry',0,'sizzle',.7)]}),
("But we've found thousands of other planets. And this is the only one, where you can step outside, with no suit on, and just breathe.",e_breathe,'warm',{'gap':.6,'sfx':[('step',-.3,'shimmer',.9)]}),
("So the deadliest planet on this list, is also the only one that's ever kept anyone alive.",e_alive,'warm',{'gap':.5,'sfx':[('only',0,'bell',.7)]}),
("And Gary is finally home. He's absolutely fine.",o_gary,'calm',{'gap':2.3,'sfx':[('fine',.62,'whoosh2',.8),('fine',1.0,'boom',1),('fine',1.45,'womp',.8)]}),
("Which planet should Gary go to next? Tell me in the comments.",o_board,'warm',{}),
("And if you want something scary that's a bit closer to home, the deep sea is full of it. Watch this one next.",o_end,'warm',{'gap':6.0}),
]
if __name__=='__main__': main(globals())
