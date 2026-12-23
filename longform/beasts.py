"""Prehistoric cast for the time-machine episode + the washing-machine time machine."""
from vec import *
from space import gary,rocks,ground,stars
YEL=h('ffd23e'); RED=h('ff5d5d'); LIM=h('c8f542'); PNK=h('ff9ad5')
def tth(c,x0,y0,x1,y1,n,l,w=.8,col=(1,1,.92)):
    s=(x1-x0)/n
    for i in range(n): a=x0+s*i; y=lerp(y0,y1,(i+.5)/n); poly(c,[(a+s*(1-w)/2,y),(a+s*(1+w)/2,y),(a+s*.5,y+l*(1 if i%2 else .78))]); fs(c,col,4)
def brow(c,x0,y0,x1,y1,w=13): line(c,[(x0,y0),(x1,y1)],OL,w,False)
def eagle(c,t=0,jaw=0,sp=6,talon=1.,**k):
    f=math.sin(t*sp)
    for s in (-1,1):
        P=[(s*50,-70),(s*170,-150-50*f),(s*330,-170-110*f),(s*430,-110-130*f)]; Q=[(s*(430-i*62),(-60-110*f+i*(20+16*f))+(34 if i%2==0 else 0)) for i in range(7)]; path(c,P+Q+[(s*50,60)],k=9); fs(c,lin(0,-220,0,120,h('9a6a3e'),h('5a3a22')),8)
        [line(c,[(s*(110+i*62),-90-(20+16*f)*i*.8),(s*(120+i*62),-10-(20+15*f)*i)],h('3a2414'),6) for i in range(5)]
    path(c,[(-70,130),(0,230),(70,130),(40,90),(-40,90)]); fs(c,h('5a3a22'),7); ell(c,0,30,82,125,f=lin(0,-90,0,150,h('c99a62'),h('7a5030')),lw=8)
    for s in (-1,1):
        line(c,[(s*44,120),(s*70,190)],OL,40); line(c,[(s*44,120),(s*70,190)],h('f2c14a'),26)
        for a in (-.7,0,.7): x,y=s*70+math.sin(a)*52,196+math.cos(a)*40*talon; path(c,[(s*70-14,190),(s*70+14,190),(x+10,y),(x-4,y+44*talon),(x-12,y)]); fs(c,h('2a2230'),5)
    ell(c,0,-98,72,66,f=h('e0b880'),lw=8); [eye(c,s*30,-108,22,h('ffb020'),(0,.3),.25,.45,5,skin=h('e0b880')) for s in (-1,1)]; brow(c,-62,-142,-10,-122); brow(c,62,-142,10,-122); path(c,[(-24,-92),(24,-92),(16,-56),(2,-28),(-10,-56)]); fs(c,h('ffcf4a'),7)
def moa(c,t=0,**k):
    for s in (-1,1): line(c,[(s*40,80),(s*46+14*math.sin(t*6+s),200)],OL,28); line(c,[(s*40,80),(s*46+14*math.sin(t*6+s),200)],h('b89a72'),16); ell(c,s*46+14*math.sin(t*6+s)+12,204,34,13,f=h('b89a72'),lw=6)
    ell(c,-10,20,150,105,f=lin(0,-90,0,130,h('a87a4e'),h('6a4528')),lw=8); tent(c,90,-20,-1.15,230,70,42,t,0,-.3,.12,h('a87a4e'),7); x,y=184+8*math.sin(t*3),-226; ell(c,x,y,44,36,f=h('a87a4e'),lw=7); eye(c,x+10,y-8,15,h('5a3a1a'),(.3,0),0,.55,4); path(c,[(x+34,y-10),(x+90,y+8),(x+34,y+18)]); fs(c,h('e0c89a'),6)
