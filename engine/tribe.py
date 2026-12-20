"""UGC ad for Tribe Lifting fabric resistance bands. Family only (Dad, Mum, the kid)."""
from padel import *   # person, P_hold, confetti, adpill, friendly Mum, FONT
from shots import sticker
import rig as RG
BANDS=[("X-LIGHT","",(250,210,40)),("LIGHT","10-15 lb",(250,140,40)),("MEDIUM","15-25 lb",(70,170,80)),("HEAVY","25-35 lb",(50,110,210)),("X-HEAVY","35-75 lb",(30,30,34))]
def room():
    def mk():
        im=Image.new('RGBA',(W,H),(232,214,186,255)); d=ImageDraw.Draw(im,'RGBA')
        for x in range(0,W,90): d.rectangle([x,0,x+44,1360],fill=(226,206,176,255))
        d.rectangle([90,560,470,900],fill=(150,200,240,255),outline=(250,250,250,255),width=18); d.line([(280,560),(280,900)],fill=(250,250,250),width=12); d.line([(90,730),(470,730)],fill=(250,250,250),width=12)
        d.ellipse([380,600,440,660],fill=(255,240,150,255))
        d.rectangle([640,880,1000,1100],fill=(30,30,36,255)); d.rectangle([656,896,984,1084],fill=(50,60,90,255)); d.rectangle([780,1100,860,1130],fill=(30,30,36,255))
        d.rectangle([600,1130,1040,1360],fill=(150,100,64,255),outline=(100,64,40,255),width=6)
        d.rectangle([0,1360,W,1920],fill=(176,124,80,255))
        for y in range(1360,1920,46): d.line([(0,y),(W,y)],fill=(150,104,66,255),width=3)
        d.ellipse([60,1440,1020,1700],fill=(120,60,70,255)); d.ellipse([110,1465,970,1675],outline=(220,180,120,255),width=6)
        d.rounded_rectangle([20,1080,360,1380],40,fill=(110,120,140,255),outline=(60,66,80,255),width=6); d.rounded_rectangle([40,1180,340,1300],30,fill=(130,140,160,255))
        return im
    return S_('room',mk).copy()
def band_img(col,w=520):
    def mk():
        s=2; L=Image.new('RGBA',(w*s,int(w*0.42)*s),(0,0,0,0)); d=ImageDraw.Draw(L); W0,H0=L.size
        d.rounded_rectangle([6,6,W0-6,H0-6],int(H0*0.45),fill=col+(255,),outline=(20,20,24,255),width=8)
        d.rounded_rectangle([int(H0*0.28),int(H0*0.28),W0-int(H0*0.28),H0-int(H0*0.28)],int(H0*0.2),fill=(0,0,0,0),outline=(20,20,24,255),width=8)
        hl=tuple(min(255,c+40) for c in col)
        for x in range(30,W0-30,26): d.line([(x,14),(x-10,int(H0*0.26))],fill=hl+(140,),width=4); d.line([(x,H0-14),(x-10,H0-int(H0*0.26))],fill=hl+(140,),width=4)
        return L.resize((w,int(w*0.42)),Image.LANCZOS)
    return S_('band'+str(col)+str(w),mk)
def bg_dark():
    im=Image.new('RGBA',(W,H),(0,0,0,255)); d=ImageDraw.Draw(im)
    for yy in range(0,H,6): k=yy/H; d.rectangle([0,yy,W,yy+6],fill=(int(28+20*k),int(24+14*k),int(30+16*k),255))
    halo(im,540,950,560,(255,180,120),60); return im
def hero_bands(lt,labels=False,detail=False):
    im=bg_dark()
    for q,(nm,lb,col) in enumerate(BANDS):
        e=clamp((lt-q*0.15)/0.4)
        if e<=0: continue
        b=band_img(col,640 if detail and q==3 else 560); b=b.rotate(-12+q*6+2*math.sin(lt*2+q),resample=Image.BICUBIC,expand=True)
        y=760+q*150+(1-sm(e))*500+8*math.sin(lt*2.3+q); x=540+(q-2)*18
        if detail and q!=3: continue
        if detail: y=980
        im.alpha_composite(b,(int(x-b.width/2),int(y-b.height/2)))
        if labels and lb:
            d=ImageDraw.Draw(im,'RGBA'); u=lt-0.6-q*0.2
            if u>0: d.rounded_rectangle([830,int(y-30),1050,int(y+30)],20,fill=(255,255,255,235)); d.text((940,int(y)),lb,font=FONT(38),fill=col if col!=(250,210,40) else (150,120,0),anchor='mm')
    if detail:
        d=ImageDraw.Draw(im,'RGBA')
        for q in range(3):
            u=lt-0.3-q*0.4
            if u>0: x=340+q*200; d.ellipse([x-18,960,x+18,996],fill=(255,230,120,255)); r=30+50*((u*1.2)%1); d.ellipse([x-r,978-r,x+r,978+r],outline=(255,230,120,int(255*(1-((u*1.2)%1)))),width=5)
    return im
