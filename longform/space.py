"""Planets with faces, Gary the garden gnome, Mo's rocket, and the worlds' surfaces."""
from vec import *
from sea import fan,teeth
YEL=h('ffd23e'); RED=h('ff5d5d'); LIM=h('c8f542'); PNK=h('ff9ad5')
PAL=dict(venus=('ffe9a8','f2b04a','a85a1e'),mars=('ff9a6a','d9542e','7a2418'),jupiter=('ffe4c4','e0a878','8a5236'),neptune=('9fd0ff','3f6fe8','1b2a8a'),cancri=('fff0a0','ff7a1f','7a1408'),hd=('c4f0ff','2f8fff','123a9a'),wasp=('fff2d0','ff8a3a','3a1424'),tres=('3a3440','17131d','060508'),polt=('b8ffd0','4f8f86','1b2f3c'),earth=('a8e8ff','2f8fe0','123f8a'))
def planet(c,t=0,kind='venus',mood='angry',R=250,look=(0,0),face=1):
    a,b,d=(h(x) for x in PAL[kind]); 
    if kind in('cancri','wasp','hd'): glow(c,0,0,R*1.7,b,.45)
    if kind=='tres': glow(c,0,0,R*1.55,(1,.12,.05),.5)
    if kind=='polt': glow(c,0,0,R*1.6,(.3,1,.6),.35)
    c.save(); c.new_path(); c.arc(0,0,R,0,6.2832); c.clip(); src(c,b); c.paint(); r=random.Random(kind); k=R/250; c.scale(k,k)
    def band(y,hh,col,w=16,sp=.5): path(c,[(-320,y)]+[(x,y+w*math.sin(x*.018+t*sp+y)) for x in range(-260,300,70)]+[(320,y),(320,y+hh)]+[(x,y+hh+w*math.sin(x*.02+t*sp+y*2)) for x in range(260,-300,-70)]+[(-320,y+hh)]); fs(c,col,0)
    if kind=='venus': [band(-250+i*62,34,mix(a,d,.25+.5*r.random())+(.6,),22,.7) for i in range(8)]
    elif kind=='jupiter': [band(-250+i*56,30,mix(a,d,(i%3)/2.4)+(.9,),9,.6) for i in range(9)]; ell(c,-110,118,76,42,f=h('d9502e'),lw=6,ol=h('8a3a20')); ell(c,-110,118,44,20,f=h('f08a5a'),lw=0)
    elif kind=='neptune': [band(-220+i*88,12,(.8,.95,1,.4),10,1.4) for i in range(6)]; ell(c,-120,120,70,36,f=h('1b2a8a'),lw=0)
    elif kind=='hd': [band(-240+i*60,16,(1,1,1,.32),20,2.2) for i in range(8)]; [line(c,[(x,y),(x+60,y-10)],(.9,1,1,.8),6) for x,y in [((r.uniform(-260,260)+t*300)%560-280,r.uniform(-230,230)) for _ in range(16)]]
    elif kind=='mars': [ell(c,x,y,q,q*.8,f=d+(.45,),lw=0) for x,y,q in ((-150,-90,50),(130,120,64),(-60,170,40),(170,-120,34),(30,-190,46))]; path(c,[(-120,-262),(-60,-206),(20,-214),(90,-200),(130,-262)]); fs(c,(1,1,1,.9),0); line(c,[(-200,60),(-90,90),(40,70),(190,96)],d+(.8,),14)
    elif kind=='cancri':
        for i in range(11): x,y=r.uniform(-230,230),r.uniform(-230,230); path(c,[(x+math.cos(q*.9)*r.uniform(34,74),y+math.sin(q*.9)*r.uniform(26,58)) for q in range(7)]); fs(c,d+(.8,),5,h('ffd23e'))
    elif kind=='wasp': c.rectangle(20,-300,400,600); src(c,lin(-60,0,140,0,h('3a1424')+(0.,),h('241026'))); c.rectangle(-80,-300,500,600); c.fill(); [line(c,[(120+i%5*30,-200+i*44+(t*200+i*70)%60),(112+i%5*30,-170+i*44+(t*200+i*70)%60)],h('ffb86a'),7) for i in range(9)]
    elif kind=='tres': [band(-220+i*90,10,(1,.15,.05,.22),14,.6) for i in range(6)]
    elif kind=='polt': [ell(c,x,y,q,q*.85,f=d+(.55,),lw=0) for x,y,q in ((-150,-110,46),(120,130,60),(-110,140,44),(160,-90,40),(0,-200,36))]
    elif kind=='earth':
        o=(t*14)%700
        for dx in (0,-700): [ (path(c,[(px+dx+o,py) for px,py in P]),fs(c,h('5fbf4a'),5,h('2f7a3c'))) for P in ([(-230,-120),(-150,-180),(-60,-160),(-90,-80),(-150,-30),(-120,40),(-170,90),(-200,0)],[(60,-150),(170,-190),(260,-120),(210,-40),(130,-60),(150,40),(100,130),(40,40),(50,-60)],[(330,60),(410,30),(450,90),(390,130)])]
        [band(-150+i*120,16,(1,1,1,.55),18,1.0) for i in range(3)]; path(c,[(-160,-262),(-60,-222),(60,-226),(160,-262)]); fs(c,(1,1,1),0)
    c.restore(); c.save(); c.new_path(); c.arc(0,0,R,0,6.2832); src(c,rad(-R*.35,-R*.4,R*1.65,(1,1,1,.30),(1,1,1,0.),(0,0,.05,.55))); c.fill_preserve(); src(c,OL if kind!='tres' else h('7a1a14')); c.set_line_width(max(5,9*k)); c.stroke(); c.scale(k,k)
    if face:
        sk=mix(b,d,.25); lk=(look[0],look[1]+.1); w=(1,1,1) if kind!='tres' else h('ff5a3a')
        lid={'angry':.3,'smug':.42,'evil':.34,'happy':0,'wow':0,'sleepy':.6}[mood]; ir=dict(venus='c8501f',mars='5a1a10',jupiter='7a3a1a',neptune='1b2a8a',cancri='ff3a1a',hd='123a9a',wasp='ff5a1f',tres='1a0504',polt='2f8f5a',earth='2f8f4a')[kind]
        for s,q in ((-1,50),(1,50)): eye(c,s*72,-34,q,h(ir),lk,lid,.45 if mood!='wow' else .28,7,white=w,skin=sk)
        if mood in('angry','evil'): [line(c,[(s*132,-112),(s*28,-78)],OL if kind!='tres' else h('ff5a3a'),17) for s in (-1,1)]
        mc=OL if kind!='tres' else h('ff5a3a')
        if mood=='evil': P=[(-92,52),(0,72),(92,46),(64,118),(0,132),(-62,116)]; path(c,P); fs(c,h('3a0a14'),8,mc); teeth(c,[(-62+i*25,62) for i in range(6)],30,w=20,seed=2)
        elif mood=='angry': line(c,[(-66,96),(0,70),(66,92)],mc,13)
        elif mood=='smug': line(c,[(-60,74),(4,92),(70,58)],mc,13)
        elif mood=='wow': ell(c,0,92,28,36,f=h('3a0a14'),lw=8)
        elif mood=='sleepy': line(c,[(-40,84),(40,84)],mc,12)
        else: line(c,[(-72,62),(0,100),(72,62)],mc,13)
    c.restore()
