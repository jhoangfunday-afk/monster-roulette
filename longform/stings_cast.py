"""Cast for What the 10 Most Painful Stings Feel Like. Centred on (0,0), about 600 units wide."""
from vec import *
from beasts import brow
import bugs

def wings(c,t,x,y,col,rim=(.25,.3,.4,.85),L=165):
    f=math.sin(t*44)*.18
    for s,a in ((0,-.95),(1,-.35)):
        c.save(); c.translate(x,y); c.rotate(a+f*(1 if s else -1)); ell(c,-L*.85,0,L,46,f=col,lw=6,ol=rim); line(c,[(-20,0),(-L*1.5,-6)],rim,3); c.restore()

def bee(c,t=0,sad=0,**k):
    Y,D=h('ffc62a'),h('2a1c14')
    wings(c,t,0,-90,(.88,.96,1,.62))
    for i,x in enumerate((-90,-10,70)): line(c,[(x,70),(x-20,130+8*math.sin(t*8+i)),(x+14,170)],OL,18)
    P=[(-60,-110),(-200,-90),(-290,0),(-220,100),(-60,120),(30,60),(30,-60)]
    path(c,P); fs(c,lin(0,-110,0,120,h('ffe07a'),Y,h('d8901a')),9)
    c.save(); path(c,P); c.clip(); [line(c,[(x,-160),(x-22,170)],D,38) for x in (-190,-100,-10)]; c.restore(); path(c,P); fs(c,None,9)
    line(c,[(-284,4),(-340,14)],OL,13)
    ell(c,70,-10,92,86,f=D,lw=9); [ell(c,30+i*26,-80+abs(i-2)*6,20,f=h('e8b030'),lw=0) for i in range(4)]
    ell(c,170,-30,104,100,f=rad(140,-70,190,h('ffdc6a'),Y,h('d8901a')),lw=9)
    for s in (-1,1): line(c,[(170+s*30,-120),(180+s*60,-190),(200+s*80,-196+6*math.sin(t*5+s))],OL,11); ell(c,200+s*80,-196+6*math.sin(t*5+s),14,f=OL,lw=0)
    for x in (145,222): eye(c,x,-44,36,h('3a2418'),(.25,.15),.2 if not sad else .45,.6,6,skin=Y)
    line(c,[(150,24),(182,44),(222,22)] if not sad else [(152,44),(184,26),(218,44)],OL,10)

def velvet(c,t=0,**k):
    R,D=h('e8362a'),h('241418')
    for i,(x,a) in enumerate(((-120,2.2),(-20,1.7),(80,1.1))):
        for off in (0,26): bugs.leg(c,x+off,40,a-.3*(off>0),88,100,(.7,.1,-.8)[i],D,15,t,i*2+off,.2)
    path(c,fur(-190,0,150,112,n=30,amp=.12,t=t)); fs(c,rad(-230,-40,230,h('ff6a3a'),R,h('a01a18')),9)
    line(c,[(-190,-108),(-196,108)],D,44)
    path(c,fur(0,-6,94,78,n=24,amp=.14,t=t,seed=5)); fs(c,D,9)
    path(c,fur(120,-24,104,94,n=26,amp=.11,t=t,seed=7)); fs(c,rad(90,-60,180,h('ff6a3a'),R,h('a01a18')),9)
    for s in (-1,1): line(c,[(130+s*26,-105),(165+s*55,-190),(235+s*55,-185+7*math.sin(t*6+s))],OL,13)
    for x in (100,176): eye(c,x,-38,33,h('ffc62a'),(.3,.1),.3,.45,6,skin=R)
    brow(c,62,-92,116,-72,13); brow(c,156,-72,212,-92,13); line(c,[(108,18),(142,8),(178,18)],OL,10)