def squat(t,depth=1.0,arms=True):
    k=depth*(0.5-0.5*math.cos(t*4)); P=dict(RG.idle(t))
    P.update(lhip=-38*k,lkn=70*k,rhip=38*k,rkn=-70*k)
    if arms: P.update(lsh=-90*k-10,rsh=90*k+10,lel=0,rel=0)
    return P,k
def band_on(im,x,s,k,col,gy=GY,key='dad'):
    c=RG.CH[KEYMAP.get(key,key)]; S=s*1.3; kx=(c['hip_dx']+c['th']*math.sin(math.radians(38*k)))*S
    y=gy-(c['sn']*math.cos(math.radians(32*k))*0.95)*S-c['lw']*0.4*S
    d=ImageDraw.Draw(im,'RGBA'); hgt=max(10,int(c['lw']*0.9*S))
    d.rounded_rectangle([x-kx-c['lw']*0.7*S,y-hgt/2,x+kx+c['lw']*0.7*S,y+hgt/2],int(hgt/2),fill=col+(255,),outline=(20,20,24,255),width=4)
def sweat(im,x,y,t):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(3):
        p=(t*1.5+q/3)%1; d.ellipse([x+q*30-10,y+p*120-14,x+q*30+10,y+p*120+14],fill=(120,190,255,int(230*(1-p))))
def endcard(lt):
    im=hero_bands(lt+3); d=ImageDraw.Draw(im,'RGBA')
    d.rounded_rectangle([140,630,940,770],30,fill=(250,246,236,235)); d.text((540,700),"TRIBE LIFTING",font=FONT(96),fill=(30,30,34),anchor='mm')
    d.rounded_rectangle([140,1240,940,1440],30,fill=(0,0,0,170)); d.text((540,1300),"tribelifting.com",font=FONT(80),fill=(255,220,120),anchor='mm'); d.text((540,1385),"Fabric Resistance Bands  ·  Set of 5",font=FONT(40),fill=(240,240,240),anchor='mm')
    return im