def sloth(c,t=0,jaw=0,hug=0,**k):
    F=lin(0,-300,0,230,h('b98a5c'),h('7a5234')); tent(c,-110,150,2.7,230,120,40,t,0,.4,.1,h('7a5234'),8); path(c,fur(0,60,185,215,n=44,amp=.03,t=t)); fs(c,F,8); ell(c,10,90,110,130,f=(1,.9,.72,.35),lw=0)
    for s in (-1,1): ell(c,s*100,240,84,42,f=h('7a5234'),lw=8)
    for s in (-1,1):
        a=(1.15 if s>0 else 1.95) if not hug else (1.95 if s>0 else 1.2); a+=.08*math.sin(t*2+s); q=tent(c,s*140,-40,a,215,92,70,t,s,0,.05,h('946842'),8)[-1]
        for i in (-1,0,1): b=a+i*.28-(s*.5 if hug else 0); x,y=q[0]+i*22*math.sin(a),q[1]-i*22*math.cos(a); path(c,[(x-10,y),(x+10,y),(x+math.cos(b)*56+8,y+math.sin(b)*56),(x+math.cos(b)*92,y+math.sin(b)*92),(x+math.cos(b)*50-10,y+math.sin(b)*50)]); fs(c,h('f0e4c8'),5)
    path(c,fur(0,-190,122,112,n=34,amp=.035,t=t)); fs(c,h('b98a5c'),8); ell(c,0,-168,88,72,f=h('ecd0a4'),lw=0); [path(c,[(s*22,-196),(s*70,-210),(s*98,-176),(s*60,-176)]) or fs(c,h('6a4528'),0) for s in (-1,1)]; [eye(c,s*44,-192,19,h('4a2a14'),(0,.2),.35,.6,5,skin=h('6a4528')) for s in (-1,1)]; ell(c,0,-158,30,21,f=h('3a2418'),lw=5); line(c,[(-46,-122),(0,-104),(46,-122)],OL,9)
def shark(c,t=0,jaw=.6,**k):
    w=18*math.sin(t*4); path(c,[(-300,0),(-430,-130+w),(-392,0+w),(-420,130+w)],k=9); fs(c,h('5a6a80'),9); path(c,[(-50,-110),(30,-250),(80,-240),(90,-105)],k=9); fs(c,h('5a6a80'),9)
    path(c,[(-320,0+w*.5),(-200,-80),(-20,-125),(160,-120),(290,-66),(330,-22),(180,10),(150,60),(60,110),(-100,86),(-230,36)]); fs(c,lin(0,-130,0,110,h('7f92aa'),h('566880'),h('e8eef4'),h('ffffff')),9)
    c.save(); c.translate(130,20); c.rotate(.5*jaw); path(c,[(-40,0),(60,10),(140,-10),(150,18),(70,60),(-30,56)]); fs(c,h('dfe8f0'),8); path(c,[(-30,2),(60,14),(134,-6),(60,30),(-20,34)]); fs(c,h('8a1f34'),4); tth(c,20,14,138,-4,6,-34); c.restore()
    path(c,[(100,16),(180,10),(322,-20),(200,40),(130,60)]); fs(c,h('6a1428'),0); tth(c,150,12,316,-16,8,38); [line(c,[(x,-36),(x-8,14),(x+4,50)],h('3a4a60'),8) for x in (-20,14,48)]; eye(c,190,-66,24,h('1a1a24'),(.4,.1),.25,.8,6,skin=h('7f92aa')); brow(c,160,-104,224,-84); path(c,[(-20,90),(-60,190),(-10,180),(60,100)],k=9); fs(c,h('5a6a80'),8)
def boa(c,t=0,jaw=.4,**k):
    G=lin(0,-200,0,230,h('8a9a4a'),h('4a5a2a'))
    for y,rx,ry in ((190,300,64),(118,240,60),(52,180,54)): ell(c,0,y,rx,ry,f=G,lw=9); [ell(c,q*rx*.27,y+10+abs(q)*-5,rx*.10,ry*.42,f=h('2f3a1a'),lw=0) for q in (-3,-2,-1,0,1,2,3)]
    P=tent(c,-60,30,-1.5,240,104,92,t,0,.7,.12,G,9,sp=1.6); [ell(c,x,y,20,14,f=h('2f3a1a'),lw=0) for x,y in P[3:10:3]]; x,y=P[-1]; c.save(); c.translate(x+10,y-6); c.rotate(.08*math.sin(t*1.6)); c.save(); c.rotate(.55*jaw); path(c,[(-30,0),(80,4),(190,0),(180,34),(80,56),(-30,44)]); fs(c,h('c9d08a'),8); path(c,[(0,4),(90,10),(176,6),(90,30)]); fs(c,h('d0506a'),0); c.restore()
    if jaw>.1 and math.sin(t*5)>-.3: line(c,[(120,18),(230,30+10*math.sin(t*20))],h('ff4a6a'),9); line(c,[(230,30+10*math.sin(t*20)),(266,14)],h('ff4a6a'),6); line(c,[(230,30+10*math.sin(t*20)),(266,50)],h('ff4a6a'),6)
    path(c,[(-60,10),(-54,-50),(20,-82),(120,-62),(200,-20),(196,8),(80,10)]); fs(c,h('8a9a4a'),9); tth(c,60,8,186,6,4,22,.4); eye(c,66,-38,23,h('ffcf3a'),(.4,0),.25,.5,6,skin=h('8a9a4a'),slit=True); brow(c,36,-74,104,-54); ell(c,176,-24,6,f=OL,lw=0); c.restore()
