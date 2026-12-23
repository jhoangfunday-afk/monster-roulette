"""Vector drawing helpers (cairo) + Mo, the Mo Knows Weird mascot. Everything is drawn live, so it can move, bend and zoom."""
import math, random, numpy as np, cairocffi as C
OL=(.07,.05,.11)
def h(s): s=s.lstrip('#'); return tuple(int(s[i:i+2],16)/255 for i in (0,2,4))
def cl(v,a=0,b=1): return a if v<a else b if v>b else v
def lerp(a,b,u): return a+(b-a)*u
def mix(a,b,u): return tuple(lerp(x,y,u) for x,y in zip(a,b))
def ss(u): u=cl(u); return u*u*(3-2*u)
def eo(u): u=cl(u); return 1-(1-u)**3
def back(u): u=cl(u); c=1.9; return max(.01,1+(c+1)*(u-1)**3+c*(u-1)**2)
def surf(w,hh,arr=None):
    if arr is None: arr=np.zeros((hh,w,4),np.uint8)
    return arr,C.ImageSurface.create_for_data(memoryview(arr).cast('B'),C.FORMAT_ARGB32,w,hh,w*4)
def lin(x0,y0,x1,y1,*st):
    g=C.LinearGradient(x0,y0,x1,y1)
    for i,c in enumerate(st): g.add_color_stop_rgba(i/(len(st)-1),*(c if len(c)==4 else c+(1,)))
    return g
def rad(x,y,r,*st):
    g=C.RadialGradient(x,y,0,x,y,r)
    for i,c in enumerate(st): g.add_color_stop_rgba(i/(len(st)-1),*(c if len(c)==4 else c+(1,)))
    return g
def src(c,f):
    if isinstance(f,tuple): c.set_source_rgba(*(f if len(f)==4 else f+(1,)))
    else: c.set_source(f)
def path(c,p,closed=True,k=6.0):
    n=len(p); c.new_path(); c.move_to(*p[0])
    for i in range(n if closed else n-1):
        a,b,d,e=(p[(i-1)%n],p[i],p[(i+1)%n],p[(i+2)%n]) if closed else (p[max(0,i-1)],p[i],p[i+1],p[min(n-1,i+2)])
        c.curve_to(b[0]+(d[0]-a[0])/k,b[1]+(d[1]-a[1])/k,d[0]-(e[0]-b[0])/k,d[1]-(e[1]-b[1])/k,*d)
    if closed: c.close_path()
def poly(c,p):
    c.new_path(); c.move_to(*p[0])
    for q in p[1:]: c.line_to(*q)
    c.close_path()
def fs(c,f=None,lw=6,ol=OL):
    c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_cap(C.LINE_CAP_ROUND)
    if f is not None: src(c,f); (c.fill_preserve() if lw else c.fill())
    if lw: src(c,ol); c.set_line_width(lw); c.stroke()
def ell(c,x,y,rx,ry=None,f=None,lw=6,ol=OL,rot=0):
    ry=rx if ry is None else ry
    if rx<=0 or ry<=0: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,2*math.pi); c.restore(); fs(c,f,lw,ol)
def line(c,p,col,w,smooth=True):
    path(c,p,False) if smooth and len(p)>2 else (c.new_path(),c.move_to(*p[0]),[c.line_to(*q) for q in p[1:]])
    c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); src(c,col); c.set_line_width(w); c.stroke()
