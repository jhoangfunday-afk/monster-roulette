import math, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter
W,H=1080,1920
FONT=__import__('os').path.join(__import__('os').path.dirname(__file__),'..','fonts','Poppins-Bold.ttf')
_f={}
def font(s):
    s=int(s)
    if s not in _f: _f[s]=ImageFont.truetype(FONT,s)
    return _f[s]
from PIL import ImageFont
OL=(16,14,30)
class SS:
    """2x supersampled RGBA canvas drawing in 1x coordinates"""
    def __init__(s,w,h,bg=(0,0,0,0)):
        s.w,s.h=w,h; s.im=Image.new('RGBA',(w*2,h*2),bg); s.d=ImageDraw.Draw(s.im)
    def P(s,pts): return [(x*2,y*2) for x,y in pts]
    def poly(s,pts,fill,ol=OL,w=5): s.d.polygon(s.P(pts),fill=fill,outline=None); 
    def poly_o(s,pts,fill,ol=OL,w=5):
        p=s.P(pts); s.d.polygon(p,fill=fill)
        if ol: s.d.line(p+[p[0]],fill=ol,width=w*2,joint='curve')
    def ell(s,box,fill,ol=OL,w=5):
        x0,y0,x1,y1=box; s.d.ellipse([x0*2,y0*2,x1*2,y1*2],fill=fill,outline=ol,width=w*2 if ol else 0)
    def rr(s,box,r,fill,ol=OL,w=5):
        x0,y0,x1,y1=box; s.d.rounded_rectangle([x0*2,y0*2,x1*2,y1*2],r*2,fill=fill,outline=ol,width=w*2 if ol else 0)
    def line(s,pts,fill,w): s.d.line(s.P(pts),fill=fill,width=int(w*2),joint='curve')
    def arc(s,box,a0,a1,fill,w): x0,y0,x1,y1=box; s.d.arc([x0*2,y0*2,x1*2,y1*2],a0,a1,fill=fill,width=int(w*2))
    def out(s): return s.im.resize((s.w,s.h),Image.LANCZOS)
def vgrad(w,h,top,bot,p=1.0):
    y=(np.linspace(0,1,h)**p)[:,None,None]; a=np.array(top)+(np.array(bot)-np.array(top))*y
    return Image.fromarray(np.repeat(a,w,1).astype('uint8')).convert('RGBA')
def glow(sz,col,r,a=255):
    g=Image.new('RGBA',(sz,sz),(0,0,0,0)); d=ImageDraw.Draw(g); d.ellipse([sz*0.3,sz*0.3,sz*0.7,sz*0.7],fill=col+(a,)); return g.filter(ImageFilter.GaussianBlur(r))
def shade(im,k=0.7):
    a=np.asarray(im).astype('float32'); a[...,:3]*=k; return Image.fromarray(a.clip(0,255).astype('uint8'),'RGBA')
# ---------------- characters
def kid(expr='calm',w=380,h=560,pj=(70,100,190)):
    s=SS(w,h); cx=w/2
    skin=(244,222,200); 
    # legs
    for sg in(-1,1): s.rr([cx+sg*42-26,360,cx+sg*42+26,520],20,(40,48,90)); s.rr([cx+sg*42-32,500,cx+sg*42+38,548],18,(236,236,240))
    # torso
    s.rr([cx-92,250,cx+92,400],42,pj); 
    s.poly_o([(cx-18,250),(cx+18,250),(cx,300)],(236,236,248),None)
    # arms
    for sg in(-1,1): s.rr([cx+sg*92-(0 if sg>0 else 34),262,cx+sg*92+(34 if sg>0 else 0),380],17,pj); s.ell([cx+sg*92-(8 if sg<0 else 6)-6,368,cx+sg*92+(26 if sg>0 else 10),404],skin)
    # head
    s.ell([cx-118,38,cx+118,282],skin)
    s.d.pieslice([ (cx-122)*2,28*2,(cx+122)*2,240*2],180,360,fill=(58,38,34)); s.d.arc([(cx-122)*2,28*2,(cx+122)*2,240*2],180,360,fill=OL,width=10)
    for k in range(5): s.poly_o([(cx-100+k*45,100),(cx-70+k*45,140),(cx-45+k*45,100)],(58,38,34),None)
    # eyes
    eo={'calm':(0.0,1.0),'scared':(0.1,0.7),'shock':(0.15,0.5),'determined':(0.0,1.0)}[expr]
    for sg in(-1,1):
        ex=cx+sg*50; ey=172
        s.ell([ex-36,ey-44,ex+36,ey+44],(255,255,255)); pr=22*eo[1]
        s.ell([ex-pr+sg*3,ey-pr+4,ex+pr+sg*3,ey+pr+4],(24,24,40),None)
        s.ell([ex-pr*0.35+sg*3+6,ey-pr*0.6,ex+pr*0.1+sg*3+6,ey-pr*0.1],(255,255,255),None)
    # brows
    if expr in('scared','shock'): 
        for sg in(-1,1): s.line([(cx+sg*50-30,112+ (6 if sg>0 else 0)),(cx+sg*50+30,100+(0 if sg>0 else 6))],OL,7)
    if expr=='determined':
        for sg in(-1,1): s.line([(cx+sg*50-30,116 - sg*10),(cx+sg*50+30,100 + sg*10)],OL,8)
    # mouth
    if expr=='calm': s.arc([cx-26,208,cx+26,244],20,160,OL,6)
    elif expr=='scared': s.ell([cx-16,226,cx+16,252],(70,24,40),OL,4)
    elif expr=='shock': s.ell([cx-24,222,cx+24,268],(70,24,40),OL,5)
    else: s.line([(cx-24,232),(cx+24,232)],OL,7)
    if expr in('scared','shock'): s.ell([cx+98,96,cx+118,138],(150,210,255),None)
    return s.out()