def trex(c,t=0,jaw=.5,ouch=0,**k):
    A,B,D=h('7fae5a'),h('4f7a3c'),h('e8dca0'); w=20*math.sin(t*2.4)
    def leg(x,col,ph): q=10*math.sin(t*3+ph); line(c,[(x,110),(x+46+q,170),(x-10,226)],OL,58); line(c,[(x,110),(x+46+q,170),(x-10,226)],col,42); path(c,[(x-40,214),(x+40,210),(x+92,240),(x-44,244)]); fs(c,col,7); [poly(c,[(x+i,232),(x+i+18,232),(x+i+18,248)]) or fs(c,(1,1,.9),3) for i in (20,44,68)]; ell(c,x-10,84,80,92,f=col,lw=8)
    leg(-100,B,2); path(c,[(-470,-70+w),(-300,-60+w*.5),(-120,-120),(40,-150),(140,-250),(230,-190),(170,-60),(110,50),(0,110),(-140,96),(-280,20+w*.4)]); fs(c,lin(0,-240,0,110,A,B),9); path(c,[(170,-90),(106,46),(0,104),(-120,92),(0,60),(90,-20)]); fs(c,D,0); [path(c,[(x,y),(x+24,y-6),(x+16,y+44),(x-4,y+40)]) or fs(c,h('3a5a2a'),0) for x,y in ((-250,-62),(-180,-86),(-110,-112),(-40,-130),(30,-142))]; leg(-20,A,0)
    for s in (0,1): a=.5+.35*math.sin(t*9+s); q=tent(c,120+s*22,-20+s*6,a,62,30,20,t,0,-.7,0,A if s else B,6)[-1]; [line(c,[q,(q[0]+18*math.cos(z),q[1]+18*math.sin(z))],(1,1,.9),6,False) for z in (-.5,.5)]
    c.save(); c.translate(190,-236); c.rotate(-.06+.05*math.sin(t*2)); c.save(); c.translate(-20,20); c.rotate(.62*jaw); path(c,[(-50,-8),(60,8),(210,4),(216,40),(80,70),(-40,56)]); fs(c,B,9); path(c,[(-20,2),(80,14),(200,10),(90,34)]); fs(c,h('b8344a'),0); tth(c,60,12,206,8,6,-36); c.restore()
    path(c,[(-70,10),(-80,-70),(-10,-118),(70,-96),(190,-70),(226,-20),(214,14),(80,22)]); fs(c,A,9); path(c,[(-20,18),(80,22),(212,14),(80,34)]); fs(c,h('8a1f34'),0); tth(c,44,20,212,12,7,42); ell(c,196,-34,8,f=OL,lw=0)
    if ouch: line(c,[(14,-70),(44,-58),(14,-44)],OL,11,False); [line(c,[(70+20*i,-150-14*abs(math.sin(t*6+i))),(70+20*i,-170-14*abs(math.sin(t*6+i)))],YEL,10) for i in (-1,0,1)]
    else: eye(c,24,-56,27,h('ffb020'),(.4,.2),.2,.42,6,skin=A,slit=True); brow(c,-14,-102,66,-76,15)
    c.restore()
