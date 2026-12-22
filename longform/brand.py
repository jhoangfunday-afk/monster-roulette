import math,random,cv2,numpy as np
from vec import *
def rays(c,cx,cy,R,n,a,b,off=0):
    for i in range(n):
        q=2*math.pi*i/n+off; c.new_path(); c.move_to(cx,cy); c.arc(cx,cy,R,q,q+math.pi/n); c.close_path(); src(c,a if i%2==0 else b); c.fill()
def pfp(sz=1024):
    A,s=surf(sz,sz); c=C.Context(s); c.scale(sz/1000,sz/1000)
    src(c,rad(500,480,760,h('ffd23e'),h('ff8a1e'),h('e8431f'))); c.paint()
    for i in range(18):
        q=2*math.pi*i/18; c.new_path(); c.move_to(500,520); c.arc(500,520,900,q,q+math.pi/18); c.close_path(); src(c,(1,1,.8,.16)); c.fill()
    ell(c,500,560,372,360,f=(.25,.05,.1,.25),lw=0)
    c.save(); c.translate(500,600); c.scale(1.72,1.72); mo(c,1.0,'happy',(.12,-.05),arms=False,feet=False,talk=.75); c.restore()
    cv2.imwrite('/home/claude/deep/pfp.png',A[...,:3]); return A
def banner():
    from sea import angler,vampire,dumbo,goblin,gulper,sub,barreleye,snailfish,jelly
    W,H=2560,1440; A,s=surf(W,H); c=C.Context(s); src(c,lin(0,0,0,H,h('6d38d8'),h('3b1f9c'),h('140b3d'))); c.paint()
    for i in range(26):
        q=2*math.pi*i/26; c.new_path(); c.move_to(1280,720); c.arc(1280,720,1700,q,q+math.pi/26); c.close_path(); src(c,(1,1,1,.055)); c.fill()
    src(c,rad(1280,720,900,(.75,.5,1,.55),(.4,.2,.9,0.))); c.paint()
    r=random.Random(3)
    for _ in range(90): ell(c,r.uniform(0,W),r.uniform(0,H),r.uniform(2,8),f=(1,1,1,.25),lw=0)
    def put(f,x,y,z,face=1,**q): c.save(); c.translate(x,y); c.scale(z*face,z); f(c,1.3,**q); c.restore()
    put(goblin,560,270,.8,jaw=.9); put(gulper,2080,250,.72,-1,k=1); put(barreleye,560,1190,.85); put(snailfish,2030,1200,.85,-1); put(jelly,1280,220,1.3); put(sub,1240,1215,.85,mood='wow')
    put(vampire,215,700,.92); put(angler,2315,740,.9,-1,mouth=.8)
    put(mo,755,752,.86,mood='happy',look=(.35,0),talk=.6,feet=False)
    txt(c,'MONSTER',1450,628,186,h('ffd23e'),'a','m',17); txt(c,'EXPLAINS',1450,782,136,(1,1,1),'a','m',14); 
    txt(c,"The world's weirdest things, made simple",1450,890,38,h('d9ff5e'),'p','m',6)
    cv2.imwrite('/home/claude/deep/banner.png',A[...,:3]); g=A[...,:3].copy(); cv2.rectangle(g,(507,508),(2053,931),(0,255,255),4); cv2.rectangle(g,(0,508),(2560,931),(0,255,0),3); cv2.imwrite('/tmp/bn.png',cv2.resize(g,(1280,720),interpolation=cv2.INTER_AREA))
if __name__=='__main__':
    banner(); a=pfp(); m=[cv2.resize(a[...,:3],(k,k),interpolation=cv2.INTER_AREA) for k in (500,160,88,48)]
    f=np.full((520,1700,3),255,np.uint8); x=10
    for q in m: k=q.shape[0]; mk=np.zeros((k,k),np.uint8); cv2.circle(mk,(k//2,k//2),k//2,255,-1); f[10:10+k,x:x+k][mk>0]=q[mk>0]; x+=k+20
    A,s=surf(1700,520); A[...]=255; c=C.Context(s)
    for i,md in enumerate(['happy','wow','scared','laugh','yuck','smug','love']): c.save(); c.translate(140+i*235,280); c.scale(.52,.52); mo(c,1+i*.3,md,(.3,0)); c.restore()
    cv2.imwrite('/tmp/b.png',np.vstack([f,A[...,:3]]))