def price(im,lt):
    if lt<0: return
    s=1+0.2*max(0,1-lt/0.2); L=Image.new('RGBA',(700,360),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle([0,0,700,360],40,fill=(250,246,236,255),outline=(30,30,34,255),width=8)
    d.text((350,130),"$22.97",font=FONT(150),fill=(30,30,34),anchor='mm'); d.text((350,250),"was $29.97",font=FONT(56),fill=(200,50,50),anchor='mm'); d.line([(250,250),(470,250)],fill=(200,50,50),width=6)
    d.text((350,315),"Set of 5 bands",font=FONT(36),fill=(80,80,90),anchor='mm')
    L=L.resize((int(700*s),int(360*s))); im.alpha_composite(L,(int(540-L.width/2),int(1080-L.height/2)))
LINES=[('whimsical',"Dad's New Year's resolution: get fit. Again."),('whimsical',"The gym is too far. Too busy. Too cold."),
 ('warm',"So Mum ordered these."),('warm',"Five fabric bands. Colour-coded from extra light to extra heavy."),
 ('warm',"The wide fabric means they don't roll or pinch."),('whimsical',"Dad starts on yellow. Very confident."),
 ('whimsical',"Mum goes straight for black. Doesn't even blink."),('chaos',"Dad... is still on yellow."),
 ('party',"Two weeks later, Dad's on blue. Nobody's laughing now."),('warm',"They fit in a gym bag. So no more excuses."),
 ('warm',"And the price?"),('warm',"Get stronger every day.")]
DX,MX,KX=540,820,250
def scene(li,lt,ld,t):
    n=len(LINES); z0,z1,fx,fy=1.0,1.05,0.5,0.62; stick=None
    if li==n-1: im=endcard(lt); adpill(im); return im,'mid'
    if li==n-2: im=hero_bands(lt+2); price(im,lt-0.2); adpill(im); return im,'mid'
    if li==2: im=hero_bands(lt); adpill(im); return cam(im,lt,ld,1.0,1.06,0.5,0.5),'mid'
    if li==3: im=hero_bands(lt+2,labels=True); adpill(im); return cam(im,lt,ld,1.02,1.08,0.5,0.5),'mid'
    if li==4: im=hero_bands(lt,detail=True); adpill(im); return cam(im,lt,ld,1.0,1.15,0.5,0.52),'mid'
    im=room()
    if li==0:
        person(im,'dad',300,dict(RG.idle(t),lean=-8,head=-8,lsh=-20,rsh=20,lel=-40,rel=40),0.7,t)
        person(im,'kid',800,dict(RG.idle(t),head=10),0.7,t); z0,z1,fx=1.12,1.0,0.4
        stick=("*CRUNCH*",560,1180,lt-0.5)
    elif li==1:
        P=dict(RG.idle(t)); P.update(rsh=150 if int(lt/0.7)%2==0 else 120,rel=-20,head=6*math.sin(t*5)); person(im,'dad',DX,P,0.72,t)
        person(im,'mum',MX+60,dict(RG.idle(t),lsh=60,rsh=-60,lel=-90,rel=90,head=-8),0.68,t)
    elif li==5:
        P,k=squat(t,0.6); person(im,'dad',DX,P,0.72,t); band_on(im,DX,0.72,k,BANDS[0][2]); sweat(im,DX+90,780,t)
        person(im,'kid',KX,dict(RG.idle(t),head=10),0.66,t); stick=("*STRAIN*",DX+300,1150,lt-0.6)
    elif li==6:
        P,k=squat(t*1.4,1.0); person(im,'mum',MX,P,0.7,t); band_on(im,MX,0.7,k,BANDS[4][2],key='mum')
        P2,k2=squat(t,0.4); person(im,'dad',300,P2,0.66,t); band_on(im,300,0.66,k2,BANDS[0][2]); sweat(im,380,830,t)
    elif li==7:
        P=dict(RG.idle(t),lsh=-150,rsh=150,lel=0,rel=0,head=12,lean=0); person(im,'dad',DX,P,0.72,t,rot=82,gy=GY+40); 
        person(im,'kid',KX,dict(RG.idle(t),head=12),0.66,t); person(im,'mum',MX,dict(RG.idle(t),head=-10,lsh=60,rsh=-60,lel=-90,rel=90),0.68,t)
        stick=("*FLOP*",DX+120,1100,lt-0.3)
    elif li==8:
        P,k=squat(t,0.8); person(im,'dad',DX,P,0.72,t); band_on(im,DX,0.72,k,BANDS[3][2])
        for x,key,s in ((KX,'kid',0.66),(MX+40,'mum',0.68)):
            Q=RG.wave(t,dict(RG.idle(t))); person(im,key,x,Q,s,t)
        confetti(im,lt)
    elif li==9:
        d=ImageDraw.Draw(im,'RGBA'); bx,by=540,1180
        d.rounded_rectangle([bx-260,by-150,bx+260,by+150],60,fill=(40,44,56,255),outline=(20,20,24,255),width=6); d.arc([bx-120,by-260,bx+120,by-60],180,360,fill=(20,20,24,255),width=22)
        for q,(nm,lb,col) in enumerate(BANDS):
            e=clamp((lt-q*0.2)/0.4); b=band_img(col,300); yy=lerp(700,by-60+q*12,sm(e))
            if e<1: im.alpha_composite(b,(int(bx-150+(q-2)*20),int(yy-60)))
        person(im,'dad',880,dict(RG.idle(t),rsh=140,rel=-30),0.6,t)
    adpill(im)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    if li==1:
        for q in range(min(3,int(lt/0.6)+1)): frm=sticker(frm,["*SIGH*","*YAWN*","*SHIVER*"][q],170,740+q*150,lt-q*0.6,seed=q,col=(255,220,90),size=0.7)
    if stick: frm=sticker(frm,stick[0],stick[1],stick[2],stick[3],seed=li,col=(255,220,90),size=0.8)
    return frm,'mid'
sfx=[(i,0.0,'whoosh',.3) for i in range(len(LINES))]+[(0,0.5,'pop',.6),(1,0.0,'pop',.5),(1,0.6,'pop',.5),(1,1.2,'pop',.5),(2,0.1,'shimmer',.8)]+[(3,0.15*q,'pop',.6) for q in range(5)]+[(4,0.3,'pop',.6),(5,0.6,'womp',.5),(6,0.2,'shimmer',.6),(7,0.3,'boom',.8),(7,0.35,'womp',.7),(8,0.0,'clap',1.0),(8,0.1,'shimmer',.8),(9,0.0,'whoosh2',.6),(10,0.2,'bell',.6),(10,0.25,'pop',1.0)]
ST=S7(LINES,['wide']*len(LINES),scene,None,sfx,lambda t:Image.new('RGB',(W,H)),0.0,seed=701,
      Y={'FIT.','THESE.','FIVE','EXCUSES.','PRICE?','DAY.','BLUE.'},R={"DAD'S",'DAD','DAD...','YELLOW.'},B={'MUM','BLACK.','FABRIC'},minD={11:3.4,10:3.0,6:2.6},fade=0.8)
INTRO_MOODS=[]
def intro_events(): return []
