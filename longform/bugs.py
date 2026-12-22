"""Mind-control cast. Faces right, centred on (0,0), about 500-700 units long. hyp=1 gives spiral 'hijacked' eyes."""
from vec import *
from sea import body,fan,teeth,sub
def beye(c,x,y,r,iris=h('ffb020'),look=(.2,0),hyp=0,t=0,lw=5,white=(1,1,1)):
    if hyp<.5: return eye(c,x,y,r,iris,look,0,.5,lw,white)
    ell(c,x,y,r,f=h('eaffb0'),lw=lw); P=[(x+math.cos(a*.55+t*5)*r*.86*a/22,y+math.sin(a*.55+t*5)*r*.86*a/22) for a in range(1,23)]; line(c,P,h('7a1fd0'),max(2.5,r*.17))
def leg(c,x,y,a,L1,L2,b,col,w,t=0,ph=0,sw=.25,ol=OL):
    a+=sw*math.sin(t*7+ph); k=(x+math.cos(a)*L1,y+math.sin(a)*L1); f=(k[0]+math.cos(a+b)*L2,k[1]+math.sin(a+b)*L2)
    for cc,ww in ((ol,w+8),(col,w)): line(c,[(x,y),k,f],cc,ww,False)
def ant(c,t=0,hyp=0,stalk=0.,walk=1.,bite=0,wob=0,col=None,threads=0):
    A,B=col or (h('b4502e'),h('5a1f1c')); c.save(); c.rotate(wob*.12*math.sin(t*6))
    for i,(x,a) in enumerate(((-6,2.25),(26,1.6),(60,1.0))): leg(c,x,24,a-.5*(1-i)*.2,86,92,.55*(1 if i<2 else -1)*(-1 if i==0 else 1)*.9,h('4a1a18'),12,t*walk,i*2+1,.2)
    ell(c,-196,-6,142,92,f=lin(0,-98,0,86,A,B),lw=7,rot=.08)
    for k in range(3): c.new_path(); c.arc(-196+k*44-60,-6,78-k*3,-1.0,1.0); src(c,(.2,.05,.05,.4)); c.set_line_width(5); c.stroke()
    ell(c,-226,-56,58,16,f=(1,1,1,.3),lw=0,rot=-.12); ell(c,-50,0,20,22,f=B,lw=6); ell(c,24,-6,72,46,f=lin(0,-52,0,40,A,B),lw=7)
    for i,(x,a) in enumerate(((-10,2.3),(24,1.62),(64,.95))): leg(c,x,20,a,92,96,(-.75,-.1,.75)[i],h('6b2822'),14,t*walk,i*2,.22)
    if stalk>0:
        s=stalk; P=[(166,-70)]+[(166-(30*u)*s+8*math.sin(t*2+u*3)*u,-70-300*u*s) for u in (.25,.5,.75,1)]; line(c,P,OL,30); line(c,P,h('d9c9a0'),18); q=P[-1]
        if s>.5: ell(c,q[0],q[1],34*s,48*s,f=lin(0,q[1]-40,0,q[1]+40,h('ffb35c'),h('b5562a')),lw=6); [ell(c,q[0]-12+k*12,q[1]-20+(k%2)*24,5,f=h('ffe3b0'),lw=0) for k in range(3)]
    for s in (-1,1): a=-1.0+s*.25+.12*math.sin(t*4+s); m=(196+math.cos(a)*70,-64+math.sin(a)*70); e=(m[0]+80,m[1]+(18 if not hyp else 60)+10*math.sin(t*5+s)); [line(c,[(190,-60),m,e],q,w) for q,w in ((OL,15),(h('6b2822'),8))]
    for s in (-1,1): o=0 if bite else 10+7*math.sin(t*5); path(c,[(232,14+s*8),(292,14+s*(34+o)),(326,14+s*(8+o*.6)),(286,14+s*(12+o*.4))]); fs(c,h('3b1412'),6)
    ell(c,166,-22,86,74,f=lin(0,-96,0,52,A,B),lw=7); ell(c,146,-66,34,13,f=(1,1,1,.3),lw=0,rot=-.2)
    beye(c,196,-34,31,h('ffcf4a'),(.3,0),hyp,t)
    if threads>0:
        r=random.Random(3)
        for i in range(16): x0,y0=r.choice([(-196,-6),(24,-6),(166,-22),(-250,0),(-140,10)]); a=r.uniform(0,6.28); P=[(x0,y0)]+[(x0+math.cos(a+math.sin(k+i)*.6)*k*20*threads,y0+math.sin(a+math.sin(k+i)*.6)*k*12*threads) for k in (1,2,3,4)]; line(c,P,(1,.95,.7,.9),6)
    c.restore()
