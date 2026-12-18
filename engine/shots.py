"""Cinematic shots learned from the references: shading, face close-ups, reaction shots, comic burst stickers, detailed house front."""
import math, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from engine import W,H,clamp,sm,lerp,flash
from art import vgrad, glow as glow_img
from dualwheel import A
_sh={}
def shade(sp,light=(-1,-1),k=0.55,rim=(255,240,220)):
    """soft directional shading + rim light inside the sprite alpha"""
    import hashlib
    key=(sp.size,k,hashlib.md5(sp.resize((48,48)).tobytes()).hexdigest())
    if key in _sh: return _sh[key]
    if len(_sh)>60: _sh.clear()
    a=np.asarray(sp).astype('float32'); h,w=a.shape[:2]; al=a[...,3]/255.0
    xs=np.linspace(-1,1,w)[None,:]; ys=np.linspace(-1,1,h)[:,None]
    g=1.0+k*0.5*(-(xs*light[0]+ys*light[1]*0.6))   # brighter toward the light
    a[...,:3]*=np.clip(g,0.6,1.25)[...,None]
    m=Image.fromarray((al*255).astype('uint8')); inner=np.asarray(m.filter(ImageFilter.MinFilter(9))).astype('float32')/255
    sh=np.asarray(m.transform(m.size,Image.AFFINE,(1,0,-6*light[0],0,1,-6*light[1]))).astype('float32')/255
    rimm=np.clip(al-np.minimum(inner,sh),0,1)*0.55
    for c in range(3): a[...,c]=a[...,c]*(1-rimm)+rim[c]*rimm
    out=Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA'); out.info.update(sp.info); _sh[key]=out; return out
