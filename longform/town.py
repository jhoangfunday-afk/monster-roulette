"""Night-in-town cast: moody T. rex, her baby, houses, kitchen, clock, notepad."""
from beasts import *
from sea import teeth
def rex(c,t=0,jaw=.3,mood='angry',walk=1.,look=(.4,.2),head=0.,sit=0,**k):
    A,B,D=h('7fae5a'),h('4f7a3c'),h('e8dca0'); w=20*math.sin(t*2.4)
    def leg(x,col,ph):
        q=26*walk*math.sin(t*3+ph); lift=16*walk*max(0,math.cos(t*3+ph))
        if sit: line(c,[(x-10,120),(x+90,200),(x+30,222)],OL,58); line(c,[(x-10,120),(x+90,200),(x+30,222)],col,42); path(c,[(x-10,206),(x+110,206),(x+170,238),(x-14,242)]); fs(c,col,7)
        else: line(c,[(x,110),(x+46+q,170-lift),(x-10+q,226-lift)],OL,58); line(c,[(x,110),(x+46+q,170-lift),(x-10+q,226-lift)],col,42); path(c,[(x-40+q,214-lift),(x+40+q,210-lift),(x+92+q,240-lift),(x-44+q,244-lift)]); fs(c,col,7); [poly(c,[(x+i+q,232-lift),(x+i+18+q,232-lift),(x+i+18+q,248-lift)]) or fs(c,(1,1,.9),3) for i in (20,44,68)]
        ell(c,x-10,84,80,92,f=col,lw=8)
    leg(-100,B,2); path(c,[(-470,(120 if sit else -70)+w),(-300,(60 if sit else -60)+w*.5),(-120,-120),(40,-150),(140,-250),(230,-190),(170,-60),(110,50),(0,110),(-140,96),(-280,20+w*.4+(60 if sit else 0))]); fs(c,lin(0,-240,0,110,A,B),9); path(c,[(170,-90),(106,46),(0,104),(-120,92),(0,60),(90,-20)]); fs(c,D,0); [path(c,[(x,y),(x+24,y-6),(x+16,y+44),(x-4,y+40)]) or fs(c,h('3a5a2a'),0) for x,y in ((-180,-80),(-110,-112),(-40,-130),(30,-142))]; leg(-20,A,0)
    for s in (0,1): a=.5+.25*math.sin(t*(9 if mood=='angry' else 2)+s); q=tent(c,120+s*22,-20+s*6,a,62,30,20,t,0,-.7,0,A if s else B,6)[-1]; [line(c,[q,(q[0]+18*math.cos(z),q[1]+18*math.sin(z))],(1,1,.9),6,False) for z in (-.5,.5)]
    c.save(); c.translate(190,-236); c.rotate(head-.06+.04*math.sin(t*2)); rhead(c,t,jaw,mood,look); c.restore()
def rhead(c,t=0,jaw=.3,mood='angry',look=(.4,.2)):
    A,B=h('7fae5a'),h('4f7a3c'); c.save(); c.translate(-20,20); c.rotate(.62*jaw); path(c,[(-50,-8),(60,8),(210,4),(216,40),(80,70),(-40,56)]); fs(c,B,9)
    if jaw>.08: path(c,[(-20,2),(80,14),(200,10),(90,34)]); fs(c,h('b8344a'),0); tth(c,60,12,206,8,6,-36)
    c.restore(); path(c,[(-70,10),(-80,-70),(-10,-118),(70,-96),(190,-70),(226,-20),(214,14),(80,22)]); fs(c,A,9)
    if jaw>.08: path(c,[(-20,18),(80,22),(212,14),(80,34)]); fs(c,h('8a1f34'),0)
    tth(c,44,20,212,12,7,42 if jaw>.08 else 24); ell(c,196,-34,8,f=OL,lw=0)
    if mood=='angry': eye(c,24,-56,27,h('ffb020'),look,.2,.42,6,skin=A,slit=True); brow(c,-14,-102,66,-76,15)
    elif mood=='sad': eye(c,24,-54,32,h('ffb020'),look,.18,.66,6,skin=A); brow(c,-12,-84,60,-106,13); ell(c,40,-14+18*((t*.6)%1),9,13,f=(.6,.9,1,.95),lw=4)
    elif mood=='love': line(c,[(-6,-48),(24,-68),(54,-48)],OL,13); ell(c,60,-24,20,12,f=(1,.4,.5,.6),lw=0)
    else: eye(c,24,-56,33,h('ffb020'),look,.0,.6,6,skin=A); brow(c,-10,-108,62,-108,12)