def fluke(c,t=0,mood='evil',drive=0):
    w=8*math.sin(t*4); P=[(-190,w),(-120,-52),(0,-78-w*.4),(110,-60),(176,-6),(120,58),(0,76+w*.4),(-120,48)]; path(c,P); fs(c,lin(0,-78,0,76,h('ffb7c9'),h('f27ba0'),h('b43c6c')),7)
    line(c,[(-140,w*.6),(-40,0),(70,-4)],h('a03060'),12); [line(c,[(-90+k*46,-2),(-104+k*46,-34 if k%2 else 32)],h('a03060'),7) for k in range(4)]
    for x,r in ((64,24),(122,20)): eye(c,x,-26,r,h('7fe04a'),(.2,.1),.35 if mood=='evil' else 0,.45,5,skin=h('f27ba0'))
    line(c,[(70,22),(100,34),(132,18)] if mood=='evil' else [(74,34),(100,22),(130,36)],OL,8)
    if drive:
        a=.6*math.sin(t*3); c.save(); c.translate(262,66); c.rotate(a); c.new_path(); c.arc(0,0,66,0,6.29); [(src(c,q),c.set_line_width(z),c.stroke_preserve()) for q,z in ((OL,30),(h('3b4250'),17))]; c.new_path(); [line(c,[(0,0),(math.cos(z)*62,math.sin(z)*62)],OL,13,False) for z in (0,2.09,4.19)]; ell(c,0,0,16,f=h('d0483a'),lw=5); c.restore()
        for s in (-1,1): line(c,[(110,s*30+10),(190,s*34+44),(256+math.cos(a+s*1.4)*50,66+math.sin(a+s*1.4)*50)],OL,19); line(c,[(110,s*30+10),(190,s*34+44),(256+math.cos(a+s*1.4)*50,66+math.sin(a+s*1.4)*50)],h('f27ba0'),10)
def snail(c,t=0,inf=0.,lost=0,sad=0):
    path(c,[(-300,120),(-240,84),(-80,60),(90,56),(170,-20),(220,-52),(286,-30),(300,30),(262,90),(240,122)]); fs(c,lin(0,-50,0,122,h('f1d69a'),h('cda35e')),7); line(c,[(-270,110),(0,96),(230,108)],(.5,.3,.1,.35),6)
    ell(c,-70,-46,170,148,f=rad(-120,-110,300,h('ffcf86'),h('d98c3f'),h('8a4a22')),lw=8); P=[(-70+math.cos(a*.5)*(8+a*5.4),-46+math.sin(a*.5)*(7+a*4.7)) for a in range(0,27)]; line(c,P,(.35,.15,.05,.75),10)
    for i,(x,a) in enumerate(((206,-1.95),(262,-1.2))):
        if lost and i==1: ell(c,x,-44,17,f=h('cda35e'),lw=6); continue
        L=150; w0=lerp(26,64,inf); pu=1+.22*math.sin(t*9+i*1.6)*inf
        q=tent(c,x,-34,a,L*lerp(1,1.12,inf)*(1+.06*math.sin(t*9+i)*inf),w0*pu,lerp(17,50,inf)*pu,t,i,0,.12,h('e6c585') if inf<.5 else h('f3f7c8'),6)
        if inf>.5:
            for k in range(1,11):
                m=q[k]; b=(k/11-t*.9+i*.3)%1; col=h('2fae4a') if int(b*6)%2 else h('d8f06a'); n=lerp(w0,50,k/12)*pu*.46; aa=a+.05; c.save(); c.translate(*m); c.rotate(aa); ell(c,0,0,8,n,f=col,lw=0); c.restore()
            e=q[-1]; ell(c,e[0],e[1],25*pu,f=h('a03a2a'),lw=5)
        else: e=q[-1]; eye(c,e[0],e[1]-6,24,h('6b4a2a'),(.2,0),.3*sad,.55,5,skin=h('e6c585'))
    line(c,[(246,40),(270,48),(292,36)] if not (inf>.5 or sad) else [(246,50),(268,38),(290,50)],OL,8)
    if inf>.5: line(c,[(212,8),(236,16)],OL,7); line(c,[(262,16),(286,6)],OL,7)
def cricket(c,t=0,hyp=0,walk=1.,wormy=0.,air=0):
    A,B=h('b98a4a'),h('5f3d20')
    for s,x in ((0,60),(1,130)): leg(c,x,40,1.3-.5*s,64,70,.6-s*.9,B,13,t*walk,s*2,.2)
    line(c,[(-250,10),(-350,-20)],OL,10); line(c,[(-250,26),(-346,30)],OL,10)
    P=[(-270,14),(-200,-44),(-40,-66),(90,-60),(130,0),(90,54),(-60,64),(-210,54)]; path(c,P); fs(c,lin(0,-66,0,64,h('d9a860'),A,B),7)
    if wormy>0: c.save(); path(c,P); c.clip(); W_=[(-240+k*17,10+34*math.sin(k*.95+t*2)) for k in range(21)]; line(c,W_,OL,17); line(c,W_,h('ffe3c0'),9); c.restore()
    path(c,[(-250,-30),(-120,-86),(60,-78),(96,-44),(-60,-24)]); fs(c,(.45,.28,.12,.85),6); [line(c,[(-200+k*56,-40),(-160+k*56,-70)],(.2,.1,.05,.6),5) for k in range(5)]
    ell(c,150,-16,64,66,f=lin(0,-80,0,50,h('d9a860'),A),lw=7)
    for s in (-1,1): a=-.7+s*.18+.1*math.sin(t*4+s); [line(c,[(180,-60),(180+math.cos(a)*120,-60+math.sin(a)*110),(180+math.cos(a)*230,-90+math.sin(a)*120+30*s)],q,w) for q,w in ((OL,10),(B,5))]
    beye(c,172,-26,27,h('ffcf4a'),(.3,0),hyp,t); line(c,[(172,24),(194,28),(208,18)],OL,7)
    e=.5*air; k=(-130,-150+60*air) if not air else (-190,-40); f=(-190,118) if not air else (-370,70); 
    for q,w in ((OL,42),(B,30)): line(c,[(-20,26),k],q,w,False)
    for q,w in ((OL,20),(B,11)): line(c,[k,f,(f[0]+46,f[1]+8)],q,w,False)
