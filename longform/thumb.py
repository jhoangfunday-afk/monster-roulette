import cv2
from explain import *; import deep
def A_():
    G=G_(); G.begin(1.25); c=G.c; G.bg(1900,0,0); c.save(); c.translate(330,40); c.scale(-2.05,2.05); angler(c,1.25,mouth=1.,look=(.8,.6)); c.restore()
    G.put(sub,-640,250,.88,mood='scared',light=.6,look=(.8,-.1)); 
    txt(c,'IT\'S REAL',-480,-330,270,h('ffe23e'),'a','m',26); G.s.flush(); cv2.imwrite(f'{OUT}/thumb_A.jpg',cv2.resize(G.A[...,:3],(1280,720),interpolation=cv2.INTER_AREA),[1,93])
def B_():
    G=G_(); G.STOPS=[(a,b,c,d,e*(1.12 if a=='dumbo' else 1.32)) for a,b,c,d,e in deep.STOPS]; G.begin(1.3); c=G.c; G.load(np.full((H,W,4),255,np.uint8))
    for n,i in enumerate((0,1,4,5,7,8,6,9)): 
        x=-705+(n%4)*470; y=-130+(n//4)*440; G.tile(i,x,y,410,dark=(n==7))
    txt(c,'EVERY DEEP SEA MONSTER',0,-440,150,OL,'a','m',0); G.s.flush(); cv2.imwrite(f'{OUT}/thumb_B.jpg',cv2.resize(G.A[...,:3],(1280,720),interpolation=cv2.INTER_AREA),[1,93])
A_(); B_()
