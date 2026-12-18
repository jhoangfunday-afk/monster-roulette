import math, random, numpy as np
__all__=["halo","haze","silhouette","speedlines","hit","hpbar","hp_from","movepill"]
from PIL import Image, ImageDraw, ImageFilter
from engine import *
_g={}
def halo(im,x,y,r,col,a=200):
    a=int(a); k=(r,col,a)
    if k not in _g:
        s=max(8,int(r*4)//4); g=Image.new('RGBA',(s,s),(0,0,0,0)); ImageDraw.Draw(g).ellipse([s*0.25,s*0.25,s*0.75,s*0.75],fill=col+(a,)); _g[k]=g.filter(ImageFilter.GaussianBlur(s/8)).resize((int(r*4),int(r*4)),Image.BILINEAR)
    g=_g[k]; im.alpha_composite(g,(int(x-g.width/2),int(y-g.height/2)))
def haze(im,t,y0=1100,y1=1760,col=(170,130,200),a=70,n=5,seed=1):
    lay=Image.new('RGBA',(W//4,H//4),(0,0,0,0)); d=ImageDraw.Draw(lay); r=random.Random(seed)
    for k in range(n):
        y=(y0+(y1-y0)*k/max(1,n-1))/4; x=((r.uniform(0,W)+t*(12+k*5))%(W+600)-300)/4; d.ellipse([x-200,y-22,x+200,y+22],fill=col+(a,))
    lay=lay.filter(ImageFilter.GaussianBlur(10)).resize((W,H),Image.BILINEAR); im.alpha_composite(lay)
def silhouette(sp,col=(14,8,22)):
    a=sp.getchannel('A'); s=Image.new('RGBA',sp.size,col+(255,)); s.putalpha(a); return s
def speedlines(frm,t,cx=W/2,cy=H/2,n=40,a=150,seed=0):
    d=ImageDraw.Draw(frm,'RGBA'); r=random.Random(int(t*20)+seed)
    for i in range(n):
        ang=r.uniform(0,6.283); r0=r.uniform(380,520); r1=r0+r.uniform(250,600)
        d.line([(cx+math.cos(ang)*r0,cy+math.sin(ang)*r0),(cx+math.cos(ang)*r1,cy+math.sin(ang)*r1)],fill=(255,255,255,a),width=r.randint(3,8))
def hit(frm,lt,t0,cx,cy,col=(255,210,90),seed=1,big=1.0):
    """impact beat: 2 inverted frames, sparks, chroma, shake"""
    e=lt-t0
    if e<0 or e>0.6: return frm
    if e<0.067: return impact_frame(frm,cx,cy,seed)
    frm=sparks(frm,cx,cy,e/0.6,seed=seed,col=col,n=int(40*big)); frm=chroma(frm,12*big*max(0,1-e/0.35)); frm=flash(frm,0.35*max(0,1-e/0.2))
    if e<0.4: frm=cam(Image.fromarray(np.asarray(frm)).convert('RGBA'),0,1,1.0,1.0,0.5,0.5,shake=60*big*(1-e/0.4),sd=int(e*60)+seed)
    return frm
def hpbar(frm,hl,hr,nl,nr,dmg_l=0,dmg_r=0,y=262):
    d=ImageDraw.Draw(frm,'RGBA')
    for side,hp,nm,dm in ((0,hl,nl,dmg_l),(1,hr,nr,dmg_r)):
        x0=40 if side==0 else 500; w=380
        d.rounded_rectangle([x0,y,x0+w,y+34],12,fill=(10,10,20,220),outline=(255,255,255,230),width=3)
        col=(255,70,70) if side==0 else (90,170,255)
        if dm>0: d.rounded_rectangle([x0+4,y+4,x0+4+(w-8)*min(1,(hp+dm)/100),y+30],9,fill=(255,240,200,255))
        if hp>0.5: d.rounded_rectangle([x0+4,y+4,x0+4+(w-8)*hp/100,y+30],9,fill=col+(255,))
        d.text((x0+(0 if side==0 else w),y-22),nm,font=font(28),fill=(255,255,255),anchor='lm' if side==0 else 'rm',stroke_width=5,stroke_fill=(0,0,0))
        d.text((x0+w/2,y+17),f"{max(0,int(round(hp)))}%",font=font(22),fill=(255,255,255),anchor='mm',stroke_width=3,stroke_fill=(0,0,0))
def hp_from(track,li,lt,ld):
    """track: list per line of (L,R) at end of line; smooth drain over first 0.5s"""
    prev=track[li-1] if li>0 else (100,100); cur=track[li]; p=sm(clamp(lt/0.5)); q=clamp((lt-0.5)/0.6)
    hl=lerp(prev[0],cur[0],p); hr=lerp(prev[1],cur[1],p)
    return hl,hr,max(0,prev[0]-hl)*(1-q)+ (prev[0]-cur[0])*(1-q) if prev[0]>cur[0] else 0,(prev[1]-cur[1])*(1-q) if prev[1]>cur[1] else 0
def movepill(frm,txt,col,lt,y=560):
    if lt<1.6:
        s=0.6+0.4*sm(clamp(lt/0.15)); pill(frm,W/2,y,txt,col,int(44*s))
__all__+=["remap","afterimage","ground_crack","debris","aura","combo","punch"]
def remap(lt,hits,stop=0.12,slow=0.6,k=0.35):
    """hit-stop then slow motion after each hit time; returns the scene time to draw"""
    off=0.0
    for h in sorted(hits):
        if lt<h: break
        e=lt-h
        if e<stop: return h-off
        if e<stop+slow: return h+(e-stop)*k-off
        off+=stop+slow*(1-k)
    return lt-off
def afterimage(im,spr,pts,alpha=110):
    for i,(x,y) in enumerate(pts):
        a=int(alpha*(i+1)/len(pts)); p=spr.copy(); p.putalpha(p.getchannel('A').point(lambda v:int(v*a/255)))
        im.alpha_composite(p,(int(x-p.width/2),int(y-p.height)))
def ground_crack(im,x,y,k,seed=1,col=(20,14,20)):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for b in range(7):
        a=r.uniform(-3.0,-0.1) if b%2 else r.uniform(0.1,3.0); px,py=x,y; pts=[(px,py)]
        for s in range(6):
            a+=r.uniform(-0.5,0.5); L=r.uniform(30,70)*k; px+=math.cos(a)*L; py+=math.sin(a)*L*0.35; pts.append((px,py))
        d.line(pts,fill=col+(255,),width=int(10*k)+2)
def debris(im,x,y,e,seed=1,n=16,col=(110,80,60)):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for i in range(n):
        a=r.uniform(-2.9,-0.25); v=r.uniform(300,800); px=x+math.cos(a)*v*e; py=y+math.sin(a)*v*e+900*e*e; s=r.uniform(10,26)*(1-e*0.5)
        d.polygon([(px-s,py),(px,py-s),(px+s,py+s*0.4)],fill=col+(int(255*(1-e*0.7)),))
def aura(im,x,y,r,t,col,k=1.0):
    d=ImageDraw.Draw(im,'RGBA')
    for i in range(14):
        a=t*5+i*0.45; rr=r*(0.8+0.25*math.sin(t*7+i)); px=x+math.cos(a)*rr; py=y+math.sin(a)*rr*1.4
        d.line([(px,py),(px+math.cos(a+1.6)*70*k,py+math.sin(a+1.6)*70*k)],fill=col+(int(200*k),),width=10)
    halo(im,x,y,int(r*1.2),col,int(150*k))
def combo(frm,n,u,x=W/2,y=820):
    if u<0 or u>1.4: return
    d=ImageDraw.Draw(frm); s=1.0+0.4*max(0,1-u/0.12)
    d.text((x,y),f"{n} HIT COMBO!",font=font(int(64*s)),fill=(255,214,60),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
def punch(lt,hits,amt=0.12):
    z=1.0
    for h in hits:
        e=lt-h
        if 0<=e<0.4: z=max(z,1.0+amt*math.exp(-e*8))
    return z