def baby(c,t=0,mood='happy',body=1,jaw=0,**k):
    """about 300 tall; fluffy hatchling"""
    A,B,F_=h('a8d87a'),h('6fa04c'),h('e8f0b0')
    if body:
        tent(c,-60,70,2.6,130,44,10,t,0,.5,.2,B,7); [line(c,[(x,110),(x+6,150)],OL,30) or line(c,[(x,110),(x+6,150)],B,18) or ell(c,x+16,152,26,12,f=B,lw=6) for x in (-28,30)]; path(c,fur(0,66,84,76,n=26,amp=.06,t=t)); fs(c,A,7); ell(c,14,78,48,50,f=F_,lw=0); [line(c,[(60,50+s*12),(92,62+s*12)],OL,17) or line(c,[(60,50+s*12),(92,62+s*12)],A,9) for s in (0,1)]
    path(c,fur(0,-60,118,98,n=30,amp=.045,t=t)); fs(c,A,8); ell(c,46,-22,86,48,f=A,lw=0); [line(c,[(q*18-20,-150),(q*30-24,-190+abs(q)*8)],F_,12) for q in (-1,0,1)]
    if jaw: path(c,[(10,-16),(120,-20),(100,26),(40,30)]); fs(c,h('a8304a'),7)
    else: line(c,[(20,-10),(66,4),(112,-12)],OL,9)
    ell(c,108,-52,5,f=OL,lw=0)
    if mood=='sleep': [line(c,[(x-22,-66),(x,-56),(x+22,-66)],OL,9) for x in (-20,62)]
    else: [eye(c,x,-72,31,h('ffb020'),(.3,.1),0,.78,6) for x in (-20,62)]; [ell(c,x-8,-84,8,f=(1,1,1),lw=0) for x in (-20,62)]
    [ell(c,x,-28,17,10,f=(1,.45,.5,.55),lw=0) for x in (-56,96)]
def eleph(c,t=0,**k):
    E_=h('9aa3b5'); [rrect(c,x,60,80,200,20) or fs(c,E_,9) for x in (-180,-60,60)]; ell(c,-60,0,230,160,f=E_,lw=10); ell(c,170,-60,120,110,f=E_,lw=10); tent(c,250,0,1.3,250,72,34,t,0,-.5,.2,E_,9); ell(c,100,-50,80,110,f=h('8690a4'),lw=9); eye(c,206,-80,17,h('3a2a1a'),(0,0),.2,.6,5,skin=E_)
def clock(c,t=0,hr=1.,R=200,sun=0,**k):
    ell(c,0,0,R,f=(1,1,1),lw=R*.08); 
    if sun: c.new_path(); c.move_to(0,0); c.arc(0,0,R*.9,2*math.pi*hr/12-math.pi/2,2*math.pi*8/12-math.pi/2); c.close_path(); src(c,h('ffd23e')); c.fill()
    [line(c,[(math.sin(i*.5236)*R*.78,-math.cos(i*.5236)*R*.78),(math.sin(i*.5236)*R*.9,-math.cos(i*.5236)*R*.9)],OL,R*.04,False) for i in range(12)]; a=2*math.pi*hr/12; m=2*math.pi*(hr%1); line(c,[(0,0),(math.sin(a)*R*.5,-math.cos(a)*R*.5)],OL,R*.09,False); line(c,[(0,0),(math.sin(m)*R*.76,-math.cos(m)*R*.76)],RED,R*.055,False); ell(c,0,0,R*.07,f=OL,lw=0)
def tree(c,t=0,**k): rrect(c,-34,-60,68,360,14); fs(c,h('7a5230'),9); [ell(c,x,y,q,q*.85,f=h('3f7a3a'),lw=9) for x,y,q in ((-110,-120,120),(110,-120,120),(0,-210,140))]; [ell(c,x,y,q,q*.8,f=h('4f9a44'),lw=0) for x,y,q in ((-90,-140,90),(90,-140,90),(0,-220,110))]
def fridge(c,t=0,**k):
    rrect(c,-190,-330,380,640,26); fs(c,h('dfe8f0'),11); rrect(c,-160,-300,320,580,14); fs(c,h('fff8e0'),7); glow(c,0,-60,320,(1,.95,.7),.6); [line(c,[(-160,y),(160,y)],h('9fb0c0'),11,False) for y in (-160,-20,120)]; path(c,[(190,-330),(420,-290),(420,350),(190,310)],k=40); fs(c,h('c8d4e0'),11); [rrect(c,230,y,150,60,8) or fs(c,h('b0c0d0'),6) for y in (-160,20,180)]; path(c,[(-120,-34),(-30,-90),(-10,-34)],k=16); fs(c,h('ffd23e'),7); [ell(c,x,y,8,6,f=h('d8a018'),lw=0) for x,y in ((-60,-50),(-34,-66))]
