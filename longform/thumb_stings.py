"""Thumbnail: Mo covered in stings, one hornet, two words."""
from stings import *
def draw(G,c):
    src(c,rad(-250,40,1300,h('fff06a'),h('ff9a1a'),h('d8231a'))); c.paint()
    for i in range(30): a=i*.2094; c.new_path(); c.move_to(-420,80); c.arc(-420,80,1800,a,a+.1); c.close_path(); src(c,(1,1,1,.16)); c.fill()
    c.save(); c.translate(-470,110); c.scale(2.25,2.25); mos(c,1.2,n=10,mood='scared',look=(.7,0),feet=False); c.restore()
    c.save(); c.translate(560,230); c.scale(-1.25,1.25); c.rotate(.12); hornet(c,1.2); c.restore()
    for s,y,sz,col in (('MAXIMUM',-360,230,(1,1,1)),('OW',-55,370,h('ffe23e'))): txt(c,s,420,y,sz,col,'a','m',30)
G=G_(); G.begin(1.2); draw(G,G.c); G.s.flush(); im=cv2.resize(G.A[...,:3],(1280,720),interpolation=cv2.INTER_AREA)
cv2.imwrite('/home/claude/stings/thumb.jpg',im,[1,94]); sm=cv2.resize(im,(168,95),interpolation=cv2.INTER_AREA); big_=cv2.resize(im,(900,506)); o=np.full((616,900,3),30,np.uint8); o[:506]=big_; o[510:605,20:188]=sm; cv2.imwrite('/tmp/th.jpg',o)