def gary(c,t=0,helmet=0,soot=0.,ice=0.,melt=0.,metal=0.,rad_=0.,holes=0,wave=0,brolly=0,dark=0,look=(0,0),dust=0.,hat=1):
    """Garden gnome, about 460 tall, boots at y=190. His face never changes. That's the joke."""
    if rad_>0: glow(c,0,0,430,(.3,1,.4),.75*rad_)
    if melt>0: ell(c,0,186,120+250*melt,16+30*melt,f=lin(0,150,0,230,h('d0483a'),h('5b8def')),lw=7)
    c.save(); c.translate(0,190); c.scale(1+.45*melt,1-.72*melt); c.translate(0,-190); c.push_group()
    for s in (-1,1): ell(c,s*56,172,54,26,f=h('4a2f20'),lw=7)
    path(c,[(-118,168),(-110,40),(-70,-50),(70,-50),(110,40),(118,168),(0,180)]); fs(c,lin(0,-50,0,180,h('6fa8ff'),h('3e6fd8'),h('274a9a')),7); path(c,[(-116,92),(0,112),(116,92),(118,124),(0,146),(-118,124)]); fs(c,h('5a3a22'),6); rrect(c,-28,100,56,46,8); fs(c,YEL,6)
    for s in (-1,1):
        a=(math.pi/2-s*.55) if not(wave and s>0) else -1.0+.35*math.sin(t*9); q=tent(c,s*88,0,a,122,54,42,t,0,0,.03,h('3e6fd8'),7)[-1]; ell(c,q[0],q[1],27,f=h('c98a5a'),lw=6)
    path(c,[(-92,-74),(92,-74),(100,0),(58,74),(0,122),(-58,74),(-100,0)]); fs(c,lin(0,-74,0,122,(1,1,1),h('d9dde8')),7); [line(c,[(x,-6+abs(x)*.1),(x*.7,64-abs(x)*.3)],(.6,.65,.75,.7),5) for x in (-48,-16,16,48)]
    rrect(c,-78,-116,156,74,34); fs(c,h('f1c39b'),6)
    for s in (-1,1): ell(c,s*36+look[0]*6,-84+look[1]*5,9,f=OL,lw=0); ell(c,s*36+look[0]*6-3,-87+look[1]*5,3,f=(1,1,1),lw=0); line(c,[(s*54,-104),(s*22,-106)],(1,1,1),11)
    ell(c,0,-62,25,21,f=h('e88a6a'),lw=6); path(c,[(-58,-38),(-26,-50),(0,-40),(26,-50),(58,-38),(20,-22),(0,-28),(-20,-22)]); fs(c,(1,1,1),5)
    if hat: path(c,[(-106,-104),(-70,-190),(-24,-272),(26,-330),(40,-262),(78,-184),(106,-104),(0,-122)],k=7); fs(c,lin(-100,0,100,0,h('ff7a66'),h('e0402f'),h('a8241c')),7)
    if holes: r=random.Random(5); [ell(c,r.uniform(-90,90),r.uniform(-240,150),r.uniform(8,15),f=h('1b2a5a'),lw=4) for _ in range(24)]
    c.set_operator(C.OPERATOR_ATOP)
    for q,col in ((soot*.42,(1,.22,.05)),(ice,(.62,.88,1)),(metal,(.62,.64,.7)),(rad_*.8,(.35,1,.4)),(dust,(.85,.42,.25)),(dark,(0,0,0))):
        if q>0: src(c,tuple(col)+(min(.93,q*.86),)); c.paint()
    if metal>0: src(c,lin(-110,-200,110,160,(1,1,1,.0),(1,1,1,.75*metal),(1,1,1,.0),(1,1,1,.35*metal),(1,1,1,0.))); c.paint()
    c.set_operator(C.OPERATOR_OVER); c.pop_group_to_source(); c.paint()
    if ice>.5: [poly(c,[(x-10,y),(x+10,y),(x,y+44)]) or fs(c,(.85,.96,1,.95),4) for x,y in ((-60,-20),(-20,60),(24,50),(66,-10),(-96,130),(96,130))]
    if soot>.15:
        k=min(1,soot*1.1); glow(c,14,-330,230*k,(1,.6,.15),.6); fl=lambda w,H_,col,ph: (path(c,[(20-w,-290),(20-w*1.15,-350),(20-w*.5+10*math.sin(t*13+ph),-350-H_*.55),(20+12*math.sin(t*17+ph),-330-H_),(20+w*.6+10*math.sin(t*11+ph),-350-H_*.45),(20+w*1.1,-345),(20+w*.9,-290),(20,-272)]),fs(c,h(col),6 if w>40 else 0))
        fl(62*k,150*k,'ff6a1f',0); fl(36*k,88*k,'ffd23e',2); [ell(c,20+30*math.sin(t*2+q*2),-520*k-60*((t*.8+q*.33)%1)*2,(16+22*((t*.8+q*.33)%1))*k,f=(.45,.42,.45,.55*(1-(t*.8+q*.33)%1)),lw=0) for q in range(3)]
        [ell(c,s_*62,-62,17,11,f=(1,.25,.15,.75*k),lw=0) for s_ in (-1,1)]
    if helmet: ell(c,0,-150,205,215,f=(.75,.92,1,.16),lw=11,ol=(.9,.95,1,.95)); line(c,[(-140,-230),(-100,-290),(-50,-318)],(1,1,1,.8),13); rrect(c,-130,40,260,34,14); fs(c,h('d9dde8'),7)
    c.restore()
    if brolly: line(c,[(118,60),(118,-330)],OL,16); path(c,[(-130,-310),(-40,-430),(118,-480),(280,-430),(370,-310),(300,-330),(240,-306),(180,-330),(118,-306),(60,-330),(0,-306),(-60,-330)]); fs(c,h('c8f542'),8)
