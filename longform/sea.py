"""Deep-sea cast. Every creature faces right, centred on (0,0), roughly 600-800 units long."""
from vec import *
def spine(x,t,head,amp=16,sp=5,k=.011): return amp*cl((head-x)/420)**1.3*math.sin(x*k+t*sp)
def body(prof,t,head,**kw):
    """prof: [(x,top,bottom)] tail->head; returns outline + y-offset function"""
    f=lambda x: spine(x,t,head,**kw)
    return [(x,f(x)-a) for x,a,b in prof]+[(x,f(x)+b) for x,a,b in prof[::-1]],f
def fan(c,x,y,a,spread,L,n,col,t=0,lw=5,ol=OL,flap=.12,ray=None):
    a+=flap*math.sin(t*4); P=[(x,y)]+[(x+math.cos(a+spread*(i/(n-1)-.5))*L*(1-.12*abs(i/(n-1)-.5)*2),y+math.sin(a+spread*(i/(n-1)-.5))*L) for i in range(n)]
    c.new_path(); c.move_to(x,y); [c.line_to(*p) for p in P[1:]]; c.close_path(); fs(c,col,lw,ol)
    for p in P[2:-1]: line(c,[(lerp(x,p[0],.25),lerp(y,p[1],.25)),(lerp(x,p[0],.93),lerp(y,p[1],.93))],ray or ol+(.45,),3)
def teeth(c,pts,L,up=False,w=15,col=(1,1,.94),seed=1):
    r=random.Random(seed)
    for x,y in pts:
        l=L*r.uniform(.6,1.15)*(-1 if up else 1); poly(c,[(x-w/2,y),(x+w/2,y),(x+r.uniform(-4,4),y+l)]); fs(c,col,3)
# 1 -------------------------------------------------
def barreleye(c,t=0,eyes=0.,hi=0.,mouth=0.):
    B=(h('8a5a3c'),h('4a2c22')); P,f=body([(-300,16,16),(-210,34,34),(-90,82,78),(40,104,96),(150,92,92),(240,48,78),(296,6,44)],t,120)
    y=f(-300); fan(c,-285,y,math.pi,1.7,130,8,h('6b4030'),t)
    fan(c,-120,f(-120)-70,-math.pi*.62,.9,120,6,h('6b4030'),t); fan(c,-130,f(-130)+66,math.pi*.62,.9,110,6,h('6b4030'),t)
    path(c,P); fs(c,lin(0,-110,0,110,B[0],B[1]),7)
    c.save(); path(c,P); c.clip()
    for i in range(7):
        for j in range(5): x=-230+i*48+(j%2)*24; yy=f(x)-88+j*42; c.new_path(); c.arc(x,yy,30,-1.1,1.1); src(c,(.12,.05,.05,.45)); c.set_line_width(4); c.stroke()
    ell(c,60,-70,190,26,f=(1,1,1,.12),lw=0); c.restore()
    fan(c,60,44,math.pi*.72,1.0,150,7,h('7d4d38'),t,flap=.25)
    # head cavity
    D=[(48,-88),(70,-150),(150,-182),(232,-150),(272,-84),(268,-34),(200,-10),(110,-20)]
    path(c,D); fs(c,h('2b1a22'),7)
    a=-math.pi/2+eyes*math.pi/2*.93
    for x,y,k in ((206,-62,.86),(146,-54,1)):
        c.save(); c.translate(x,y); c.rotate(a); c.scale(k,k); rrect(c,-30,-30,66,60,16); fs(c,lin(0,-30,0,30,h('d9d2c4'),h('8c8478')),6)
        ell(c,38,0,26,35,f=rad(44,-8,38,h('d8ff7a'),h('4be04a'),h('0f8f3c')),lw=6); ell(c,46,-13,7,9,f=(1,1,1,.9),lw=0); c.restore()
    path(c,D); fs(c,lin(100,-180,220,-10,(.75,.95,1,.42),(.4,.75,.95,.12)),7,mix(OL,(.6,.8,1),.25)); line(c,[(84,-138),(140,-166),(196,-158)],(1,1,1,.85),9)
    # face
    ell(c,262,6,11,13,f=h('1a1016'),lw=5,ol=h('b98a6a')); 
    if mouth>0: ell(c,293,34,9+8*mouth,8+18*mouth,f=h('3a0f20'),lw=5)
    else: line(c,[(268,44),(288,38),(300,24)],OL,7)