def saus(c,n=4): [tent(c,-60*n/2+i*64,0,.15*(-1)**i,56,30,30,1,0,0,0,h('d8704a'),6) for i in range(n)]
def lamp(c,x,y,s=1.,on=1):
    c.save(); c.translate(x,y); c.scale(s,s); line(c,[(0,0),(0,-420),(60,-460)],h('2a2f42'),20); ell(c,80,-452,36,20,f=h('fff0a0') if on else h('5a6070'),lw=7)
    if on: glow(c,80,-430,240,(1,.9,.5),.45)
    c.restore()
def bin_(c,x,y,s=1.): c.save(); c.translate(x,y); c.scale(s,s); path(c,[(-70,-150),(70,-150),(58,0),(-58,0)],k=30); fs(c,h('4f7a5a'),9); rrect(c,-82,-176,164,32,10); fs(c,h('3f6a4a'),8); c.restore()
HC=('b0506a','4f6fb0','c08a3f','5a9a7a','8a5ab0')
def house(c,x,i,day=0,s=1.,lit=0):
    c.save(); c.translate(x,150); c.scale(s,s); b=h(HC[i%5]); b=b if day else mix(b,(.08,.08,.25),.5); rrect(c,-170,-400,340,400,6); fs(c,b,9); poly(c,[(-200,-396),(0,-540),(200,-396)]); fs(c,mix(b,(0,0,0),.4),9)
    for q in (-1,1): rrect(c,q*84-52,-350,104,110,6); fs(c,h('ffe9a0') if lit==q else (h('bfe8ff') if day else h('26305a')),8); line(c,[(q*84,-350),(q*84,-240)],OL,6,False); line(c,[(q*84-52,-295),(q*84+52,-295)],OL,6,False)
    rrect(c,-42,-150,84,150,6); fs(c,h('d0483a') if i%2 else h('3f6fb0'),8); ell(c,26,-74,7,f=h('ffd23e'),lw=3); rrect(c,64,-160,80,90,6); fs(c,h('bfe8ff') if day else h('26305a'),8); c.restore()
def street(day=0,dawn=0):
    def f(c):
        src(c,lin(0,-540,0,200,*([h('6fc6ff'),h('ffe0b0')] if day else [h('3a2a6a'),h('d8604a'),h('ffc070')] if dawn else [h('0a0e2e'),h('24306a')]))); c.paint(); 
        if not day: stars(c,40 if dawn else 130,4)
        if day or dawn: ell(c,520,60 if dawn else -300,110,f=h('fff0a0'),lw=0); glow(c,520,60 if dawn else -300,420,(1,.8,.4),.5)
        else: ell(c,620,-380,64,f=h('fff6d0'),lw=0); glow(c,620,-380,240,(1,1,.8),.35)
        [house(c,-1000+i*400,i,day,1.,0) for i in range(6)]; c.rectangle(-1300,140,2600,110); fs(c,h('9a9aa8') if day else h('565a7a') if dawn else h('3a3f60'),8); c.rectangle(-1300,250,2600,400); fs(c,lin(0,250,0,540,*( [h('6a6a78'),h('4a4a58')] if day else [h('4a4660'),h('2f2c44')] if dawn else [h('24284a'),h('141830')])),8); [rrect(c,x,352,120,18,4) or fs(c,(1,1,1,.55),0) for x in range(-1250,1300,240)]; [lamp(c,x,240,.9,not day) for x in (-800,0,800)]
    return f
st_night=street(); st_dawn=street(dawn=1); st_day=street(day=1); st_night.__name__,st_dawn.__name__,st_day.__name__='st_night','st_dawn','st_day'
def kitchen(c):
    src(c,h('2f5a6a')); c.paint(); [line(c,[(x,-560),(x,250)],h('2a505f'),5,False) for x in range(-1200,700,90)]; c.rectangle(-1300,230,2600,400); fs(c,h('c8b090'),9); [poly(c,[(x,230),(x+90,230),(x+30,560),(x-90,560)]) or fs(c,h('a89070'),0) for x in range(-1300,1300,220)]
    rrect(c,-560,-400,300,240,10); fs(c,h('141a44'),13,h('e8e0d0')); ell(c,-470,-320,30,f=h('fff6d0'),lw=0); line(c,[(-410,-400),(-410,-160)],h('e8e0d0'),9,False)
    rrect(c,-1100,-20,900,260,8); fs(c,h('e8d8b8'),9); rrect(c,-1120,-50,940,40,8); fs(c,h('7a5a48'),8); [rrect(c,x,10,190,210,8) or fs(c,h('f4e8d0'),7) or ell(c,x+160,110,9,f=h('8a6a4a'),lw=4) for x in (-1080,-870,-660,-450)]
    path(c,[(260,250),(330,130),(270,20),(360,-90),(290,-230),(430,-330),(400,-480),(560,-600),(1400,-600),(1400,250)],k=14); fs(c,lin(300,0,1200,0,h('141a44'),h('0a0e2e')),14); r=random.Random(5); [ell(c,r.uniform(620,1150),r.uniform(-500,0),3,f=(1,1,1),lw=0) for _ in range(30)]; [rrect(c,r.uniform(180,560),r.uniform(240,400),r.uniform(50,100),r.uniform(28,44),6) or fs(c,h('b86a50'),7) for _ in range(12)]
