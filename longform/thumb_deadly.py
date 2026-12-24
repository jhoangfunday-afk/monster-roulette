"""Thumbnail: one snail, three words."""
from deadliest import *
import thumbs_v2 as T
def A(G,c):
    src(c,rad(200,0,1300,h('fff06a'),h('ffb02a'),h('f0601a'))); c.paint(); [ (c.new_path(),c.move_to(330,60),c.arc(330,60,1600,a,a+.1),c.close_path(),src(c,(1,1,1,.2)),c.fill()) for a in [i*.2094 for i in range(30)]]
    c.save(); c.translate(310,215); c.scale(1.78,1.78); bugs.snail(c,1.2); c.restore()
    for x,q in ((584,1),(880,-1)): y=-105; poly(c,[(x-q*92,y-104),(x+q*80,y-34),(x+q*74,y+6),(x-q*98,y-62)]); fs(c,OL,0)
    T.words(c,[('DEADLIER',-520,-370,250,(1,1,1)),('THAN',-660,-110,210,(1,1,1)),('SHARKS',-545,160,270,h('ff2a2a'))])
def B(G,c):
    src(c,rad(0,0,1300,h('8ff0ff'),h('1f9fe0'),h('0a4a90'))); c.paint()
    c.save(); c.translate(330,190); c.scale(1.9,1.9); bugs.snail(c,1.2); c.restore()
    c.save(); c.translate(-560,250); c.scale(-.8,.8); shark(c,1.2,jaw=.2); c.restore()
    T.words(c,[('14,000',-430,-340,300,h('ffe23e')),('A YEAR',-470,-90,170,(1,1,1))])
import os; T.O='/home/claude/deadly/'
T.save(A,'thumb_A'); T.save(B,'thumb_B')
ims=[cv2.imread(f'/home/claude/deadly/thumb_{k}.jpg') for k in 'AB']; big_=np.hstack([cv2.resize(i,(900,506)) for i in ims]); sm=np.full((110,1800,3),30,np.uint8); [sm.__setitem__((slice(5,100),slice(20+k*900,188+k*900)),cv2.resize(i,(168,95),interpolation=cv2.INTER_AREA)) for k,i in enumerate(ims)]; cv2.imwrite('/tmp/th.jpg',np.vstack([big_,sm]))
