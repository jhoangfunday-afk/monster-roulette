import math, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from engine import *
from chars2 import *
from chars3 import mum, room_bg, tree, chain
from story import draw_kid, scaled, spr, ring, kidS
import intro3
from intro3 import ticker
CAPS_ON=True
KR=lambda:spr('kr',krampus); MU=lambda:spr('mu',mum); RO=lambda:spr('ro',roomba)
def put_c(im,sp,x,gy,rot=0,alpha=1.0,dy=0,pivot=None):
    if rot: sp=sp.rotate(rot,expand=True,resample=Image.BICUBIC,center=pivot or (sp.width/2,sp.height))
    if alpha<1: sp=sp.copy(); sp.putalpha(sp.getchannel('A').point(lambda v:int(v*alpha)))
    im.alpha_composite(sp,(int(x-sp.width/2),int(gy-sp.height+dy)))
def draw_k(im,x,gy,s,t,rot=0,alpha=1.0,dy=0,rage=0):
    sp=scaled('k',KR(),s); 
    if rage>0:
        a=np.asarray(sp).astype('float32'); a[...,0]=np.minimum(255,a[...,0]+90*rage); sp=Image.fromarray(a.astype('uint8'),'RGBA')
    shadow_ell(im,x,gy,sp.width*0.9,110); put_c(im,sp,x,gy,rot+math.sin(t*3)*1.2,alpha,dy)
def draw_m(im,x,gy,s,t,alpha=1.0,dy=0):
    sp=scaled('m',MU(),s); shadow_ell(im,x,gy,sp.width*0.8,110); put_c(im,sp,x,gy,math.sin(t*6)*1.2,alpha,dy)
def draw_r(im,x,gy,s,t,rot=0,dead=False,dy=0):
    sp=scaled('r',RO(),s)
    if dead:
        sp=sp.resize((sp.width,int(sp.height*0.45)),Image.LANCZOS); d=ImageDraw.Draw(sp); cx,cy=sp.width*0.5,sp.height*0.42; d.line([(cx-20,cy-14),(cx+20,cy+14)],fill=(255,255,255,255),width=7); d.line([(cx-20,cy+14),(cx+20,cy-14)],fill=(255,255,255,255),width=7)
    shadow_ell(im,x,gy,sp.width*0.9,100); put_c(im,sp,x,gy,rot,1.0,dy)
def draw_slipper(im,x,y,rot):
    sp=SS(120,80); sp.rr([6,10,114,70],30,(240,200,220)); sp.rr([6,30,70,70],24,(200,60,100)); sp=sp.out().rotate(rot,expand=True,resample=Image.BICUBIC); im.alpha_composite(sp,(int(x-sp.width/2),int(y-sp.height/2)))
CAPS=[
 (14.3,16.4,"CHRISTMAS EVE. ^MIDNIGHT"),(16.4,18.6,"YOU'RE *STILL* AWAKE"),(18.8,21.0,"MUM'S ONE ^RULE"),(21.0,23.0,"BE ASLEEP BY *12*"),(23.0,25.0,"OR ^HE COMES"),
 (25.4,27.2,"*JINGLE* ^JINGLE"),(27.2,29.0,"THE CHIMNEY ^RUMBLES"),(29.4,31.0,"HOLY ^SH*T"),
 (31.2,33.4,"KRAMPUS. ^LEGENDARY"),(33.4,37.0,"CHECKING THE *NAUGHTY* *LIST*"),(37.0,40.0,"WE ARE ^COOKED COOKED"),
 (40.6,43.0,"THEN SOMETHING *BEEPS*"),(43.0,46.0,"A ^ROOMBA"),
 (46.2,48.2,"IT HAS *12%* BATTERY"),(48.3,50.2,"IT BUMPS HIS ^FOOT"),(50.4,52.0,"HE ^WHIPS IT"),(52.0,54.0,"IT SUCKS UP HIS *CHAIN*"),(54.0,55.2,"HE ^FALLS"),(55.6,57.4,"^CRUNCH."),
 (57.4,59.4,"THE SAVIOUR ^LOST"),(59.4,61.4,"HE'S KICKING YOUR *A$$*"),(61.4,63.2,"A ~LIGHT TURNS ON"),(63.6,66.2,"WHAT THE ^HELL IS GOING ON"),(66.2,68.0,"KRAMPUS ^FREEZES"),(68.0,70.0,"KRAMPUS ^LEAVES"),
 (70.2,72.2,"CHRISTMAS ^MORNING"),(72.2,74.0,"MUM *FIXED* IT. SORT OF"),(74.0,75.6,"BUT HER ^SHADOW..."),(75.6,77.0,"HAS ^HORNS"),
]
def cy_for(t):
    if 31<=t<40: return 360
    if 46<=t<70: return 640
    return 1010