# 2 -------------------------------------------------
def vampire(c,t=0,cloak=0.,fil=0.,tips=1.):
    R=(h('c23548'),h('6d1330')); n=8; e=ss(cloak)
    if fil>0:
        P=[(60,40)]+[(60+u*620*fil,40+60*math.sin(u*5+t*1.3)+u*190*fil) for u in (.2,.4,.6,.8,1)]; line(c,P,OL,11); line(c,P,h('f3b7a8'),5)
    for sx in (-1,1):
        c.save(); c.translate(sx*92,-150); c.rotate(sx*(.5+.35*math.sin(t*4))); path(c,[(0,-22),(sx*70,-52),(sx*112,-20),(sx*76,26),(0,24)]); fs(c,lin(0,-50,0,30,*R),7); c.restore()
    def hem(i,k=1): 
        u=i/n*2-1; w=8*math.sin(t*3+i*1.1); return (lerp(u*205,u*96,e)+w*(1-e),lerp(210-60*u*u+w,-262+70*u*u,e))
    def rib(i):
        u=i/n*2-1; q=hem(i); return [(u*62,14),(lerp(u*150,u*215,e),lerp(100,-70,e)),q]
    def skirt(inside):
        P=[(-62,8)]+[rib(0)[1]]; 
        for i in range(n+1):
            P.append(hem(i)); 
            if i<n: a,b=hem(i),hem(i+1); P.append(((a[0]+b[0])/2,(a[1]+b[1])/2+lerp(-34,30,e)))
        P+= [rib(n)[1],(62,8)]; path(c,P); fs(c,lin(0,-250,0,230,h('2a1020'),h('4a1830')) if inside else lin(0,0,0,230,R[0],R[1]),7)
    ell(c,0,-110,108,132,f=lin(-80,-230,80,20,h('e2566a'),R[0],R[1]),lw=7); ell(c,-34,-184,34,20,f=(1,1,1,.25),lw=0,rot=-.5)
    for sx in (-1,1): eye(c,sx*62,-34,38,h('38b6ff'),(.15*math.sin(t),.1),0,.5,6)
    skirt(e>.5)
    for i in range(n+1):
        r=rib(i); 
        for q in range(1,8):
            u=q/8; x=(1-u)**2*r[0][0]+2*u*(1-u)*r[1][0]+u*u*r[2][0]; y=(1-u)**2*r[0][1]+2*u*(1-u)*r[1][1]+u*u*r[2][1]; s=8+34*e
            dx=x/(abs(x)+60); poly(c,[(x-7-4*e,y),(x+7+4*e,y),(x+dx*s,y-s*.75*(1 if e>.5 else -1)*max(.35,e))]); fs(c,h('ff9aa0') if e>.4 else h('d9606c'),3)
        if tips: q=hem(i); glow(c,q[0],q[1],46,(.3,.8,1),.7*tips); ell(c,*q,9,f=h('bff2ff'),lw=4)
# 3 -------------------------------------------------
def squid(c,t=0,baby=False,reach=0.):
    if baby: A,B,S=(.86,.95,1,.62),(.62,.8,.95,.5),(1,.55,.3,.75)
    else: A,B,S=h('f0563c'),h('8e1a24'),(.45,.05,.1,.5)
    def g(y0,y1): return lin(0,y0,0,y1,A,B)
    fl=18*math.sin(t*3)
    for sx in (-1,1): path(c,[(-400,0),(-330,sx*(120+fl)),(-220,sx*(135-fl)),(-140,sx*52),(-200,0)]); fs(c,g(-140,140),7)
    for i in range(8):
        a=(i-3.5)*.17; w=tent(c,120,(i-3.5)*13,a,235+20*(i%3),30,6,t,i*.9,(-1)**i*.35,.4,g(-60,60),6,sp=2.5)
        if not baby:
            for q in w[5:11:2]: line(c,[q,(q[0]+8,q[1]+13),(q[0]-3,q[1]+17)],h('fff0c8'),5)
    for sx in (-1,1):
        w=tent(c,122,sx*8,sx*.1,430+130*reach,17,11,t,sx,sx*.12,.22,A,6,sp=2); q=w[-1]; a=math.atan2(q[1]-w[-2][1],q[0]-w[-2][0])
        c.save(); c.translate(*q); c.rotate(a); ell(c,34,0,52,19,f=A,lw=6)
        if not baby:
            for k in range(5): 
                for s in (-1,1): line(c,[(2+k*17,s*12),(9+k*17,s*30),(-2+k*17,s*33)],h('fff0c8'),6)
        c.restore()
    P=[(-405,0),(-330,-44),(-200,-82),(-40,-92),(48,-74),(60,0),(48,74),(-40,92),(-200,82),(-330,44)]
    path(c,P); fs(c,g(-92,92),7); c.save(); path(c,P); c.clip(); r=random.Random(5)
    for _ in range(46): ell(c,r.uniform(-380,40),r.uniform(-80,80),r.uniform(4,12),f=S,lw=0)
    ell(c,-150,-58,190,14,f=(1,1,1,.28),lw=0); c.restore()
    ell(c,88,0,66,70,f=g(-70,70),lw=7); eye(c,96,-6,52,h('ffd34a') if not baby else h('5ad1ff'),(.4,.05),0,.55 if not baby else .7,7)
