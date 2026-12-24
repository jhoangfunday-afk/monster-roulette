"""Cast for The 10 Deadliest Animals."""
from beasts import *
import bugs
def tape(c,t=0,**k):
    P=[(-430+i*34,130*math.sin(i*.42-t*1.6)*(1-.25*i/24)+10) for i in range(25)]
    for i in range(24,0,-1): x,y=P[i-1]; w=52-i*.9; a=math.atan2(P[i][1]-y,P[i][0]-x); c.save(); c.translate(x,y); c.rotate(a); rrect(c,-24,-w,46,2*w,12); fs(c,h('fff0dc') if i%2 else h('f0d8c0'),7); c.restore()
    x,y=P[-1]; ell(c,x+14,y,66,60,f=rad(x-10,y-20,90,(1,1,1),h('f4dcc4'),h('d0a890')),lw=8); [eye(c,x+q,y-12,17,h('c0304a'),(.4,0),.25,.5,5,skin=h('f0d8c0')) for q in (-8,38)]; [poly(c,[(x+14+q*17-7,y+22),(x+14+q*17+7,y+22),(x+14+q*17,y+40)]) or fs(c,OL,0) for q in (-1,0,1)]
def scorp(c,t=0,glow_=0,**k):
    A,B=(h('d9a441'),h('8a5a1e')) if not glow_ else (h('6affd8'),h('1fa88a'))
    if glow_: glow(c,0,0,520,(.3,1,.85),.55)
    for s in (0,1):
        for i in range(4): x=-90+i*62; q=16*math.sin(t*6+i+s*2); line(c,[(x,60),(x-34+q,20+s*20),(x-60+q,150)],OL,24); line(c,[(x,60),(x-34+q,20+s*20),(x-60+q,150)],B if s==0 else A,12)
    T=[(-190,20),(-255,-20),(-305,-78),(-325,-150),(-305,-222),(-250,-280),(-175,-305),(-100,-300+14*math.sin(t*3))]
    for i,(x,y) in enumerate(T): ell(c,x,y,50-i*4,44-i*4,f=lin(x,y-40,x,y+40,A,B),lw=8)
    x,y=T[-1]; ell(c,x+40,y+14,38,32,f=A,lw=8); path(c,[(x+66,y),(x+112,y+44),(x+70,y+40)]); fs(c,h('3a1a10') if not glow_ else B,6)
    path(c,[(-190,0),(-60,-54),(110,-52),(190,20),(120,84),(-60,92),(-190,70)]); fs(c,lin(0,-60,0,90,A,B),9); [line(c,[(q,-44),(q-8,80)],B,8) for q in (-120,-50,20)]
    for s in (0,1): yy=-60+s*110; P=[(150,10+s*40),(250,-40+s*130),(330,yy)]; line(c,P,OL,48); line(c,P,A,32); o=.25+.2*math.sin(t*5+s); [path(c,[(330,yy),(370,yy-z*52),(450,yy-z*(16+60*o)),(400,yy-z*6)]) or fs(c,A,8) for z in (-1,1)]
    [eye(c,q,-12,21,h('7a1a10'),(.4,0),.25,.5,5,skin=A) for q in (112,160)]; brow(c,92,-44,128,-30,10); brow(c,146,-30,184,-42,10)
def round_(c,t=0,**k):
    P=[(-360+i*52,90*math.sin(i*.75-t*2)) for i in range(15)]; line(c,P,OL,92); line(c,P,h('ff9fb8'),74); line(c,[(x,y-16) for x,y in P],h('ffd0dc'),20); [line(c,[(x-6,y-26),(x+6,y+28)],h('d9708e'),6) for x,y in P[1:-1]]; x,y=P[-1]; ell(c,x+6,y,54,50,f=h('ff9fb8'),lw=8); [eye(c,x+q,y-12,18,h('5a2a8a'),(.3,0),.3,.55,5,skin=h('ff9fb8')) for q in (-10,34)]; line(c,[(x-8,y+22),(x+14,y+28),(x+36,y+20)],OL,8)
