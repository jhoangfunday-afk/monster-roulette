import cv2
from parasites import *
EP.update(globals())
def T1():
    G=G_(); G.begin(1.2); G.place('forest_t',forest,0); c=G.c; glow(c,300,-60,800,(.6,1,.4),.35); c.save(); c.translate(20,150); c.scale(1.9,1.9); c.rotate(-.04); ant(c,1.2,hyp=1,stalk=0,walk=0); c.restore()
    c.save(); c.translate(330,-20); c.rotate(.12); P=[(0,0),(-10,-140),(24,-280)]; line(c,P,OL,58); line(c,P,h('e9dcb8'),36); ell(c,28,-320,74,98,f=lin(0,-420,0,-220,h('ffb35c'),h('d0562a')),lw=11); [ell(c,-6+k%3*32,-370+k//3*44,10,f=h('ffe9c0'),lw=0) for k in range(9)]; c.restore()
    G.put(mo,-740,330,.72,mood='scared',look=(.8,-.4)); txt(c,'NOT IN',-560,-370,200,(1,1,1),'a','m',24); txt(c,'CONTROL',-500,-160,230,h('ffe23e'),'a','m',26); G.s.flush(); cv2.imwrite('/home/claude/para/thumb_A.jpg',cv2.resize(G.A[...,:3],(1280,720),interpolation=cv2.INTER_AREA),[1,93])
T1()