# 4 -------------------------------------------------
def blobfish(c,t=0,mood=0):
    P,f=body([(-330,8,8),(-240,22,22),(-110,52,48),(20,112,84),(150,150,100),(250,126,98),(306,50,70)],t,150,amp=12,sp=3)
    fan(c,-315,f(-315),math.pi,1.1,90,7,h('9c7f86'),t)
    path(c,P); fs(c,lin(0,-150,0,110,h('d9b6b2'),h('a98390'),h('6f5566')),7)
    c.save(); path(c,P); c.clip(); r=random.Random(8)
    for _ in range(34): ell(c,r.uniform(-260,260),r.uniform(-130,90),r.uniform(5,13),f=(.35,.2,.3,.35),lw=0)
    ell(c,150,-112,110,20,f=(1,1,1,.25),lw=0); c.restore()
    fan(c,40,56,math.pi*.68,1.5,150,9,h('c39a9c'),t,flap=.18)
    ell(c,276,-6,34,28,f=h('d3a8a6'),lw=6); eye(c,196,-58,31,h('3f7f8f'),(.2,.1),.18,.5,6,skin=h('c79fa0')); eye(c,268,-58,25,h('3f7f8f'),(.2,.1),.18,.5,6,skin=h('c79fa0'))
    line(c,[(170,62),(228,40),(296,58)],OL,9)
def blob(c,t=0,k=1.):
    """the famous out-of-water face"""
    w=1+.03*math.sin(t*4); c.save(); c.scale(w,1/w)
    P=[(-330,150),(-300,40),(-220,-60),(-90,-128),(60,-132),(200,-80),(290,20),(336,140),(250,176),(80,166),(-60,178),(-230,170)]
    path(c,P); fs(c,rad(-60,-60,420,h('ffd3d6'),h('f2a0ac'),h('c86d84')),8)
    line(c,[(-210,20),(-160,70),(-190,120)],(.7,.3,.42,.6),7); line(c,[(220,10),(196,70),(240,120)],(.7,.3,.42,.6),7)
    for x in (-112,112): ell(c,x,-44,24,f=(.05,.03,.06),lw=6,ol=h('fff0f0')); ell(c,x-6,-50,7,f=(1,1,1),lw=0)
    line(c,[(-168,108),(-90,74),(0,66),(90,74),(170,110)],OL,13); line(c,[(-150,128),(0,92),(150,130)],h('e58a9c'),12)
    path(c,[(-48,-50),(0,-76),(48,-50),(66,30),(40,82),(0,92),(-40,82),(-66,30)]); fs(c,rad(-10,0,110,h('ffc2ca'),h('e88b9d')),7); c.restore()