def quetz(c,t=0,jaw=.3,**k):
    A,B=h('d98a5a'),h('8a4a34')
    for s,x in ((-1,-90),(1,50)): line(c,[(x,20),(x-24*s,130),(x+10*math.sin(t*3+s),240)],OL,32); line(c,[(x,20),(x-24*s,130),(x+10*math.sin(t*3+s),240)],B,19)
    path(c,[(-40,-10),(90,0),(60,140),(-60,150),(-190,60),(-140,-10)],k=9); fs(c,h('b8644a'),8); ell(c,-20,0,120,68,f=lin(0,-60,0,70,A,B),lw=8,rot=-.25); tent(c,50,-30,-1.35,290,66,44,t,0,.15,.08,A,8,sp=1.5); x,y=100+8*math.sin(t*1.5),-316; c.save(); c.translate(x,y); c.rotate(.18); c.save(); c.rotate(.22*jaw); path(c,[(-10,4),(150,8),(310,14),(150,30),(0,34)]); fs(c,h('e8b84a'),7); c.restore(); path(c,[(-50,10),(-60,-40),(-30,-110),(20,-60),(120,-22),(316,8),(150,14),(0,20)]); fs(c,h('f2c85a'),8); path(c,[(-56,-30),(-30,-108),(14,-60),(0,-30)]); fs(c,h('d0483a'),6); eye(c,24,-16,18,h('ff5a1f'),(.4,.2),.25,.45,5,skin=h('f2c85a')); brow(c,-2,-46,48,-32,10); c.restore()
def quetzfly(c,t=0,**k):
    f=math.sin(t*3); A,B=h('d98a5a'),h('8a4a34')
    for s in (-1,1): path(c,[(s*30,-20),(s*220,-110-70*f),(s*560,-50-190*f),(s*330,30-70*f),(s*180,60-20*f),(s*60,80)],k=8); fs(c,lin(0,-160,0,90,A,B),9); line(c,[(s*30,-20),(s*220,-110-70*f),(s*560,-50-190*f)],h('6a3424'),12,False)
    ell(c,0,20,52,84,f=A,lw=8); tent(c,0,-40,-1.57,110,46,38,t,0,0,.05,A,8); path(c,[(-30,-150),(-20,-200),(0,-230),(20,-200),(30,-150),(12,-60),(0,10),(-12,-60)]); fs(c,h('f2c85a'),8); path(c,[(-12,-190),(0,-270),(12,-190)]); fs(c,h('d0483a'),6); [eye(c,s*17,-156,13,h('ff5a1f'),(0,.4),.2,.5,4,skin=h('f2c85a')) for s in (-1,1)]; [line(c,[(s*22,96),(s*30,170)],B,14) for s in (-1,1)]
def deino(c,t=0,jaw=.5,**k):
    A,B,D=h('6a8a5a'),h('3f5a3a'),h('d8d09a'); w=26*math.sin(t*2)
    [line(c,[(x,70),(x-30,140),(x+20,166)],OL,52) or line(c,[(x,70),(x-30,140),(x+20,166)],B,36) for x in (-220,20)]
    path(c,[(-560,60+w),(-380,-20+w*.4),(-200,-86),(0,-96),(120,-70),(130,60),(0,110),(-220,104),(-380,60)]); fs(c,lin(0,-96,0,110,A,B,D),9); [poly(c,[(x,y),(x+22,y-38),(x+46,y+2)]) or fs(c,B,6) for x,y in ((-380,-24+w*.3),(-310,-52),(-240,-76),(-170,-90),(-100,-96),(-30,-94),(40,-86))]
    c.save(); c.translate(110,0); c.save(); c.translate(0,20); c.rotate(.42*jaw); path(c,[(-20,-6),(140,6),(350,0),(372,26),(330,46),(140,58),(-20,52)]); fs(c,D,9); path(c,[(10,2),(150,12),(350,8),(150,30)]); fs(c,h('c8506a'),0); tth(c,50,8,356,4,9,-36); c.restore()
    c.save(); c.rotate(-.24*jaw); path(c,[(-30,20),(-34,-50),(30,-88),(100,-66),(180,-34),(330,-34),(384,-10),(372,18),(150,22)]); fs(c,A,9); tth(c,60,20,368,16,10,42); ell(c,346,-24,9,f=OL,lw=0); eye(c,46,-62,25,h('ffd23e'),(.4,.1),.25,.42,6,skin=A,slit=True); brow(c,12,-102,84,-84,14); c.restore(); c.restore()
