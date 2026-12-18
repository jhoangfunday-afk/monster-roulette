import math, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from art import *
from scenes import *
sm=lambda t:t*t*(3-2*t)
def lerp(a,b,t): return a+(b-a)*t
def clamp(x,a=0,b=1): return max(a,min(b,x))
def cam(im,t,T,z0=1.0,z1=1.08,fx=.5,fy=.5,shake=0,sd=0):
    u=sm(clamp(t/T)); z=lerp(z0,z1,u); w=W/z; h=H/z
    cx=clamp(fx*W,w/2,W-w/2); cy=clamp(fy*H,h/2,H-h/2)
    dx=dy=0
    if shake>0: r=random.Random(int(t*60)+sd); a=shake; dx=r.uniform(-a,a); dy=r.uniform(-a,a)
    x0=clamp(cx-w/2+dx,0,W-w); y0=clamp(cy-h/2+dy,0,H-h)
    return im.convert('RGB').resize((W,H),Image.BICUBIC,box=(x0,y0,x0+w,y0+h))
YEL=(255,214,60); RED=(255,84,84); BLU=(104,184,255); WHT=(255,255,255)
def parse(txt):
    out=[]
    for w in txt.split(' '):
        c=WHT
        if w.startswith('*'): c=YEL; w=w[1:]
        elif w.startswith('^'): c=RED; w=w[1:]
        elif w.startswith('~'): c=BLU; w=w[1:]
        w=w.rstrip('*^~') if c!=WHT else w
        out.append((w,c))
    return out
def caption(im,txt,t,y=1500,size=68,pop=0.12,cx=W/2,maxw=900):
    d=ImageDraw.Draw(im); words=parse(txt); sz=int(size*(0.82+0.18*sm(clamp(t/pop))))
    lines=[[]]; cur=0
    for w,c in words:
        wl=d.textlength(w+' ',font=font(sz))
        if cur+wl>maxw and lines[-1]: lines.append([]); cur=0
        lines[-1].append((w,c)); cur+=wl
    yy0=y-(len(lines)-1)*(sz*0.62)
    for li,line in enumerate(lines):
        tot=sum(d.textlength(w+' ',font=font(sz)) for w,_ in line); x=cx-tot/2; yy=yy0+li*sz*1.24
        for w,c in line:
            d.text((x,yy),w+' ',font=font(sz),fill=c,anchor='lm',stroke_width=10,stroke_fill=(0,0,0)); x+=d.textlength(w+' ',font=font(sz))
    return im
def pill(im,x,y,txt,col,size=30,anchor='mm'):
    d=ImageDraw.Draw(im,'RGBA'); tw=d.textlength(txt,font=font(size)); w=tw+44; h=size+26
    x0=x-w/2; d.rounded_rectangle([x0,y-h/2,x0+w,y+h/2],h/2,fill=col+(235,)); d.text((x,y),txt,font=font(size),fill=(255,255,255),anchor='mm')
def survive_bar(im,p,label="SURVIVE UNTIL MORNING",y=110):
    d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle([140,y-46,940,y+54],30,fill=(8,12,30,210),outline=(110,140,220,200),width=3)
    d.text((W/2,y-18),label,font=font(24),fill=(170,190,240),anchor='mm')
    d.rounded_rectangle([190,y+10,890,y+28],9,fill=(40,50,90,255)); 
    if p>0.01: d.rounded_rectangle([190,y+10,190+700*p,y+28],9,fill=(255,200,80,255))
    d.ellipse([190+700*p-14,y+5,190+700*p+14,y+33],fill=(255,230,150,255))
    d.text((170,y+19),"🌙" if False else "",font=font(20),fill=WHT,anchor='mm')
def vignette(im,k=0.5):
    if not hasattr(vignette,'m'):
        yy,xx=np.mgrid[0:H,0:W]; vignette.m=np.clip(1-k*(((xx-W/2)/(W/1.05))**2+((yy-H/2)/(H/0.95))**2),0.25,1)[...,None].astype('float32')
    a=np.asarray(im).astype('float32')*vignette.m; return Image.fromarray(a.clip(0,255).astype('uint8'))
def grain(im,s=6,seed=0):
    r=np.random.RandomState(seed); a=np.asarray(im).astype('float32')+r.randn(H,W,1)*s; return Image.fromarray(a.clip(0,255).astype('uint8'))
def flash(im,a,col=(255,255,255)):
    return Image.blend(im,Image.new('RGB',(W,H),col),clamp(a)) if a>0 else im
