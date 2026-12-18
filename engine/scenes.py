import math, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from art import *
rnd=random.Random(11)
def stars(im,n=140,ymax=900,seed=1):
    r=random.Random(seed); d=ImageDraw.Draw(im,'RGBA')
    for _ in range(n):
        x,y=r.randint(0,W),r.randint(0,ymax); rr=r.choice([1,1,2,2,3]); d.ellipse([x-rr,y-rr,x+rr,y+rr],fill=(255,255,255,r.randint(90,230)))
def halo(im,cx,cy,r,col=(220,230,255),a=40):
    g=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(g)
    for k,(rr,aa) in enumerate([(r*3.0,a*0.35),(r*2.2,a*0.6),(r*1.5,a)]): d.ellipse([cx-rr,cy-rr,cx+rr,cy+rr],fill=col+(int(aa),))
    g=g.filter(ImageFilter.GaussianBlur(r*0.45)); im.alpha_composite(g)
def put(im,spr,x,y,scale=1.0,rot=0,alpha=1.0,anchor='c'):
    if scale!=1: spr=spr.resize((max(1,int(spr.width*scale)),max(1,int(spr.height*scale))),Image.LANCZOS)
    if rot: spr=spr.rotate(rot,expand=True,resample=Image.BICUBIC)
    if alpha<1: spr=spr.copy(); spr.putalpha(spr.getchannel('A').point(lambda v:int(v*alpha)))
    if anchor=='c': xy=(int(x-spr.width/2),int(y-spr.height/2))
    elif anchor=='b': xy=(int(x-spr.width/2),int(y-spr.height))
    else: xy=(int(x),int(y))
    im.alpha_composite(spr,xy)
def fog(im,y,h,a=60,col=(170,190,230),seed=0):
    g=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(g); r=random.Random(seed)
    for _ in range(10): x=r.randint(-200,W); yy=y+r.randint(0,h); d.ellipse([x,yy,x+r.randint(500,900),yy+r.randint(90,200)],fill=col+(a,))
    g=g.filter(ImageFilter.GaussianBlur(40)); im.alpha_composite(g)
# ---------- backgrounds (cached)
_c={}
def cache(k,f):
    if k not in _c: _c[k]=f()
    return _c[k]
def bg_night_ext(show_cottage=True,lit=True):
    def f():
        im=vgrad(W,H,(6,9,32),(44,60,120),0.9); stars(im,140,800,2)
        halo(im,760,430,150,(210,225,255),44); put(im,moon(150),760,430)
        for k,(b,c,hh) in enumerate([(1240,(24,36,86,255),260),(1380,(16,26,66,255),320),(1480,(10,16,44,255),380)]):
            im.alpha_composite(pine_layer(W,H,b,c,k+3,hh-60,hh+60))
        fog(im,1220,160,50,(150,170,220),4)
        if show_cottage:
            s=SS(520,420); s.rr([40,170,480,410],10,(92,60,44)); 
            for kx in range(9): s.line([(40+kx*50,170),(40+kx*50,410)],(70,46,34),4)
            s.poly_o([(10,180),(260,40),(510,180)],(60,50,72),OL,6); s.rr([300,0,340,100],6,(70,60,70),OL,5)
            s.rr([90,240,190,340],10,(255,206,100) if lit else (30,36,70),OL,6); s.line([(140,240),(140,340)],OL,5); s.line([(90,290),(190,290)],OL,5)
            s.rr([300,260,390,410],10,(60,40,30),OL,6)
            cot=s.out(); 
            if lit: 
                g=glow_img(700,(255,190,80),70,150); im.alpha_composite(g,(10+int(-70),1330-290))
            put(im,cot,330,1330,1.0)
        d=ImageDraw.Draw(im); d.rectangle([0,1560,W,H],fill=(8,12,30,255))
        # path
        d.polygon([(330,1560),(470,1560),(760,H),(120,H)],fill=(22,28,56,255))
        return im
    return cache(('ext',show_cottage,lit),f).copy()