def arthro(c,t=0,jaw=0,n=17,**k):
    P=[(-430+i*50,30*math.sin(i*.55-t*3)) for i in range(n)]
    for i,(x,y) in enumerate(P):
        for s in (0,1): a=.5*math.sin(t*9-i*.9+s*2); line(c,[(x,y+30),(x+30*math.sin(a),y+86),(x+44*math.sin(a),y+116)],OL if s==0 else h('3a1a14'),17); line(c,[(x,y+30),(x+30*math.sin(a),y+86),(x+44*math.sin(a),y+116)],h('e0884a'),8) if s else 0
    for i,(x,y) in enumerate(P): q=min(1,.55+i*.14,.6+(n-i)*.13); path(c,[(x-40,y+46*q),(x-38,y-40*q),(x,y-74*q),(x+34,y-44*q),(x+34,y+46*q)]); fs(c,lin(0,y-74,0,y+46,h('c8553a') if i%2 else h('a83f2c'),h('5a1f1a')),7); ell(c,x-2,y-34*q,9,f=h('ffb86a'),lw=0)
    x,y=P[-1]; ell(c,x+52,y+2,60,54,f=h('c8553a'),lw=8); [tent(c,x+76,y-36,-.9+s*.35,130,13,5,t,s,.5,.4,h('5a1f1a'),4) for s in (0,1)]; [eye(c,x+44+s*38,y-10,20,h('2a1a14'),(.4,0),0,.6,5) for s in (0,1)]; line(c,[(x+44,y+28),(x+66,y+38),(x+92,y+26)],OL,8)
def dunk(c,t=0,jaw=.6,**k):
    w=26*math.sin(t*4); A,B=h('8a7f74'),h('4f4a52'); path(c,[(-60,-90),(-220,-60),(-360,-20+w*.6),(-470,-110+w),(-440,10+w),(-480,110+w),(-350,40+w*.6),(-200,90),(-40,120)]); fs(c,lin(0,-100,0,120,h('5a7a86'),h('35505e')),9); path(c,[(-160,-80),(-190,-170),(-90,-150),(-60,-90)],k=9); fs(c,h('4a6874'),8)
    c.save(); c.translate(80,50); c.rotate(.6*jaw); path(c,[(-60,-10),(60,0),(170,-26),(196,10),(120,70),(-40,84)]); fs(c,B,9); poly(c,[(70,2),(110,-62),(138,-8),(170,-70),(192,-14)]); fs(c,h('efe6d2'),6); c.restore()
    path(c,[(-90,-110),(20,-168),(140,-150),(236,-80),(262,10),(200,38),(100,30),(60,70),(-60,124)]); fs(c,lin(0,-168,0,120,h('b0a596'),A,B),10); poly(c,[(244,10),(226,96),(196,30),(166,84),(128,28)]); fs(c,h('efe6d2'),6)
    [line(c,q,h('3f3a42'),7) for q in ([(-10,-158),(10,-60),(-20,60),(-10,110)],[(10,-60),(100,-20),(100,28)],[(60,-160),(90,-90),(200,-100)])]; ell(c,146,-60,42,f=h('d8cdb8'),lw=9); eye(c,146,-60,29,h('ff5a1f'),(.4,.1),.15,.4,5,skin=h('d8cdb8')); brow(c,100,-116,196,-92,15); [ell(c,x,y,7,f=h('5f564e'),lw=0) for x,y in ((40,-120),(-40,-70),(-50,30),(60,-10),(20,-20))]