def rocket(c,t=0,mood='happy',flame=1.,look=(.5,0),talk=0):
    """points right"""
    if flame>0: f=1+.25*math.sin(t*37); path(c,[(-250,-60),(-250-190*f*flame,-26),(-250-300*f*flame,0),(-250-190*f*flame,26),(-250,60)]); fs(c,h('ff7a1f'),7); path(c,[(-250,-34),(-250-110*f*flame,0),(-250,34)]); fs(c,h('fff0a0'),0); glow(c,-330,0,230,(1,.6,.2),.5*flame)
    for s in (-1,1): path(c,[(-120,s*84),(-250,s*190),(-290,s*180),(-240,s*60)]); fs(c,h('d0483a'),8)
    path(c,[(-250,-84),(-90,-128),(120,-116),(260,-50),(320,0),(260,50),(120,116),(-90,128),(-250,84)]); fs(c,lin(0,-128,0,128,(1,1,1),h('dfe3ee'),h('9aa3b8')),8); path(c,[(196,-88),(260,-50),(320,0),(260,50),(196,88),(214,0)]); fs(c,h('d0483a'),7); line(c,[(-190,-98),(-190,98)],h('8b4fe0'),22)
    ell(c,30,-4,92,f=h('123a55'),lw=16,ol=h('5a6378')); c.save(); c.new_path(); c.arc(30,-4,85,0,7); c.clip(); c.translate(30,16); c.scale(.43,.43); mo(c,t,mood,look,talk,arms=mood in('wow','scared','laugh'),feet=False); c.restore(); c.new_path(); c.arc(30,-4,72,3.5,4.4); src(c,(1,1,1,.6)); c.set_line_width(11); c.stroke()
