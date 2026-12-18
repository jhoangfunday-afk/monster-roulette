import math, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from art import *
_c={}
def cache(k,f):
    if k not in _c: _c[k]=f()
    return _c[k]
def sky(top,bot,h=1100): 
    im=vgrad(W,H,top,top); im.paste(vgrad(W,h,top,bot),(0,0)); return im
def allotment():
    def f():
        im=Image.new('RGBA',(W,H),(0,0,0,255)); im.paste(vgrad(W,1100,(255,170,140),(255,236,196)),(0,0)); d=ImageDraw.Draw(im,'RGBA')
        g=glow_img(900,(255,230,150),90,255); im.alpha_composite(g,(120,300)); d.ellipse([350,740,490,880],fill=(255,244,200,255))
        d.polygon([(0,900),(260,760),(520,860),(800,740),(1080,860),(1080,1100),(0,1100)],fill=(150,130,170,255))
        d.rectangle([0,1000,W,H],fill=(120,176,92,255)); d.rectangle([0,1000,W,1030],fill=(150,200,110,255))
        # crop rows in perspective
        for r in range(6):
            y=1090+r*95; hh=44+r*10; d.rectangle([0,y,W,y+hh],fill=(116,80,58,255))
            n=5+r; 
            for k in range(n):
                x=(k+0.5)*W/n+(r%2)*20; rr=16+r*5; col=(96,160,120) if (k+r)%2 else (130,180,90)
                d.ellipse([x-rr,y-rr*0.7,x+rr,y+rr*0.9],fill=col+(255,),outline=(40,70,50,255),width=3)
        # shed (right)
        d.rectangle([700,640,1040,1050],fill=(158,110,70,255),outline=(60,40,30,255),width=6)
        for k in range(1,8): d.line([(700+k*42,640),(700+k*42,1050)],fill=(120,80,52,255),width=4)
        d.polygon([(680,650),(870,540),(1060,650)],fill=(90,70,70,255),outline=(40,30,30,255)); d.rectangle([800,820,930,1050],fill=(88,60,40,255),outline=(40,30,20,255),width=5); d.ellipse([900,930,916,946],fill=(240,210,90,255))
        # fence
        for x in range(0,W,90): d.rectangle([x,990,x+22,1090],fill=(190,160,120,255),outline=(70,50,40,255),width=3)
        d.rectangle([0,1020,W,1036],fill=(200,170,130,255)); d.rectangle([0,1056,W,1070],fill=(200,170,130,255))
        d.rectangle([0,1560,W,H],fill=(96,150,76,255))
        return im
    return cache('allot',f)
def river():
    def f():
        im=Image.new('RGBA',(W,H),(0,0,0,255)); im.paste(vgrad(W,1000,(110,190,250),(210,240,255)),(0,0)); d=ImageDraw.Draw(im,'RGBA')
        g=glow_img(800,(255,250,200),80,255); im.alpha_composite(g,(-100,-120)); d.ellipse([110,90,270,250],fill=(255,250,210,255))
        for (x,y,s) in [(500,300,1.0),(860,200,0.8),(720,430,0.7)]:
            for dx,dy,r in [(0,0,60),(50,-20,50),(100,0,60),(50,20,50)]: d.ellipse([x+dx*s-r*s,y+dy*s-r*s*0.6,x+dx*s+r*s,y+dy*s+r*s*0.6],fill=(255,255,255,235))
        d.polygon([(0,820),(200,700),(420,800),(640,690),(900,790),(1080,720),(1080,980),(0,980)],fill=(76,140,96,255))
        for k in range(14):
            x=k*84+20; hh=140+(k*37)%90; d.polygon([(x,960),(x+40,960-hh),(x+80,960)],fill=(50,110,76,255))
        d.rectangle([0,960,W,1290],fill=(60,150,220,255)); d.rectangle([0,1280,W,1310],fill=(40,110,70,255))
        d.rectangle([0,1290,W,H],fill=(126,196,96,255)); d.polygon([(0,1290),(W,1290),(W,1330),(0,1360)],fill=(104,170,80,255))
        return im
    return cache('river',f)
def river_anim(im,t):
    d=ImageDraw.Draw(im,'RGBA')
    for k in range(16):
        y=985+(k*37)%290; x=((k*173+t*60*(1+k%3*0.4))%(W+200))-100; d.line([(x,y),(x+80,y)],fill=(255,255,255,120),width=5)
def blanket(im):
    d=ImageDraw.Draw(im,'RGBA'); pts=[(220,1580),(900,1580),(980,1800),(150,1800)]; d.polygon(pts,fill=(230,70,70,255),outline=(90,20,20,255))
    for r in range(4):
        for c in range(8):
            if (r+c)%2==0:
                x0=lerp_(220,150,r/4)+c*(lerp_(680,830,r/4))/8; y0=1580+r*55
                d.polygon([(x0,y0),(x0+85,y0),(x0+85,y0+55),(x0,y0+55)],fill=(255,255,255,255))