def wasp2(c,t,A,B,wing,legc,rim=(.25,.3,.4,.85),bands=None,face=None):
    wings(c,t,-10,-60,wing,rim,175)
    for i,x in enumerate((-30,20,70)): bugs.leg(c,x,26,(2.15,1.65,1.05)[i],86,100,(.7,-.3,-.75)[i],legc,13,t,i*2,.14)
    P=[(-90,0),(-150,-52),(-260,-42),(-340,26),(-262,70),(-150,52)]
    path(c,P); fs(c,lin(0,-55,0,75,A,B),8)
    c.save(); path(c,P); c.clip()
    if bands: [line(c,[(x,-90),(x-16,100)],bands,24) for x in (-170,-240)]
    ell(c,-200,-30,80,12,f=(1,1,1,.3),lw=0); c.restore(); path(c,P); fs(c,None,8)
    line(c,[(-336,30),(-396,62)],OL,12)
    line(c,[(-95,4),(-55,0)],OL,24); ell(c,10,-8,82,60,f=lin(0,-70,0,52,A,B),lw=8); ell(c,-8,-38,38,12,f=(1,1,1,.3),lw=0)
    H=face or A
    for s in (-1,1): a=-.8+s*.22+.1*math.sin(t*6+s); line(c,[(150,-70),(150+80*math.cos(a),-70+100*math.sin(a)),(150+160*math.cos(a+.3),-70+125*math.sin(a+.2))],OL,11)
    ell(c,132,-20,74,70,f=lin(0,-90,0,50,H,mix(H,(0,0,0),.4)),lw=8)
    for x in (120,176): eye(c,x,-34,31,h('e0304a'),(.3,.1),.28,.5,6,skin=H)
    brow(c,84,-84,138,-64,12); brow(c,158,-64,212,-84,12); line(c,[(140,22),(166,28),(188,12)],OL,9)

def hornet(c,t=0,**k): wasp2(c,t,h('ffc02a'),h('b86a10'),(.82,.62,.35,.62),h('5a2e14'),bands=h('2a1610'),face=h('ffa81e'))
def hawk(c,t=0,**k): wasp2(c,t,h('3452a8'),h('0e1436'),(1,.5,.08,.88),h('1c2652'),rim=(.45,.16,.02,1))
def warrior(c,t=0,**k): wasp2(c,t,h('4a5f9a'),h('141a34'),(.45,.4,.72,.68),h('232c4c'),face=h('6a7ab8'))
def bullet(c,t=0,**k): bugs.ant(c,t,col=(h('5a4048'),h('160c12')))

def platypus(c,t=0,spur=1,**k):
    A,B=h('9a6438'),h('4a2c1a')
    path(c,[(-220,-10),(-360,-52),(-440,-10),(-430,70),(-340,96),(-220,70)]); fs(c,h('5a3822'),9); [line(c,[(-410+i*46,-24),(-380+i*46,72)],(.2,.1,.05,.45),7) for i in range(4)]
    for x in (-160,130): rrect(c,x-24,90,50,80,18); fs(c,B,8); path(c,[(x-52,176),(x,146),(x+60,176),(x+34,188),(x+6,176),(x-20,188)]); fs(c,h('3a3440'),7)
    ell(c,-40,30,240,125,f=lin(0,-95,0,155,h('c08a52'),A,B),lw=10); ell(c,-20,100,170,44,f=(1,.9,.7,.35),lw=0)
    ell(c,150,-40,130,112,f=lin(0,-150,0,70,h('c08a52'),A),lw=10)
    path(c,[(225,-55),(330,-48),(420,-12),(418,30),(330,44),(232,34)]); fs(c,lin(0,-55,0,44,h('6a6878'),h('34323e')),9); line(c,[(248,6),(408,10)],OL,7); [ell(c,x,-22,9,f=OL,lw=0) for x in (366,394)]
    for x in (138,212): eye(c,x,-78,28,h('2a1a10'),(.3,.1),.18,.65,6,skin=A)
    if spur: poly(c,[(-190,118),(-258,108),(-196,148)]); fs(c,h('ffe9b0'),7)

def stonefish(c,t=0,hide=0,**k):
    A,B=h('8a7a62'),h('453a30')
    for i in range(13):
        x=-260+i*40; y=-95-70*math.sin(math.pi*(i+.5)/13); poly(c,[(x-20,y+70),(x+4*math.sin(t*2+i),y-62),(x+22,y+68)]); fs(c,h('b5603a') if i%2 else h('6a5a48'),7)
    path(c,[(-250,20),(-350,-70),(-400,10),(-350,110),(-250,60)]); fs(c,B,9)
    r=random.Random(11); P=[(math.cos(a)*(285+r.uniform(-28,26)),30+math.sin(a)*(145+r.uniform(-22,22))) for a in [i*2*math.pi/26 for i in range(26)]]
    path(c,P,k=9); fs(c,lin(0,-120,0,180,h('a8967a'),A,B),10)
    c.save(); path(c,P,k=9); c.clip()
    for i in range(46): ell(c,r.uniform(-280,270),r.uniform(-100,170),r.uniform(10,34),r.uniform(8,24),f=[h('b5603a'),h('5f7a52'),h('5a4a3a'),h('c4b290')][i%4]+(.75,),lw=0)
    c.restore()
    if not hide:
        ell(c,200,110,96,50,f=B,lw=9,rot=-.2)
        for x,y in ((120,-52),(225,-42)): ell(c,x,y,48,40,f=h('6a5a48'),lw=8); eye(c,x,y,28,h('ffc62a'),(.2,-.2),.45,.5,6,skin=h('8a7a62'))
        line(c,[(120,78),(170,40),(248,46),(290,88)],OL,16)