def lander(c,t=0,dead=0):
    for s in (-1,0,1): line(c,[(s*90,40),(s*150,150)],OL,22); line(c,[(s*90,40),(s*150,150)],h('8c94a8'),11)
    path(c,[(-190,150),(190,150),(160,184),(-160,184)]); fs(c,h('9aa3b5'),8); ell(c,0,-20,120,f=rad(-40,-60,190,(1,1,1),h('c4cad8'),h('7a8298')),lw=9); rrect(c,-150,-50,300,34,12); fs(c,h('c9a24a'),7); rrect(c,-46,-190,92,80,12); fs(c,h('c4cad8'),7); eye(c,0,0,38,h('3e6fd8'),(.3,0),1 if dead else 0,.5,6,skin=h('9aa3b5')); 
def stars(c,n=150,seed=2,w=1200):
    r=random.Random(seed); [ell(c,r.uniform(-w,w),r.uniform(-540,540),r.uniform(1,3.6),f=(1,1,1,r.uniform(.3,.95)),lw=0) for _ in range(n)]
# ---- surfaces (static, baked) ----
def rocks(c,cols,y=250,seed=1,n=16):
    r=random.Random(seed)
    for i in range(n): x=r.uniform(-1200,1200); q=r.uniform(24,90); yy=r.uniform(y+40,540); path(c,[(x-q,yy),(x-q*.7,yy-q*.6),(x-q*.1,yy-q*.8),(x+q*.6,yy-q*.5),(x+q,yy)],k=9); fs(c,mix(h(cols[0]),h(cols[1]),r.random()),6)
