import cv2
from prehistoric import *
EP.update(globals()); EP.pop('LAB',None)
G=G_(); G.begin(1.2); G.place('b_cret',b_cret,0); c=G.c; src(c,(.12,.02,.10,.45)); c.paint(); glow(c,250,-60,800,(1,.6,.2),.6)
F(G,trex,-160,330,2.35,jaw=1.15); F(G,gary,590,-72,.80,rot=1.35)
txt(c,'NOT',-640,-330,250,(1,1,1),'a','m',28); txt(c,'GARY!',-590,-50,270,YEL,'a','m',30)
G.s.flush(); cv2.imwrite('/home/claude/prehist/thumb_A.jpg',cv2.resize(G.A[...,:3],(1280,720),interpolation=cv2.INTER_AREA),[1,93])