def grandma(w=380,h=560):
    s=SS(w,h); cx=w/2; skin=(240,214,190)
    for sg in(-1,1): s.rr([cx+sg*40-24,380,cx+sg*40+24,520],18,(80,60,70)); s.rr([cx+sg*40-30,500,cx+sg*40+36,548],18,(60,40,50))
    s.rr([cx-100,250,cx+100,410],48,(120,70,150))
    for k in range(3): s.ell([cx-5,290+k*34,cx+5,300+k*34],(230,210,120),None)
    s.rr([cx+86,262,cx+130,380],20,(120,70,150)); s.rr([cx-130,262,cx-86,380],20,(120,70,150))
    s.ell([cx+88,368,cx+130,404],skin); s.line([(cx-108,380),(cx-100,300)],skin,0)
    s.ell([cx-110,366,cx-70,402],skin)
    s.ell([cx-110,10,cx+110,200],(210,210,220)); s.ell([cx-34,-8,cx+34,48],(210,210,220))
    s.ell([cx-100,40,cx+100,282],skin)
    s.d.pieslice([(cx-104)*2,30*2,(cx+104)*2,200*2],180,360,fill=(210,210,220))
    for sg in(-1,1):
        ex=cx+sg*46; ey=160; s.ell([ex-36,ey-34,ex+36,ey+34],(214,230,245),(60,60,80),5); s.ell([ex-13,ey-13,ex+13,ey+13],(30,30,50),None)
    s.line([(cx-10,160),(cx+10,160)],(60,60,80),5); s.arc([cx-30,196,cx+30,240],20,160,OL,6)
    return s.out()
# ---------------- creatures
def hut(pose=0,door_open=False,w=760,h=1020):
    s=SS(w,h); cx=w/2
    wood=(122,84,56); wood2=(98,66,44)
    # legs (chicken)
    def leg(x,lift,flip):
        hip=(x,640); knee=(x+flip*60,780-lift*0.4); ank=(x-flip*20,900-lift)
        s.line([hip,knee],(218,160,52),46); s.line([knee,ank],(218,160,52),32)
        s.line([hip,knee],OL,6); 
        for k in range(5): s.ell([hip[0]-26+(k%2)*8,hip[1]+k*18,hip[0]+30,hip[1]+k*18+34],(236,184,70),None)
        for tx in(-58,-8,46):
            s.poly_o([(ank[0]-14,ank[1]),(ank[0]+tx,ank[1]+60-lift*0.1),(ank[0]+14,ank[1])],(226,170,60),OL,4)
        s.poly_o([(ank[0]-8,ank[1]-10),(ank[0]-70,ank[1]+30),(ank[0]-12,ank[1]+14)],(226,170,60),OL,4)
    leg(cx-150,0 if pose==0 else 120,1); leg(cx+150,120 if pose==0 else 0,-1)
    # house body
    s.rr([cx-250,330,cx+250,680],20,wood)
    for k in range(8): s.line([(cx-250+k*62,330),(cx-250+k*62,680)],wood2,5)
    # roof
    s.poly_o([(cx-330,340),(cx,60),(cx+330,340)],(214,170,70),OL,6)
    for k in range(14): s.line([(cx-300+k*46,330),(cx-170+k*30,210)],(170,126,44),5)
    s.poly_o([(cx+110,150),(cx+170,150),(cx+170,60),(cx+130,40),(cx+110,60)],(90,70,70),OL,5)
    # windows eyes
    for sg in(-1,1): s.rr([cx+sg*130-50,420,cx+sg*130+50,520],14,(255,200,70)); s.line([(cx+sg*130,420),(cx+sg*130,520)],OL,5); s.line([(cx+sg*130-50,470),(cx+sg*130+50,470)],OL,5)
    if door_open:
        s.rr([cx-70,520,cx+70,678],10,(20,6,10)); 
        for k in range(7): s.poly_o([(cx-70+k*20,520),(cx-60+k*20,560),(cx-50+k*20,520)],(240,240,230),OL,3)
        for k in range(7): s.poly_o([(cx-70+k*20,678),(cx-60+k*20,640),(cx-50+k*20,678)],(240,240,230),OL,3)
    else:
        s.rr([cx-60,520,cx+60,680],10,(80,52,34)); s.ell([cx+34,596,cx+48,610],(230,200,100),None)
    return s.out()