def ground(c,y,a,b,amp=24,seed=1,lw=8): path(c,[(-1300,700)]+[(x,y+amp*math.sin(x*.006+seed)+amp*.4*math.sin(x*.017+seed*2)) for x in range(-1300,1400,100)]+[(1300,700)]); fs(c,lin(0,y,0,560,h(a),h(b)),lw)
def g_venus(c): src(c,lin(0,-540,0,400,h('b8641e'),h('f2b04a'),h('ffdf8a'))); c.paint(); r=random.Random(3); [ell(c,r.uniform(-1200,1200),r.uniform(-540,-220),r.uniform(120,300),r.uniform(30,70),f=(1,.9,.6,.28),lw=0) for _ in range(22)]; path(c,[(-1300,300),(-800,60),(-620,40),(-300,240),(200,150),(560,-10),(700,0),(1000,200),(1300,140),(1300,400),(-1300,400)]); fs(c,(.55,.26,.1,.55),0); ground(c,230,'c9742e','6a3010'); rocks(c,('a85a1e','7a3a14'))
def g_mars(c): src(c,lin(0,-540,0,300,h('c98a6a'),h('f2c49a'))); c.paint(); ell(c,560,-300,36,f=h('fff4e0'),lw=0); glow(c,560,-300,200,(1,1,1),.4); path(c,[(-1300,300),(-900,40),(-760,30),(-500,220),(-100,170),(300,-40),(460,-50),(800,180),(1300,90),(1300,400),(-1300,400)]); fs(c,h('c06a44'),0); ground(c,220,'d9663a','8a2f1a'); rocks(c,('b04a28','8a3218'))
def g_jup(c):
    src(c,lin(0,-540,0,540,h('f7dcb8'),h('d9985e'),h('8a4a2a'),h('2f1410'))); c.paint(); r=random.Random(6)
    for i in range(16): y=-560+i*74; path(c,[(-1300,y)]+[(x,y+26*math.sin(x*.005+i*1.7)) for x in range(-1200,1300,110)]+[(1300,y),(1300,y+40)]+[(x,y+40+26*math.sin(x*.006+i*2.1)) for x in range(1200,-1300,-110)]+[(-1300,y+40)]); fs(c,(1,.92,.8,.20) if i%2 else (.4,.15,.08,.20),0)
def g_nep(c): src(c,lin(0,-540,0,540,h('1b2a8a'),h('2f55d8'),h('0f1550'))); c.paint(); r=random.Random(7); [ell(c,r.uniform(-1200,1200),r.uniform(-540,540),r.uniform(160,420),r.uniform(14,44),f=(.8,.92,1,r.uniform(.06,.2)),lw=0) for _ in range(40)]
def g_lava(c):
    src(c,lin(0,-540,0,260,h('2a0808'),h('8a1f0f'),h('ff6a1f'))); c.paint(); ell(c,-420,-230,250,f=rad(-420,-230,250,(1,1,.85),h('ffd23e'),h('ff9a2e')),lw=0); glow(c,-420,-230,760,(1,.6,.2),.55); path(c,[(-1300,300),(-900,120),(-700,180),(-300,130),(100,190),(400,70),(560,60),(860,170),(1300,120),(1300,400),(-1300,400)]); fs(c,h('3a0f0a'),0); c.rectangle(-1300,220,2600,400); fs(c,lin(0,220,0,540,h('ffb02e'),h('ff5a1f'),h('c8281a')),0); r=random.Random(8)
    for i in range(20): x,y=r.uniform(-1200,1200),r.uniform(270,520); q=r.uniform(40,120); path(c,[(x-q,y),(x-q*.4,y-q*.2),(x+q*.6,y-q*.16),(x+q,y+4),(x+q*.3,y+q*.18),(x-q*.6,y+q*.14)]); fs(c,h('4a140c'),5,h('ffd23e'))
