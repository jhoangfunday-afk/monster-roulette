import cv2,numpy as np
from prehistoric import *
EP.update(globals()); EP.pop('LAB',None)
def words(c,L):
    for s,x,y,sz,col in L: txt(c,s,x,y,sz,col,'a','m',30)
def rays(c,a,b,x=300,y=0):
    src(c,rad(x,y,1300,h(a),h(b))); c.paint()
    for i in range(26): q=6.283*i/26; c.new_path(); c.move_to(x,y); c.arc(x,y,1800,q,q+.12); c.close_path(); src(c,(1,1,1,.10)); c.fill()
def save(f,n):
    G=G_(); G.begin(1.2); f(G,G.c); G.s.flush(); im=cv2.resize(G.A[...,:3],(1280,720),interpolation=cv2.INTER_AREA); cv2.imwrite(f'/home/claude/prehist/{n}.jpg',im,[1,94]); return im
def A(G,c):   # tiny T. rex, something enormous behind it
    src(c,lin(0,-540,0,540,h('3fd0e8'),h('b8f4f0'))); c.paint()
    for i in range(5): ell(c,330,-240,1010-i*26,640-i*22,f=(.02,.05,.13,.42),lw=0)
    for s in (0,): glow(c,480,-160,430,(1,.75,.1),.7); ell(c,440,-170,235,f=h('ffcf2e'),lw=20); ell(c,380,-140,128,f=h('a85a10'),lw=0); ell(c,376,-134,100,f=(.03,.02,.05),lw=0); ell(c,425,-205,36,f=(1,1,1),lw=0)
    path(c,[(-1100,330),(-400,350),(300,335),(1100,350),(1100,700),(-1100,700)]); fs(c,lin(0,330,0,540,h('8fd84a'),h('3f8a2a')),16)
    F(G,trex,-430,300,.68,jaw=1.1); [line(c,[(x,y),(x+dx,y+dy)],(1,1,1),13,False) for x,y,dx,dy in ((-190,60,40,-40),(-170,110,56,-10),(-240,30,14,-52))]
    words(c,[('BIGGER THAN',-430,-400,190,(1,1,1)),('T. REX?!',-500,-190,230,h('ffe23e'))])
def B(G,c):   # snake round a bus
    rays(c,'ffe45a','ff7a1f',250,60)
    def body(P,w,sp=1):
        line(c,P,OL,w+26); line(c,P,h('5f9a2f'),w); line(c,[(x,y-w*.2) for x,y in P],h('8fc84a'),w*.35)
        [ell(c,x,y+4,w*.2,w*.15,f=h('274a16'),lw=0) for x,y in P[1:-1]] if sp else 0
    body([(1050,-120),(860,-250),(640,-190),(560,60),(640,330)],150)
    bus(c,250,190,1.65)
    body([(-20,-120),(-130,40),(-90,250),(40,400)],150); body([(470,-160),(380,30),(430,250),(560,400)],150)
    body([(560,400),(300,455),(40,400)],150,0); body([(-20,-120),(80,-240),(240,-290),(400,-240),(470,-160)],150,0)
    c.save(); c.translate(-230,130); c.scale(-2.15,2.15); path(c,[(-70,20),(-60,60),(60,90),(170,80),(180,50),(60,30)]); fs(c,h('d8e09a'),9); path(c,[(-20,30),(60,40),(168,54),(60,72)]); fs(c,h('d0304a'),0); path(c,[(-90,40),(-70,-50),(20,-82),(120,-62),(200,-10),(196,30),(80,30)]); fs(c,h('7ab83a'),9); tth(c,70,28,186,28,4,30,.45); eye(c,66,-30,27,h('ffcf3a'),(.4,0),.25,.5,7,skin=h('7ab83a'),slit=True); brow(c,30,-76,108,-48,15); c.restore()
    words(c,[('LONGER THAN',-440,-425,175,(1,1,1)),('A BUS?!',-590,-235,200,h('ff3b3b'))])
def Cc(G,c):   # millipede and person
    rays(c,'c8ff6a','1f8a4a',200,0)
    path(c,[(-1100,380),(0,350),(1100,380),(1100,700),(-1100,700)]); fs(c,lin(0,350,0,540,h('3f7a34'),h('1f4a22')),16)
    F(G,arthro,120,150,2.05,jaw=0)
    c.save(); c.translate(-640,470); c.scale(1.55,1.55); ell(c,0,-250,46,f=h('f1c39b'),lw=9); path(c,[(-46,-258),(-40,-306),(20,-312),(48,-262),(10,-280)]); fs(c,h('5a3222'),7); [ell(c,s*16,-250,8,f=OL,lw=0) for s in (-1,1)]; ell(c,0,-224,12,16,f=h('6a1428'),lw=0); rrect(c,-52,-200,104,120,24); fs(c,h('ff3b5b'),9); [line(c,[(s*50,-180),(s*92,-262)],OL,34) or line(c,[(s*50,-180),(s*92,-262)],h('ff3b5b'),20) for s in (-1,1)]; [rrect(c,s*26-19,-86,38,86,10) or fs(c,h('2f4fb8'),8) for s in (-1,1)]; c.restore()
    words(c,[('FOUND IN',250,-400,200,(1,1,1)),('ENGLAND',250,-195,240,h('ffe23e'))])
I=[save(A,'new_A'),save(B,'new_B')]
old=cv2.imread('/home/claude/prehist/thumb_A.jpg')
big=np.hstack(I); sm=np.full((150,2560,3),18,np.uint8)
for k,im in enumerate(I+[old]): sm[20:20+95,60+k*200:60+k*200+168]=cv2.resize(im,(168,95),interpolation=cv2.INTER_AREA)
cv2.imwrite('/tmp/t.jpg',np.vstack([big,sm]))
