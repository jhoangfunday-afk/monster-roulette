import math, random
from art import *
from chars2 import *
def mum(w=440,h=820,calm=False):
    s=SS(w,h); cx=w/2
    for sg in(-1,1): s.rr([cx+sg*40-20,620,cx+sg*40+20,780],14,(236,206,190)); s.rr([cx+sg*40-34,770,cx+sg*40+38,812],18,(200,60,100))
    s.poly_o([(cx-120,300),(cx+120,300),(cx+160,690),(cx-160,690)],(214,60,90))
    for k in range(6): s.line([(cx-130+k*52,300),(cx-150+k*60,690)],(176,40,70),6)
    s.rr([cx-120,470,cx+120,500],8,(120,30,50),None)
    s.rr([cx-170,300,cx-120,540],24,(214,60,90)); s.ell([cx-182,520,cx-130,580],(236,206,190))
    # raised arm with slipper
    s.rr([cx+120,160,cx+170,330],24,(214,60,90)); s.ell([cx+116,130,cx+176,190],(236,206,190)); s.poly_o([(cx+150,60),(cx+230,40),(cx+246,110),(cx+160,150)],(240,200,220),OL,5); s.rr([cx+150,66,cx+170,150],6,(200,60,100),None)
    s.ell([cx-100,60,cx+100,310],(240,214,196))
    for sg in(-1,1):
        for k in range(3): s.ell([cx+sg*(90-k*10)-24,24+k*34,cx+sg*(90-k*10)+24,86+k*34],(255,150,200))
    s.ell([cx-96,30,cx+96,130],(120,80,60))
    if calm:
        for sg in(-1,1):
            s.ell([cx+sg*40-26,150,cx+sg*40+26,206],(255,255,255)); s.ell([cx+sg*40-10,166,cx+sg*40+10,196],(40,30,30),None); s.line([(cx+sg*40-30,134),(cx+sg*40+30,134)],INK,8)
        s.arc([cx-46,214,cx+46,284],20,160,INK,9)
        for sg in(-1,1): s.ell([cx+sg*66-18,218,cx+sg*66+18,240],(255,150,160),None)
    else:
        for sg in(-1,1):
            s.ell([cx+sg*40-26,150,cx+sg*40+26,206],(255,255,255)); s.ell([cx+sg*40-10,166,cx+sg*40+10,196],(255,40,40),None); s.line([(cx+sg*40-32,126+sg*(-8)*-1),(cx+sg*40+32,150-sg*14)],INK,9)
        s.arc([cx-40,226,cx+40,286],200,340,INK,8); s.ell([cx-30,250,cx+30,280],(90,20,30),None)

    return s.out()