def fly_(c,t=0,big=0,**k):
    f=math.sin(t*40)*.25; col,D=h('d8b888'),h('8a6a4a')
    for s in (-1,1): c.save(); c.translate(0,-50); c.rotate(s*(.75+f)); path(c,[(0,0),(s*34,-150),(0,-290),(s*-50,-150)]); fs(c,(.9,.95,1,.6),6); [line(c,[(0,0),(s*q,-240)],(.5,.5,.6,.7),4) for q in (-16,10)]; c.restore()
    for i in range(3):
        for s in (-1,1): line(c,[(s*40,20+i*26),(s*(150+i*14),-30+i*50),(s*(190+i*10),130+i*40)],OL,15)
    path(c,[(-46,40),(46,40),(34,190),(0,230),(-34,190)]); fs(c,lin(0,40,0,230,col,D),8); [line(c,[(-40,y),(40,y)],D,7) for y in (80,115,150)]; path(c,fur(0,-6,82,74,n=30,amp=.08,t=t)); fs(c,col,8); path(c,fur(0,-110,66,58,n=24,amp=.08,t=t)); fs(c,col,8); [eye(c,s*32,-116,28,h('1a1a24'),(0,.3),.2,.72,5,skin=col) for s in (-1,1)]; line(c,[(0,-70),(0,-10)],OL,13); [line(c,[(s*20,-160),(s*70,-230)],OL,7) for s in (-1,1)]
def kiss(c,t=0,lips=1,**k):
    for i in range(3):
        for s in (-1,1): q=12*math.sin(t*6+i*2+s); line(c,[(s*70,-30+i*70),(s*180,-70+i*80+q),(s*230,20+i*86+q)],OL,20)
    path(c,[(-60,-110),(60,-110),(150,60),(110,210),(0,260),(-110,210),(-150,60)]); fs(c,lin(0,-110,0,260,h('5a3a34'),h('2a1a1c')),9); [path(c,[(s*138,y),(s*108,y+16),(s*128,y+40)],k=20) or fs(c,h('ff7a3a'),4) for s in (-1,1) for y in (30,85,140)]; path(c,[(0,-60),(86,60),(50,200),(0,236),(-50,200),(-86,60)]); fs(c,h('3a2628'),6); line(c,[(0,-50),(0,220)],h('1a1012'),6)
    ell(c,0,-150,66,70,f=h('5a3a34'),lw=9); [eye(c,s*36,-164,26,h('ff7a3a'),(0,.2),.35,.5,5,skin=h('5a3a34')) for s in (-1,1)]; [line(c,[(s*30,-210),(s*80,-280),(s*150,-290)],OL,9) for s in (-1,1)]
    if lips: path(c,[(-40,-116),(-16,-128),(0,-120),(16,-128),(40,-116),(18,-96),(0,-92),(-18,-96)]); fs(c,h('ff3b6a'),6); line(c,[(-34,-114),(0,-110),(34,-114)],h('8a1438'),5)
def dog(c,t=0,mood='happy',tongue=1,**k):
    A,B=h('d9a05a'),h('8a5a30'); tent(c,-170,20,-2.2+.35*math.sin(t*14),150,50,20,t,0,-.4,.1,A,8)
    [rrect(c,x,80,58,150,24) or fs(c,A if i%2 else B,8) for i,x in enumerate((-150,-90,60,116))]; ell(c,-10,40,190,110,f=lin(0,-70,0,150,h('ecc080'),A,B),lw=9); ell(c,20,90,110,52,f=h('fff0d8'),lw=0)
    ell(c,150,-110,130,118,f=lin(0,-230,0,0,h('ecc080'),A),lw=9); ell(c,210,-66,76,60,f=h('fff0d8'),lw=7); ell(c,256,-94,30,23,f=OL,lw=0); ell(c,248,-102,9,6,f=(1,1,1),lw=0)
    for s,x in ((-1,50),(1,214)): path(c,[(50,-190),(76,-214),(70,-120),(30,-50),(4,-70),(14,-140)] if s<0 else [(226,-214),(252,-206),(296,-160),(300,-120),(272,-128),(240,-170)]); fs(c,B,8)
    if mood=='happy': [eye(c,x,-134,24,h('5a3a1a'),(.2,.1),0,.7,5) for x in (120,184)]
    elif mood=='sad': [eye(c,x,-134,24,h('5a3a1a'),(0,.4),.25,.75,5,skin=A) for x in (120,184)]; brow(c,92,-168,140,-184,10); brow(c,170,-184,214,-168,10)
    line(c,[(170,-46),(216,-30),(262,-50)],OL,9)
    if tongue: path(c,[(196,-36),(240,-38),(238,16+8*math.sin(t*12)),(216,28+8*math.sin(t*12)),(198,14)]); fs(c,h('ff7a9a'),7)