# 5 -------------------------------------------------
def goblin(c,t=0,jaw=0.,amp=20):
    P,f=body([(-420,10,10),(-330,24,22),(-180,60,52),(-20,86,76),(110,84,74),(210,62,46),(276,40,14)],t,140,amp=amp,sp=4)
    A,B=h('f3b3b8'),h('b0637c'); y=f(-420)
    path(c,[(-405,y-10),(-520,y-120),(-560,y-138),(-500,y-30),(-478,y+38),(-400,y+12)]); fs(c,lin(0,y-130,0,y+30,A,B),7)
    path(c,[(-60,f(-60)-74),(-110,f(-110)-136),(-150,f(-150)-128),(-150,f(-150)-58)]); fs(c,B,7); path(c,[(-270,f(-270)-36),(-310,f(-310)-74),(-330,f(-330)-22)]); fs(c,B,6)
    path(c,[(-250,f(-250)+36),(-300,f(-300)+88),(-332,f(-332)+22)]); fs(c,B,6)
    j=jaw*150
    if jaw>.02:
        path(c,[(150,20),(210+j,-2),(258+j,20),(262+j,40),(150,52)]); fs(c,lin(150,0,260+j,0,h('d97a8e'),h('ffc6cc')),7)
        dr=70*jaw; path(c,[(150,40),(214+j,46+dr*.8),(250+j,58+dr),(230+j,84+dr),(140,86)]); fs(c,lin(150,0,260+j,0,h('c5647c'),h('f6aab4')),7)
        teeth(c,[(178+j+k*13,30) for k in range(7)],36,w=9,seed=2); teeth(c,[(176+j+k*12,56+dr*.85) for k in range(7)],34,True,w=9,seed=3)
    path(c,P); fs(c,lin(0,-90,0,86,A,h('e08f9f'),B),7)
    c.save(); path(c,P); c.clip(); ell(c,-60,-62,240,16,f=(1,1,1,.3),lw=0); c.restore()
    path(c,[(196,-60),(300,-66),(430,-44),(446,-34),(430,-26),(310,-8),(214,-2)]); fs(c,lin(0,-66,0,0,h('ffc9cb'),h('d98697')),7)
    if jaw<=.02: line(c,[(250,14),(196,34),(140,30)],OL,8); teeth(c,[(168+k*13,33-k*2) for k in range(6)],20,w=8,seed=4)
    for k in range(5): line(c,[(66-k*17,-26),(58-k*17,8),(66-k*17,36)],(.45,.15,.25,.8),6)
    eye(c,176,-24,17,h('2f2f3f'),(.2,0),0,.7,5,white=h('e8e4d0'))
    path(c,[(30,62),(-10,140),(-70,150),(-50,66)]); fs(c,B,7)
# 6 -------------------------------------------------
def isopod(c,t=0,walk=1.,sad=False):
    A,B=h('d9cdd6'),h('8f7d92'); S=10
    for k in range(7):
        x=-170+k*55; a=.5*math.sin(t*6*walk+k*1.1)*walk; q=[(x,40),(x+22+26*a,88),(x-4+44*a,132)]; line(c,q,OL,20); line(c,q,h('b7a3b4'),10)
    for s,o in ((0,0),(1,.5)): w=tent(c,262,-6+s*18,-.45+s*.35,210,13,4,t,o,.7,.25,h('c9b4c6'),5)
    for k in range(4): fan(c,-262-k*2,18+k*9,math.pi-.45+k*.3,.42,96,4,h('a18da2'),t,flap=.03)
    ell(c,-10,34,250,46,f=h('6d5b70'),lw=7)
    for k in range(9):
        u=k/8; x=-236+k*56; hh=70+92*math.sin(math.pi*(.12+.8*u)); w=74
        path(c,[(x-w*.5,52),(x-w*.62,-hh*.35),(x-w*.1,-hh),(x+w*.55,-hh*.97),(x+w*.66,-hh*.3),(x+w*.5,58)]); fs(c,lin(0,-hh,0,60,h('f0e6ec'),A,B),7)
        line(c,[(x-w*.12,-hh*.78),(x+w*.3,-hh*.8)],(1,1,1,.6),7)
    path(c,[(222,54),(214,-30),(252,-66),(300,-44),(318,6),(290,54)]); fs(c,lin(0,-66,0,54,h('efe3ea'),A,B),7)
    path(c,[(250,-34),(292,-26),(300,0),(262,6)]); fs(c,h('15121c'),6); line(c,[(262,-22),(284,-18)],(.6,.8,1,.9),6)
    line(c,[(268,36),(286,30),(304,38)] if sad else [(266,30),(284,38),(304,28)],OL,7)