def iruk(c,t=0,glow_=1,**k):
    if glow_: glow(c,0,-60,360,(.45,.8,1),.28)
    w=10*math.sin(t*3)
    for i,x in enumerate((-105,-42,42,105)):
        P=[(x+22*math.sin(j*.7-t*3+i)*min(1,j/3),30+j*32) for j in range(12)]; line(c,P,(.1,.2,.4,.9),15); line(c,P,(1,.62,.85,1),8); [ell(c,p[0],p[1],7,f=(1,1,1),lw=0) for p in P[2::3]]
    path(c,[(-128,44),(-140,-70),(-96-w,-176),(0,-206),(96+w,-176),(140,-70),(128,44),(64,26),(0,48),(-64,26)]); fs(c,lin(0,-206,0,48,(.92,.98,1,.9),(.55,.8,1,.62),(.7,.6,1,.72)),9)
    ell(c,-62,-130,24,50,f=(1,1,1,.55),lw=0,rot=.5)
    for x in (-44,44): eye(c,x,-72,30,h('6a3ad0'),(0,.2),.34,.55,6,skin=h('cfe4ff'))
    line(c,[(-32,-14),(0,-4),(34,-22)],OL,9)

def gleaf(c,x,y,a,s,t,hairs=1):
    c.save(); c.translate(x,y); c.rotate(a+.03*math.sin(t*2+x)); c.scale(s,s)
    P=[(0,0),(50,-92),(140,-122),(235,-84),(330,0),(235,84),(140,122),(50,92)]
    Q=[]
    for (ax,ay),(bx,by) in zip(P,P[1:]+P[:1]):
        Q.append((ax,ay)); mx,my=(ax+bx)/2,(ay+by)/2; Q.append((mx+(mx-150)*.09,my*1.1))
    poly(c,Q); fs(c,lin(0,-120,0,120,h('8fd05a'),h('4f9a3a'),h('2f6a2a')),8)
    line(c,[(6,0),(300,0)],h('d8f0a0'),9)
    for k in (60,130,200): [line(c,[(k,0),(k+58,q*70)],h('b8e080'),6) for q in (-1,1)]
    if hairs:
        r=random.Random(int(abs(x+y))+3)
        for _ in range(70):
            u,v=r.uniform(30,300),r.uniform(-1,1); v*=95*math.sin(math.pi*u/340); line(c,[(u,v),(u+r.uniform(-6,6),v-r.uniform(18,32))],(1,1,1,.85),3)
    c.restore()
def gympie(c,t=0,face=1,**k):
    line(c,[(0,280),(-10,90),(6,-90)],OL,44); line(c,[(0,280),(-10,90),(6,-90)],h('5a8a3a'),28)
    gleaf(c,0,120,math.pi+.25,.9,t); gleaf(c,0,110,-.3,.95,t); gleaf(c,0,-30,math.pi+.55,.85,t); gleaf(c,0,-50,-.65,.82,t); gleaf(c,6,-80,-math.pi/2,.92,t)
    for x,y in ((-46,60),(-20,92),(-58,98),(40,30),(66,52)): ell(c,x,y,24,f=h('b04ad0'),lw=6); ell(c,x-7,y-7,6,f=(1,1,1,.8),lw=0)
    if face:
        for x in (-40,46): eye(c,x,-188,34,h('ffc62a'),(0,.2),.4,.5,7,skin=h('6ab04a'))
        line(c,[(-30,-134),(6,-120),(44,-142)],OL,11)

CASTK=dict(bee=bee,velvet=velvet,hornet=hornet,hawk=hawk,warrior=warrior,bullet=bullet,platy=platypus,stone=stonefish,iruk=iruk,gympie=gympie)
if __name__=='__main__':
    import cv2
    A,s=surf(3000,1500); c=C.Context(s); src(c,h('8ac0a0')); c.paint()
    for i,f in enumerate(CASTK.values()): c.save(); c.translate(320+i%5*590,420+i//5*700); c.scale(.64,.64); f(c,1.1); c.restore()
    s.flush(); cv2.imwrite('/tmp/cast.png',cv2.resize(A[...,:3],(1600,800),interpolation=cv2.INTER_AREA))
