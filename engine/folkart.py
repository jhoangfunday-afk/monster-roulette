"""Landscape (1920x1080) stills for 'Every Folklore Monster Explained'."""
import math, random, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import storyS  # registers sprites in intro6.ART
import intro6 as I6
from shots import shade
from dualwheel import A as ANTON
import rig as RG, family
W,H=1920,1080
POPF=os.path.join(os.path.dirname(__file__),'..','fonts','Poppins-Bold.ttf')
def P(n): return ImageFont.truetype(POPF,n)
_sp={}
def SP(k):
    if k not in _sp:
        s=shade(I6.ART[k]()); _sp[k]=s.crop(s.getbbox())
    return _sp[k]
CAP=None
MONK={'silbon','ban','shuck','krampus','kappa','gasha','moth','chupa','hut','horse'}
def put(im,k,cx,base,h,flip=False,tint=None,alpha=1.0,img=None):
    if CAP is not None and img is None and k in MONK and alpha>=1.0:
        CAP.append((k,cx,base,h,flip)); return (0,0)
    s=img if img is not None else SP(k); r=h/s.height; s=s.resize((max(1,int(s.width*r)),int(h)),Image.LANCZOS)
    if flip: s=s.transpose(Image.FLIP_LEFT_RIGHT)
    if tint:
        a=s.getchannel('A'); t=Image.new('RGBA',s.size,tint+(255,)); s=Image.blend(s.convert('RGBA'),t,tint and 0.35); s.putalpha(a)
    if alpha<1: s.putalpha(s.getchannel('A').point(lambda v:int(v*alpha)))
    im.alpha_composite(s,(int(cx-s.width/2),int(base-s.height)))
    return s.size
def grad(top,bot):
    im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): k=y/H; d.line([(0,y),(W,y)],fill=tuple(int(top[i]*(1-k)+bot[i]*k) for i in range(3))+(255,))
    return im
def stars(im,n=140,seed=1,ymax=600):
    d=ImageDraw.Draw(im); r=random.Random(seed)
    for _ in range(n): x,y=r.uniform(0,W),r.uniform(0,ymax); s=r.choice([1,1,2,2,3]); d.ellipse([x-s,y-s,x+s,y+s],fill=(255,255,240,r.randint(120,255)))
def moon(im,x,y,r,col=(250,246,220)):
    g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).ellipse([x-r*2.2,y-r*2.2,x+r*2.2,y+r*2.2],fill=col+(60,)); g=g.filter(ImageFilter.GaussianBlur(r*0.8)); im.alpha_composite(g)
    d=ImageDraw.Draw(im); d.ellipse([x-r,y-r,x+r,y+r],fill=col+(255,))
    for cx,cy,cr in ((-0.3,-0.2,0.18),(0.25,0.2,0.12),(0.1,-0.4,0.08)): d.ellipse([x+cx*r-cr*r,y+cy*r-cr*r,x+cx*r+cr*r,y+cy*r+cr*r],fill=tuple(int(c*0.92) for c in col)+(255,))
def hills(im,y,amp,col,seed=1,freq=3):
    d=ImageDraw.Draw(im); r=random.Random(seed); ph=[r.uniform(0,6) for _ in range(3)]
    pts=[(x,y-amp*(0.5*math.sin(x/W*freq*math.pi+ph[0])+0.3*math.sin(x/W*freq*2.3*math.pi+ph[1])+0.2*math.sin(x/W*freq*5*math.pi+ph[2]))) for x in range(0,W+20,20)]
    d.polygon(pts+[(W,H),(0,H)],fill=col+(255,))
def grass(im,y,col,seed=2,n=260):
    d=ImageDraw.Draw(im); r=random.Random(seed)
    for _ in range(n): x=r.uniform(0,W); yy=y+r.uniform(0,H-y); h=r.uniform(14,40)*(0.5+(yy-y)/(H-y)); d.line([(x,yy),(x+r.uniform(-8,8),yy-h)],fill=col+(255,),width=3)
def fog(im,y,a=90,seed=3):
    g=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(g); r=random.Random(seed)
    for _ in range(18): x=r.uniform(-200,W); w=r.uniform(300,700); yy=y+r.uniform(-60,60); d.ellipse([x,yy-50,x+w,yy+50],fill=(220,225,235,a))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(30)))
def tree(d,x,base,h,col=(20,26,30)):
    d.rectangle([x-h*0.04,base-h*0.45,x+h*0.04,base],fill=col)
    for k in range(4): w=h*(0.32-k*0.06); y=base-h*0.35-k*h*0.17; d.polygon([(x-w,y),(x+w,y),(x,y-h*0.3)],fill=col)