def bg_room(lights=True,dawn=False,fire=False):
    def f():
        im=Image.new('RGBA',(W,H),(0,0,0,255)); d=ImageDraw.Draw(im)
        wall=(96,64,46) if lights or dawn or fire else (34,30,52)
        d.rectangle([0,0,W,1380],fill=wall)
        for x in range(0,W,90): d.line([(x,0),(x,1380)],fill=tuple(int(c*0.8) for c in wall),width=5)
        d.rectangle([0,1380,W,H],fill=tuple(int(c*0.7) for c in wall))
        for y in range(1380,H,110): d.line([(0,y),(W,y)],fill=tuple(int(c*0.5) for c in wall),width=5)
        # window
        wx0,wy0,wx1,wy1=620,300,960,760
        sky=vgrad(wx1-wx0,wy1-wy0,(255,190,110),(255,230,170)) if dawn else vgrad(wx1-wx0,wy1-wy0,(8,12,40),(40,56,110))
        im.alpha_composite(sky,(wx0,wy0)); 
        if not dawn: 
            d2=ImageDraw.Draw(im); 
            for sx in range(8): d2.ellipse([wx0+30+sx*38,wy0+20+(sx*53)%120,wx0+34+sx*38,wy0+24+(sx*53)%120],fill=(255,255,255,200))
            d2.ellipse([wx0+190,wy0+50,wx0+250,wy0+110],fill=(246,240,214,255))
        tl=pine_layer(wx1-wx0,wy1-wy0,wy1-wy0-30,(8,12,28,255) if not dawn else (70,50,60,255),9,110,170,40,70); im.alpha_composite(tl,(wx0,wy0))
        d.rectangle([wx0-18,wy0-18,wx1+18,wy1+18],outline=(60,40,30),width=18); d.line([((wx0+wx1)//2,wy0),((wx0+wx1)//2,wy1)],fill=(60,40,30),width=12); d.line([(wx0,(wy0+wy1)//2),(wx1,(wy0+wy1)//2)],fill=(60,40,30),width=12)
        d.rectangle([wx0-40,wy1+14,wx1+40,wy1+40],fill=(70,46,34))
        # curtains
        d.polygon([(wx0-60,wy0-40),(wx0+30,wy0-40),(wx0+10,wy1+40),(wx0-70,wy1+40)],fill=(120,34,48)); d.polygon([(wx1+60,wy0-40),(wx1-30,wy0-40),(wx1-10,wy1+40),(wx1+70,wy1+40)],fill=(120,34,48))
        # bed (left)
        d.rectangle([40,1010,480,1380],fill=(70,44,34)); d.rectangle([40,1090,480,1280],fill=(58,102,150) if lights or dawn else (30,50,80)); d.ellipse([60,1040,250,1130],fill=(240,236,230) if lights or dawn else (110,116,140))
        d.rectangle([50,1260,70,1420],fill=(50,30,24)); d.rectangle([450,1260,470,1420],fill=(50,30,24))
        # clock
        d.ellipse([300,460,440,600],fill=(240,236,220),outline=(60,40,30),width=10)
        # shelf lamp
        d.rectangle([500,1160,560,1380],fill=(70,46,34)); d.polygon([(480,1160),(580,1160),(560,1080),(500,1080)],fill=(255,220,140) if lights else (110,100,90))
        if fire:
            d.rectangle([60,700,520,1380],fill=(70,46,40)); d.rectangle([110,900,470,1380],fill=(24,12,10))
            g=glow_img(900,(255,150,50),90,200); im.alpha_composite(g,(-150,740))
            for k in range(5): d.polygon([(190+k*50,1380),(210+k*50,1230-k%2*50),(230+k*50,1380)],fill=(255,170-k*10,40))
        if lights or dawn or fire:
            g=glow_img(1200,(255,200,110) if not dawn else (255,210,150),120,90); im.alpha_composite(g,(-60,500))
        else:
            g=glow_img(900,(120,150,255),120,70); im.alpha_composite(g,(300,200))
        return im
    return cache(('room',lights,dawn,fire),f).copy()
def bg_forest():
    def f():
        im=vgrad(W,H,(4,6,22),(26,40,84),0.8); stars(im,80,700,5); halo(im,540,420,170,(200,220,255),38); put(im,moon(170),540,420)
        for k,(b,c,hh) in enumerate([(1180,(20,30,70,255),420),(1360,(12,20,50,255),520),(1560,(6,10,28,255),620)]):
            im.alpha_composite(pine_layer(W,H,b,c,k+20,hh-80,hh+80,90,170))
        fog(im,1100,260,60,(140,160,210),7)
        d=ImageDraw.Draw(im); d.rectangle([0,1600,W,H],fill=(4,6,18,255)); return im
    return cache('forest',f).copy()
def bg_dawn():
    def f():
        im=vgrad(W,H,(255,170,110),(255,226,170),1.2)
        d=ImageDraw.Draw(im,'RGBA'); d.ellipse([760,820,1000,1060],fill=(255,244,210,255)); halo(im,880,940,120,(255,220,160),50)
        for k,(b,c,hh) in enumerate([(1250,(150,90,90,255),240),(1400,(90,56,70,255),300),(1520,(46,34,52,255),360)]): im.alpha_composite(pine_layer(W,H,b,c,k+40,hh-60,hh+60))
        fog(im,1300,160,60,(255,220,190),9)
        d=ImageDraw.Draw(im); d.rectangle([0,1600,W,H],fill=(40,30,46,255)); return im
    return cache('dawn',f).copy()
if __name__=='__main__':
    ims=[bg_night_ext(),bg_room(True),bg_room(False),bg_room(True,False,True),bg_forest(),bg_dawn(),bg_room(True,True)]
    sh=Image.new('RGB',(270*len(ims),480))
    for i,im in enumerate(ims): sh.paste(im.convert('RGB').resize((270,480)),(i*270,0))
    sh.save('bgs.jpg',quality=88)