def cobra(c,t=0,jaw=.5,**k):
    A,B=h('b8863a'),h('6a4a1e'); 
    for y,rx in ((200,280),(140,220)): ell(c,0,y,rx,56,f=lin(0,y-50,0,y+50,A,B),lw=9); [ell(c,q*rx*.3,y+8,20,14,f=B,lw=0) for q in (-2,-1,0,1,2)]
    s=16*math.sin(t*2); path(c,[(-60,130),(-50+s,0),(-150+s,-90),(-150+s,-220),(-60+s,-300),(60+s,-300),(150+s,-220),(150+s,-90),(50+s,0),(60,130)]); fs(c,lin(-150,0,150,0,B,A,h('d8a858'),A,B),10); [line(c,[(-46+s*.9,y),(46+s*.9,y)],h('fff0c0'),15) for y in range(-140,120,42)]
    ell(c,s,-250,92,76,f=h('d8a858'),lw=9); [eye(c,s+q*42,-268,25,h('ff3a1a'),(0,.2),.2,.4,5,skin=h('d8a858'),slit=True) for q in (-1,1)]; brow(c,s-80,-310,s-20,-288,13); brow(c,s+80,-310,s+20,-288,13)
    if jaw>.1: path(c,[(s-46,-218),(s+46,-218),(s+34,-218+70*jaw),(s-34,-218+70*jaw)]); fs(c,h('7a1428'),7); [poly(c,[(s+q*28-8,-216),(s+q*28+8,-216),(s+q*28,-176)]) or fs(c,(1,1,1),3) for q in (-1,1)]
    y=-218+60*jaw; line(c,[(s,y),(s,y+46)],h('ff3a5a'),8); [line(c,[(s,y+46),(s+q*18,y+70)],h('ff3a5a'),6) for q in (-1,1)]
def guy(c,t=0,shirt='3f7fe0',mood='happy',hair='5a3222',skin='f1c39b',**k):
    S=h(skin); [line(c,[(s*34,110),(s*38,220)],OL,56) or line(c,[(s*34,110),(s*38,220)],h('3a4060'),38) or ell(c,s*46,232,46,20,f=h('2a2430'),lw=6) for s in (-1,1)]; rrect(c,-88,-60,176,190,46); fs(c,h(shirt),9)
    for s in (-1,1): a=.9+.12*math.sin(t*3+s); x,y=s*(84+math.cos(a)*110),-26+math.sin(a)*110; line(c,[(s*80,-26),(x,y)],OL,48); line(c,[(s*80,-26),(x,y)],h(shirt),31); ell(c,x,y,24,f=S,lw=6)
    ell(c,0,-150,104,108,f=S,lw=9); path(c,[(-106,-150),(-100,-240),(-30,-276),(50,-272),(104,-226),(106,-150),(70,-206),(0,-216),(-66,-200)]); fs(c,h(hair),8); [eye(c,s*38,-148,24,h('4a7ac0'),(0,0),0,.55,5) for s in (-1,1)]
    line(c,[(-34,-96),(0,-80),(34,-96)],OL,9) if mood=='happy' else line(c,[(-30,-84),(0,-92),(30,-84)],OL,9) if mood=='sad' else ell(c,0,-88,17,21,f=h('6a1428'),lw=6)
def mosq(c,t=0,sil=0,full=0.,**k):
    f=math.sin(t*46)*.22; A,B=h('5a5a78'),h('2a2a40')
    for s in (-1,1): c.save(); c.translate(-10,-70); c.rotate(-.5+s*(.42+f)); path(c,[(0,0),(-60,-180),(-20,-370),(50,-190)]); fs(c,(.85,.93,1,.55),6); line(c,[(0,0),(-10,-320)],(.5,.55,.7,.7),5); c.restore()
    for i in range(3):
        for s in (0,1): x=-40+i*50; q=8*math.sin(t*5+i+s); P=[(x,20),(x-70+i*70-s*26,-50+q),(x-150+i*110-s*30,210)]; line(c,P,OL,15); [ell(c,lerp(P[1][0],P[2][0],u),lerp(P[1][1],P[2][1],u),9,f=(1,1,1),lw=3) for u in (.3,.65)]
    path(c,[(-50,-20),(-170,10),(-330,80),(-350,130),(-300,140),(-150,100+60*full),(-40,50)]); fs(c,lin(0,-20,0,150,A if full<.3 else h('d0405a'),B if full<.3 else h('7a1428')),9); [line(c,[(-110-i*62,-2+i*24),(-120-i*60,86+i*16+30*full)],(1,1,1,.85),11) for i in range(4)]
    ell(c,0,-14,96,80,f=lin(0,-90,0,60,h('7a7a9a'),A,B),lw=9); [line(c,[(-30+i*26,-80),(-34+i*26,-40)],(1,1,1,.8),8) for i in range(3)]; line(c,[(150,30),(230,110),(290,200)],OL,17); line(c,[(150,30),(230,110),(290,200)],h('9a9ab8'),7); ell(c,120,-20,70,64,f=A,lw=9); [eye(c,q,-34,30,h('e0304a'),(.3,.2),.25,.5,6,skin=A) for q in (100,154)]; brow(c,70,-76,112,-62,11); brow(c,142,-62,190,-72,11); [line(c,[(130+q*20,-78),(180+q*50,-150)],OL,8) for q in (0,1)]
