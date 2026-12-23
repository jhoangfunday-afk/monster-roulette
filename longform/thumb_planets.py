import cv2
from planets import *
EP.update(globals())
G=G_(); G.begin(1.2); G.place('space',g_space,0); c=G.c; glow(c,520,-20,900,(1,.6,.15),.7); path(c,[(-1300,700),(-1300,390),(-600,330),(0,372),(600,330),(1300,390),(1300,700)]); fs(c,lin(0,330,0,540,h('c9742e'),h('6a3010')),12); P(G,'venus',560,-70,430,'evil')
G.put(gary,-80,190,1.42,soot=1); txt(c,"DON'T",-630,-330,240,(1,1,1),'a','m',26); txt(c,'LAND',-630,-70,270,h('ffe23e'),'a','m',28) 
G.s.flush(); cv2.imwrite('/home/claude/plan/thumb_A.jpg',cv2.resize(G.A[...,:3],(1280,720),interpolation=cv2.INTER_AREA),[1,93])