def hairworm(c,t=0,L=1.,face=1):
    P=[(k*26*L,46*math.sin(k*.55-t*4)*min(1,k/6)+18*math.sin(k*.21+t)) for k in range(30)]; line(c,P,OL,24); line(c,P,h('ffe0b8'),14); line(c,P,(1,1,1,.4),4)
    if face: x,y=P[-1]; ell(c,x,y,26,22,f=h('ffe0b8'),lw=6); eye(c,x+2,y-8,10,h('7fe04a'),lw=3); eye(c,x+20,y-8,8,h('7fe04a'),lw=3); line(c,[(x+4,y+8),(x+14,y+11),(x+22,y+5)],OL,4)
def cater(c,t=0,hyp=0,swing=0.,walk=1.,fat=1.,holes=0,rear=0.):
    G1,G2=h('a8dc5a'),h('4f8f2f'); n=9; X=[]
    for i in range(n):
        u=i/(n-1); x=-280+u*(480); y=40-26*abs(math.sin(t*4*walk-i*.7))*walk
        if rear and i>4: v=(i-4)/4; x=-280+.5*480+v*(110+190*math.sin(swing)); y=40-v*210*math.cos(swing*.8)
        X.append((x,y))
    for i,(x,y) in enumerate(X[:-1]):
        if i<5 or not rear: line(c,[(x,y+40*fat),(x+4,y+76*fat)],OL,24); line(c,[(x,y+40*fat),(x+4,y+74*fat)],h('6b4a22'),13)
        ell(c,x,y,52*fat,60*fat,f=lin(0,y-60,0,y+60,h('d2f08a'),G1,G2),lw=7); ell(c,x,y-6,9,f=h('ffe04a'),lw=4)
        if holes: [ell(c,x-18+k*24,y+14-k*20,7,f=h('3b2a1a'),lw=3) for k in range(2)]
    x,y=X[-1]; r=72; [line(c,[(x+s*20,y-56),(x+s*34+6*math.sin(t*5),y-104)],OL,10) for s in (-1,1)]; ell(c,x,y,r,r,f=rad(x-20,y-30,120,h('ffd08a'),h('e08a3a')),lw=7)
    beye(c,x-8,y-12,24,h('5a3a1a'),(.3,0),hyp,t); beye(c,x+40,y-10,20,h('5a3a1a'),(.3,0),hyp,t)
    line(c,[(x+2,y+34),(x+22,y+(42 if not hyp else 30)),(x+44,y+32)],OL,7)