def whale(c,t=0,mood='happy',spout=0,**k):
    w=22*math.sin(t*1.6)
    path(c,[(-420,10+w*.5),(-560,-70+w),(-600,-40+w),(-520,20+w),(-590,80+w),(-540,96+w)],k=8); fs(c,h('3f6fa8'),9); path(c,[(-440,14+w*.5),(-260,-60),(0,-128),(260,-120),(430,-50),(470,30),(400,100),(200,150),(-40,130),(-260,70)]); fs(c,lin(0,-130,0,150,h('6fa4d8'),h('3f74b0'),h('2c5488')),10); path(c,[(466,36),(330,56),(120,58),(-40,124),(200,148),(396,98)]); fs(c,h('cfe0ee'),7); [line(c,[(430-i*46,66+i*2),(300-i*52,96+i*6),(120-i*30,122+i*2)],h('8fa8c0'),5) for i in range(4)]; line(c,[(468,34),(330,56),(160,52),(110,30)],OL,9); eye(c,130,6,20,h('2a3a5a'),(.3,.2),.12,.6,6,skin=h('5a8ec4')); path(c,[(0,110),(-70,220),(-20,214),(80,130)],k=9); fs(c,h('3a66a0'),8); path(c,[(-250,-58),(-290,-104),(-210,-72)],k=9); fs(c,h('3a66a0'),7); [ell(c,x,y,q,q*.6,f=(1,1,1,.14),lw=0) for x,y,q in ((-120,-40,34),(20,-70,26),(180,-70,30),(-220,0,22),(280,-40,20))]
    if spout: [ell(c,260+s*(30+80*u)*1.0,-130-260*math.sin(u*2.2),26-8*u,f=(.88,.97,1,.9),lw=4,ol=h('6fb4e0')) for s in (-1,1) for u in [((t*.9+i/7)%1) for i in range(7)]]
def bald(c,t=0,hat=0,**k):
    """Gary without his hat"""
    if not hat: ell(c,0,-112,76,58,f=h('f1c39b'),lw=7); [line(c,[(x,-166+abs(x)*.12),(x*1.3+5*math.sin(t*3),-196+abs(x)*.2)],(1,1,1),8) for x in (-22,0,22)]
    gary(c,t,hat=hat,**k)
def hat(c,t=0,**k): path(c,[(-106,104),(-70,18),(-24,-64),(26,-122),(40,-54),(78,24),(106,104),(0,86)],k=7); fs(c,lin(-100,0,100,0,h('ff7a66'),h('e0402f'),h('a8241c')),8)
def wash(c,t=0,on=0,inside=None,door=0,num='10',shut=1):
    """time machine made from a washing machine, ~560x680"""
    if on: c.translate(5*math.sin(t*50)*on,4*math.cos(t*43)*on); glow(c,0,40,480,(.5,1,.2),.55*on)
    rrect(c,-280,-340,560,680,40); fs(c,lin(-280,0,280,0,(1,1,1),h('e4e8f2'),h('b4bccc')),11); rrect(c,-250,-312,500,120,18); fs(c,h('2a2f42'),7); ell(c,-196,-252,34,f=RED if not on else h('ff8a8a'),lw=7); rrect(c,-130,-290,190,76,10); fs(c,h('0f2a16'),5); txt(c,str(num),-35,-252,58,h('7dff8a')); [ell(c,110+i*52,-252,16,f=[YEL,h('5bd0ff'),PNK][i] if (int(t*6)+i)%3 or not on else (1,1,1),lw=5) for i in range(3)]
    ell(c,0,60,212,f=h('8c94a8'),lw=11); ell(c,0,60,172,f=h('12203a'),lw=9); c.save(); c.new_path(); c.arc(0,60,168,0,7); c.clip()
    if on: swirl(c,t,0,60,180)
    if inside: c.save(); c.translate(0,80); inside(c); c.restore()
    c.restore()
    if shut: c.new_path(); c.arc(0,60,140,3.5,4.5); src(c,(1,1,1,.6)); c.set_line_width(15); c.stroke()
    else: c.save(); c.translate(-212,60); c.scale(.42,1); ell(c,-190,0,200,f=(.7,.9,1,.45),lw=16,ol=h('8c94a8')); c.restore()
    line(c,[(-60,-352),(-110,-430)],OL,12,False); line(c,[(60,-352),(110,-430)],OL,12,False); [ell(c,s*110,-436,20,f=LIM,lw=6) for s in (-1,1)]
def swirl(c,t,x,y,R,cols=('c8f542','8f7bff','2fd6c3')):
    glow(c,x,y,R*1.2,(.6,1,.3),.5)
    for i in range(6): P=[(x+math.cos(a*.5+i*1.047-t*5)*R*(a/12),y+math.sin(a*.5+i*1.047-t*5)*R*(a/12)) for a in range(0,13)]; line(c,P,h(cols[i%3])+(.9,),max(4,R*.09))