# 7 -------------------------------------------------
def gulper(c,t=0,k=0.,light=1.):
    ink=h('2c2640'); rim=h('8d83c9'); P=tent(c,-40,0,math.pi,620,58,5,t,0,.25,.42,lin(-640,0,0,0,h('17142a'),ink),6,rim,n=18,sp=2.2); q=P[-1]
    b=.6+.4*math.sin(t*6); glow(c,q[0],q[1],110*light,(1,.3,.55),.9*b*light); ell(c,q[0],q[1],12,f=h('ff8fb8'),lw=4,ol=h('ffd5e4'))
    e=back(k) if k<1 else 1+.02*math.sin(t*7)
    if k<.02:
        path(c,[(-60,-26),(60,-40),(230,-30),(262,-14),(240,2),(60,14),(-60,28)]); fs(c,ink,6,rim)
        path(c,[(-50,12),(80,26),(236,4),(250,14),(100,56),(-30,40)]); fs(c,h('3a3157'),6,rim); eye(c,214,-24,9,h('cfe8ff'),lw=4)
    else:
        rx,ry=lerp(150,250,e),lerp(40,205,e); cx=lerp(90,120,e)
        ell(c,cx,26*e,rx,ry,f=rad(cx-60,-70,rx*1.35,h('6a5da0'),h('3a3164'),h('1e1935')),lw=7,ol=rim)
        for i in range(-3,4): c.save(); c.translate(cx,26*e); c.scale(abs(i)/3.6+.001,1); c.new_path(); c.arc(0,0,ry*.97,(-1.2 if i>0 else math.pi-1.2),(1.2 if i>0 else math.pi+1.2)); c.restore(); src(c,(.65,.6,.95,.3)); c.set_line_width(4); c.stroke()
        ell(c,cx+rx*.42,26*e+ry*.12,rx*.42,ry*.62*e,f=h('0d0a18'),lw=6,ol=rim); eye(c,cx+rx*.36,26*e-ry*.7,13,h('cfe8ff'),lw=4)
# 8 -------------------------------------------------
def male(c,t=0,shock=False):
    P,f=body([(-90,5,5),(-50,16,15),(10,30,26),(60,26,24),(88,8,12)],t,30,amp=8,sp=9); fan(c,-84,f(-84),math.pi,1.2,34,5,h('7a5a4e'),t,lw=4)
    path(c,P); fs(c,lin(0,-30,0,28,h('c79a7e'),h('6f4a42')),5); eye(c,48,-6,17,h('ffcf4a'),(.3,0),0,.6,4); line(c,[(66,14),(80,10)],OL,5)
def angler(c,t=0,mouth=.5,lure=1.,males=0,look=(.3,0)):
    A,B=h('7d5563'),h('2f1a2b'); rim=h('c79aa8')
    fan(c,-196,6,math.pi,1.3,120,7,h('5a3748'),t,ol=rim); fan(c,-90,-168,-math.pi*.66,.8,90,5,h('5a3748'),t,ol=rim); fan(c,-80,168,math.pi*.66,.8,80,5,h('5a3748'),t,ol=rim)
    s=9*math.sin(t*2); rod=[(86,-150),(110,-250),(190,-300),(276,-268+s),(318,-206+s)]; line(c,rod,rim,17); line(c,rod,h('5a3748'),9)
    lx,ly=322,-186+s; pu=.8+.2*math.sin(t*5); glow(c,lx,ly,330*lure,(.25,.85,1),.75*pu*lure); ell(c,lx,ly,27,f=rad(lx-6,ly-6,30,(1,1,1),h('a5f6ff'),h('3ccfe8')),lw=5)
    P=[(-210,0),(-170,-104),(-60,-178),(80,-172),(176,-104),(206,-40),(150,10),(214,86+50*mouth),(150,168+30*mouth),(20,196),(-120,150)]
    path(c,P); fs(c,rad(40,-90,360,A,h('5b3647'),B),8,rim)
    c.save(); path(c,P); c.clip(); r=random.Random(4)
    for _ in range(26): ell(c,r.uniform(-190,60),r.uniform(-150,170),r.uniform(4,11),f=(.12,.04,.1,.45),lw=0)
    c.restore()
    o=18+66*mouth; M=[(-6,24),(90,-22-o*.25),(214,-40),(196,10),(222,58+o),(120,92+o*.9),(26,72)]; path(c,M); fs(c,h('1a0512'),7,rim)
    teeth(c,[(62,-10-o*.2),(92,-20-o*.25),(122,-28-o*.2),(152,-34),(182,-38),(204,-36)],66,w=15,col=(.93,1,.98)); teeth(c,[(66,78+o*.7),(98,84+o*.85),(130,86+o*.9),(162,76+o),(194,64+o),(214,56+o)],76,True,w=15,col=(.93,1,.98),seed=3)
    eye(c,96,-104,25,h('9df0ff'),look,0,.4,6)
    fan(c,-70,40,math.pi*.8,1.1,78,6,h('6b4355'),t,ol=rim,flap=.25)
    for i in range(males):
        x,y,a=[(20,206,-1.4),(-70,196,-1.8),(-140,140,-2.3),(100,196,-1.2),(-190,80,-2.8),(-120,-150,2.4),(-30,-196,1.8),(-190,-70,2.9)][i]; c.save(); c.translate(x,y); c.rotate(a+.06*math.sin(t*5+i)); c.scale(.62,.62); c.translate(-88,0); male(c,t+i); c.restore()