def g_hd(c): src(c,lin(0,-540,0,540,h('0f2f8a'),h('2f8fff'),h('7ad0ff'),h('1b4ab0'))); c.paint(); r=random.Random(9); [ell(c,r.uniform(-1200,1200),r.uniform(-540,540),r.uniform(200,460),r.uniform(16,50),f=(1,1,1,r.uniform(.08,.26)),lw=0) for _ in range(36)]
def g_wday(c): src(c,lin(0,-540,0,540,h('ffd98a'),h('ff9a3a'),h('d9481f'))); c.paint(); ell(c,-300,-140,420,f=rad(-300,-140,420,(1,1,.95),h('ffe9a0'),h('ffc04a')),lw=0); glow(c,-300,-140,900,(1,.8,.4),.5); r=random.Random(3); [ell(c,r.uniform(-1200,1200),r.uniform(200,540),r.uniform(140,300),r.uniform(40,90),f=(.9,.5,.2,.4),lw=0) for _ in range(26)]
def g_wnight(c): src(c,lin(-900,0,900,0,h('c8501f'),h('5a1f34'),h('1a0f26'))); c.paint(); r=random.Random(4); [ell(c,r.uniform(-1200,1200),r.uniform(-540,-260),r.uniform(160,320),r.uniform(50,100),f=(.2,.1,.16,.8),lw=0) for _ in range(26)]; ground(c,300,'4a2a34','1a0f1a')
def g_dark(c): src(c,rad(0,540,900,(.28,.03,.02),(.05,.01,.02),(.01,.0,.01))); c.paint()
def g_polt(c): src(c,lin(0,-540,0,300,h('050812'),h('0f2030'))); c.paint(); stars(c,200,5); r=random.Random(5); [tent(c,x,-120+r.uniform(-60,60),-1.57,r.uniform(200,380),90,20,0,i,.2,.5,(.3,1,.6,.10),0) for i,x in enumerate(range(-1100,1200,120))]; path(c,[(-1300,300),(-800,130),(-300,220),(200,90),(700,200),(1300,110),(1300,400),(-1300,400)]); fs(c,h('16262c'),0); ground(c,240,'3a5a58','14201f'); rocks(c,('2f4a48','1c2f30'))
def g_garden(c):
    src(c,lin(0,-540,0,200,h('6fc6ff'),h('dff4ff'))); c.paint(); ell(c,620,-360,80,f=h('fff0a0'),lw=0); [ell(c,x+q*66,y-(24 if q==0 else 0),78,46,f=(1,1,1,.95),lw=0) for x,y in ((-640,-330),(60,-400),(900,-200)) for q in (-1,0,1)]
    for i in range(20): x=-1200+i*126; path(c,[(x,240),(x,-60),(x+54,-104),(x+108,-60),(x+108,240)],k=60); fs(c,h('f7efe0'),7)
    ground(c,210,'7fce5a','3f8a3f',12); r=random.Random(6)
    for i in range(34): x,y=r.uniform(-1150,1150),r.uniform(270,520); (line(c,[(x,y),(x,y-46)],h('2f7a3c'),8),[ell(c,x+math.cos(q*1.256)*15,y-52+math.sin(q*1.256)*15,11,f=h(('ff8fb0','ffd23e','b98bff','ffffff')[i%4]),lw=3) for q in range(5)],ell(c,x,y-52,8,f=h('ff9a2e'),lw=0)) if i%2 else line(c,[(x,y),(x+8,y-40)],h('3f8a3f'),9)