def particles(im,t,n,seed,col=(255,230,150),rad=(2,5),speed=(10,40),drift=(0,-1),alpha=200,area=(0,0,W,H)):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed); x0,y0,x1,y1=area
    for i in range(n):
        px=r.uniform(x0,x1); py=r.uniform(y0,y1); sp=r.uniform(*speed); ph=r.uniform(0,6.28); rr=r.uniform(*rad)
        x=(px+math.sin(t*0.8+ph)*20+drift[0]*sp*t)%W; y=(py+drift[1]*sp*t)%H; a=int(alpha*(0.5+0.5*math.sin(t*2+ph)))
        d.ellipse([x-rr,y-rr,x+rr,y+rr],fill=col+(a,))
def rays_fx(im,cx,cy,a=30,n=12,seed=3,col=(200,220,255)):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); r=random.Random(seed)
    for i in range(n):
        an=r.uniform(0.3,2.8); w=r.uniform(0.02,0.07); d.polygon([(cx,cy),(cx+math.cos(an-w)*2600,cy+math.sin(an-w)*2600),(cx+math.cos(an+w)*2600,cy+math.sin(an+w)*2600)],fill=col+(a,))
    lay=lay.filter(ImageFilter.GaussianBlur(16)); b=im.convert('RGBA'); b.alpha_composite(lay); return b.convert('RGB')
def impact_frame(im,cx,cy,seed=1):
    g=np.asarray(im.convert('L')).astype('float32'); th=np.percentile(g,60); inv=Image.fromarray((255-np.where(g>th,255,0)).astype('uint8')).convert('RGBA')
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); r=random.Random(seed)
    for i in range(80):
        a=r.uniform(0,6.283); w=r.uniform(0.01,0.035); l0=260*r.uniform(0.8,1.6)
        d.polygon([(cx+math.cos(a-w)*l0,cy+math.sin(a-w)*l0),(cx+math.cos(a+w)*l0,cy+math.sin(a+w)*l0),(cx+math.cos(a)*2200,cy+math.sin(a)*2200)],fill=(0,0,0,255))
    inv.alpha_composite(lay); return Image.blend(inv.convert('RGB'),im.convert('RGB'),0.3)
def sparks(im,cx,cy,e,seed=2,n=60,col=(255,210,90)):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); r=random.Random(seed)
    for i in range(n):
        a=r.uniform(0,6.283); l=r.uniform(60,420)*(0.3+e*2.2); w=r.uniform(3,8); x0=cx+math.cos(a)*l*0.45; y0=cy+math.sin(a)*l*0.45; x1=cx+math.cos(a)*l; y1=cy+math.sin(a)*l
        al=int(240*max(0,1-e*1.3)); d.line([(x0,y0),(x1,y1)],fill=col+(al,),width=int(w)); d.ellipse([x1-w,y1-w,x1+w,y1+w],fill=(255,255,255,al))
    b=im.convert('RGBA'); b.alpha_composite(lay); return b.convert('RGB')
def qbloom(im,th=236,r=26,k=0.8):
    sm_=im.resize((W//4,H//4),Image.BILINEAR); a=np.asarray(sm_).astype('float32'); m=((a.max(axis=2,keepdims=True)>th)*a).astype('uint8')
    g=Image.fromarray(m).filter(ImageFilter.GaussianBlur(r/4)).resize((W,H),Image.BILINEAR); g2=Image.fromarray(m).filter(ImageFilter.GaussianBlur(r/1.6)).resize((W,H),Image.BILINEAR)
    out=np.asarray(im).astype('float32')+np.asarray(g).astype('float32')*k+np.asarray(g2).astype('float32')*k*0.6; return Image.fromarray(out.clip(0,255).astype('uint8'))
def chroma(im,dx):
    a=np.asarray(im).copy(); dx=int(dx); a[...,0]=np.roll(a[...,0],dx,1); a[...,2]=np.roll(a[...,2],-dx,1); return Image.fromarray(a)
def glitch(im,amt,seed):
    a=np.asarray(im).copy(); r=random.Random(seed); dx=int(amt*0.5)
    a[...,0]=np.roll(a[...,0],dx,axis=1); a[...,2]=np.roll(a[...,2],-dx,axis=1)
    for _ in range(int(6+amt*0.3)):
        y=r.randint(0,H-60); h=r.randint(10,70); s=r.randint(-int(amt*3),int(amt*3)); a[y:y+h]=np.roll(a[y:y+h],s,axis=1)
    return Image.fromarray(a)
def tint(im,col,a):
    return Image.blend(im,Image.new('RGB',(W,H),col),a)
def shadow_ell(im,x,y,w,a=110):
    g=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(g); d.ellipse([x-w/2,y-w*0.12,x+w/2,y+w*0.12],fill=(0,0,0,a)); g=g.filter(ImageFilter.GaussianBlur(10)); im.alpha_composite(g)
