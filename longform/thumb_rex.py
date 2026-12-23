import cv2
from rexnight import *
from thumbs_v2 import words
EP.update(globals()); EP.pop('LAB',None)
G=G_(); G.begin(1.2); c=G.c; src(c,rad(-300,100,1300,h('ffd98a'),h('ff9a4a'),h('a8402a'))); c.paint()
c.rectangle(-1000,300,2000,300); fs(c,h('8a4a2a'),14)
path(c,[(-60,330),(40,150),(-70,20),(60,-140),(-20,-330),(120,-430),(90,-600),(1100,-600),(1100,330)],k=16); fs(c,lin(0,-540,0,330,h('1a2060'),h('3a2f8a')),18); [ell(c,x,y,5,f=(1,1,1),lw=0) for x,y in ((250,-480),(420,-500),(900,-490),(820,-400))]
c.save(); c.translate(690,40); c.scale(-3.0,3.0); rhead(c,1.2,1.0,'angry',(.5,.5)); c.restore()
[rrect(c,x,y,110,60,8) or fs(c,h('c8553a'),9) for x,y in ((-110,330),(20,350),(-30,290),(150,340),(260,360))]
F(G,mo,-680,190,1.15,mood='scared',look=(.9,-.4)); F(G,gary,-420,240,.75)
words(c,[("DON'T",-660,-405,225,(1,1,1)),('MOVE!',-600,-170,255,h('ffe23e'))])
G.s.flush(); im=cv2.resize(G.A[...,:3],(1280,720),interpolation=cv2.INTER_AREA); cv2.imwrite('/home/claude/rex/thumb_A.jpg',im,[1,94]); im[600:695,1090:1258]=cv2.resize(im,(168,95),interpolation=cv2.INTER_AREA); cv2.imwrite('/tmp/th.jpg',im)