def cocoons(c,t=0,n=12,tw_=1):
    r=random.Random(6)
    for i in range(n): x=(i%6)*58-150+(i//6)*26; y=30-(i//6)*52; c.save(); c.translate(x,y); c.rotate(.12*math.sin(t*3+i)*tw_+r.uniform(-.2,.2)); ell(c,0,0,23,42,f=lin(-20,0,20,0,(1,1,1),h('e9dcc0')),lw=6); [line(c,[(-14,-16+k*15),(14,-10+k*15)],(.6,.5,.35,.5),4) for k in range(3)]; c.restore()
def wasp(c,t=0,jewel=1,sting=0.,mood=0,wings=1.):
    A,B=(h('3fe0a0'),h('0a7a5c')) if jewel else (h('ffb52e'),h('2a1a16')); f=math.sin(t*46)*wings
    for s in (-1,1): c.save(); c.translate(0,-46); c.rotate(-.5-.45*f*(1 if s>0 else .7)); ell(c,-120,-26,150,34+6*s,f=(.8,.95,1,.5),lw=5,ol=(.2,.3,.4,.8),rot=.12*s); c.restore()
    for i,x in enumerate((-20,16,50)): leg(c,x,24,(2.0,1.6,1.0)[i],66,78,(.7,-.3,-.7)[i],h('d0483a') if jewel else h('ff9a2e'),11,t,i*2,.12)
    P=[(-70,6),(-130,-40),(-230,-34),(-300,24+30*sting),(-236,56+30*sting),(-130,42)]; path(c,P); fs(c,lin(0,-40,0,70,A,B),7)
    c.save(); path(c,P); c.clip(); [line(c,[(-120-k*48,-60),(-132-k*48,80)],(0,.15,.12,.45) if jewel else OL,20) for k in range(4)]; ell(c,-180,-22,70,10,f=(1,1,1,.4),lw=0); c.restore()
    line(c,[(-296,26+30*sting),(-296-60*(.4+sting),44+60*sting)],OL,10)
    line(c,[(-72,4),(-40,0)],OL,20); ell(c,10,-6,74,52,f=lin(0,-58,0,46,A,B),lw=7); ell(c,-8,-34,34,11,f=(1,1,1,.45),lw=0)
    for s in (-1,1): a=-.75+s*.2+.1*math.sin(t*6+s); line(c,[(140,-60),(140+70*math.cos(a),-60+90*math.sin(a)),(140+140*math.cos(a+.3),-60+110*math.sin(a+.2))],OL,9)
    ell(c,120,-14,58,54,f=lin(0,-68,0,40,A,B),lw=7); eye(c,140,-22,30,h('ff5d5d') if not jewel else h('9d4be0'),(.25,.05),.3,.5,5,skin=A); line(c,[(138,20),(158,24),(172,12)],OL,7)
def grub(c,t=0,mood=1):
    for i in range(6): x=-100+i*38; y=8*math.sin(t*5-i*.8); ell(c,x,y,40-abs(i-3)*2,42-abs(i-3)*3,f=lin(0,-42,0,42,h('fff6d8'),h('e8cf96')),lw=6)
    x=112; y=8*math.sin(t*5-5); ell(c,x,y,38,f=h('e0a85a'),lw=6); eye(c,x+10,y-8,14,h('5a3a1a'),lw=4); line(c,[(x+4,y+16),(x+18,y+20),(x+30,y+12)],OL,6)
def spider(c,t=0,hyp=0,grubon=0.,walk=1.):
    A,B=h('7f8fd6'),h('2f3570')
    for s in (-1,1):
        for i in range(4): a=(-.95+i*.5) if s>0 else math.pi-(-.95+i*.5); leg(c,s*30,-6,a,120,130,s*(.85 if i>1 else -.5)*1.0*(1 if i>1 else 1),h('454d96'),12,t*walk,i*1.7+s,.1)
    ell(c,0,-84,96,112,f=lin(0,-190,0,20,h('e8f0ff'),A,B),lw=7); [ell(c,k*34,-110+abs(k)*20,12,26,f=h('ffd23e'),lw=4) for k in (-1,0,1)]
    ell(c,0,44,70,62,f=lin(0,-10,0,100,A,B),lw=7)
    beye(c,-26,50,24,h('ffcf4a'),(0,.2),hyp,t); beye(c,26,50,24,h('ffcf4a'),(0,.2),hyp,t)
    for x,y in ((-52,24),(52,24),(-14,16),(14,16)): ell(c,x,y,8,f=OL,lw=0); ell(c,x-2,y-3,3,f=(1,1,1),lw=0)
    if grubon>0: c.save(); c.translate(70,-150); c.rotate(-.5); c.scale(.55*grubon,.55*grubon); grub(c,t); c.restore()
def web(c,R=430,u=1.,bad=0,col=(1,1,1,.85)):
    if not bad:
        n=16
        for i in range(n): a=2*math.pi*i/n; line(c,[(0,0),(math.cos(a)*R*u,math.sin(a)*R*u)],col,4,False)
        for k in range(1,10):
            if k/10>u: break
            q=R*k/10; P=[(math.cos(2*math.pi*i/n)*q*(1 if i%1==0 else .94),math.sin(2*math.pi*i/n)*q) for i in range(n+1)]; line(c,P,col,3,False)
    else:
        for a in (.35,1.25,2.3,3.4,4.3,5.5): L=R*1.5*u; [line(c,[(0,0),(math.cos(a+z)*L,math.sin(a+z)*L)],col,6,False) for z in (-.018,0,.018)]
        r=random.Random(2); [line(c,[(r.uniform(-60,60)*u,r.uniform(-50,50)*u) for _ in range(5)],col,4) for _ in range(7)]
def roach(c,t=0,hyp=0,walk=1.,cut=0,front=1,shake=0):
    A,B=h('a8562a'),h('4f2212'); w=walk
    for s,o in ((0,-1),(1,0)):
        for i,x in enumerate((-130,-10,120)): 
            if i==2 and not front: line(c,[(x,30),(x+60,66),(x+130,72)],OL,20); line(c,[(x,30),(x+60,66),(x+130,72)],h('7a3a1c'),11); continue
            leg(c,x+o*18,30,(2.35,1.8,.95)[i],70,84,(-.7,-.45,.75)[i],h('7a3a1c') if o==0 else B,12,t*w,i*2+s*3,.25)
    for s in (-1,1): line(c,[(-280,s*14),(-350,s*34)],OL,11)
    L=110 if cut else 330
    for s in (-1,1): a=-.62+s*.16+(.1*math.sin(t*4+s) if w or not hyp else 0); P=[(226,-50),(226+math.cos(a)*L*.5,-50+math.sin(a)*L*.6),(226+L*.95*math.cos(a*.6),-50+math.sin(a*.75)*L*(.9 if not hyp else .55))]; line(c,P,OL,12); line(c,P,h('7a3a1c'),6)
    path(c,[(-300,8),(-240,-56),(-60,-86),(110,-80),(170,-20),(130,48),(-80,58),(-250,48)]); fs(c,lin(0,-86,0,58,h('d98a4a'),A,B),7); line(c,[(-280,0),(-60,-28),(130,-30)],(.2,.07,.02,.55),6); [line(c,[(-220+k*70,-46-k*4),(-170+k*70,-12)],(.2,.07,.02,.35),5) for k in range(5)]
    ell(c,132,-26,82,60,f=lin(0,-86,0,36,h('f0b070'),h('b5652e')),lw=7); ell(c,132,-34,40,24,f=(.3,.1,.03,.4),lw=0)
    ell(c,206,-4,50,50,f=lin(0,-54,0,46,h('c97838'),B),lw=7); beye(c,220,-14,24,h('ffcf4a'),(.3,0),hyp,t); line(c,[(214,26),(230,22) if hyp else (230,32),(244,20)],OL,7)
def cicada(c,t=0,gone=0.,hyp=0,fly=1.):
    f=math.sin(t*40)*fly
    if gone<1: path(c,[(-60,-44),(-200,-40),(-300,0),(-210,42),(-60,50)]); fs(c,lin(0,-44,0,50,h('4a4f5c'),h('1f222c')),7); [line(c,[(-110-k*46,-40+k*5),(-116-k*46,42-k*7)],h('ff9a3c'),6) for k in range(4)]
    if gone>0: path(c,[(-70,-46),(-130,-50),(-176,-20),(-184,10),(-160,40),(-70,48)]); fs(c,rad(-120,-10,90,(1,1,1),h('f0e6d0')),7); r=random.Random(4); [ell(c,r.uniform(-170,-90),r.uniform(-34,34),r.uniform(5,11),f=h('d9c9a4'),lw=0) for _ in range(14)]
    for i,x in enumerate((-20,30,76)): leg(c,x,40,(2.0,1.6,1.0)[i],46,50,(.6,-.3,-.7)[i],h('ff9a3c'),10,t,i,.1)
    path(c,[(-80,-50),(30,-84),(130,-66),(160,0),(110,50),(-60,52)]); fs(c,lin(0,-84,0,50,h('5c6270'),h('22252f')),7); ell(c,30,-54,60,13,f=(1,1,1,.22),lw=0)
    for s in (0,1): c.save(); c.translate(20,-60); c.rotate(-.12-.4*f*(1 if s else .75)-(.35 if fly else 0)*s); path(c,[(20,0),(-90,-70),(-270,-76),(-360,-30),(-300,14),(-120,18)]); fs(c,(1,.86,.6,.5),6,h('ff9a3c')); [line(c,[(0,-4),(-130-k*60,-50+k*22),(-320,-40+k*16)],h('d97a20'),4) for k in range(3)]; c.restore()
    ell(c,150,-14,54,56,f=h('343844'),lw=7); beye(c,176,-44,30,h('e02020'),(.2,0),hyp,t,white=h('ff6a5a')); beye(c,184,14,24,h('e02020'),(.2,0),hyp,t,white=h('ff6a5a')); line(c,[(196,-70),(236,-96)],OL,8)
def crab(c,t=0,sac=0.,mood='ok',wave=0.,roots=0.,hyp=0):
    A,B=h('5fae7a'),h('235a48')
    for s in (-1,1):
        for i in range(4): leg(c,s*130,40+i*4,(.15+i*.24) if s>0 else math.pi-(.15+i*.24),100,96,s*.75,h('3f8a62'),18,t,i*1.5+s,.08)
        a=-.75+.25*math.sin(t*3+s)-wave*.5*math.sin(t*8+s); x,y=s*(170+math.cos(a)*90),-10+math.sin(a)*110; line(c,[(s*140,0),(x,y)],OL,44); line(c,[(s*140,0),(x,y)],h('3f8a62'),30)
        c.save(); c.translate(x,y); c.scale(s,1); c.rotate(-.7); o=.22+.16*math.sin(t*4+s); path(c,[(-20,-34),(50,-60),(120,-40),(150,-8*(1+o*4)),(80,-10),(40,0),(82,16),(140,12+o*60),(110,50),(40,56),(-16,34)]); fs(c,lin(0,-60,0,56,h('8fd8a0'),A,B),7); c.restore()
    if sac>0: pu=1+.05*math.sin(t*5); ell(c,0,112,104*sac*pu,72*sac*pu,f=rad(-26,90,130,h('fff0a0'),h('f2c23a'),h('b57a18')),lw=7); [line(c,[(-60*sac+k*30*sac,80),(-50*sac+k*30*sac,146)],(.6,.35,.05,.4),6) for k in range(5)] if sac>.6 else 0
    P=[(-180,0),(-190,-54),(-120,-104),(0,-120),(120,-104),(190,-54),(180,0),(120,70),(0,90),(-120,70)]; path(c,P); fs(c,lin(0,-120,0,90,h('9be0a8'),A,B),8); [ell(c,x,y,9,f=(.1,.35,.25,.6),lw=0) for x,y in ((-90,-60),(-50,-84),(60,-80),(96,-50),(0,-60),(-110,-20),(112,-12))]
    if roots>0:
        c.save(); path(c,P); c.clip()
        for i in range(13): a=-math.pi*(i/12); [line(c,[(0,90),(math.cos(a)*80*roots+10*math.sin(i*3),90+math.sin(a)*76*roots),(math.cos(a+z)*190*roots,90+math.sin(a+z)*190*roots)],h('ffe06a'),8) for z in (-.12,.1)]
        c.restore()
    for s in (-1,1): line(c,[(s*50,-108),(s*58,-150)],OL,22); line(c,[(s*50,-108),(s*58,-150)],A,12); beye(c,s*60,-166,30,h('3a2a1a'),(0,.3 if sac else 0),hyp,t)
    line(c,[(-34,10),(0,30),(34,10)] if mood!='sad' else [(-34,26),(0,8),(34,26)],OL,9)
def rat(c,t=0,hyp=0,walk=1.,mood='ok'):
    A,B=h('b3adb8'),h('6b6474'); w=tent(c,-210,60,math.pi,330,26,8,t,0,-.5,.5,h('f2a7b4'),6)
    for x in (-130,100): leg(c,x,80,1.7,44,40,-.5,B,20,t*walk,x,.35)
    path(c,[(-250,60),(-220,-60),(-90,-120),(60,-104),(170,-70),(262,-6),(330,36),(320,64),(220,88),(40,112),(-140,116)]); fs(c,lin(0,-120,0,116,h('d6d0da'),A,B),7); ell(c,-60,74,130,40,f=(1,1,1,.22),lw=0)
    for x in (-90,130): leg(c,x,84,1.5,44,40,-.6,A,20,t*walk,x+2,.35)
    for x,y in ((120,-96),(176,-88)): ell(c,x,y,44,46,f=B,lw=7); ell(c,x+3,y+4,26,28,f=h('f2a7b4'),lw=0)
    beye(c,216,-24,27,h('2a1a1a'),(.3,0),hyp,t); ell(c,330,46,15,13,f=h('ff8fa0'),lw=5)
    for k in (-1,0,1): line(c,[(292,50),(366,42+k*26)],(1,1,1,.8),4)
    if mood=='love': line(c,[(240,60),(264,72),(290,62)],OL,7)
    elif mood=='scared': ell(c,266,68,13,18,f=h('3a0f33'),lw=6)
    else: line(c,[(246,66),(272,66),(292,58)],OL,7)
def cat(c,t=0,mood='smug',size=1):
    A,B=h('ff9f43'),h('b85a1c'); tent(c,-170,90,-2.2,250,44,34,t,0,1.4,.35,A,7,sp=2); ell(c,-40,70,190,130,f=lin(0,-60,0,200,h('ffc06a'),A,B),lw=8); [line(c,[(-150+k*56,-44+abs(k-1)*16),(-146+k*56,10)],h('b85a1c'),15) for k in range(4)]
    for x in (-110,70): ell(c,x,188,60,30,f=A,lw=7)
    for s in (-1,1): poly(c,[(130+s*100,-120),(130+s*112,-236),(130+s*30,-170)]); fs(c,A,8); poly(c,[(130+s*92,-138),(130+s*100,-202),(130+s*50,-164)]); fs(c,h('ffb7b7'),0)
    ell(c,130,-70,134,112,f=rad(100,-110,220,h('ffc87a'),A,h('d9772a')),lw=8); [line(c,[(130+k*26,-176),(130+k*20,-136)],h('b85a1c'),12) for k in (-1,0,1)]
    lid={'smug':.4,'happy':1,'wow':0}[mood]
    for s in (-1,1):
        if lid==1: line(c,[(130+s*56-26,-74),(130+s*56,-94),(130+s*56+26,-74)],OL,10)
        else: eye(c,130+s*56,-78,34,h('6fd84a'),(.1,.2),lid,.5,6,skin=A,slit=True)
    poly(c,[(116,-38),(146,-38),(131,-22)]); fs(c,h('ff7a8a'),5); line(c,[(92,-12),(112,-4),(131,-20),(150,-4),(170,-12)],OL,8)
    for s in (-1,1): [line(c,[(130+s*70,-30+k*14),(130+s*176,-44+k*24)],(1,1,1,.9),5) for k in range(3)]
def toxo(c,t=0,mood='evil'):
    w=10*math.sin(t*4); P=[(-150,60+w),(-120,-30),(-30,-92),(80,-84),(160,-20+w*.5),(176,40),(110,20),(20,8),(-60,40)]; path(c,P); glow(c,0,-10,230,(.5,1,.4),.35); path(c,P); fs(c,rad(-20,-60,220,h('d8ffb0'),h('7fd84a'),h('2f8f3a')),7); ell(c,-50,-14,26,20,f=h('2f8f3a'),lw=5)
    for x,r in ((60,24),(108,19)): eye(c,x,-38,r,h('b02fd0'),(.2,.1),.35 if mood=='evil' else 0,.5,5,skin=h('7fd84a'))
    line(c,[(66,-4),(92,8),(122,-2)],OL,7)
def cow(c,t=0,chew=0):
    W_,K=(1,1,1),h('2f2a33')
    for x in (-150,-80,90,150): rrect(c,x-22,70,44,130,12); fs(c,W_,7); rrect(c,x-24,176,48,30,8); fs(c,K,6)
    line(c,[(-240,-60),(-290,20),(-280,90)],OL,16); path(c,[(-250,-70),(-120,-110),(120,-104),(200,-60),(196,70),(60,112),(-180,108),(-256,50)]); fs(c,lin(0,-110,0,110,W_,h('d9d4e0')),8)
    c.save(); path(c,[(-250,-70),(-120,-110),(120,-104),(200,-60),(196,70),(60,112),(-180,108),(-256,50)]); c.clip(); [ell(c,x,y,a,b,f=K,lw=0) for x,y,a,b in ((-170,-50,70,56),(20,-60,86,50),(-40,80,60,40),(150,50,50,46))]; c.restore()
    j=6*math.sin(t*7)*chew
    for s in (-1,1): ell(c,250+s*88,-110,42,20,f=h('d9d4e0'),lw=6,rot=s*.3); line(c,[(250+s*40,-150),(250+s*60,-190)],OL,24); line(c,[(250+s*40,-150),(250+s*60,-188)],h('e8d8b0'),12)
    path(c,[(180,-130),(250,-160),(320,-130),(326,-20),(300,40),(200,40),(174,-20)]); fs(c,W_,8); ell(c,200,-80,34,48,f=K,lw=0); ell(c,250+j,20,84,50,f=h('ffb7c4'),lw=8); [ell(c,250+j+s*30,6,9,12,f=h('b0506a'),lw=0) for s in (-1,1)]; line(c,[(210+j,40),(250+j,50),(290+j,40)],OL,7)
    for s in (-1,1): eye(c,250+s*36,-76,20,h('4a2a1a'),(0,.2),.25,.6,5,skin=W_)
def bird(c,t=0,peck=0.,mouthful=0,open_=0.):
    A,B=h('4f8fe0'),h('24508f'); c.save(); c.rotate(peck*.5)
    for s in (-1,1): line(c,[(-20+s*30,110),(-20+s*30,190),(20+s*30,196)],OL,11)
    path(c,[(-150,0),(-330,-30),(-340,20),(-160,70)]); fs(c,B,7); ell(c,-30,30,160,112,f=lin(0,-80,0,140,A,h('ffd9a0')),lw=8); f=.2*math.sin(t*10); c.save(); c.translate(-20,0); c.rotate(f); path(c,[(60,-10),(-60,-50),(-220,10),(-120,60),(20,56)]); fs(c,B,7); c.restore()
    ell(c,110,-76,92,84,f=lin(0,-160,0,10,h('7fb4f4'),A),lw=8); o=open_*26; poly(c,[(186,-98),(300,-76-o),(190,-66)]); fs(c,h('ffb02e'),7); poly(c,[(188,-66),(284,-62+o),(184,-42)]); fs(c,h('e08a1a'),7); eye(c,140,-94,26,h('3a2a1a'),(.4,.1),0,.55,5); 
    if mouthful: c.save(); c.translate(296,-60); c.rotate(1.1+.3*math.sin(t*12)); [ell(c,k*22,0,14,24,f=h('2fae4a') if k%2 else h('d8f06a'),lw=4) for k in range(5)]; ell(c,112,0,18,f=h('a03a2a'),lw=5); c.restore()
    c.restore()
def frog(c,t=0,open_=0.,sick=0):
    A,B=(h('7fd85a'),h('2f7f3a')) if not sick else (h('b5d85a'),h('6b8f2a')); [ell(c,s*170,110,90,46,f=B,lw=8,rot=s*.3) for s in (-1,1)]; ell(c,0,60,180,120,f=lin(0,-60,0,180,A,h('e8f7b0')),lw=8); ell(c,0,-40,190,110,f=lin(0,-150,0,70,h('b0f07a'),A),lw=8)
    for s in (-1,1): ell(c,s*110,-130,56,f=A,lw=8); eye(c,s*110,-134,40,h('ffcf4a'),(0,.4 if open_ else 0),.2 if not open_ else 0,.6,6,skin=A)
    if open_>.02: ell(c,0,0,120,18+64*open_,f=h('7a1f35'),lw=8); ell(c,0,30*open_+8,70,20*open_+4,f=h('ff7a8a'),lw=0)
    else: line(c,[(-130,-14),(0,24 if not sick else -4),(130,-14)],OL,10)
    for s in (-1,1): line(c,[(s*70,130),(s*80,186)],OL,30); line(c,[(s*70,130),(s*80,184)],A,18)
def bug(c,t=0):
    for i,x in enumerate((-50,0,50)): leg(c,x,30,(2.2,1.6,1.0)[i],36,44,(-.6,-.2,.6)[i],h('5a3a22'),8,t,i,.3)
    path(c,[(-110,20),(-70,-46),(20,-60),(96,-20),(100,20),(0,40)]); fs(c,lin(0,-60,0,40,h('c98a4a'),h('6b3f1c')),6); poly(c,[(-20,-50),(30,-56),(4,0)]); fs(c,h('8a5528'),4); eye(c,92,-4,13,lw=4); line(c,[(100,-16),(136,-40)],OL,6)
def cap(c,t=0,wild=0,girl=0):
    pass
def brain(c,t=0):
    A,B=h('ffb0c4'),h('d9607f'); path(c,[(-190,20),(-200,-70),(-130,-140),(-20,-160),(100,-146),(186,-80),(200,10),(140,80),(20,96),(-110,90)]); fs(c,lin(0,-160,0,96,h('ffd0dc'),A,B),9)
    for P in ([(-150,-60),(-90,-90),(-60,-40),(-110,-10)],[(-40,-130),(-20,-70),(40,-90),(50,-30)],[(90,-120),(110,-60),(160,-50)],[(-140,40),(-70,20),(-30,60)],[(10,10),(60,30),(110,0),(150,30)],[(-10,-20),(-30,20)]): line(c,P,h('b03a60'),11)
def human(c,t=0,shadow=0):
    if shadow: ell(c,0,-70,130,150,f=(.03,.02,.06),lw=0); path(c,[(-300,420),(-250,150),(-80,90),(80,90),(250,150),(300,420)]); fs(c,(.03,.02,.06),0); return
    path(c,[(-330,440),(-270,190),(-90,120),(90,120),(270,190),(330,440)]); fs(c,h('3e6fd8'),9); rrect(c,-52,50,104,110,30); fs(c,h('d9a57c'),8); ell(c,0,-70,140,158,f=rad(-40,-120,260,h('ffdcb8'),h('f1c39b'),h('d9a57c')),lw=9); path(c,[(-150,-80),(-140,-190),(-40,-250),(80,-240),(150,-170),(150,-80),(100,-150),(-30,-160),(-110,-130)]); fs(c,h('5a3422'),8); [eye(c,s*52,-70,27,h('4a8a5a'),(.1,0),0,.5,6) for s in (-1,1)]; line(c,[(-40,14),(0,26),(42,12)],OL,8); line(c,[(0,-44),(10,-18),(-4,-14)],(.6,.35,.25,.7),6)
BUGS=dict(ant=ant,ant2=lambda c,t=0,**k: ant(c,t,col=(h('8a4a6a'),h('3a1a3a')),**k),spider=spider,cricket=cricket,snail=snail,cater=cater,cicada=cicada,roach=roach,crab=crab,rat=rat)
if __name__=='__main__':
    import cv2
    A,s=surf(2400,2700); c=C.Context(s); src(c,h('3a6b5a')); c.paint()
    L=[(ant,{}),(ant,dict(hyp=1,stalk=1,walk=0,bite=1)),(fluke,dict(drive=1)),(snail,{}),(snail,dict(inf=1)),(cricket,dict(wormy=1)),(cricket,dict(hyp=1,air=1)),(hairworm,{}),(cater,{}),(cater,dict(hyp=1,rear=1,swing=.5,walk=0,holes=1)),(cocoons,{}),(wasp,{}),(wasp,dict(jewel=0,sting=1)),(grub,{}),(spider,dict(grubon=1)),(roach,{}),(roach,dict(hyp=1,cut=1)),(cicada,{}),(cicada,dict(gone=1,hyp=1)),(crab,dict(sac=1)),(crab,dict(roots=1)),(rat,{}),(cat,{}),(toxo,{})]
    for i,(f,k) in enumerate(L): c.save(); c.translate(300+i%4*600,235+i//4*450); c.scale(.6,.6); f(c,1.3,**k); c.restore()
    cv2.imwrite('/tmp/cast.png',cv2.resize(A[...,:3],(1700,1912)))
    A,s=surf(2400,900); c=C.Context(s); src(c,h('3a6b5a')); c.paint()
    for i,(f,k) in enumerate([(cow,{}),(bird,dict(mouthful=1)),(frog,{}),(frog,dict(open_=1)),(bug,{}),(brain,{}),(human,{}),(lambda c,t:web(c,300,1,1),{})]): c.save(); c.translate(300+i%4*600,225+i//4*450); c.scale(.55,.55); f(c,1.3,**k); c.restore()
    cv2.imwrite('/tmp/cast2.png',cv2.resize(A[...,:3],(1600,600)))