def story_frame(t):
    if t<14.0: return intro3.intro_frame(t)
    # ---- A 14-25
    if t<25.0:
        u=t-14; im=room_bg(); tree(im,t,330); 
        draw_kid(im,640,1780,0.9,'calm' if t<21 else 'scared',t,tremble=(3 if t>=23 else 0))
        frm=cam(im,u,11,1.0,1.1,0.5,0.7)
        if t<22: pill(frm,200,205,"SCREEN TIME: 9H",(190,30,40),30)
    # ---- B 25-31 bells + reveal
    elif t<31.0:
        u=t-25; im=room_bg(); tree(im,t,330)
        k=sm(clamp((t-28.6)/1.0)) if t>=28.6 else 0
        if k>0: draw_k(im,860,1500-(1-k)*0,lerp(0.4,0.95,k) if False else 0.95,t,alpha=1.0, dy=(1-k)*380)
        draw_kid(im,420,1780,0.9,'shock' if t>=28.6 else 'scared',t,tremble=5)
        sh=0
        if 27.2<=t<28.6: sh=10
        frm=cam(im,u,6,1.0,1.08,0.5,0.7,shake=sh,sd=int(t*30))
        d=ImageDraw.Draw(frm)
        if 25.4<=t<27.2: d.text((300+8*math.sin(t*30),820),"JINGLE JINGLE",font=font(76),fill=(255,214,60),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
        if t>=28.6: ticker(frm,t,"KRAMPUS SPOTTED  -  TIKTOK COMMENTS: 'WE'RE COOKED'  -  RUN",y=215)
    # ---- C 31-40 naughty scan
    elif t<40.0:
        u=t-31; im=room_bg(); tree(im,t,330)
        draw_k(im,740,1760,1.0,t,rage=0.0); draw_kid(im,250,1780,0.8,'scared',t,tremble=6)
        shk=0
        if t>=38.4: shk=16*math.exp(-((t-38.4)*2.5%1)*4)
        frm=cam(im,u,9,1.0,1.06,0.5,0.7,shake=shk,sd=int(t*20)); d=ImageDraw.Draw(frm,'RGBA')
        if 33.4<=t<37.4:
            q=(t-33.4)/4.0; yy=int(1180+560*abs(math.sin(q*9))); d.rectangle([40,yy,480,yy+8],fill=(255,80,80,230)); d.rectangle([40,yy-60,480,yy],fill=(255,80,80,50))
            n=min(97,int(97*clamp(q*1.15))); pill(frm,260,1050,"NAUGHTY: %d%%"%n,(170,30,40),38)
        ticker(frm,t,"KRAMPUS SPOTTED  -  TIKTOK COMMENTS: 'WE'RE COOKED'  -  RUN",y=215)
    # ---- D 40-46 roomba arrives
    elif t<46.0:
        u=t-40; im=room_bg(); tree(im,t,330)
        draw_k(im,740,1760,1.0,t); draw_kid(im,150,1890,0.6,'shock',t,tremble=4)
        rx=lerp(-200,420,sm(clamp((u-1.0)/4.0))); draw_r(im,rx,1790,0.55,t,rot=math.sin(t*20)*2)
        frm=cam(im,u,6,1.0,1.05,0.5,0.7); d=ImageDraw.Draw(frm)
        if 1.5<u<4.5: d.text((rx+60,1450),"BEEP BEEP" if int(t*4)%2 else "BEEP!",font=font(60),fill=(255,255,255),anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
        if u>4.5: d.text((820,820),"?",font=font(int(180*clamp((u-4.5)/0.2))+1),fill=(255,214,60),anchor='mm',stroke_width=10,stroke_fill=(0,0,0))
    # ---- E fight 46-70
    elif t<70.0:
        u=t-46; im=room_bg(); tree(im,t,330); gy=1760
        kx=720; kr=0; ka=1.0; kdy=0; ks=1.0; rage=0.0; rx=330; rrot=0; rdead=False; rdy=0
        kidx=140; kidgy=1890; kid_hold=False; kid_s=0.6; kid_e='shock'
        mx=None
        if u<1.5: rx=lerp(-200,330,sm(u/1.5))
        elif u<2.4: rx=lerp(330,570,sm((u-1.5)/0.9)); rrot=math.sin(u*40)*8
        elif u<4.4: rx=lerp(570,430,sm((u-2.4)/2.0))
        elif u<4.9: p=(u-4.4)/0.5; rx=lerp(430,140,sm(p)); rrot=170*sm(p); rdy=-160*math.sin(p*math.pi)
        elif u<6.0: rx=140; rrot=170+math.sin(u*30)*6
        elif u<6.6: p=sm((u-6.0)/0.6); rx=140; rrot=lerp(170,360,p)
        elif u<9.6: rx=lerp(140,200,sm((u-6.6)/1.5)); rrot=math.sin(u*40)*3
        else: rx=250; rdead=True
        # tug
        tug=6.0<=u<8.0
        if tug: kx=lerp(720,600,sm((u-6.0)/2.0))+math.sin(u*35)*5
        if 8.0<=u<9.0: p=sm((u-8.0)/0.5) if u<8.5 else 1.0; kr=-65*p if u<8.5 else lerp(-65,0,sm((u-8.5)/0.5)); kx=600; kdy=0
        if 9.0<=u<9.6: p=(u-9.0)/0.6; kx=lerp(600,300,sm(p)); kdy=-140*math.sin(p*math.pi); rage=1.0; kr=0
        if u>=9.6 and u<12.6: kx=300; rage=1.0*(1-clamp((u-10)/2.6))
        if u>=12.6 and u<16.4: p=sm(clamp((u-12.6)/1.6)); kx=lerp(300,520,p)
        if 16.4<=u<19.5: kx=lerp(520,720,sm(clamp((u-16.4)/3.0)))+math.sin(u*40)*4
        # krampus flee
        if u>=19.5: p=sm(clamp((u-19.5)/2.0)); kx=lerp(720,840,p); gyk=lerp(gy,1420,p); ks=lerp(1.0,0.5,p); ka=1-clamp((p-0.7)/0.3)
        else: gyk=gy
        # kid grab
        if 12.6<=u<16.4: kid_hold=True
        if u>=16.4: kidx=lerp(kx_ if False else 560,560,0); kidgy=1790; kid_s=0.85; kid_e='scared' if u<22 else 'calm'
        # draw order: roomba, krampus, kid
        # chain
        if 4.4<=u<9.0:
            hx=kx-110; hy=gyk-460
            if u<4.9: chain(im,hx,hy,lerp(hx,rx,(u-4.4)/0.5),lerp(hy,1700,(u-4.4)/0.5),t,60)
            else: chain(im,hx,hy,rx+150,1730,t,30 if not tug else 8)
        draw_r(im,rx,1790,0.8,t,rot=rrot,dead=rdead,dy=rdy)
        if ka>0.02: draw_k(im,kx,gyk,0.95*ks,t,rot=kr,alpha=ka,dy=kdy,rage=rage)
        if kid_hold: draw_kid(im,kx-150+math.sin(t*8)*8,gyk-340,0.6,'shock',t,tremble=8,tilt=math.sin(t*6)*10)
        else: draw_kid(im,kidx,kidgy,kid_s,kid_e,t,tremble=(5 if u>=16.4 else 0))
        # debris after stomp
        if 9.6<=u<11.0:
            e=u-9.6; rr_=random.Random(3); d_=ImageDraw.Draw(im,'RGBA')
            for i in range(14): a=rr_.uniform(0,6.28); vx=math.cos(a)*rr_.uniform(150,520); vy=-abs(math.sin(a))*rr_.uniform(200,600); x=300+vx*e; y=1700+vy*e+900*e*e; d_.ellipse([x-9,y-9,x+9,y+9],fill=(160,168,200,int(255*(1-e/1.4))))
        # mum
        if u>=14.4:
            p=sm(clamp((u-14.4)/1.2)); mxx=lerp(-80,90,p) if u<16.4 else lerp(90,400,sm(clamp((u-16.4)/3.0)))
            if u<16.0: 
                g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).rectangle([0,700,200,1900],fill=(255,240,180,int(150*p))); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(30)))
            draw_m(im,mxx,1850,0.95+0.1*clamp((u-16.4)/3.0),t)
        # slipper
        if 19.8<=u<20.4:
            q=(u-19.8)/0.6; draw_slipper(im,lerp(520,800,q),lerp(1400,1500,q)-120*math.sin(q*math.pi),q*900)
        frm=cam(im,u,24,1.0,1.05,0.5,0.75); d=ImageDraw.Draw(frm)
        # effects
        HITS=[(2.3,640,1700,1),(4.45,430,1700,0),(8.5,600,1500,1),(9.6,300,1700,2),(20.3,760,1450,1)]
        ph_=None
        for ht,cxh,cyh,ty in HITS:
            dt=u-ht
            if 0<=dt<0.9: ph_=(dt,ht,cxh,cyh,ty)
        if ph_:
            dt,ht,cxh,cyh,ty=ph_
            if dt<0.04 and ty!=1: frm=impact_frame(frm,cxh,cyh,seed=int(ht*10))
            else:
                frm=sparks(frm,cxh,cyh,dt/0.9,seed=int(ht*10),col=(255,210,90),n=(60 if ty==2 else 30)); frm=flash(frm,(0.6 if ty==2 else 0.3)*max(0,1-dt/0.25)); frm=chroma(frm,10*max(0,1-dt/0.35))
                if dt<0.5: frm=cam(Image.fromarray(np.asarray(frm)).convert('RGBA'),0,1,1.0,1.0,0.5,0.5,shake=(80 if ty==2 else 35)*(1-dt/0.5),sd=int(dt*60))
        d=ImageDraw.Draw(frm)
        if 9.8<=u<10.8: d.text((W/2,410),"CRUNCH!",font=font(150),fill=(255,90,90),anchor='mm',stroke_width=12,stroke_fill=(0,0,0))
        if 4.5<=u<5.3: d.text((W/2,410),"WHIP!",font=font(140),fill=(255,214,60),anchor='mm',stroke_width=12,stroke_fill=(0,0,0))
        if 6.2<=u<8.0: d.text((260,1420+int(8*math.sin(u*40))),"VRRRRR",font=font(80),fill=(255,255,255),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
        if 8.4<=u<9.0: d.text((W/2,410),"THUD",font=font(130),fill=(255,214,60),anchor='mm',stroke_width=12,stroke_fill=(0,0,0))
        if 20.3<=u<21.0: d.text((W/2,410),"WHACK!",font=font(150),fill=(255,214,60),anchor='mm',stroke_width=12,stroke_fill=(0,0,0))
        if 16.0<=u<18.0: 
            sc_=1.0+0.04*math.sin(u*40); d.text((W/2+8*math.sin(u*45),400),"WHAT. IS. GOING. ON.",font=font(int(64*sc_)),fill=(255,60,60),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
        if 22.4<=u<24.0: d.text((W/2,380),"GO. TO. BED.",font=font(100),fill=(255,60,60),anchor='mm',stroke_width=10,stroke_fill=(0,0,0))
        if 23.2<=u<24.0: pill(frm,560,1100,"yes mum...",(60,60,80),44)
        for a_,b_,lab,col_ in [(1.0,2.4,"ROOMBA: SPIN CYCLE",(30,100,200)),(4.4,6.0,"KRAMPUS: CHAIN LASH",(170,30,40)),(6.0,8.0,"ROOMBA: TURBO SUCTION",(30,100,200)),(9.4,10.8,"KRAMPUS: STOMP",(170,30,40)),(10.8,12.4,"ROOMBA: 0% BATTERY",(100,100,110)),(14.4,16.4,"MUM: UNRANKED",(120,40,150)),(19.6,21.0,"MUM: SLIPPER",(120,40,150))]:
            if a_<=u<b_: pill(frm,W/2,300,lab,col_,36)
    # ---- F morning 70-77
    elif t<77.0:
        u=t-70; im=room_bg(True); tree(im,t,330)
        # shadow twist
        if u>=3.6:
            sp=scaled('ks',spr('kblk',lambda:Image.fromarray(np.where(np.asarray(krampus())[...,3:4]>0,np.array([10,20,20,160],dtype=np.uint8),np.array([0,0,0,0],dtype=np.uint8)).astype('uint8'),'RGBA')),1.7); k_=sm(clamp((u-3.6)/1.0)); a=sp.copy(); a.putalpha(a.getchannel('A').point(lambda v:int(v*k_))); im.alpha_composite(a,(int(180-a.width/2+400),int(1500-a.height)))
        draw_m(im,420,1780,0.95,t); draw_kid(im,760,1780,0.85,'calm' if u<3.6 else 'shock',t,tremble=(5 if u>=3.6 else 0))
        draw_r(im,560,1790,0.7,t,dead=True)
        d=ImageDraw.Draw(im); d.line([(520,1740),(600,1765)],fill=(230,230,230),width=8); 
        frm=cam(im,u,7,1.0,1.08,0.5,0.7)
        if u>=3.6: frm=tint(frm,(40,0,10),0.12*clamp((u-3.6)/1.0))
    # ---- G end card 77-83
    else:
        u=t-77.0; v=vgrad(W,H,(8,10,28),(40,20,60)).convert('RGB'); frm=v; particles(frm,t,30,6,(255,200,120),(2,5),(10,40)); d=ImageDraw.Draw(frm)
        sc_=0.85+0.15*sm(clamp(u/0.4))
        d.text((W/2,640),"PART 2",font=font(int(150*sc_)),fill=(255,214,60),anchor='mm',stroke_width=10,stroke_fill=(0,0,0)); d.text((W/2,820),"MUM VS KRAMPUS",font=font(int(80*sc_)),fill=(255,255,255),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
        d.text((W/2,980),"RARITY: UNRANKED",font=font(46),fill=(190,200,240),anchor='mm',stroke_width=6,stroke_fill=(0,0,0)); d.text((W/2,1050),"POWER: ???",font=font(46),fill=(190,200,240),anchor='mm',stroke_width=6,stroke_fill=(0,0,0))
        d.text((W/2,1300),"WHO'S NEXT?",font=font(100),fill=(255,84,84),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
    if 14.0<=t<77.0:
        pr=0 if t<14.5 else clamp((t-14.5)/(70-14.5))*0.9
        if t>=70: pr=lerp(0.9,1.0,clamp((t-70)/3))
        survive_bar(frm,pr)
    for a,b,txt in (CAPS if CAPS_ON else []):
        if a<=t<b: caption(frm,txt,t-a,y=cy_for(t),size=64)
    return frm
def finish(frm,fid): return grain(vignette(frm,0.5),5,fid)