# 9 -------------------------------------------------
def dumbo(c,t=0,mood='cute',spread=0.):
    A,B=h('ffc48a'),h('e8744f'); fl=math.sin(t*3.6)
    for sx in (-1,1):
        c.save(); c.translate(sx*112,-96); c.rotate(sx*(-.25+.5*fl)); path(c,[(-sx*10,-26),(sx*60,-74),(sx*138,-58),(sx*150,-6),(sx*96,36),(-sx*6,26)]); fs(c,lin(0,-70,0,40,h('ffd9ae'),h('f09868')),7); path(c,[(sx*22,-14),(sx*70,-44),(sx*112,-34),(sx*104,-2),(sx*60,14)]); fs(c,(1,.55,.45,.5),0); c.restore()
    n=6; w=1+.5*spread; H=[(( i/n*2-1)*190*w+7*math.sin(t*3+i),150-34*(i/n*2-1)**2-50*spread+10*math.sin(t*3.6+i)) for i in range(n+1)]
    P=[(-118,0)]
    for i in range(n+1):
        P.append(H[i]); 
        if i<n: P.append(((H[i][0]+H[i+1][0])/2,(H[i][1]+H[i+1][1])/2-36))
    P.append((118,0)); path(c,P); fs(c,lin(0,0,0,150,h('f59a68'),h('c9543f')),7)
    for i in range(n+1): line(c,[((i/n*2-1)*96,20),(H[i][0]*.8,H[i][1]*.62),H[i]],(.6,.2,.15,.35),7)
    path(c,[(-136,20),(-140,-80),(-96,-170),(0,-200),(96,-170),(140,-80),(136,20),(0,52)]); fs(c,rad(-40,-110,280,h('ffe6c4'),A,B),7); ell(c,-50,-150,36,18,f=(1,1,1,.45),lw=0,rot=-.4)
    for sx in (-1,1): eye(c,sx*66,-44,34,h('3a2a4a'),(.1*math.sin(t),.05),1 if (t%3.1)<.12 else 0,.75,6,white=h('5a3f63'),skin=A); ell(c,sx*92,0,22,12,f=(1,.4,.45,.5),lw=0)
    if mood=='cute': line(c,[(-18,-6),(0,6),(18,-6)],OL,7)
    else: ell(c,0,6,20+14*spread,18+12*spread,f=h('4a1220'),lw=6)
# 10 ------------------------------------------------
def snailfish(c,t=0,liver=.55):
    P,f=body([(-420,6,6),(-320,20,20),(-200,40,38),(-70,66,62),(60,104,92),(170,112,94),(250,84,78),(292,26,44)],t,140,amp=30,sp=4,k=.012)
    fin=[(x,f(x)-a-26) for x,a in ((-430,2),(-320,20),(-200,40),(-70,60),(20,84))]+[(x,f(x)+b+26) for x,b in ((0,70),(-70,58),(-200,38),(-320,20),(-430,2))]
    path(c,fin); fs(c,(1,.86,.92,.45),5,mix(OL,(1,.8,.9),.45))
    path(c,P); fs(c,lin(0,-112,0,100,(1,.95,.97,.96),(1,.8,.86,.92),(.87,.6,.72,.92)),7,h('5a3550'))
    c.save(); path(c,P); c.clip(); ell(c,60,34,86,50,f=(1,.45,.35,liver),lw=0); line(c,[(-400,f(-400)),(-200,f(-200)-4),(0,-12),(100,-20)],(1,1,1,.5),8); ell(c,150,-86,96,14,f=(1,1,1,.7),lw=0); c.restore()
    fan(c,96,60,math.pi*.66,1.3,112,9,(1,.84,.9,.85),t,ol=h('5a3550'),flap=.3)
    for x,r in ((206,17),(272,13)): ell(c,x,-28,r,f=h('17101c'),lw=5,ol=h('fff3f6')); ell(c,x-4,-33,4,f=(1,1,1),lw=0)
    line(c,[(214,34),(246,48),(282,32)],h('5a3550'),7); ell(c,190,18,20,11,f=(1,.45,.55,.5),lw=0)