def g_early(c): src(c,lin(0,-540,0,260,h('5a2a3a'),h('c8643a'),h('e8a05a'))); c.paint(); ell(c,-500,-300,150,f=h('d9cdb8'),lw=0); [ell(c,-500+x,-300+y,q,f=(.6,.55,.5,.5),lw=0) for x,y,q in ((-50,-30,26),(40,30,34),(50,-60,16))]; path(c,[(-1300,300),(-500,250),(-120,-80),(40,-90),(300,240),(800,260),(1300,220),(1300,400),(-1300,400)]); fs(c,h('3a1f24'),0); line(c,[(-40,-90),(-20,40),(-60,200)],h('ff7a1f'),26); c.rectangle(-1300,240,2600,400); fs(c,lin(0,240,0,540,h('6a8a5a'),h('2a3f34')),7); rocks(c,('4a3034','2a1a20'),260,3,12)
def g_ice(c): src(c,lin(0,-540,0,260,h('8fb8e8'),h('e8f4ff'))); c.paint(); path(c,[(-1300,300),(-900,20),(-600,200),(-200,-60),(200,190),(600,0),(1000,180),(1300,90),(1300,400),(-1300,400)],k=14); fs(c,h('c4def4'),6,h('8fb0d0')); ground(c,220,'ffffff','a8cbe8'); [line(c,[(x,330),(x+80,380),(x+40,460)],h('8fb8dc'),7) for x in range(-1100,1200,260)]
def g_future(c): src(c,lin(0,-540,0,240,h('ff9a4a'),h('ffd98a'))); c.paint(); ell(c,200,-240,300,f=rad(200,-240,300,(1,1,.9),h('ffd23e'),h('ff8a2e')),lw=0); glow(c,200,-240,900,(1,.7,.3),.5); ground(c,230,'c99a5e','7a4a2a',14); [line(c,[(x,250),(x+60,320),(x-10,400),(x+70,520)],h('6a3f22'),8) for x in range(-1150,1250,150)]; path(c,[(-520,300),(-300,280),(-40,300),(-120,360),(-420,366)]); fs(c,h('4fa0d0'),7)
def g_space(c): src(c,rad(0,0,1200,h('2a1a5a'),h('120c30'),h('060412'))); c.paint(); stars(c,220,4)
def g_probe(c): src(c,h('10131f')); c.paint(); stars(c,120,8)
CASTS_={k:(lambda c,t=0,_k=k,**q: planet(c,t,_k,**{'mood':'angry',**q})) for k in PAL}
if __name__=='__main__':
    import cv2
    A,s=surf(2500,2000); c=C.Context(s); src(c,h('2a2450')); c.paint()
    for i,k in enumerate(PAL): c.save(); c.translate(250+i%5*500,270+i//5*520); c.scale(.8,.8); planet(c,1.2,k,['angry','evil','smug','angry','evil','smug','evil','angry','evil','happy'][i]); c.restore()
    for i,k in enumerate([{},dict(helmet=1),dict(soot=1),dict(ice=1),dict(melt=.8),dict(metal=1),dict(rad_=1),dict(holes=1,brolly=1),dict(wave=1),dict(dust=.7)]): c.save(); c.translate(180+i%7*330,1290+i//7*460); c.scale(.72,.72); gary(c,1.2,**k); c.restore()
    c.save(); c.translate(1500,1780); c.scale(.8,.8); rocket(c,1.2); c.restore(); c.save(); c.translate(2150,1780); lander(c); c.restore()
    cv2.imwrite('/tmp/cast.png',cv2.resize(A[...,:3],(1750,1400)))
