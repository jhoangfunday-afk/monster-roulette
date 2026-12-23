"""Click-focused thumbnails: one huge subject, one weird true fact, words a stranger understands."""
import cv2,numpy as np
from prehistoric import *
import sea,bugs
EP.update(globals()); EP.pop('LAB',None); O='/home/claude/prehist/'
def words(c,L):
    for s,x,y,sz,col in L: txt(c,s,x,y,sz,col,'a','m',30)
def save(f,n):
    G=G_(); G.begin(1.2); f(G,G.c); G.s.flush(); im=cv2.resize(G.A[...,:3],(1280,720),interpolation=cv2.INTER_AREA); cv2.imwrite(f'{O}{n}.jpg',im,[1,94]); return im
def deep(G,c):
    src(c,rad(250,60,1300,h('2fd0e8'),h('0f6fb8'),h('07264f'))); c.paint()
    for i in range(16): r=random.Random(i); ell(c,r.uniform(-950,950),r.uniform(-500,500),r.uniform(8,30),f=(1,1,1,.12),lw=4,ol=(1,1,1,.35))
    B=h('8a5632')
    path(c,[(-1050,60),(-500,-20),(60,40),(560,120),(850,250),(900,330),(840,420),(500,500),(-200,620),(-1050,640)]); fs(c,lin(0,0,0,560,h('a86a3e'),B,h('4a2a18')),20)
    [c.new_path() or c.arc(-820+i%7*150+(i//7%2)*75,230+i//7*105,62,.25,2.9) or (src(c,h('5a3420')),c.set_line_width(9),c.stroke()) for i in range(21)]
    path(c,[(-190,70),(-150,-190),(60,-330),(330,-330),(560,-190),(650,40),(640,190),(300,130)]); src(c,(.75,.95,1,.40)); c.fill_preserve(); src(c,(.93,1,1)); c.set_line_width(17); c.stroke()
    for x in (90,360): glow(c,x,-110,270,(.3,1,.35),.55); rrect(c,x-88,-90,176,230,40); fs(c,lin(x-88,0,x+88,0,(1,1,1),h('9fb0bc')),15); ell(c,x,-110,120,104,f=rad(x-30,-150,150,h('d8ff9a'),h('4fe04a'),h('168a2a')),lw=16); ell(c,x,-128,46,42,f=(.02,.08,.03),lw=0); ell(c,x-42,-158,20,f=(1,1,1),lw=0)
    line(c,[(-70,-130),(10,-230),(130,-285)],(1,1,1,.9),24); path(c,[(640,370),(760,350),(860,385)],False); src(c,OL); c.set_line_width(18); c.stroke(); ell(c,735,270,22,f=h('3a2214'),lw=8)
    words(c,[('SEE-THROUGH',-470,-420,178,(1,1,1)),('HEAD?!',-610,-215,230,h('ffe23e'))])
def folk(G,c):
    src(c,lin(0,-540,0,540,h('3a1a78'),h('8a2f9a'),h('ff7a5a'))); c.paint(); stars(c,70,3,950); glow(c,430,-120,700,(1,.9,.6),.6); ell(c,430,-120,390,f=rad(330,-220,560,h('fffbe0'),h('ffe9a0'),h('ffc95a')),lw=0); [ell(c,x,y,q,q*.8,f=(.8,.6,.3,.25),lw=0) for x,y,q in ((250,-260,50),(620,40,70),(640,-280,40))]
    K=h('0c0716')
    path(c,[(-1100,380),(-300,340),(400,360),(1100,330),(1100,700),(-1100,700)]); fs(c,K,0)
    path(c,[(560,-40),(690,-60),(790,60),(780,230),(680,290),(560,240)]); fs(c,K,0)
    path(c,[(330,-110),(540,-110),(590,120),(560,400),(480,400),(450,170),(410,400),(330,400),(290,120)],k=9); fs(c,K,0); line(c,[(560,-60),(620,40),(590,-20)],K,50); line(c,[(320,-60),(210,80),(120,190)],K,46); [line(c,[(120,190),(120+dx,190+dy)],K,15,False) for dx,dy in ((-70,30),(-60,70),(-20,90),(20,80))]
    ell(c,435,-200,92,112,f=K,lw=0); ell(c,435,-275,250,34,f=K,lw=0); path(c,[(320,-275),(345,-410),(525,-410),(550,-275)],k=12); fs(c,K,0)
    for s in (-1,1): glow(c,435+s*38,-205,90,(1,.15,.05),.9); ell(c,435+s*38,-205,21,15,f=h('ff3b1f'),lw=0); ell(c,435+s*38,-205,8,f=h('ffe23e'),lw=0)
    c.save(); c.translate(-420,400); c.scale(1.35,1.35); glow(c,95,-90,200,(1,.8,.3),.7); [line(c,[(s*22,-60),(s*24,0)],OL,44) or line(c,[(s*22,-60),(s*24,0)],h('2f4fb8'),30) for s in (-1,1)]; rrect(c,-56,-170,112,124,30); fs(c,h('ffb02e'),10); line(c,[(44,-140),(96,-110)],OL,36); line(c,[(44,-140),(96,-110)],h('ffb02e'),22); rrect(c,76,-104,40,54,8); fs(c,h('fff0a0'),8); ell(c,0,-235,72,f=h('f1c39b'),lw=10); path(c,[(-72,-240),(-60,-310),(10,-326),(70,-290),(72,-236),(20,-272)]); fs(c,h('5a3222'),8); [ell(c,-26+s*24,-232,19,f=(1,1,1),lw=6) or ell(c,-34+s*24,-232,8,f=OL,lw=0) for s in (-1,1)]; ell(c,-26,-192,12,15,f=h('6a1428'),lw=5); c.restore()
    words(c,[('CAN YOU',-600,-415,200,(1,1,1)),('HEAR HIM?',-505,-195,200,h('ffe23e'))])
def para(G,c):
    src(c,rad(300,0,1200,h('d8ff5a'),h('5fc83a'),h('1a6a3a'))); c.paint(); r=random.Random(3); [ell(c,r.uniform(-950,950),r.uniform(-520,520),r.uniform(20,80),f=(1,1,1,.10),lw=0) for _ in range(18)]
    R_=lin(0,-200,0,450,h('e0603a'),h('a8321f'),h('5a1812'))
    path(c,[(-1100,330),(-700,120),(-330,170),(-180,330),(-260,540),(-1100,640)]); fs(c,R_,20)
    for a in (-.35,.25): line(c,[(520,-40),(700,-190+a*160),(900,-150+a*330)],OL,42); line(c,[(520,-40),(700,-190+a*160),(900,-150+a*330)],h('8a2a1a'),22)
    line(c,[(250,-120),(225,-260),(300,-390)],OL,92); line(c,[(250,-120),(225,-260),(300,-390)],h('f4e8c8'),64); ell(c,320,-405,120,96,f=lin(0,-500,0,-310,h('ffc05a'),h('e07a1f')),lw=18,rot=-.4); [ell(c,320+dx,-405+dy,12,f=h('fff0c0'),lw=0) for dx,dy in ((-60,10),(-20,-40),(30,-55),(-10,20),(45,0),(20,45),(75,-30))]
    path(c,[(-240,300),(-200,20),(40,-150),(360,-160),(620,-10),(680,200),(560,400),(240,500),(-80,470)]); fs(c,R_,22)
    path(c,[(560,250),(800,250),(890,370),(800,470),(790,370),(680,350)]); fs(c,h('5a1812'),16); path(c,[(500,370),(700,420),(740,530),(620,560),(600,470),(480,460)]); fs(c,h('5a1812'),16)
    for x,y,q in ((60,150,165),(420,130,150)): ell(c,x,y,q,f=(1,1,1),lw=20); line(c,[(x+math.cos(a*.35)*q*.82*a/52,y+math.sin(a*.35)*q*.82*a/52) for a in range(53)],h('8b2fe0'),22)
    words(c,[('ZOMBIE',-560,-400,235,(1,1,1)),('ANT?!',-630,-160,250,h('ff3b3b'))])
if __name__=='__main__':
    I=[save(folk,'v2_folklore'),save(deep,'v2_deepsea'),save(para,'v2_parasites')]+[cv2.imread(O+'new_A.jpg')]
    sm=np.full((130,2560,3),18,np.uint8)
    for k,im in enumerate(I): sm[18:113,40+k*220:208+k*220]=cv2.resize(im,(168,95),interpolation=cv2.INTER_AREA)
    cv2.imwrite('/tmp/t.jpg',np.vstack([np.hstack(I[:2]),np.hstack(I[2:]),sm]))