def lerp_(a,b,t): return a+(b-a)*t
def coast():
    def f():
        im=Image.new('RGBA',(W,H),(0,0,0,255)); im.paste(vgrad(W,1000,(6,10,28),(34,56,90)),(0,0)); d=ImageDraw.Draw(im,'RGBA')
        g=glow_img(900,(200,220,255),90,200); im.alpha_composite(g,(330,-70)); d.ellipse([700,310,860,470],fill=(244,246,255,255))
        rr=random.Random(4)
        for _ in range(60): x=rr.uniform(0,W); y=rr.uniform(0,600); d.ellipse([x,y,x+3,y+3],fill=(255,255,255,200))
        d.rectangle([0,900,W,1010],fill=(14,28,52,255))
        for k in range(10): d.line([(760-k*14+rr.uniform(-10,10),920+k*8),(900+k*14,920+k*8)],fill=(200,220,255,90),width=4)
        d.polygon([(0,860),(260,800),(420,900),(420,1010),(0,1010)],fill=(10,18,26,255))
        d.rectangle([0,1000,W,H],fill=(20,46,40,255)); d.rectangle([0,1000,W,1020],fill=(30,64,54,255))
        # road
        d.polygon([(0,1500),(W,1380),(W,1480),(0,1620)],fill=(54,56,70,255))
        # barn (right)
        d.rectangle([640,700,1060,1330],fill=(110,44,40,255),outline=(30,14,14,255),width=6)
        d.polygon([(610,720),(850,540),(1090,720)],fill=(70,34,34,255),outline=(30,14,14,255))
        d.rectangle([780,930,960,1330],fill=(10,6,10,255)); 
        for rect in [(780,930,960,1330)]: d.line([(780,930),(960,1330)],fill=(230,220,200,255),width=8); d.line([(960,930),(780,1330)],fill=(230,220,200,255),width=8)
        d.rectangle([700,780,760,840],fill=(255,214,120,255),outline=(30,14,14,255),width=4)
        # farmhouse window glow left of barn
        d.rectangle([60,1060,360,1330],fill=(60,50,60,255),outline=(20,14,20,255),width=6); d.rectangle([110,1110,210,1220],fill=(255,206,110,255),outline=(20,14,20,255),width=5); d.line([(160,1110),(160,1220)],fill=(20,14,20,255),width=4)
        d.polygon([(40,1070),(210,950),(380,1070)],fill=(50,30,36,255))
        for x in range(380,640,70): d.rectangle([x,1220,x+16,1330],fill=(120,100,80,255)); 
        d.rectangle([380,1250,640,1262],fill=(140,120,96,255))
        return im
    return cache('coast',f)
def fog(im,t,a=60):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    for k in range(7):
        y=960+k*130; x=((k*211+t*22*(1+k%2))%(W+700))-500; d.ellipse([x,y,x+900,y+160],fill=(210,225,245,a))
    lay=lay.filter(ImageFilter.GaussianBlur(40)); im.alpha_composite(lay)