def closeup(bg,face,name,u,col=(255,60,60),tilt=-6):
    """big face reveal: blurred dark-red background, slow push-in, glowing title"""
    frm=bg.convert('RGB').resize((W//6,H//6)).filter(ImageFilter.GaussianBlur(3)).resize((W,H))
    frm=Image.blend(frm,Image.new('RGB',(W,H),(70,0,8)),0.55).convert('RGBA')
    halo=glow_img(900,col,120,140); frm.alpha_composite(halo,(W//2-450,520))
    s=(1.0+0.06*u)*min(1000/face.width,1150/face.height); f=face.resize((int(face.width*s),int(face.height*s)),Image.LANCZOS)
    frm.alpha_composite(f,(int(W/2-f.width/2),int(1380-f.height)))
    if name:
        t=Image.new('RGBA',(W,300),(0,0,0,0)); d=ImageDraw.Draw(t); sz=int(150*(1.15-0.15*sm(clamp(u/0.25))))
        d.text((W/2,150),name,font=A(sz),fill=(255,70,70),anchor='mm',stroke_width=4,stroke_fill=(255,220,220))
        gl=t.filter(ImageFilter.GaussianBlur(18)); t2=t.rotate(tilt,resample=Image.BICUBIC); gl=gl.rotate(tilt,resample=Image.BICUBIC)
        frm.alpha_composite(gl,(0,1200)); frm.alpha_composite(gl,(0,1200)); frm.alpha_composite(t2,(0,1200))
    vg=Image.new('L',(W,H),0); ImageDraw.Draw(vg).ellipse([-200,100,W+200,H-100],fill=255); vg=vg.filter(ImageFilter.GaussianBlur(160))
    dark=Image.new('RGBA',(W,H),(0,0,0,255)); dark.putalpha(vg.point(lambda v:int((255-v)*0.85))); frm.alpha_composite(dark)
    return frm.convert('RGB')
def reaction(bg,face,u,col=(80,120,255),shake=0):
    """big reaction close-up of a character's face over the blurred scene"""
    frm=bg.convert('RGB').resize((W//6,H//6)).filter(ImageFilter.GaussianBlur(3)).resize((W,H)).convert('RGBA')
    frm.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,90)))
    s=(1.0+0.05*u)*(1250/face.width); f=face.resize((int(face.width*s),int(face.height*s)),Image.LANCZOS)
    x=W/2-f.width/2+random.Random(int(u*30)).uniform(-shake,shake); frm.alpha_composite(f,(int(x),int(560)))
    return frm.convert('RGB')
def sticker(frm,text,x,y,u,col=(255,220,60),seed=1,size=1.0):
    """comic burst: jagged star with chunky text that pops in"""
    if u<0 or u>1.3: return frm
    s=size*(0.4+0.75*sm(clamp(u/0.12))-0.15*sm(clamp((u-0.12)/0.15)))
    if u>1.0: s*=1-(u-1.0)/0.3
    if s<=0.05: return frm
    r=random.Random(seed); n=14; lay=Image.new('RGBA',(700,500),(0,0,0,0)); d=ImageDraw.Draw(lay)
    pts=[]
    for i in range(n*2):
        a=i*math.pi/n; rr=(220 if i%2==0 else 150)+r.uniform(-20,20); pts.append((350+math.cos(a)*rr*1.3,250+math.sin(a)*rr*0.85))
    d.polygon(pts,fill=(255,255,255,255),outline=(0,0,0,255)); d.line(pts+[pts[0]],fill=(0,0,0,255),width=8)
    d.text((350,250),text,font=A(110),fill=col,anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
    lay=lay.rotate(r.uniform(-12,12),resample=Image.BICUBIC).resize((int(700*s),int(500*s)),Image.BICUBIC)
    f=frm.convert('RGBA'); f.alpha_composite(lay,(int(x-lay.width/2),int(y-lay.height/2))); return f.convert('RGB')
_hf={}
def house_front(night=True):
    """detailed suburban house at night: siding, shutters, porch, arched door, lamp, lawn, picket fence"""
    if 'h' in _hf: return _hf['h'].copy()
    im=Image.new('RGBA',(W,H)); im.paste(vgrad(W,H,(8,12,34),(30,40,80)),(0,0)); d=ImageDraw.Draw(im,'RGBA'); r=random.Random(5)
    for _ in range(80): x=r.uniform(0,W); y=r.uniform(0,520); s=r.uniform(1,2.4); d.ellipse([x-s,y-s,x+s,y+s],fill=(255,255,255,int(r.uniform(80,220))))
    im.alpha_composite(glow_img(500,(220,230,255),60,150),(640,30)); d.ellipse([820,180,940,300],fill=(240,240,230,255))
    # house body + siding
    d.rectangle([-20,420,W+20,1480],fill=(74,86,130,255))
    for y in range(430,1480,26): d.line([(-20,y),(W+20,y)],fill=(60,70,112,255),width=3)
    d.polygon([(-60,430),(W/2,170),(W+60,430)],fill=(40,44,70,255),outline=(16,14,30,255)); 
    for k in range(9): d.line([(-60+k*30,430-k*29),(W+60-k*30,430-k*29)],fill=(52,56,86,255),width=3) if k<9 else None
    d.ellipse([W/2-50,280,W/2+50,380],fill=(20,24,44,255),outline=(16,14,30,255),width=6); d.line([(W/2-50,330),(W/2+50,330)],fill=(16,14,30,255),width=5); d.line([(W/2,280),(W/2,380)],fill=(16,14,30,255),width=5)
    # upstairs windows with shutters
    for x in (170,700):
        d.rectangle([x-40,500,x-4,740],fill=(36,90,60,255),outline=(16,14,30,255),width=5); d.rectangle([x+214,500,x+250,740],fill=(36,90,60,255),outline=(16,14,30,255),width=5)
        d.rectangle([x,500,x+210,740],fill=(30,46,100,255),outline=(230,230,240,255),width=12); d.line([(x+105,500),(x+105,740)],fill=(230,230,240,255),width=8); d.line([(x,620),(x+210,620)],fill=(230,230,240,255),width=8)
        for _ in range(3): sx=x+r.uniform(20,190); sy=r.uniform(520,720); d.polygon([(sx,sy-8),(sx+3,sy-2),(sx+8,sy),(sx+3,sy+2),(sx,sy+8),(sx-3,sy+2),(sx-8,sy),(sx-3,sy-2)],fill=(80,200,120,200))
    # porch roof
    d.polygon([(120,880),(960,880),(1020,950),(60,950)],fill=(58,64,96,255),outline=(16,14,30,255))
    d.rectangle([60,950,1020,975],fill=(230,230,240,255),outline=(16,14,30,255),width=4)
    for x in (100,980): d.rectangle([x-16,975,x+16,1420],fill=(235,235,245,255),outline=(16,14,30,255),width=4)
    # door
    d.rectangle([400,1040,640,1420],fill=(200,40,44,255),outline=(16,14,30,255),width=8); d.chord([430,1060,610,1220],180,360,fill=(255,200,90,255),outline=(16,14,30,255),width=6)
    d.rectangle([425,1250,615,1400],outline=(160,28,34,255),width=6); d.ellipse([600,1250,620,1270],fill=(240,200,80,255))
    d.rounded_rectangle([250,1090,330,1160],10,fill=(30,30,40,255),outline=(200,200,210,255),width=4); d.text((290,1125),"211",font=A(44),fill=(240,240,240),anchor='mm')
    d.rounded_rectangle([700,1110,740,1170],8,fill=(255,230,140,255),outline=(16,14,30,255),width=4)
    im.alpha_composite(glow_img(400,(255,210,120),50,170),(520,940))
    # porch floor, railings, steps
    d.rectangle([40,1420,1040,1460],fill=(150,150,170,255),outline=(16,14,30,255),width=4)
    for x0,x1 in ((60,360),(680,1020)):
        d.rectangle([x0,1250,x1,1270],fill=(235,235,245,255),outline=(16,14,30,255),width=3)
        for x in range(x0+10,x1,32): d.rectangle([x,1270,x+12,1420],fill=(235,235,245,255),outline=(16,14,30,255),width=2)
    for k in range(3): d.rectangle([380+k*0,1460+k*40,660,1500+k*40],fill=(130,130,150,255),outline=(16,14,30,255),width=4)
    # lawn, bushes, fence
    d.rectangle([0,1480,W,H],fill=(36,70,48,255)); d.polygon([(380,1580),(660,1580),(720,H),(320,H)],fill=(110,104,100,255))
    for x in (60,240,850,1030): 
        for k in range(3): d.ellipse([x-90+k*50,1380+k*8,x-10+k*50,1500],fill=(30,72,46,255),outline=(16,30,20,255),width=4)
    for x in range(-10,W,64):
        if 330<x<700: continue
        d.polygon([(x,1690),(x+22,1660),(x+44,1690),(x+44,1820),(x,1820)],fill=(230,230,236,255),outline=(16,14,30,255))
    d.rectangle([0,1720,330,1736],fill=(220,220,228,255)); d.rectangle([700,1720,W,1736],fill=(220,220,228,255))
    _hf['h']=im; return im.copy()
def grade(frm,col=(20,40,90),a=0.18):
    """night colour grade + soft vignette"""
    f=Image.blend(frm.convert('RGB'),Image.new('RGB',(W,H),col),a)
    return f

import re
def chunk_words(text,n=4):
    ws=text.split(); out=[]; cur=[]
    for w in ws:
        cur.append(w)
        if len(cur)>=n or re.search(r"[.!?,:]$",w): out.append(' '.join(cur)); cur=[]
    if cur: out.append(' '.join(cur))
    # merge tiny tails
    m=[]
    for c in out:
        if m and len(c.split())==1 and len(m[-1].split())<4: m[-1]+=' '+c
        else: m.append(c)
    return m
def anton_caption(frm,text,u,Y=set(),R=set(),B=set(),y=1330,size=92):
    """reference-style caption: Anton caps, white with coloured keywords, quick pop"""
    d=ImageDraw.Draw(frm); words=text.upper().split(); s=1.0+0.18*max(0,1-u/0.1); f=A(int(size*s))
    def col(w):
        c=re.sub(r"[^A-Z0-9']","",w)
        return (255,214,60) if c in Y else (255,70,70) if c in R else (90,170,255) if c in B else (255,255,255)
    lines=[[]]; 
    for w in words:
        test=' '.join(x for x in lines[-1]+[w]); 
        if lines[-1] and d.textlength(test,font=f)>900: lines.append([w])
        else: lines[-1].append(w)
    for li,ln in enumerate(lines):
        tot=d.textlength(' '.join(ln),font=f); x=W/2-tot/2; yy=y+(li-(len(lines)-1)/2)*size*1.12*s
        for w in ln:
            d.text((x,yy),w,font=f,fill=col(w),anchor='lm',stroke_width=7,stroke_fill=(0,0,0)); x+=d.textlength(w+' ',font=f)
_rn={}
def river_night():
    """detailed night river: moon + reflection, treeline, ripples, reeds, rocks, wooden jetty"""
    if 'r' in _rn: return _rn['r'].copy()
    im=Image.new('RGBA',(W,H)); im.paste(vgrad(W,1100,(6,10,30),(28,40,84)),(0,0)); d=ImageDraw.Draw(im,'RGBA'); r=random.Random(8)
    for _ in range(120): x=r.uniform(0,W); y=r.uniform(0,850); s=r.uniform(1,2.6); d.ellipse([x-s,y-s,x+s,y+s],fill=(255,255,255,int(r.uniform(70,230))))
    im.alpha_composite(glow_img(560,(220,230,255),70,170),(500,160)); d.ellipse([700,330,840,470],fill=(244,242,230,255)); d.ellipse([730,360,760,385],fill=(220,218,206,255)); d.ellipse([790,410,808,426],fill=(220,218,206,255))
    # far hills + treeline
    d.polygon([(0,930),(180,860),(380,910),(600,840),(820,900),(W,850),(W,1010),(0,1010)],fill=(22,30,56,255))
    for k in range(26):
        x=k*44-10; h=90+(k*53)%80; d.polygon([(x,1010),(x+22,1010-h),(x+44,1010)],fill=(14,22,40,255))
    # water
    d.rectangle([0,1000,W,1420],fill=(16,32,70,255))
    for k in range(40):
        y=1010+k*10.5; a=int(60+60*(k/40)); d.line([(0,y),(W,y)],fill=(26,46,92,a),width=2)
    # far bank rocks
    for x in (120,300,940): d.ellipse([x-70,980,x+70,1030],fill=(30,36,52,255))
    # near bank
    d.polygon([(0,1400),(260,1380),(560,1420),(820,1390),(W,1410),(W,H),(0,H)],fill=(30,56,40,255))
    d.polygon([(0,1430),(W,1440),(W,H),(0,H)],fill=(36,66,46,255))
    for x,y,s in ((140,1500,1.0),(460,1470,0.7),(380,1560,0.9)): d.ellipse([x-90*s,y-50*s,x+90*s,y+30*s],fill=(70,76,90,255),outline=(20,20,30,255),width=5); d.ellipse([x-60*s,y-40*s,x+10*s,y-10*s],fill=(96,104,120,255))
    # reeds
    for k in range(30):
        x=r.uniform(0,W); y=r.uniform(1380,1480); h=r.uniform(90,190); d.line([(x,y),(x+r.uniform(-14,14),y-h)],fill=(50,90,56,255),width=6)
        if k%3==0: d.rounded_rectangle([x-7,y-h-10,x+7,y-h+40],7,fill=(110,70,40,255))
    # wooden jetty on the right
    d.polygon([(700,1300),(1080,1300),(1080,1360),(700,1360)],fill=(120,84,52,255),outline=(40,26,16,255))
    for k in range(8): d.line([(700+k*50,1300),(700+k*50,1360)],fill=(80,54,32,255),width=4)
    for x in (720,880,1040): d.rectangle([x-10,1360,x+10,1460],fill=(90,60,36,255),outline=(40,26,16,255),width=3)
    d.rectangle([0,1600,W,H],fill=(32,60,42,255))
    _rn['r']=im; return im.copy()
def fireflies(im,t,n=14,seed=3):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for i in range(n):
        x=r.uniform(0,W)+math.sin(t*0.8+i)*40; y=r.uniform(1100,1550)+math.cos(t*0.6+i*2)*30; a=int(160+90*math.sin(t*3+i))
        d.ellipse([x-5,y-5,x+5,y+5],fill=(230,255,150,max(0,a)))

def water_anim(im,t,cx=770):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(int(t*6))
    for k in range(26):
        y=1015+k*15; w=max(8,150-k*5)*(0.7+0.3*math.sin(t*2+k)); x=cx+math.sin(t*1.5+k*0.7)*12
        d.line([(x-w*r.uniform(0.4,1),y),(x+w*r.uniform(0.4,1),y)],fill=(240,240,230,max(20,130-k*4)),width=4)