def shuck(pose=0,w=720,h=470,eye=(255,50,40)):
    s=SS(w,h); body=(30,30,52); fur=(46,46,76)
    # legs
    for i,x in enumerate((170,230,470,530)):
        sw=(18 if (i+pose)%2 else -18); s.poly_o([(x-26,250),(x+30,250),(x+14+sw,420),(x-20+sw,420)],body,None); s.ell([x-28+sw,404,x+24+sw,440],body,None)
    # body shaggy
    pts=[(90,250),(130,170),(200,130),(300,120),(420,120),(520,130),(600,180),(630,250),(600,330),(480,330),(300,340),(150,330)]
    s.poly_o(pts,body,None)
    for k in range(18):
        x=120+k*28; s.poly_o([(x,330),(x+12,382+(k%3)*12),(x+26,330)],body,None)
    # head
    s.poly_o([(560,140),(640,100),(700,150),(704,210),(660,240),(590,240)],fur,None)
    s.poly_o([(612,100),(640,30),(672,108)],body,None)
    s.ell([634,126,672,160],eye,None); s.ell([646,134,658,150],(255,230,200),None)
    s.poly_o([(660,210),(700,200),(700,230),(664,240)],(10,8,16),None)
    for k in range(4): s.poly_o([(664+k*10,230),(668+k*10,248),(674+k*10,230)],(236,236,230),None)
    # tail
    s.poly_o([(90,250),(30,190),(20,230),(60,290)],body,None)
    return s.out()
def moon(r=150):
    s=SS(r*2+40,r*2+40); c=r+20
    s.ell([20,20,c+r,c+r],(246,240,214),None)
    for (dx,dy,rr_) in((-50,-30,34),(40,40,46),(10,-70,24),(-30,60,20),(70,-20,18)): s.ell([c+dx-rr_,c+dy-rr_,c+dx+rr_,c+dy+rr_],(228,220,190),None)
    return s.out()
def glow_img(size,col,blur,a=255):
    g=Image.new('RGBA',(size,size),(0,0,0,0)); d=ImageDraw.Draw(g); d.ellipse([size*0.25,size*0.25,size*0.75,size*0.75],fill=col+(a,)); return g.filter(ImageFilter.GaussianBlur(blur))
def pine_layer(w,h,base,col,seed,hmin,hmax,wmin=70,wmax=140):
    r=random.Random(seed); s=SS(w,h)
    x=-40
    while x<w+40:
        tw=r.randint(wmin,wmax); th=r.randint(hmin,hmax)
        for k in range(4): 
            ww=tw*(1-k*0.18); yy=base-th*k*0.22; s.poly([(x-ww/2,yy),(x+ww/2,yy),(x,yy-th*0.36)],col)
        s.d.rectangle([ (x-6)*2,(base-th*0.1)*2,(x+6)*2,(base+60)*2],fill=col)
        x+=int(tw*r.uniform(0.5,0.9))
    s.d.rectangle([0,base*2,w*2,h*2],fill=col)
    return s.out()
if __name__=='__main__':
    ims=[kid('calm'),kid('scared'),kid('shock'),grandma(),hut(0),hut(1,True),shuck(0),shuck(1)]
    sh=Image.new('RGBA',(1500,820),(40,50,90,255))
    x=0
    for im in ims[:4]: im=im.resize((im.width//2*1,im.height//2*1)); sh.alpha_composite(im,(x,10)); x+=im.width+10
    x=0
    for im in ims[4:6]: im=im.resize((im.width//2,im.height//2)); sh.alpha_composite(im,(x,300)); x+=im.width+10
    for im in ims[6:]: im=im.resize((int(im.width*0.5),int(im.height*0.5))); sh.alpha_composite(im,(x,300)); x+=im.width+10
    sh.convert('RGB').save('sprites.jpg',quality=90)