def lion(c,t=0,mood='grr',**k):
    [path(c,fur(0,0,200,196,n=22,amp=.12,t=t)) or fs(c,h('a8541e'),10)]; ell(c,0,10,134,128,f=h('f2b850'),lw=9); [ell(c,s*118,-116,40,f=h('f2b850'),lw=8) for s in (-1,1)]; [eye(c,s*50,-20,27,h('8a5a1a'),(0,.1),.25,.45,5,skin=h('f2b850')) for s in (-1,1)]; brow(c,-88,-62,-26,-46,12); brow(c,88,-62,26,-46,12); ell(c,0,58,62,42,f=h('fff0d0'),lw=6); poly(c,[(-22,30),(22,30),(0,52)]); fs(c,OL,4); line(c,[(-30,82),(0,70),(30,82)],OL,8)
def bear(c,t=0,**k):
    A=h('7a4e2c'); [ell(c,s*112,-112,50,f=A,lw=9) or ell(c,s*112,-112,24,f=h('c08a60'),lw=0) for s in (-1,1)]; ell(c,0,0,160,148,f=A,lw=9); ell(c,0,56,80,62,f=h('d8a878'),lw=7); ell(c,0,30,30,20,f=OL,lw=0); line(c,[(-36,84),(0,70),(36,84)],OL,8); [eye(c,s*60,-34,24,h('3a2010'),(0,.1),.3,.55,5,skin=A) for s in (-1,1)]; brow(c,-96,-78,-34,-60,12); brow(c,96,-78,34,-60,12)
def wolf(c,t=0,**k):
    A=h('8a94a8'); [poly(c,[(s*50,-110),(s*140,-210),(s*150,-50)]) or fs(c,A,9) for s in (-1,1)]; path(c,[(-160,-40),(-100,-130),(100,-130),(160,-40),(110,60),(40,150),(-40,150),(-110,60)]); fs(c,A,9); path(c,[(-60,20),(60,20),(40,136),(-40,136)]); fs(c,h('e8ecf4'),6); ell(c,0,56,28,20,f=OL,lw=0); line(c,[(-34,112),(0,96),(34,112)],OL,8); [eye(c,s*66,-30,24,h('ffc928'),(0,.1),.35,.4,5,skin=A) for s in (-1,1)]; brow(c,-108,-74,-40,-52,12); brow(c,108,-74,40,-52,12)
def hippo(c,t=0,**k):
    A=h('9a86a8'); [ell(c,s*100,-140,34,f=A,lw=8) for s in (-1,1)]; ell(c,0,-60,150,120,f=A,lw=9); ell(c,0,70,190,120,f=h('b09cbc'),lw=9); [ell(c,s*70,20,18,13,f=h('4a3a5a'),lw=0) for s in (-1,1)]; [eye(c,s*58,-90,25,h('5a3a2a'),(0,.1),.35,.5,5,skin=A) for s in (-1,1)]; line(c,[(-110,100),(0,118),(110,100)],OL,10); [rrect(c,s*60-14,100,28,44,6) or fs(c,(1,1,.92),6) for s in (-1,1)]
CASTK=dict(tape=tape,scorp=scorp,round=round_,sand=fly_,kiss=kiss,snail=bugs.snail,dog=dog,cobra=cobra,guy=guy,mosq=mosq)
if __name__=='__main__':
    import cv2
    A,s=surf(2700,2200); c=C.Context(s); src(c,h('8ac0a0')); c.paint()
    for i,f in enumerate(list(CASTK.values())+[lion,hippo]): c.save(); c.translate(360+i%4*660,380+i//4*730); c.scale(.8,.8); f(c,1.1); c.restore()
    s.flush(); cv2.imwrite('/tmp/cast.png',cv2.resize(A[...,:3],(1620,1320),interpolation=cv2.INTER_AREA))