def bedroom(morning=False):
    def f():
        im=Image.new('RGBA',(W,H),(0,0,0,255)); im.paste(vgrad(W,1420,(34,38,78),(52,48,96)),(0,0)); d=ImageDraw.Draw(im,'RGBA')
        r=random.Random(9)
        for _ in range(40):
            x=r.uniform(0,W); y=r.uniform(300,1380); s=r.uniform(6,12); d.polygon([(x,y-s),(x+s*.3,y-s*.3),(x+s,y),(x+s*.3,y+s*.3),(x,y+s),(x-s*.3,y+s*.3),(x-s,y),(x-s*.3,y-s*.3)],fill=(255,240,180,40))
        # floor
        d.rectangle([0,1420,W,H],fill=(120,80,56,255))
        for k in range(9): d.line([(0,1420+k*60),(W,1420+k*60)],fill=(96,62,42,255),width=4)
        d.rectangle([0,1400,W,1430],fill=(200,190,210,255))
        # window
        d.rectangle([70,560,410,960],fill=(14,20,48,255),outline=(220,210,230,255),width=16)
        d.ellipse([280,610,370,700],fill=(244,246,255,255))
        for _ in range(14): x=r.uniform(90,390); y=r.uniform(580,940); d.ellipse([x,y,x+4,y+4],fill=(255,255,255,220))
        d.line([(240,560),(240,960)],fill=(220,210,230,255),width=12); d.line([(70,760),(410,760)],fill=(220,210,230,255),width=12)
        d.polygon([(40,540),(110,540),(80,1000),(30,1000)],fill=(150,60,90,255)); d.polygon([(370,540),(440,540),(450,1000),(400,1000)],fill=(150,60,90,255))
        # door
        d.rectangle([470,840,650,1410],fill=(150,110,80,255),outline=(70,46,30,255),width=8); d.rectangle([495,870,625,1100],outline=(110,76,52,255),width=6); d.rectangle([495,1140,625,1380],outline=(110,76,52,255),width=6); d.ellipse([610,1120,632,1142],fill=(230,200,90,255))
        # poster
        d.rectangle([720,620,960,880],fill=(240,90,90,255),outline=(30,20,30,255),width=6); d.ellipse([790,680,890,780],fill=(255,220,80,255)); d.rectangle([760,800,920,840],fill=(30,20,30,255))
        # bed
        d.rounded_rectangle([960,1000,1070,1560],20,fill=(110,70,50,255),outline=(50,30,20,255),width=6)
        d.rounded_rectangle([680,1300,1050,1560],24,fill=(90,130,210,255),outline=(30,40,80,255),width=6)
        d.rounded_rectangle([880,1240,1040,1330],30,fill=(250,250,255,255),outline=(150,150,180,255),width=5)
        d.rectangle([680,1520,1050,1600],fill=(110,70,50,255),outline=(50,30,20,255),width=6)
        # dresser + TV
        d.rectangle([60,1180,420,1420],fill=(160,110,76,255),outline=(70,46,30,255),width=6)
        for k in range(2): d.rectangle([84,1206+k*104,396,1296+k*104],outline=(110,76,52,255),width=5); d.ellipse([232,1244+k*104,252,1264+k*104],fill=(230,200,90,255))
        d.rounded_rectangle([90,950,330,1170],14,fill=(40,40,50,255),outline=(10,10,16,255),width=6); d.rectangle([110,970,310,1140],fill=(16,18,30,255)); d.rectangle([190,1170,230,1184],fill=(30,30,40,255))
        # lamp
        d.rectangle([372,1090,384,1180],fill=(60,50,50,255)); d.polygon([(340,1090),(416,1090),(400,1030),(356,1030)],fill=(255,210,130,255))
        # rug
        d.ellipse([140,1600,940,1820],fill=(170,60,90,255),outline=(120,40,60,255),width=8); d.ellipse([240,1640,840,1780],outline=(230,180,90,255),width=6)
        return im
    im=cache('bed',f).copy()
    if morning: im=tint(im.convert('RGB'),(255,210,140),0.3).convert('RGBA')
    return im
def street():
    def f():
        im=Image.new('RGBA',(W,H),(0,0,0,255)); im.paste(vgrad(W,1400,(26,10,52),(110,40,110)),(0,0)); d=ImageDraw.Draw(im,'RGBA'); r=random.Random(11)
        for _ in range(120): x=r.uniform(0,W); y=r.uniform(0,900); s=r.uniform(1,3); d.ellipse([x-s,y-s,x+s,y+s],fill=(255,255,255,int(r.uniform(90,230))))
        g=glow_img(700,(255,220,200),80,120); im.alpha_composite(g,(330,180)); d.ellipse([600,420,800,620],fill=(240,232,210,255))
        # far city
        for k in range(12):
            x=k*95-20; h=300+(k*137)%320; d.rectangle([x,1300-h,x+110,1300],fill=(70,34,96,255))
        for k in range(9):
            x=k*125-30; h=200+(k*97)%260; d.rectangle([x,1380-h,x+130,1380],fill=(46,24,70,255))
            for wy in range(int(1380-h+30),1360,60):
                for wx in (x+20,x+70):
                    if r.random()<0.55: d.rectangle([wx,wy,wx+24,wy+30],fill=(240,190,100,255))
        # house on the right with door + window
        d.rectangle([600,980,1080,1420],fill=(90,60,96,255),outline=(30,16,40,255),width=6); d.polygon([(570,990),(840,780),(1110,990)],fill=(60,30,60,255),outline=(30,16,40,255))
        d.rectangle([660,1060,820,1200],fill=(255,206,110,255),outline=(30,16,40,255),width=6)
        d.rectangle([880,1180,1010,1420],fill=(120,60,50,255),outline=(30,16,40,255),width=6); d.ellipse([985,1290,1001,1306],fill=(240,210,90,255))
        # pavement + road
        d.rectangle([0,1400,W,1480],fill=(80,70,96,255)); d.rectangle([0,1480,W,H],fill=(36,30,46,255))
        for k in range(6): d.polygon([(500+k*0,1560+k*70),(540,1560+k*70),(550,1600+k*70),(490,1600+k*70)],fill=(170,150,80,255))
        # lamp post (left)
        d.rectangle([174,820,188,1430],fill=(20,14,26,255)); d.ellipse([136,760,226,850],fill=(255,190,80,255))
        return im
    im=cache('street',f).copy(); g=glow_img(600,(255,170,80),70,150); im.alpha_composite(g,(-119,505)); return im