# extras --------------------------------------------
def sub(c,t=0,mood='happy',light=1.,look=(.6,.1),talk=0,beam=True,face=1):
    Y=h('ffc928'); c.save(); c.scale(face,1)
    if beam and light>0:
        c.save(); c.set_operator(C.OPERATOR_ADD); g=lin(200,30,1050,60,(1,.95,.7,.42*light),(1,.95,.7,0.)); c.new_path(); c.move_to(196,30); c.line_to(1100,-240); c.line_to(1100,330); c.close_path(); c.set_source(g); c.fill(); c.restore()
    c.save(); c.translate(-226,20); s=math.cos(t*14); path(c,[(0,-60*s),(-22,0),(0,60*s),(16,0)]); fs(c,h('d0483a'),6); c.restore()
    path(c,[(-60,-118),(-40,-168),(30,-168),(50,-118)]); fs(c,h('e8a812'),7); line(c,[(0,-168),(0,-212),(34,-212)],OL,20); line(c,[(0,-168),(0,-212),(34,-212)],h('e8a812'),9)
    ell(c,0,10,220,136,f=lin(0,-126,0,146,h('ffe27a'),Y,h('d18a10')),lw=8); line(c,[(-190,60),(0,98),(190,60)],h('d0483a'),16)
    ell(c,62,-8,104,f=h('123a55'),lw=16,ol=h('8a5a10')); c.save(); c.new_path(); c.arc(62,-8,97,0,7); c.clip(); c.translate(62,16); c.scale(.48,.48); c.scale(face,1); mo(c,t,mood,look,talk,arms=mood in('wow','scared','laugh'),feet=False); c.restore()
    c.new_path(); c.arc(62,-8,82,3.5,4.4); src(c,(1,1,1,.6)); c.set_line_width(12); c.stroke()
    for x in (-150,-104): ell(c,x,6,17,f=h('7fd8ff'),lw=6)
    ell(c,206,30,22,30,f=h('fff6c8'),lw=6); glow(c,210,30,110,(1,.9,.6),.6*light); c.restore()
def person(c,col=h('ffb43d')):
    ell(c,0,-150,24,f=h('f1c39b'),lw=5); rrect(c,-28,-122,56,76,20); fs(c,col,5)
    for s in (-1,1): line(c,[(s*14,-50),(s*16,0)],OL,24); line(c,[(s*14,-50),(s*16,0)],h('33507a'),14); line(c,[(s*28,-106),(s*46,-54)],OL,20); line(c,[(s*28,-106),(s*46,-54)],col,11)
def diver(c,t=0):
    for s in (-1,1): a=.35*math.sin(t*5+s); line(c,[(-60,10),(-130,16+50*a),(-190,20+90*a)],OL,30); line(c,[(-60,10),(-130,16+50*a),(-190,20+90*a)],h('2b3350'),18); fan(c,-186,20+88*a,math.pi+a,.5,70,4,h('ff7a3a'),t,flap=0)
    rrect(c,-76,-44,96,30,14); fs(c,h('ffd23e'),6); ell(c,-20,8,84,34,f=h('2b3350'),lw=7); ell(c,84,-6,38,f=h('f1c39b'),lw=7); path(c,[(74,-40),(38,-20),(44,24),(66,-6)]); fs(c,h('2b3350'),6); rrect(c,84,-24,38,32,10); fs(c,h('9fe8ff'),6); line(c,[(30,30),(90,56),(130,40)],OL,24); line(c,[(30,30),(90,56),(130,40)],h('2b3350'),13)
def whale(c,t=0,mouth=0.):
    P,f=body([(-560,20,20),(-420,44,44),(-200,96,90),(60,150,120),(320,168,96),(500,160,70),(560,100,40)],t,100,amp=26,sp=2,k=.006); y=f(-560); A,B=h('6e7f98'),h('35425a')
    path(c,[(-540,y),(-640,y-90),(-720,y-84),(-650,y),(-716,y+90),(-640,y+84)]); fs(c,B,8); path(c,P); fs(c,lin(0,-160,0,120,A,B),9)
    m=mouth*70; path(c,[(120,104),(330,92),(520,86),(530,104+m*.4),(330,140+m),(140,150+m*.5)]); fs(c,h('8997ad'),8); teeth(c,[(300+k*26,100+m*.8) for k in range(8)],24,True,w=14); eye(c,190,54,17,h('2a3550'),lw=6); path(c,[(60,110),(10,200),(-70,200),(-40,104)]); fs(c,B,8); line(c,[(-60,-120),(200,-140),(440,-140)],(1,1,1,.2),14)