def rrect(c,x,y,w,hh,r):
    c.new_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+hh-r,r,0,math.pi/2); c.arc(x+r,y+hh-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def glow(c,x,y,r,col,a=.5):
    if a<=0 or r<=0: return
    c.save(); c.set_operator(C.OPERATOR_ADD); c.set_source(rad(x,y,r,col+(a,),tuple(col)+(a*.35,),tuple(col)+(0.,))); c.rectangle(x-r,y-r,2*r,2*r); c.fill(); c.restore()
def tent(c,x0,y0,ang,L,w0,w1,t,ph=0,curl=0,wave=.35,fill=None,lw=5,ol=OL,n=12,sp=3):
    """tapered bending limb; returns its centre line"""
    x,y,a=x0,y0,ang; P=[]; A=[]
    for i in range(n+1):
        u=i/n; P.append((x,y)); a2=a+curl*u+wave*u*math.sin(t*sp-u*4+ph); A.append(a2); x+=math.cos(a2)*L/n; y+=math.sin(a2)*L/n
    if fill is not None:
        l=[];r=[]
        for i,(q,b) in enumerate(zip(P,A)):
            w=lerp(w0,w1,i/n)/2; l.append((q[0]-math.sin(b)*w,q[1]+math.cos(b)*w)); r.append((q[0]+math.sin(b)*w,q[1]-math.cos(b)*w))
        path(c,l+r[::-1]); fs(c,fill,lw,ol)
    return P
_F={'a':'Anton','p':'Poppins','c':'Comic Relief'}
def tw(c,s,sz,f='a'):
    c.select_font_face(_F[f],C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_NORMAL if f=='a' else C.FONT_WEIGHT_BOLD); c.set_font_size(sz); return c.text_extents(s)[4]
def txt(c,s,x,y,sz,col=(1,1,1),f='a',an='m',st=0,sc=OL):
    w=tw(c,s,sz,f); x-= w/2 if an=='m' else w if an=='r' else 0; c.new_path(); c.move_to(x,y+sz*.36); c.text_path(s)
    c.set_line_join(C.LINE_JOIN_ROUND)
    if st: src(c,sc); c.set_line_width(st*2); c.stroke_preserve()
    src(c,col); c.fill(); return w
def eye(c,x,y,r,iris=h('ffb020'),look=(0,0),lid=0,pr=.45,lw=5,white=(1,1,1),skin=None,slit=False):
    ell(c,x,y,r,f=white,lw=lw)
    ix,iy=x+look[0]*r*.38,y+look[1]*r*.38
    ell(c,ix,iy,r*.62,f=rad(ix,iy,r*.62,iris,mix(iris,(0,0,0),.35)),lw=0); ell(c,ix,iy,r*pr*(.4 if slit else 1)*.8,r*pr*.8*(1.3 if slit else 1),f=(.03,.02,.05),lw=0)
    ell(c,ix-r*.2,iy-r*.22,r*.15,f=(1,1,1),lw=0)
    if lid>0 and skin:
        c.save(); c.new_path(); c.arc(x,y,r+lw/2,0,2*math.pi); c.clip(); c.rectangle(x-r*2,y-r-lw,r*4,(2*r+lw)*lid); fs(c,skin,lw); c.restore()
# ---------------- Mo ----------------
PUR=h('8b4fe0'); PUD=h('5a2ba8'); PUL=h('b98bff'); LIME=h('c8f542')
def fur(cx,cy,rx,ry,n=34,amp=.055,t=0,seed=3):
    r=random.Random(seed); P=[]
    for i in range(n*2):
        a=i*math.pi/n; k=1+(amp if i%2==0 else -amp*.4)*(1+.5*r.random())+.006*math.sin(t*3+i); P.append((cx+math.cos(a)*rx*k,cy+math.sin(a)*ry*k))
    return P
def mo(c,t=0,mood='happy',look=(0,0),talk=0,arms=True,feet=True,point=None):
    """Mo: about 400 wide, centred on (0,0). Two odd eyes, one snaggle tooth, a question-mark curl."""
    b=1+.015*math.sin(t*3); c.save(); c.scale(1/b,b)
    if feet:
        for sx in (-1,1): ell(c,sx*75,190,58,30,f=PUD)
    if arms:
        for sx in (-1,1):
            if mood in('wow','scared'): a=-math.pi/2+sx*.75; ln=135
            elif mood=='laugh': a=math.pi/2-sx*.4; ln=110
            else: a=math.pi/2-sx*.75; ln=125
            if point and sx==point[0]: a=point[1]; ln=165
            P=tent(c,sx*165,30,a,ln,52,44,t,sx,0,.12,PUR,6); q=P[-1]; ell(c,q[0],q[1],33,f=PUR)
    # question-mark curl
    s=6*math.sin(t*2.4); q=[(0,-165),(4+s*.3,-205),(34+s,-232),(44+s,-268),(12+s,-298),(-26+s,-282),(-30+s,-256)]
    line(c,q,OL,36); line(c,q,LIME,23)
    poly(c,fur(0,0,190,182,t=t)); fs(c,rad(-60,-80,330,PUL,PUR,PUD),7)
    ell(c,0,70,118,88,f=(1,1,1,.10),lw=0)
    if mood in('happy','smug','love','laugh','yuck'):
        for sx in (-1,1): ell(c,sx*132,42,25,15,f=(1,.45,.65,.55),lw=0)
    if mood=='laugh':
        for x,y,r in ((-62,-48,60),(74,-42,40)): line(c,[(x-r*.75,y+14),(x,y-r*.45),(x+r*.75,y+14)],OL,13)
    else:
        lid={'smug':.42,'yuck':.4,'happy':0,'love':0}.get(mood,0); pr={'wow':.28,'scared':.2,'love':.62}.get(mood,.45); k=1.12 if mood in('wow','scared') else 1
        bl=1 if (t%3.7)<.12 and mood in('happy','smug') else lid
        eye(c,-62,-48,74*k,h('ff9d1c'),look,bl,pr,7,skin=PUR); eye(c,76,-40,48*k,h('2fd6c3'),look,bl,pr,7,skin=PUR)
    # mouth
    o={'happy':.35,'laugh':1,'wow':.9,'scared':.5,'smug':0,'yuck':.15,'love':.35}[mood]; o=max(o,talk)
    if mood=='wow': ell(c,8,86,36,44,f=h('3a0f33'),lw=7)
    elif mood in('scared','yuck'):
        p=[(-70,95),(-42,78),(-14,96),(14,78),(42,96),(70,80)]; line(c,p,OL,11)
        if mood=='yuck': ell(c,34,112,22,30,f=h('ff6f91'),lw=6)
    elif o<.05: line(c,[(-60,72),(0,92),(74,58)],OL,10)
    else:
        yb=62+20+70*o; P=[(-86,58),(0,74),(92,54),(70,yb-16),(4,yb+8),(-62,yb-10)]; path(c,P); fs(c,h('3a0f33'),7)
        c.save(); path(c,P); c.clip(); ell(c,8,yb+14,48,34,f=h('ff6f91'),lw=0); c.restore()
        for x,w,l in ((-48,24,30),(52,20,22)): poly(c,[(x,64+(4 if x<0 else 2)),(x+w,68),(x+w/2-2,64+l)]); fs(c,(1,1,.93),4)
    if mood=='scared': line(c,[(-150,-120),(-166,-92)],h('8fe3ff'),14)
    if mood=='love':
        for i in range(3):
            u=(t*.5+i/3)%1; x=-120+i*120+14*math.sin(t*3+i); y=-190-120*u; c.save(); c.translate(x,y); c.scale(.6,.6); path(c,[(0,34),(-36,-4),(-20,-30),(0,-12),(20,-30),(36,-4)]); fs(c,(1,.3,.5,1-u),4); c.restore()
    c.restore()