def cupboard(c): src(c,h('1a1220')); c.paint(); [ (rrect(c,-900+i*300,-540,250,1080,0),fs(c,h('2a1e30'),0)) for i in range(7)]; [line(c,[(-1200,y),(1200,y)],(1,.85,.5,.16),12,False) for y in range(-420,440,60)]; line(c,[(-1200,-440),(1200,-440)],h('6a4a34'),22,False); [path(c,[(x-90,-430),(x+90,-430),(x+120,60),(x-120,60)]) or fs(c,h(q),9) for x,q in ((-620,'5a3a7a'),(-420,'3a5a7a'),(500,'7a3a4a'),(720,'3a6a4a'))]
def hall(c): src(c,h('6a4a6a')); c.paint(); [line(c,[(x,-560),(x,230)],h('61435f'),30,False) for x in range(-1200,1300,120)]; c.rectangle(-1300,230,2600,400); fs(c,h('8a5a3a'),9); rrect(c,130,-400,400,640,8); fs(c,h('3f2a3a'),12); rrect(c,-760,-330,220,160,6); fs(c,h('ffe9a0'),10,h('c98f56')); ell(c,-650,-250,50,f=h('8b4fe0'),lw=5)
def door(c,x=330,y=-80): rrect(c,x-180,y-300,360,600,8); fs(c,h('c0503a'),11); [rrect(c,x+q*84-66,y+k,132,220,8) or fs(c,h('a8402c'),7) for q in (-1,1) for k in (-260,20)]; ell(c,x-140,y+10,18,f=YEL,lw=6)
def bedroom(c): src(c,h('4a3a7a')); c.paint(); c.rectangle(-1300,260,2600,400); fs(c,h('6a4a4a'),9); rrect(c,-60,-420,820,560,14); fs(c,h('0f1438'),22,h('e8e0d0')); rrect(c,-900,60,620,260,20); fs(c,h('8a5a3a'),10); rrect(c,-880,40,600,150,40); fs(c,h('5b8def'),10); rrect(c,-870,-20,190,110,40); fs(c,(1,1,1),9)
def note(c,n,w,myst=0):
    c.save(); c.rotate(-.04); rrect(c,-330,-300,680,640,14); fs(c,(0,0,0,.35),0); rrect(c,-340,-310,680,640,14); fs(c,h('fff6c8'),11); c.rectangle(-340,-310,680,90); fs(c,h('ff7a5a'),8); [line(c,[(-300,y),(300,y)],(.4,.6,.9,.5),5,False) for y in range(-150,320,70)]; [ell(c,x,-318,13,f=h('5a6070'),lw=5) for x in range(-280,300,80)]; txt(c,f'IDEA {n}',0,-264,76,(1,1,1),'a','m',8); W_=w.split('|')
    if myst: txt(c,'?',0,40,380,RED,'a','m',10)
    else: [txt(c,q,0,(-10 if len(W_)>1 else 50)+i*160,min(170,int(170*560/max(1,tw(c,q,170)))),OL) for i,q in enumerate(W_)]
    c.restore()
if __name__=='__main__':
    import cv2
    A,s=surf(2800,2100); c=C.Context(s); src(c,h('8a86b0')); c.paint()
    for i,m in enumerate(('angry','curious','sad','love')): c.save(); c.translate(380+i*690,330); c.scale(.72,.72); rex(c,1.,mood=m,jaw=[.8,0,0,0][i],sit=i==2); c.restore()
    for i,(f,q) in enumerate(((baby,1.),(eleph,.8),(clock,1),(tree,.8),(fridge,.7))): c.save(); c.translate(300+i*550,860); c.scale(q,q); f(c,1.); c.restore()
    for i,f in enumerate((st_night,st_dawn,st_day,kitchen,cupboard,hall,bedroom)): c.save(); c.translate(350+i%4*700,1330+i//4*400); c.scale(.35,.35); c.rectangle(-960,-540,1920,1080); c.clip(); f(c); c.restore()
    cv2.imwrite('/tmp/cast.png',cv2.resize(A[...,:3],(1680,1260),interpolation=cv2.INTER_AREA))