def horse(c,t=0):
    B=h('9a5f38')
    for x in (-110,-70,80,120): line(c,[(x,20),(x+4,150)],OL,34); line(c,[(x,20),(x+4,150)],B,22)
    line(c,[(-150,-40),(-200,20),(-190,90)],h('3b241a'),26); ell(c,0,-20,160,72,f=lin(0,-90,0,50,h('b87748'),B),lw=7); path(c,[(90,-50),(150,-190),(210,-210),(296,-150),(290,-118),(220,-128),(170,0)]); fs(c,B,7); path(c,[(150,-196),(160,-240),(186,-204)]); fs(c,B,6); line(c,[(146,-190),(110,-120),(90,-60)],h('3b241a'),24); ell(c,214,-168,8,f=OL,lw=0)
def football(c,r=60):
    ell(c,0,0,r,f=(1,1,1),lw=6); P=[(math.cos(i*1.2566-1.57)*r*.34,math.sin(i*1.2566-1.57)*r*.34) for i in range(5)]; poly(c,P); fs(c,OL,2)
    for i,p in enumerate(P): a=i*1.2566-1.57; line(c,[p,(math.cos(a)*r*.68,math.sin(a)*r*.68)],OL,5); c.save(); ell(c,math.cos(a)*r*.86,math.sin(a)*r*.86,r*.17,f=OL,lw=0); c.restore()
def jelly(c,t=0,col=(.7,.9,1)):
    s=1+.1*math.sin(t*4)
    for i in range(5): tent(c,-36+i*18,6,math.pi/2,110,8,2,t,i,0,.5,col+(.6,),0)
    path(c,[(-60*s,10),(-50*s,-36),(0,-60/s),(50*s,-36),(60*s,10),(0,0)]); fs(c,col+(.55,),5,(1,1,1,.8)); glow(c,0,-20,120,(.3,.6,.9),.4)
def shrimp(c,t=0):
    for k in range(5): line(c,[(-24+k*12,10),(-30+k*12+5*math.sin(t*10+k),28)],OL,5)
    path(c,[(-60,18),(-40,-8),(0,-22),(38,-14),(56,0),(30,14),(-10,12),(-40,22)]); fs(c,h('ff8f6a'),5); ell(c,38,-6,5,f=OL,lw=0); line(c,[(50,-4),(86,-22),(110,-14)],h('ff8f6a'),4)
def worm(c,t=0): tent(c,-70,0,0,150,26,14,t,0,0,.9,h('ff9fb0'),6,sp=6)
def boat(c,t=0):
    c.save(); c.rotate(.03*math.sin(t*2)); path(c,[(-210,0),(210,0),(160,80),(-160,80)]); fs(c,h('d0483a'),8); rrect(c,-90,-92,130,90,10); fs(c,(1,1,1),7); rrect(c,-66,-70,34,34,6); fs(c,h('7fd8ff'),5); rrect(c,-16,-70,34,34,6); fs(c,h('7fd8ff'),5); c.restore()
CAST=dict(barreleye=barreleye,vampire=vampire,squid=squid,blobfish=blobfish,goblin=goblin,isopod=isopod,gulper=gulper,angler=angler,dumbo=dumbo,snailfish=snailfish)
if __name__=='__main__':
    import cv2
    A,s=surf(2400,2250); c=C.Context(s); src(c,h('17496b')); c.paint()
    L=[(barreleye,{}),(barreleye,dict(eyes=1,mouth=1)),(vampire,{}),(vampire,dict(cloak=1)),(squid,{}),(squid,dict(baby=True)),(blobfish,{}),(blob,{}),(goblin,{}),(goblin,dict(jaw=1)),(isopod,{}),(gulper,{}),(gulper,dict(k=1)),(angler,dict(males=3)),(dumbo,{}),(snailfish,{}),(sub,{}),(whale,{}),(horse,{}),(diver,{})]
    for i,(f,k) in enumerate(L): c.save(); c.translate(300+i%4*600,225+i//4*450); c.scale(.58,.58); f(c,1.3,**k); c.restore()
    cv2.imwrite('/tmp/cast.png',cv2.resize(A[...,:3],(1800,1688)))