def room_bg(morning=False):
    import numpy as np
    from scenes import stars, halo, put, cache
    from art import moon
    def f():
        im=Image.new('RGBA',(W,H),(0,0,0,255)); d=ImageDraw.Draw(im)
        wall=(60,92,84) if morning else (22,38,44); d.rectangle([0,0,W,1400],fill=wall)
        for x in range(0,W,120): d.line([(x,0),(x,1400)],fill=tuple(int(c*0.85) for c in wall),width=6)
        d.rectangle([0,1180,W,1400],fill=tuple(int(c*0.7) for c in wall)); d.line([(0,1180),(W,1180)],fill=(200,190,160),width=8)
        d.rectangle([0,1400,W,H],fill=(94,64,44) if morning else (48,34,28))
        for y in range(1400,H,100): d.line([(0,y),(W,y)],fill=(70,48,34) if morning else (34,24,20),width=5)
        d.ellipse([60,1620,1020,1900],fill=(150,40,50) if morning else (80,24,34))
        # window left
        wx0,wy0,wx1,wy1=80,260,400,760
        sky=vgrad(wx1-wx0,wy1-wy0,(255,200,150),(255,236,200)) if morning else vgrad(wx1-wx0,wy1-wy0,(8,12,40),(50,66,120)); im.alpha_composite(sky,(wx0,wy0))
        d.rectangle([wx0-18,wy0-18,wx1+18,wy1+18],outline=(230,230,236),width=18); d.line([((wx0+wx1)//2,wy0),((wx0+wx1)//2,wy1)],fill=(230,230,236),width=12); d.line([(wx0,(wy0+wy1)//2),(wx1,(wy0+wy1)//2)],fill=(230,230,236),width=12)
        if not morning: d.ellipse([wx0+190,wy0+50,wx0+260,wy0+120],fill=(246,240,214,255))
        # fireplace right
        d.rectangle([620,640,1040,1400],fill=(120,60,50)); 
        for yy in range(660,1400,60):
            for xx in range(620,1040,90): d.rectangle([xx+((yy//60)%2)*40,yy,xx+80+((yy//60)%2)*40,yy+50],outline=(90,40,36),width=4)
        d.rectangle([590,600,1070,660],fill=(70,44,36)); d.rectangle([700,860,960,1400],fill=(10,6,6))
        g=glow_img(900,(255,140,50),90,200 if not morning else 90); im.alpha_composite(g,(830-450,1250-450))
        for k in range(5): d.polygon([(730+k*45,1400),(750+k*45,1250-(k%2)*50),(770+k*45,1400)],fill=(255,170-k*10,40))
        for sx,c in ((660,(220,40,50)),(740,(60,160,80)),(820,(220,40,50)),(900,(60,160,80)),(980,(220,40,50))):
            d.polygon([(sx-22,660),(sx+22,660),(sx+18,760),(sx+40,790),(sx-14,790),(sx-18,760)],fill=c); d.rectangle([sx-26,656,sx+26,672],fill=(240,240,240))
        return im
    return cache(('room',morning),f).copy()
def tree(im,t,x=420,base=1420):
    d=ImageDraw.Draw(im,'RGBA')
    for k,(wd,yt,yb) in enumerate([(300,base-840,base-560),(380,base-700,base-380),(460,base-520,base-180)]): d.polygon([(x,yt),(x-wd/2,yb),(x+wd/2,yb)],fill=(24,90,54,255),outline=(12,50,30,255))
    d.rectangle([x-24,base-180,x+24,base],fill=(90,56,34,255))
    r=random.Random(5); cols=[(255,60,60),(255,220,60),(80,180,255),(255,120,220)]
    for i in range(26):
        yy=base-820+r.random()*620; half=(yy-(base-840))/ (840-180)*230+16; xx=x+r.uniform(-half,half)*0.8; on=int(t*3+i)%3!=0
        d.ellipse([xx-9,yy-9,xx+9,yy+9],fill=cols[i%4]+((255 if on else 90),))
    d.polygon([(x,base-880),(x+22,base-840),(x-22,base-840)],fill=(255,220,80,255))
    for (px,c) in ((x-230,(200,50,60)),(x-130,(60,120,200)),(x+190,(230,190,50))): d.rectangle([px,base-70,px+90,base],fill=c+(255,)); d.rectangle([px+38,base-70,px+52,base],fill=(240,240,240,255))
def chain(im,x0,y0,x1,y1,t,slack=40):
    d=ImageDraw.Draw(im); n=12
    for i in range(n):
        p=i/(n-1); x=lerp(x0,x1,p); y=lerp(y0,y1,p)+math.sin(p*math.pi)*slack+math.sin(t*20+i)*4
        d.ellipse([x-13,y-9,x+13,y+9],outline=(190,190,210),width=6)
def lerp(a,b,t): return a+(b-a)*t
if __name__=='__main__':
    ims=[mum(),room_bg().convert('RGBA'),room_bg(True)]
    sh=Image.new('RGB',(1600,640),(40,50,80)); x=0
    sh.paste(ims[0].resize((330,615)).convert('RGB'),(0,0),ims[0].resize((330,615))); 
    b=room_bg(); tree(b,0.3); sh.paste(b.convert('RGB').resize((360,640)),(340,0)); sh.paste(room_bg(True).convert('RGB').resize((360,640)),(720,0)); sh.save('c3.jpg')