# ---- places ----
def fern(c,x,y,s,col,n=7):
    for i in range(n): a=-math.pi/2+(i-(n-1)/2)*.36; P=tent(c,x,y,a,s*(1-.05*abs(i-n//2)),s*.11,3,0,i,(i-(n-1)/2)*.22,0,h(col),4); [line(c,[P[j],(P[j][0]+math.cos(a+z)*s*.16,P[j][1]+math.sin(a+z)*s*.16)],h(col),6,False) for j in range(3,12,2) for z in (.9,-.9)]
def hills(c,y,col,amp=120,seed=1,k=6.0,lw=0): r=random.Random(seed); path(c,[(-1400,700)]+[(x,y-r.uniform(0,amp)) for x in range(-1400,1500,170)]+[(1400,700)],k=k); fs(c,h(col),lw)
def sky(c,*st): src(c,lin(0,-540,0,320,*[h(q) for q in st])); c.paint()
def b_nz(c): sky(c,'8fc8e8','dff0f4'); hills(c,60,'a8bccc',260,3,14); hills(c,150,'6f9a7a',120,4); ground(c,230,'6aa850','2f6034',14); r=random.Random(2); [fern(c,r.uniform(-1150,1150),r.uniform(290,330),r.uniform(90,150),'3f7a44') for _ in range(9)]
def b_pampa(c): sky(c,'ffd9a0','fff0d0'); ell(c,620,-300,90,f=h('fff4c0'),lw=0); hills(c,190,'d8b070',70,5); ground(c,220,'c9a850','8a6a2a',14); r=random.Random(4); [[line(c,[(x+q*9,y),(x+q*22,y-60)],h('9a7a30'),7) for q in (-1,0,1)] for x,y in [(r.uniform(-1150,1150),r.uniform(270,520)) for _ in range(28)]]
def b_jungle(c):
    sky(c,'2f6a4a','a8d88a'); r=random.Random(6); [line(c,[(x,-600),(x+r.uniform(-30,30),0),(x+r.uniform(-30,30),420)],h(q),w) for x,q,w in [(r.uniform(-1200,1200),('2a5238','234530')[i%2],r.uniform(40,90)) for i in range(14)]]; [ell(c,r.uniform(-1200,1200),r.uniform(-560,-380),r.uniform(130,240),r.uniform(60,110),f=h(('2f6a3a','23542e')[i%2]),lw=0) for i in range(24)]; ground(c,230,'5a7a3a','2a3f1e',12); [fern(c,x,300,r.uniform(130,210),'3a7a3a') for x in (-1000,-760,740,980)]
def b_cret(c): sky(c,'ff9a5a','ffd9a0'); path(c,[(-1400,320),(300,260),(560,-140),(700,-150),(980,260),(1400,300),(1400,700),(-1400,700)]); fs(c,h('8a4a44'),0); [ell(c,620+q*50,-230-abs(q)*30-20*q,80,46,f=(.45,.32,.34,.8),lw=0) for q in (0,1,2,3)]; hills(c,200,'7a6a3a',50,8); ground(c,230,'8a9a4a','4a5426',14); r=random.Random(7); [fern(c,x,310,r.uniform(110,190),'4a7a34') for x in (-1050,-820,820,1060)]
def b_sky(c): sky(c,'5fb0e8','cfeeff'); r=random.Random(8); [[ell(c,x+q*80,y-(26 if q==0 else 0),100,52,f=(1,1,1,.9),lw=0) for q in (-1,0,1)] for x,y in [(r.uniform(-1100,1100),r.uniform(-460,460)) for _ in range(9)]]
def b_swamp(c): sky(c,'6a8a6a','d8dca0'); hills(c,130,'4a6a4a',90,9); r=random.Random(3); [line(c,[(x,-200),(x+10,180)],h('3a4a34'),w) for x,w in ((-900,60),(-640,40),(700,54),(980,70))]; [ell(c,x,-240,170,80,f=h('3f6a3f'),lw=0) for x in (-900,-640,700,980)]; c.rectangle(-1400,150,2800,500); fs(c,lin(0,150,0,540,h('7a9a7a'),h('2a4438')),6); [ell(c,r.uniform(-1100,1100),r.uniform(200,500),r.uniform(40,90),r.uniform(10,18),f=h('5a8a4a'),lw=4) for _ in range(14)]
def b_carb(c): sky(c,'8ab8a0','e8f0c8'); r=random.Random(5); [ (line(c,[(x,320),(x,-420)],h(q),w),[line(c,[(x,-420),(x+math.cos(a)*170,-420+math.sin(a)*90+40)],h('4a8a5a'),16) for a in (0,.6,1.2,1.9,2.5,3.14,-.6,-2.5)]) for x,q,w in ((-1020,'7a8a5a',50),(-720,'8a9a6a',34),(-380,'9aac7a',24),(480,'9aac7a',24),(780,'8a9a6a',38),(1080,'7a8a5a',52))]; ground(c,220,'8a8a4a','4a4a24',12); [fern(c,r.uniform(-1150,1150),r.uniform(290,360),r.uniform(80,140),'3f7a4a') for _ in range(7)]
def b_beach(c): sky(c,'9ab8cc','e0e8ea'); c.rectangle(-1400,60,2800,300); fs(c,h('6a94a8'),0); path(c,[(300,-300),(1400,-340),(1400,300),(420,300),(340,100)],k=12); fs(c,lin(0,-300,0,300,h('b89a72'),h('7a6040')),8); [line(c,[(340,y),(1400,y-20)],h('6a5236'),7) for y in (-200,-110,-20,80)]; ground(c,230,'e8d4a0','b89a68',10)
def b_shed(c): src(c,lin(0,-540,0,540,h('5a4a8a'),h('3a2f60'))); c.paint(); [line(c,[(x,-560),(x,260)],h('32285a'),6,False) for x in range(-1200,1300,120)]; rrect(c,-900,-380,340,260,10); fs(c,h('1a1a3a'),12,h('c98f56')); ell(c,-790,-300,34,f=h('fff4c0'),lw=0); c.rectangle(-1400,250,2800,400); fs(c,lin(0,250,0,540,h('8a6a4a'),h('5a4030')),8); [line(c,[(560,y),(960,y)],h('c98f56'),20,False) for y in (-240,-60)]; [rrect(c,x,y-w,50,w,8) or fs(c,h(q),6) for x,y,w,q in ((600,-252,90,'d0483a'),(680,-252,60,'ffd23e'),(780,-252,110,'3fb8c8'),(620,-72,70,'8f7bff'),(740,-72,100,'5fbf4a'),(840,-72,60,'ff9ad5'))]
def b_sea(c): src(c,lin(0,-540,0,0,h('8fd8ff'),h('eef9ff'))); c.paint(); [[ell(c,x+q*70,y-(22 if q==0 else 0),86,44,f=(1,1,1,.95),lw=0) for q in (-1,0,1)] for x,y in ((-700,-400),(100,-450),(760,-380))]; ell(c,480,-330,76,f=h('ffe27a'),lw=0); path(c,[(-1400,700)]+[(x,110+14*math.sin(x*.012)) for x in range(-1400,1500,90)]+[(1400,700)]); fs(c,lin(0,110,0,540,h('3fb4e0'),h('0f4a80')),8,(1,1,1,.9))
CASTB=dict(eagle=eagle,sloth=sloth,shark=shark,boa=boa,trex=trex,quetz=quetz,deino=deino,arthro=arthro,dunk=dunk,whale=whale)
if __name__=='__main__':
    import cv2
    A,s=surf(2600,2300); c=C.Context(s); src(c,h('8a86b0')); c.paint()
    for i,(k,f) in enumerate(CASTB.items()): c.save(); c.translate(440+i%3*860,300+i//3*560); c.scale(.8,.8); f(c,1.2,jaw=.6); c.restore()
    c.save(); c.translate(1150,2000); c.scale(.75,.75); wash(c,1.2,on=1,inside=lambda c:(c.scale(.6,.6),gary(c,1.))); c.restore(); c.save(); c.translate(1600,2060); c.scale(.8,.8); bald(c,1.); c.restore(); c.save(); c.translate(2000,2060); moa(c,1.); c.restore(); c.save(); c.translate(2350,2000); c.scale(.4,.4); quetzfly(c,.3); c.restore()
    cv2.imwrite('/tmp/cast.png',cv2.resize(A[...,:3],(1560,1380),interpolation=cv2.INTER_AREA))