def bare(d,x,base,h,col=(18,18,24),seed=1):
    r=random.Random(seed)
    def br(x0,y0,a,l,w,dep):
        if dep==0 or l<8: return
        x1=x0+math.cos(a)*l; y1=y0+math.sin(a)*l; d.line([(x0,y0),(x1,y1)],fill=col,width=max(1,int(w)))
        for s in (-1,1): br(x1,y1,a+s*r.uniform(0.3,0.7),l*r.uniform(0.6,0.75),w*0.65,dep-1)
    br(x,base,-math.pi/2,h*0.38,h*0.05,6)
def glow(im,x,y,r,col,a=120):
    g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).ellipse([x-r,y-r,x+r,y+r],fill=col+(a,)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(r*0.45)))
def vignette(im,k=0.55):
    v=Image.new('L',(W,H),0); ImageDraw.Draw(v).ellipse([-W*0.15,-H*0.25,W*1.15,H*1.25],fill=255); v=v.filter(ImageFilter.GaussianBlur(160))
    dark=Image.new('RGBA',(W,H),(0,0,0,255)); m=v.point(lambda p:int((255-p)*k)); im.paste(dark,(0,0),m); return im
def label(im,icon,title,sub=None):
    d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle([30,28,30+130+max(d.textlength(title,font=ANTON(58)),d.textlength(sub or '',font=P(26)))+50,150],28,fill=(0,0,0,150))
    c=Image.new('RGBA',(104,104),(0,0,0,0)); ImageDraw.Draw(c).ellipse([0,0,103,103],fill=(240,236,226,255))
    s=SP(icon); s=s.crop((0,0,s.width,min(s.height,int(s.width*1.1)))); r=86/max(s.size); s=s.resize((max(1,int(s.width*r)),max(1,int(s.height*r))))
    m=Image.new('L',(104,104),0); ImageDraw.Draw(m).ellipse([0,0,103,103],fill=255); layer=Image.new('RGBA',(104,104),(0,0,0,0)); layer.alpha_composite(s,((104-s.width)//2,(104-s.height)//2+6)); layer.putalpha(Image.composite(layer.getchannel('A'),Image.new('L',(104,104),0),m))
    c.alpha_composite(layer); im.alpha_composite(c,(42,37))
    d.text((165,66 if sub else 89),title,font=ANTON(58),fill=(255,255,255),anchor='lm')
    if sub: d.text((167,118),sub,font=P(26),fill=(255,214,120),anchor='lm')
def card(title,lines,bgc=((40,26,20),(14,10,10)),accent=(255,200,90),icon=None,iconh=420,big=None):
    im=grad(*bgc); ov=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
    for k in range(0,W+400,60): od.line([(k,0),(k-400,H)],fill=(255,255,255,10),width=20)
    im.alpha_composite(ov); d=ImageDraw.Draw(im,'RGBA')
    if icon: put(im,icon,1450,920,iconh)
    x0=150 if icon else W//2; anc='lm' if icon else 'mm'
    y=330
    if big: d.text((x0,y),big,font=ANTON(200),fill=accent,anchor=anc,stroke_width=6,stroke_fill=(0,0,0)); y+=170
    d.text((x0,y),title,font=ANTON(84),fill=(255,255,255),anchor=anc,stroke_width=4,stroke_fill=(0,0,0)); y+=110
    for ln in lines: d.text((x0,y),ln,font=P(40),fill=(230,226,214),anchor=anc); y+=62
    return vignette(im,0.4)
def paper(title,head,sub,date):
    im=grad((50,44,38),(20,16,14)); d=ImageDraw.Draw(im,'RGBA')
    pg=Image.new('RGBA',(1120,860),(236,226,198,255)); pd=ImageDraw.Draw(pg)
    pd.text((560,70),title,font=ANTON(64),fill=(30,26,20),anchor='mm'); pd.line([(40,120),(1080,120)],fill=(30,26,20),width=4); pd.text((560,150),date,font=P(26),fill=(60,50,40),anchor='mm'); pd.line([(40,180),(1080,180)],fill=(30,26,20),width=2)
    pd.text((560,300),head,font=ANTON(120),fill=(20,16,12),anchor='mm'); pd.text((560,420),sub,font=P(38),fill=(60,50,40),anchor='mm')
    for k in range(9): y=500+k*38; pd.line([(60,y),(520,y)],fill=(150,140,120),width=8); pd.line([(600,y),(1060,y)],fill=(150,140,120),width=8)
    pg=pg.rotate(-3,expand=True,resample=Image.BICUBIC); im.alpha_composite(pg,((W-pg.width)//2,(H-pg.height)//2+20)); return vignette(im,0.5)
# ---------- monster grid map ----------
MON=[('silbon','EL SILBÓN','Venezuela & Colombia'),('ban','THE BANSHEE','Ireland'),('shuck','BLACK SHUCK','England'),('krampus','KRAMPUS','The Alps'),('kappa','KAPPA','Japan'),
     ('gasha','GASHADOKURO','Japan'),('moth','MOTHMAN','USA'),('chupa','CHUPACABRA','Puerto Rico'),('hut','BABA YAGA','Eastern Europe'),('horse','HEADLESS HORSEMAN','Ireland & USA')]
COMIC=os.path.join(os.path.dirname(__file__),'..','fonts','ComicRelief-Bold.ttf')
def CF(n): return ImageFont.truetype(COMIC,n)
TILE=[(255,178,102),(190,110,225),(225,85,95),(90,210,200),(90,210,140),(95,110,220),(240,215,70),(90,170,225),(255,150,120),(150,200,90)]
NAMES=['El Silbón','The Banshee','Black Shuck','Krampus','Kappa','Gashadokuro','Mothman','Chupacabra','Baba Yaga','Headless Horseman']
TS=320; GX0=56; GAP=52; GY=(130,570)
def tile_center(i): return (GX0+TS//2+(i%5)*(TS+GAP), GY[i//5]+TS//2)
def gridmap(lit=True,w=W,h=H):
    im=Image.new('RGBA',(W,H),(255,255,255,255)); d=ImageDraw.Draw(im)
    for i,(k,n,c) in enumerate(MON):
        cx,cy=tile_center(i); x0,y0=cx-TS//2,cy-TS//2
        d.rounded_rectangle([x0,y0,x0+TS,y0+TS],10,fill=(20,20,20)); d.rectangle([x0+14,y0+14,x0+TS-14,y0+TS-14],fill=TILE[i])
        sp=SP(k); r=min(250/sp.height,262/sp.width); s=sp.resize((max(1,int(sp.width*r)),max(1,int(sp.height*r))),Image.LANCZOS)
        im.alpha_composite(s,(int(cx-s.width/2),int(cy-s.height/2)))
        nm=NAMES[i]; fs=52 if len(nm)<12 else 40
        d.text((cx,y0+TS+38),nm,font=CF(fs),fill=(15,15,15),anchor='mm')
    return im
CELLS={k:tile_center(i) for i,(k,n,c) in enumerate(MON)}
# ---------- scenes ----------
def plains(silbon_x=1250,sil_h=640,dark=False):
    im=grad((10,14,40),(40,40,70)); stars(im,seed=4); moon(im,1600,190,70)
    hills(im,700,50,(26,30,46),seed=5,freq=2); hills(im,800,30,(30,40,34),seed=6,freq=3); grass(im,780,(50,70,46),seed=7)
    for x in (260,520,1700): bare(ImageDraw.Draw(im),x,800,300,seed=x)
    if silbon_x: put(im,'silbon',silbon_x,1010,sil_h)
    fog(im,900,70); return vignette(im)
def notes(im,x,y,n=5,spread=420,col=(255,240,180)):
    d=ImageDraw.Draw(im,'RGBA')
    for k in range(n):
        xx=x+k*spread/n; yy=y-k*40+20*math.sin(k*1.7)
        d.ellipse([xx-16,yy-11,xx+16,yy+11],fill=col+(255,)); d.line([(xx+14,yy),(xx+14,yy-70)],fill=col+(255,),width=6); d.line([(xx+14,yy-70),(xx+40,yy-52)],fill=col+(255,),width=6)
def sil_closefar():
    im=grad((12,14,34),(30,30,56)); d=ImageDraw.Draw(im,'RGBA'); d.line([(W//2,120),(W//2,980)],fill=(255,255,255,60),width=4)
    d.text((W*0.25,170),"WHISTLE SOUNDS CLOSE",font=ANTON(56),fill=(120,230,140),anchor='mm'); d.text((W*0.75,170),"WHISTLE SOUNDS FAR",font=ANTON(56),fill=(255,90,90),anchor='mm')
    notes(im,330,420,6,420,(120,230,140)); put(im,'silbon',W*0.25+200,960,260,alpha=0.55); d.text((W*0.25,1010),"He's far away. You're safe.",font=P(36),fill=(230,230,230),anchor='mm')
    notes(im,1250,360,3,200,(255,120,120)); put(im,'silbon',W*0.75,960,640); d.text((W*0.75,1010),"He's right next to you.",font=P(36),fill=(255,200,200),anchor='mm')
    return im
def sil_repel():
    im=card("WHAT SCARES HIM OFF",[],bgc=((30,20,40),(10,8,16)))
    d=ImageDraw.Draw(im,'RGBA')
    for i,(lab,fn) in enumerate((("A whip",0),("A barking dog",1),("Hot chilli pepper",2))):
        cx=420+i*540; cy=660; d.rounded_rectangle([cx-210,cy-200,cx+210,cy+260],30,fill=(255,255,255,235))
        if fn==0: d.arc([cx-150,cy-160,cx+150,cy+120],200,340,fill=(90,60,30),width=14); d.rounded_rectangle([cx-170,cy-40,cx-120,cy+120],10,fill=(110,70,40))
        if fn==1: put(im,'collie',cx,cy+150,320)
        if fn==2:
            d.polygon([(cx-40,cy-120),(cx+40,cy-120),(cx+70,cy+60),(cx,cy+170),(cx-60,cy+40)],fill=(220,30,30)); d.rectangle([cx-12,cy-170,cx+12,cy-118],fill=(40,140,60))
        d.text((cx,cy+220),lab,font=P(38),fill=(30,26,20),anchor='mm')
    return im
def irish(ban=True,close=False):
    im=grad((40,52,70),(90,104,110)); moon(im,1500,200,60,(230,236,240))
    hills(im,640,70,(46,64,60),seed=11,freq=2); hills(im,760,40,(52,84,60),seed=12,freq=3)
    d=ImageDraw.Draw(im); cx=520; d.rectangle([cx-180,600,cx+180,800],fill=(220,214,200)); d.polygon([(cx-210,610),(cx,470),(cx+210,610)],fill=(130,110,80)); d.rectangle([cx-30,700,cx+30,800],fill=(80,60,40))
    for x in (cx-120,cx+90): d.rectangle([x,650,x+50,700],fill=(255,220,120))
    glow(im,cx,690,160,(255,200,100),60); grass(im,800,(60,96,64),seed=13)
    if ban: put(im,'ban',1250 if not close else 1100,1050 if not close else 1250,560 if not close else 1000)
    fog(im,820,110); return vignette(im)
def shuck_lane():
    im=grad((20,24,40),(50,56,74)); stars(im,60,seed=21,ymax=300); moon(im,300,170,55)
    d=ImageDraw.Draw(im); d.polygon([(700,1080),(1220,1080),(1010,700),(910,700)],fill=(70,64,56))
    hills(im,700,30,(30,40,36),seed=22,freq=2)
    d=ImageDraw.Draw(im); d.polygon([(700,1080),(1220,1080),(1010,700),(910,700)],fill=(78,70,60))
    for x,h in ((200,420),(420,360),(1500,440),(1740,380)): bare(d,x,780,h,seed=x)
    put(im,'shuck',980,1010,520); glow(im,980,760,60,(255,60,40),90)
    fog(im,820,90); return vignette(im)
def church(storm=True,date=None):
    im=grad((14,16,26),(40,40,56)); d=ImageDraw.Draw(im,'RGBA')
    if storm:
        for k in range(300): x=random.Random(k).uniform(0,W); y=random.Random(k+1).uniform(0,H); d.line([(x,y),(x-14,y+40)],fill=(180,190,210,90),width=2)
        d.line([(1500,0),(1440,180),(1520,260),(1430,460)],fill=(240,240,255,255),width=10); glow(im,1450,250,300,(200,210,255),70)
    d=ImageDraw.Draw(im,'RGBA'); hills(im,880,20,(26,30,28),seed=31)
    d=ImageDraw.Draw(im,'RGBA'); x=760
    d.rectangle([x-300,560,x+300,880],fill=(90,88,84)); d.polygon([(x-330,570),(x,400),(x+330,570)],fill=(60,56,54)); d.rectangle([x+260,300,x+420,880],fill=(96,94,90)); d.polygon([(x+250,310),(x+340,120),(x+430,310)],fill=(60,56,54))
    for k in range(3): d.polygon([(x-220+k*170,720),(x-180+k*170,640),(x-140+k*170,720)],fill=(255,210,120)); d.rectangle([x-220+k*170,720,x-140+k*170,800],fill=(255,210,120))
    d.rounded_rectangle([x-50,760,x+50,880],40,fill=(40,30,24))
    put(im,'shuck',1250,900,330)
    if date: d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle([1260,880,1860,1040],24,fill=(0,0,0,170)); d.text((1560,960),date,font=ANTON(84),fill=(255,214,120),anchor='mm')
    return vignette(im)
def door():
    im=grad((60,52,44),(30,26,22)); d=ImageDraw.Draw(im,'RGBA')
    d.rounded_rectangle([560,120,1360,1080],380,fill=(110,80,52),outline=(60,40,26),width=16)
    for x in range(600,1340,90): d.line([(x,200),(x,1080)],fill=(80,56,36),width=6)
    for y in (420,760): d.rectangle([580,y,1340,y+30],fill=(50,46,44))
    for k in range(7):
        x=760+k*55+random.Random(k).uniform(-20,20); y=520+random.Random(k+9).uniform(-60,120); d.ellipse([x-26,y-50,x+26,y+50],fill=(20,14,10,230))
    d.rounded_rectangle([1420,820,1880,1010],24,fill=(0,0,0,170)); d.text((1650,880),"THE DEVIL'S",font=ANTON(56),fill=(255,214,120),anchor='mm'); d.text((1650,950),"FINGERPRINTS",font=ANTON(56),fill=(255,214,120),anchor='mm')
    return vignette(im)
def alpine(kr=True,crowd=False):
    im=grad((20,30,60),(70,90,120)); stars(im,80,seed=41,ymax=350)
    d=ImageDraw.Draw(im); d.polygon([(0,620),(420,220),(760,560),(1100,180),(1500,600),(1920,300),(1920,800),(0,800)],fill=(150,170,200))
    for px,py in ((420,220),(1100,180),(1920,300)): d.polygon([(px-90,py+90),(px,py),(px+90,py+90)],fill=(245,248,255))
    d.rectangle([0,780,W,H],fill=(235,240,250))
    for i,x in enumerate((180,520,1380,1720)):
        d.rectangle([x-120,600,x+120,800],fill=(150,90,60)); d.polygon([(x-150,610),(x,500),(x+150,610)],fill=(250,250,255)); d.rectangle([x-40,660,x+40,720],fill=(255,210,120)); glow(im,x,690,80,(255,200,100),70); d=ImageDraw.Draw(im)
    for k in range(200): r=random.Random(k); x=r.uniform(0,W); y=r.uniform(0,H); d.ellipse([x-3,y-3,x+3,y+3],fill=(255,255,255))
    if kr and not crowd: put(im,'krampus',980,1040,700)
    if crowd:
        for i,x in enumerate((420,760,1100,1440)): put(im,'krampus',x,1060-(i%2)*40,520+(i%2)*60,flip=i%2==1)
        glow(im,960,900,500,(255,120,60),50)
    return vignette(im)
def river_jp(kappa_h=420,close=False):
    im=grad((120,170,200),(220,230,210)); d=ImageDraw.Draw(im)
    hills(im,520,80,(90,130,100),seed=51,freq=2); d=ImageDraw.Draw(im); d.rectangle([0,640,W,H],fill=(70,130,170))
    for k in range(40): r=random.Random(k); x=r.uniform(0,W); y=r.uniform(660,H); d.line([(x,y),(x+r.uniform(40,120),y)],fill=(150,200,230),width=4)
    for x in (120,260,1700,1820): d.rectangle([x,300,x+18,700],fill=(70,120,60))
    d.rectangle([0,620,W,660],fill=(120,150,90))
    # torii
    d.rectangle([1500,300,1530,640],fill=(200,50,40)); d.rectangle([1700,300,1730,640],fill=(200,50,40)); d.rectangle([1460,290,1770,320],fill=(200,50,40)); d.rectangle([1480,350,1750,370],fill=(200,50,40))
    if close: put(im,'kappa',900,1300,1200)
    elif kappa_h: put(im,'kappa',860,900,kappa_h)
    return vignette(im,0.35)
def kappa_bow():
    im=river_jp(kappa_h=0); s=SP('kappa').rotate(-30,expand=True,resample=Image.BICUBIC); put(im,None,760,940,460,img=s)
    put(im,None,1260,940,520,img=RG.render('kid',dict(RG.idle(0),lean=-6),0).crop(RG.render('kid',dict(RG.idle(0),lean=-6),0).getbbox()))
    d=ImageDraw.Draw(im,'RGBA')
    for k in range(7): x=640-k*24; y=600+k*36; d.ellipse([x-12,y-18,x+12,y+18],fill=(120,200,255,230))
    d.rounded_rectangle([60,880,700,1040],24,fill=(0,0,0,150)); d.text((380,960),"BOW → WATER SPILLS",font=ANTON(56),fill=(255,214,120),anchor='mm')
    return im
def kappamaki():
    im=card("KAPPAMAKI",["The cucumber sushi roll,","named after the Kappa."],bgc=((30,70,50),(10,30,20)),icon='kappa',iconh=520)
    d=ImageDraw.Draw(im,'RGBA')
    for i in range(3):
        cx=300+i*260; cy=820; d.ellipse([cx-110,cy-110,cx+110,cy+110],fill=(20,30,20)); d.ellipse([cx-90,cy-90,cx+90,cy+90],fill=(250,250,245)); d.ellipse([cx-40,cy-40,cx+40,cy+40],fill=(110,190,90))
    return im
def gasha_vil(woodblock=False):
    im=grad((14,10,30),(50,30,60)); stars(im,90,seed=61,ymax=400); moon(im,1700,160,60,(255,230,200))
    put(im,'gasha',1050,1100,1150)
    d=ImageDraw.Draw(im)
    for i,x in enumerate(range(0,W,220)):
        if 700<x<1400: continue
        d.rectangle([x+20,800,x+200,1000],fill=(40,30,40)); d.polygon([(x,810),(x+110,720),(x+220,810)],fill=(30,20,30)); d.rectangle([x+80,880,x+130,930],fill=(255,190,100))
    d.rectangle([0,1000,W,H],fill=(30,24,30)); put(im,None,560,1000,130,img=RG.render('kid',RG.idle(0),0).crop(RG.render('kid',RG.idle(0),0).getbbox())); glow(im,600,930,40,(255,200,100),160)
    if woodblock:
        g=im.convert('L').convert('RGBA'); sep=Image.new('RGBA',(W,H),(200,160,110,255)); im=Image.blend(g,sep,0.45)
        d=ImageDraw.Draw(im); d.rectangle([20,20,W-20,H-20],outline=(40,20,10),width=30); d.rectangle([70,70,W-70,H-70],outline=(140,40,30),width=6)
        return im
    return vignette(im)
def gasha_sound():
    im=card("GASHA GASHA",["The rattling sound of its bones.","A ringing in your ears in the dark?"],bgc=((40,20,50),(12,6,16)),icon='gasha',iconh=760)
    d=ImageDraw.Draw(im,'RGBA')
    for k in range(5): d.arc([1150-k*60,300-k*60,1550+k*60,700+k*60],-40,40,fill=(255,214,120,200-k*35),width=8)
    return im
def moth_road():
    im=grad((6,8,18),(24,26,40)); stars(im,60,seed=71,ymax=300)
    d=ImageDraw.Draw(im); d.polygon([(560,1080),(1360,1080),(1000,640),(920,640)],fill=(40,40,46)); d.line([(960,1080),(960,640)],fill=(220,200,90),width=8)
    for x in range(0,W,70):
        if 500<x<1400: continue
        tree(d,x,700+((x//70)%3)*20,320+(x%5)*30)
    put(im,'moth',1500,700,420,alpha=0.85)
    for sg in (-1,1): glow(im,1500+sg*22,410,26,(255,30,30),255)
    d=ImageDraw.Draw(im); d.rounded_rectangle([700,860,1220,1000],40,fill=(120,30,30)); d.rectangle([780,800,1140,880],fill=(150,40,40)); d.ellipse([720,960,820,1060],fill=(20,20,20)); d.ellipse([1100,960,1200,1060],fill=(20,20,20))
    glow(im,960,760,260,(255,240,180),60); return vignette(im,0.6)
def bridge(collapsed=False):
    im=grad((40,50,70),(110,120,130)); d=ImageDraw.Draw(im)
    d.rectangle([0,760,W,H],fill=(60,80,96))
    for x in (380,1540): d.rectangle([x-20,260,x+20,760],fill=(150,156,160)); d.rectangle([x-50,250,x+50,280],fill=(150,156,160))
    if not collapsed:
        d.line([(0,520),(380,260)],fill=(170,176,180),width=10); d.arc([380,0,1540,520],20,160,fill=(170,176,180),width=10); d.line([(1540,260),(W,520)],fill=(170,176,180),width=10)
        d.rectangle([0,560,W,600],fill=(130,136,140))
    else:
        d.rectangle([0,560,380,600],fill=(130,136,140)); d.rectangle([1540,560,W,600],fill=(130,136,140)); d.polygon([(380,580),(700,760),(760,740),(420,560)],fill=(110,116,120)); d.polygon([(1540,580),(1200,780),(1150,760),(1500,560)],fill=(110,116,120))
        d.rounded_rectangle([560,120,1360,330],30,fill=(0,0,0,170)); d.text((960,190),"15 DECEMBER 1967",font=ANTON(72),fill=(255,214,120),anchor='mm'); d.text((960,275),"46 lives lost",font=P(44),fill=(240,240,240),anchor='mm')
    return vignette(im,0.4)
def statue():
    im=grad((150,190,230),(230,236,240)); d=ImageDraw.Draw(im); d.rectangle([0,860,W,H],fill=(150,150,150)); d.rectangle([760,760,1160,880],fill=(110,110,116))
    s=SP('moth').convert('L').convert('RGBA'); s2=Image.blend(s,Image.new('RGBA',s.size,(200,210,220,255)),0.3); s2.putalpha(SP('moth').getchannel('A')); put(im,None,960,770,620,img=s2)
    for sg in (-1,1): glow(im,960+sg*30,250,30,(255,40,40),200)
    for x in (200,1700): d.rectangle([x-150,560,x+150,860],fill=(180,120,90)); d.polygon([(x-170,570),(x,470),(x+170,570)],fill=(120,80,60))
    d.rounded_rectangle([1220,880,1860,1030],24,fill=(0,0,0,150)); d.text((1540,955),"POINT PLEASANT, WV",font=ANTON(64),fill=(255,255,255),anchor='mm')
    return im
def farm(chupa=False,goats=True):
    im=grad((12,16,36),(44,50,70)); stars(im,100,seed=81,ymax=420); moon(im,350,170,60)
    hills(im,700,40,(30,50,36),seed=82); grass(im,760,(40,70,40),seed=83)
    d=ImageDraw.Draw(im); d.rectangle([1300,520,1700,780],fill=(130,40,40)); d.polygon([(1270,530),(1500,400),(1730,530)],fill=(90,30,30)); d.rectangle([1450,640,1550,780],fill=(60,20,20))
    for x in range(0,W,60): d.rectangle([x,820,x+10,900],fill=(110,80,50))
    d.rectangle([0,840,W,850],fill=(110,80,50))
    if goats:
        for i,x in enumerate((300,520,760)):
            d.ellipse([x-80,880,x+80,960],fill=(240,240,235)); d.ellipse([x+60,850,x+120,900],fill=(240,240,235));
            for lx in (-50,-20,30,60): d.rectangle([x+lx,940,x+lx+10,990],fill=(200,200,195))
    if chupa: put(im,'chupa',1100,1060,560)
    return vignette(im)
def coyote():
    im=grad((200,170,120),(240,220,170)); d=ImageDraw.Draw(im); d.rectangle([0,760,W,H],fill=(200,170,110))
    for x in (300,1600): d.rectangle([x-10,560,x+10,760],fill=(80,110,60)); d.ellipse([x-80,480,x+80,600],fill=(90,130,70))
    x,y=960,820; c=(150,120,110)
    d.ellipse([x-260,y-110,x+200,y+60],fill=c); d.ellipse([x+150,y-210,x+330,y-60],fill=c); d.polygon([(x+180,y-190),(x+210,y-290),(x+240,y-190)],fill=c); d.polygon([(x+250,y-190),(x+280,y-290),(x+310,y-190)],fill=c)
    d.polygon([(x+300,y-150),(x+400,y-120),(x+310,y-100)],fill=c); d.ellipse([x+260,y-170,x+280,y-150],fill=(20,20,20))
    for lx in (-200,-120,80,150): d.rectangle([x+lx,y,x+lx+34,y+200],fill=c)
    d.line([(x-250,y-60),(x-380,y-160)],fill=c,width=20)
    for k in range(40): r=random.Random(k); px=x+r.uniform(-240,180); py=y+r.uniform(-90,40); d.ellipse([px-8,py-6,px+8,py+6],fill=(170,90,90))
    d.rounded_rectangle([80,880,820,1030],24,fill=(0,0,0,150)); d.text((450,955),"A COYOTE WITH MANGE",font=ANTON(60),fill=(255,255,255),anchor='mm')
    return im
def forest(hut=True,mortar=False):
    im=grad((20,30,26),(50,60,50)); d=ImageDraw.Draw(im)
    for k in range(26): x=k*80; d.rectangle([x,0,x+30,880],fill=(230,230,220) if k%2 else (200,200,190))
    for k in range(26): x=k*80+random.Random(k).uniform(0,20); [d.rectangle([x,y,x+30,y+8],fill=(40,40,40)) for y in range(60,880,90)]
    d.rectangle([0,860,W,H],fill=(50,60,40)); fog(im,820,90)
    if hut: put(im,'hut',1300,1040,760)
    if mortar:
        g=Image.new('RGBA',(700,700),(0,0,0,0)); gd=ImageDraw.Draw(g)
        gd.polygon([(200,380),(500,380),(450,620),(250,620)],fill=(110,100,96),outline=(40,36,34)); gd.ellipse([190,350,510,410],fill=(90,80,76),outline=(40,36,34),width=4)
        gd.ellipse([270,170,430,330],fill=(240,214,190),outline=(40,30,30),width=4); gd.ellipse([250,150,450,250],fill=(200,200,205)); gd.polygon([(350,250),(330,290),(372,288)],fill=(220,180,160))
        for sg in (-1,1): gd.ellipse([350+sg*36-14,236,350+sg*36+14,262],fill=(20,20,20))
        gd.rectangle([318,300,382,312],fill=(150,150,160)); gd.line([(470,380),(620,80)],fill=(120,90,60),width=16); gd.ellipse([240,330,460,420],fill=(80,60,80))
        g=g.rotate(8,resample=Image.BICUBIC); im.alpha_composite(g,(700,120)); fog(im,760,60)
    return vignette(im)
def baba_two():
    im=grad((30,20,30),(10,8,12)); d=ImageDraw.Draw(im,'RGBA'); d.rectangle([W//2,0,W,H],fill=(40,60,40))
    d.text((W*0.25,140),"VILLAIN",font=ANTON(100),fill=(255,90,90),anchor='mm'); d.text((W*0.75,140),"HELPER",font=ANTON(100),fill=(150,240,150),anchor='mm')
    put(im,'hut',W*0.25,980,620); put(im,'hut',W*0.75,980,620,flip=True); d=ImageDraw.Draw(im); d.text((W//2,560),"?",font=ANTON(240),fill=(255,214,120),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
    return im
def sleepy(dullahan=False):
    im=grad((14,18,30),(40,44,60)); stars(im,90,seed=91,ymax=380); moon(im,1600,180,70,(255,236,200))
    hills(im,780,30,(26,30,30),seed=92); d=ImageDraw.Draw(im)
    if not dullahan:
        d.rectangle([200,600,900,820],fill=(110,60,40)); d.polygon([(170,610),(550,440),(930,610)],fill=(80,40,30)); d.rectangle([380,680,720,820],fill=(20,14,10))
    for x in (1000,1150,1800): bare(d,x,820,420,seed=x)
    put(im,'horse',1350 if not dullahan else 1000,1020,760)
    if dullahan:
        glow(im,1240,720,90,(255,200,100),200); d=ImageDraw.Draw(im); d.ellipse([1195,670,1285,770],fill=(255,220,150)); d.arc([1215,700,1265,750],20,160,fill=(60,30,10),width=6)
        for sg in (-1,1): d.ellipse([1240+sg*18-7,700,1240+sg*18+7,716],fill=(60,30,10))
    fog(im,880,80); return vignette(im)
def book():
    im=grad((40,30,24),(14,10,8)); d=ImageDraw.Draw(im,'RGBA')
    d.rounded_rectangle([560,120,1360,1000],20,fill=(90,40,30),outline=(40,16,10),width=10); d.rectangle([600,160,1320,960],outline=(220,180,90),width=6)
    d.text((960,330),"THE LEGEND OF",font=ANTON(80),fill=(230,200,120),anchor='mm'); d.text((960,450),"SLEEPY HOLLOW",font=ANTON(110),fill=(240,214,130),anchor='mm')
    put(im,'horse',960,860,330,alpha=0.85); d.text((960,920),"Washington Irving · 1820",font=P(36),fill=(230,200,120),anchor='mm')
    return vignette(im,0.4)
def goldpin():
    im=card("GOLD",["Even a single golden pin","can send the Dullahan away."],bgc=((30,24,10),(10,8,4)),accent=(255,214,90),icon='horse',iconh=700)
    d=ImageDraw.Draw(im,'RGBA'); d.line([(200,800),(700,700)],fill=(240,200,80),width=12); d.ellipse([680,680,730,730],fill=(255,220,100)); glow(im,450,750,200,(255,220,120),80)
    return im
def banner_card():
    p='/home/claude/s6/Monster Roulette Banner.png'
    im=grad((30,10,20),(10,6,14))
    if os.path.exists(p):
        b=Image.open(p).convert('RGBA'); r=W/b.width; b=b.resize((W,int(b.height*r))); im.alpha_composite(b,(0,(H-b.height)//2))
    return im
def news():
    return paper("THE DAILY GAZETTE","MONSTER SIGHTED!","Witnesses describe glowing eyes","EXTRA EDITION")
