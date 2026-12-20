"""UGC ads for Deuce & Co (Prima padel rackets). Family only: the kid, Dad, Mum. Variants A/B."""
from gen6 import *
from fx6 import *
from eng7 import S7
from shots import shade, sticker, reaction
from dualwheel import A
import rig as RG, os, family
KEYMAP={'dad':'dad2','mum':'mum2'}
FONT=A
LORA=os.path.join(os.path.dirname(__file__),'..','fonts','Lora-Italic-Variable.ttf')
def SCRIPT(n): return ImageFont.truetype(LORA,n)

def _friendly_mum():
    h=RG.head(*RG.CH['mum']['head']); sk=h.getpixel((60,205))[:3]; d=ImageDraw.Draw(h)
    d.rectangle([62,98,186,150],fill=sk+(255,)); d.ellipse([24,14,216,124],fill=(122,84,62,255),outline=(20,20,20,255),width=5); d.ellipse([52,128,112,192],fill=sk+(255,)); d.ellipse([124,128,184,192],fill=sk+(255,))
    d.rectangle([80,198,160,262],fill=sk+(255,))
    for cx in (82,154):
        d.ellipse([cx-22,138,cx+22,182],fill=(255,255,255,255),outline=(20,20,20,255),width=4); d.ellipse([cx-11,148,cx+11,172],fill=(90,60,40,255)); d.ellipse([cx-4,150,cx+3,157],fill=(255,255,255,255))
        d.arc([cx-26,112,cx+26,140],200,340,fill=(60,40,30,255),width=6)
    d.arc([88,190,152,240],20,160,fill=(110,30,40,255),width=7)
    d.ellipse([52,200,76,216],fill=(240,170,170,255)); d.ellipse([160,200,184,216],fill=(240,170,170,255))
MID=(20,27,77); CLAY=(196,104,70); GREY=(120,124,134)
GY=1440
def court():
    def mk():
        im=Image.new('RGBA',(W,H),(10,14,34,255)); d=ImageDraw.Draw(im,'RGBA')
        for y in range(0,900,4): c=int(14+y/900*20); d.rectangle([0,y,W,y+4],fill=(c,c+6,c+34,255))
        for x in (160,540,920): d.rectangle([x-70,250,x+70,268],fill=(250,250,240,255)); halo(im,x,280,170,(255,250,220),60)
        d=ImageDraw.Draw(im,'RGBA')
        d.rectangle([0,880,W,1380],fill=(70,120,170,70))
        for x in range(0,W+1,180): d.rectangle([x-6,860,x+6,1380],fill=(26,30,40,255))
        d.rectangle([0,860,W,874],fill=(26,30,40,255))
        for x in range(0,W,180):
            for k in range(3): d.line([(x+30+k*40,900),(x+10+k*40,1360)],fill=(255,255,255,40),width=6)
        d.rectangle([0,1360,W,1920],fill=(32,90,170,255))
        d.rectangle([0,1352,W,1362],fill=(250,250,250,255))
        for y in range(1362,1920,30): d.line([(0,y),(W,y)],fill=(28,82,160,255),width=2)
        d.rectangle([0,1600,W,1608],fill=(250,250,250,255))
        d.rectangle([532,1300,548,1452],fill=(30,30,36,255))
        for x in range(380,701,18): d.line([(x,1330),(x,1440)],fill=(20,20,26,180),width=2)
        for y in range(1330,1441,18): d.line([(380,y),(700,y)],fill=(20,20,26,180),width=2)
        d.rectangle([380,1322,700,1334],fill=(245,245,245,255)); d.rectangle([372,1320,384,1452],fill=(30,30,36,255)); d.rectangle([696,1320,708,1452],fill=(30,30,36,255))
        return im
    return S_('court',mk).copy()
def racket_img(col,h=900,logo=True,shine=None):
    def mk():
        s=3; w0=int(h*0.62); L=Image.new('RGBA',(w0*s,h*s),(0,0,0,0)); d=ImageDraw.Draw(L); cx=w0*s/2
        hw,hh=w0*s*0.46,h*s*0.33; hc=h*s*0.37
        d.polygon([(cx,h*s*0.62),(cx-hw*0.45,hc+hh*0.75),(cx+hw*0.45,hc+hh*0.75)],fill=col)
        pts=[]
        for k in range(90):
            th=k/90*2*math.pi; u=math.cos(th); v=math.sin(th); ww=hw*(1-0.2*max(0,u)); pts.append((cx+v*ww,hc+u*hh))
        d.polygon(pts,fill=(30,30,34)); pts2=[(cx+(x-cx)*0.94,hc+(y-hc)*0.94) for x,y in pts]; d.polygon(pts2,fill=col)
        for i in range(-3,4):
            for j in range(-2,3):
                px=cx+j*hw*0.28; py=hc-hh*0.15+i*hh*0.17
                if ((px-cx)/(hw*0.8))**2+((py-hc)/(hh*0.8))**2<1: d.ellipse([px-h*s*0.011,py-h*s*0.011,px+h*s*0.011,py+h*s*0.011],fill=(8,8,12))
        d.rounded_rectangle([cx-w0*s*0.07,h*s*0.6,cx+w0*s*0.07,h*s*0.95],int(w0*s*0.04),fill=(122,82,52))
        for k in range(9): y=h*s*0.62+k*h*s*0.037; d.line([(cx-w0*s*0.07,y),(cx+w0*s*0.07,y+h*s*0.02)],fill=(96,62,38),width=6)
        d.rounded_rectangle([cx-w0*s*0.08,h*s*0.94,cx+w0*s*0.08,h*s*0.97],10,fill=(30,30,34))
        d.arc([cx-w0*s*0.12,h*s*0.92,cx+w0*s*0.12,h*s*1.0],0,180,fill=(250,250,250),width=14)
        if logo:
            lc=(240,234,220) if col!=CLAY else (40,30,30)
            d.text((cx,hc+hh*0.55),"deuce & co",font=SCRIPT(int(h*s*0.06)),fill=lc,anchor='mm')
        return L.resize((w0,h),Image.LANCZOS)
    return S_('rk'+str(col)+str(h)+str(logo),mk)
def hero(col,lt,rot=0,x=540,y=980,h=950,spin_in=True,col2=None):
    im=Image.new('RGBA',(W,H),(0,0,0,255)); d=ImageDraw.Draw(im)
    for yy in range(0,H,6): k=yy/H; d.rectangle([0,yy,W,yy+6],fill=(int(18+20*k),int(22+18*k),int(60+30*k),255))
    halo(im,540,950,560,(140,160,255),70)
    def one(c,xx,rr,dd):
        e=clamp((lt-dd)/0.5) if spin_in else 1; r=racket_img(c,h)
        r=r.rotate(rr+(1-sm(e))*-60+3*math.sin(lt*2+xx),resample=Image.BICUBIC,expand=True)
        s=0.4+0.6*sm(e); r=r.resize((int(r.width*s),int(r.height*s)))
        im.alpha_composite(r,(int(xx-r.width/2),int(y-r.height/2+12*math.sin(lt*2.2+xx)+(1-e)*300)))
    if col2 is None: one(col,x,rot,0)
    else: one(col,320,-8,0); one(col2,760,8,0.25)
    k=((lt*0.7)%1.6)/1.6
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).polygon([(k*1600-500,300),(k*1600-380,300),(k*1600-700,1700),(k*1600-820,1700)],fill=(255,255,255,40)); im.alpha_composite(sh)
    return im
def rings(im,pts,lt):
    d=ImageDraw.Draw(im,'RGBA')
    for q,(x,y) in enumerate(pts):
        u=lt-0.3-q*0.45
        if u<0: continue
        r=30+60*((u*1.2)%1); d.ellipse([x-r,y-r,x+r,y+r],outline=(255,230,120,int(255*(1-((u*1.2)%1)))),width=6); d.ellipse([x-12,y-12,x+12,y+12],fill=(255,230,120,255))
def ballxy(p0,p1,e,arc=260):
    return lerp(p0[0],p1[0],e),lerp(p0[1],p1[1],e)-arc*math.sin(math.pi*e)
def ball(im,x,y,r=20,trail=None):
    d=ImageDraw.Draw(im,'RGBA')
    if trail:
        for k,(tx,ty) in enumerate(trail): rr=r*(0.4+0.6*k/len(trail)); d.ellipse([tx-rr,ty-rr,tx+rr,ty+rr],fill=(220,240,80,int(40+120*k/len(trail))))
    d.ellipse([x-r,y-r,x+r,y+r],fill=(220,240,60,255),outline=(90,110,20,255),width=3); d.arc([x-r*1.5,y-r*0.7,x+r*0.2,y+r*0.9],-50,50,fill=(255,255,255,255),width=3)
def person(im,key,x,P,s,t,flip=False,gy=GY,rot=0):
    key=KEYMAP.get(key,key)
    if key in ('dad2','mum2'): s=s*1.0
    sp=RG.render(key,P,t); foot=sp.info.get('foot',(sp.width//2,sp.height)); sp=shade(sp)
    if flip: sp=sp.transpose(Image.FLIP_LEFT_RIGHT)
    bb=sp.getbbox() or (0,0,sp.width,sp.height); fx=foot[0] if not flip else sp.width-foot[0]; fy=bb[3]
    s=s*1.3
    sp2=sp.resize((int(sp.width*s),int(sp.height*s)))
    if rot: sp2=sp2.rotate(rot,resample=Image.BICUBIC,expand=False)
    im.alpha_composite(sp2,(int(x-fx*s),int(gy-fy*s)))
def P_hold(t,rcol,rsh=30,rel=-60,**kw):
    P=RG.idle(t); P.update(item='racket',rcol=rcol,rsh=rsh,rel=rel); P.update(kw); return P
def P_swing(u,rcol,t,big=False):
    P=RG.idle(t); P.update(item='racket',rcol=rcol)
    if big: P.update(RG.overhead(u)); P.update(item='racket',rcol=rcol)
    else:
        if u<1: k=sm(u); P['rsh']=30-80*k; P['rel']=-60+30*k
        elif u<1.25: k=(u-1)/0.25; P['rsh']=-50+190*k; P['rel']=-30+30*k; P['lean']=10*k
        else: k=min(1,(u-1.25)/0.5); P['rsh']=140-110*k; P['rel']=-60*k; P['lean']=10-10*k
    return P
def price_card(im,lt):
    s=1+0.2*max(0,1-lt/0.2) if lt>0 else 0
    if lt<0: return
    L=Image.new('RGBA',(760,420),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle([0,0,760,420],40,fill=(250,246,236,255),outline=(20,27,77,255),width=8)
    d.text((380,120),"£109.99",font=FONT(150),fill=(20,27,77),anchor='mm')
    d.rounded_rectangle([90,230,670,330],24,fill=(200,40,60,255)); d.text((380,282),"20% OFF  ·  CODE XMAS20",font=FONT(54),fill=(255,255,255),anchor='mm')
    d.text((380,380),"£87.99 with the code  ·  ends Wed 11:59pm",font=FONT(34),fill=(60,60,70),anchor='mm')
    L=L.resize((int(760*s),int(420*s))); im.alpha_composite(L,(int(540-L.width/2),int(1050-L.height/2)))
def endcard(lt):
    im=hero(MID,lt+3,x=360,y=1020,h=700,spin_in=False,col2=CLAY); d=ImageDraw.Draw(im,'RGBA')
    d.rounded_rectangle([90,690,990,850],30,fill=(250,246,236,235)); d.text((540,770),"deuce & co",font=SCRIPT(120),fill=(20,27,77),anchor='mm')
    d.text((540,1330),"deuceand.co",font=FONT(84),fill=(255,230,120),anchor='mm')
    d.text((540,1410),"Prima  ·  £109.99  ·  20% off with XMAS20 (ends Wed)",font=FONT(38),fill=(240,240,250),anchor='mm')
    return im
def adpill(im):
    d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle([40,280,150,335],14,fill=(0,0,0,150)); d.text((95,308),"#AD",font=FONT(34),fill=(255,255,255),anchor='mm')
V={}
V['A']=dict(seed=601,lines=[
 ('tense',"Dad said he could beat me at padel. Easily."),('whimsical',"He didn't know about my new racket."),
 ('warm',"Carbon fibre, teardrop shape, 360 grams."),('fight',"First point. Dad goes for a massive smash."),
 ('fight',"It bounces off the glass... and I'm ready."),('tense',"One soft little drop shot."),
 ('chaos',"Dad dives. Dad misses. Dad meets the floor."),('party',"Game, set, kid."),
 ('whimsical',"Now Dad keeps 'borrowing' my racket."),('warm',"The Prima by Deuce & Co. Midnight or Clay."),
 ('warm',"And the price?"),('warm',"See you on court.")])
V['B']=dict(seed=602,lines=[
 ('whimsical',"Mum booked the whole family in for padel."),('whimsical',"None of us had ever played before."),
 ('warm',"Then Mum turned up with this."),('warm',"Carbon fibre, teardrop shape, 360 grams."),
 ('chaos',"Dad's first shot hits the glass. Then it hits Dad."),('whimsical',"The kid swings at absolutely nothing."),
 ('tense',"Then Mum steps up..."),('fight',"She wins every single point."),
 ('warm',"Now padel is every Sunday. And everyone wants one."),('warm',"The Prima by Deuce & Co. Midnight or Clay."),
 ('warm',"And the price?"),('warm',"See you on court.")])
KX,DX,MX=270,820,820
def make(key):
    cfg=V[key]; LINES=cfg['lines']; n=len(LINES)
    def scene(li,lt,ld,t):
        z0,z1,fx,fy=1.0,1.05,0.5,0.62; hits=[]; stick=None
        if li==n-1: im=endcard(lt); adpill(im); return im,'mid'
        if li==n-2: im=hero(MID,lt+2,y=760,h=640,spin_in=False,x=540); price_card(im,lt-0.2); adpill(im); return im,'mid'
        if li==n-3: im=hero(MID,lt,col2=CLAY,h=900); adpill(im); return cam(im,lt,ld,1.0,1.04,0.5,0.5),'mid'
        im=court()
        if key=='A':
            if li==0:
                person(im,'dad',DX,P_hold(t,GREY,head=-6,lean=-4),0.68,t); person(im,'kid',KX,P_hold(t,MID),0.72,t); z0,z1=1.15,1.0
                frm=cam(im,lt,ld,z0,z1,0.5,0.62); frm=reaction_small(frm) if False else frm
            elif li==1: im=hero(MID,lt); adpill(im); return cam(im,lt,ld,1.0,1.08,0.5,0.5),'mid'
            elif li==2:
                im=hero(MID,lt+2,spin_in=False); rings(im,[(540,640),(540,990),(540,1300)],lt); adpill(im); return cam(im,lt,ld,1.05,1.12,0.5,0.5),'mid'
            elif li==3:
                u=clamp(lt/0.8)*1.0+clamp((lt-0.8)/0.6)*0.6; person(im,'dad',DX,P_swing(u,GREY,t,big=True),0.68,t)
                person(im,'kid',KX,P_hold(t,MID,rsh=20),0.72,t,gy=GY+int(40*clamp((lt-0.9)/0.2)))
                if lt>0.95:
                    e=clamp((lt-0.95)/0.35); bx,by=ballxy((DX-60,1000),(40,1180),e,60); ball(im,bx,by,22,[ballxy((DX-60,1000),(40,1180),max(0,e-q*0.04),60) for q in range(8,0,-1)])
                    speedlines(im,t,bx,by,n=10,a=90)
                hits=[1.3]; stick=("WHAM!",200,760,lt-1.3)
            elif li==4:
                e=clamp(lt/0.8); bx,by=ballxy((40,1180),(KX+80,1150),e,150); ball(im,bx,by,22)
                person(im,'kid',KX,P_swing(clamp(lt/0.9),MID,t),0.72,t); person(im,'dad',DX,P_hold(t,GREY),0.68,t); z0,z1=1.1,1.25; fx=0.3
            elif li==5:
                u=1.0+clamp(lt/1.4)*0.5; person(im,'kid',KX,P_swing(u,MID,t),0.72,t); person(im,'dad',DX,P_hold(t,GREY,head=8),0.68,t)
                e=clamp(lt/(ld*0.85)); bx,by=ballxy((KX+90,1150),(640,1430),e,260); ball(im,bx,by,22,[ballxy((KX+90,1150),(640,1430),max(0,e-q*0.03),260) for q in range(8,0,-1)])
                z0,z1,fx=1.0,1.25,0.55
            elif li==6:
                e=clamp(lt/0.7); rot=lerp(0,80,sm(e)); dxp=lerp(DX,660,sm(e)); P=P_hold(t,GREY,rsh=-120,rel=0,lsh=-140); person(im,'dad',dxp,P,0.68,t,rot=rot,gy=GY+int(60*e))
                ball(im,640,1430,22); person(im,'kid',KX,P_hold(t,MID),0.72,t); hits=[0.7]; stick=("THUD!",700,1200,lt-0.7)
            elif li==7:
                P=RG.wave(t,P_hold(t,MID)); P.update(item='racket',rcol=MID,rsh=150+15*math.sin(t*10)); person(im,'kid',KX+60,P,0.8,t,gy=GY-int(abs(math.sin(t*6))*30))
                P2=P_hold(t,GREY,rsh=-120,rel=0); person(im,'dad',780,P2,0.68,t,rot=80,gy=GY+60); confetti(im,lt)
            elif li==8:
                person(im,'dad',650,P_hold(t,MID,rsh=60,rel=-90,head=-8),0.75,t); person(im,'kid',300,dict(RG.idle(t),lsh=60,rsh=-60,lel=-90,rel=90,head=10),0.72,t)
                stick=("*ADMIRES*",900,1180,lt-0.4)
        else:
            if li==0:
                person(im,'mum',540,P_hold(t,CLAY,rsh=150,rel=-20),0.66,t); person(im,'dad',850,dict(RG.idle(t),head=-10,lean=-3),0.6,t); person(im,'kid',220,dict(RG.idle(t),head=10),0.66,t); z0,z1=1.12,1.0
            elif li==1:
                person(im,'dad',800,dict(RG.idle(t),lsh=-30,rsh=30,lel=60,rel=-60),0.62,t); person(im,'kid',280,dict(RG.idle(t),lsh=-30,rsh=30,lel=60,rel=-60),0.66,t)
                stick=("?!",540,1000,lt-0.3)
            elif li==2: im=hero(CLAY,lt); adpill(im); return cam(im,lt,ld,1.0,1.08,0.5,0.5),'mid'
            elif li==3:
                im=hero(CLAY,lt+2,spin_in=False); rings(im,[(540,640),(540,990),(540,1300)],lt); adpill(im); return cam(im,lt,ld,1.05,1.12,0.5,0.5),'mid'
            elif li==4:
                u=clamp(lt/0.6); person(im,'dad',DX,P_swing(u+clamp((lt-0.6)/0.3)*0.5,GREY,t),0.68,t)
                if lt<1.2: e=clamp((lt-0.6)/0.5); bx,by=ballxy((DX+40,1150),(1060,1000),e,60)
                else: e=clamp((lt-1.2)/0.4); bx,by=ballxy((1060,1000),(DX,980),e,40)
                if lt>0.6: ball(im,bx,by,22)
                hits=[1.1,1.6]; stick=("BONK!",DX-300,780,lt-1.6)
            elif li==5:
                person(im,'kid',KX,P_swing(clamp(lt/0.8)*1.6,GREY,t),0.72,t); e=clamp(lt/1.2); bx,by=ballxy((700,1100),(-40,1250),e,120); ball(im,bx,by,22)
                stick=("WHOOSH",KX+330,860,lt-0.9)
            elif li==6:
                person(im,'mum',MX,P_hold(t,CLAY,rsh=-20,rel=-40),0.68,t); person(im,'kid',KX,dict(RG.idle(t),head=8),0.62,t,gy=GY-40); person(im,'dad',120,dict(RG.idle(t),head=8),0.58,t,gy=GY-60)
                z0,z1,fx,fy=1.0,1.3,0.72,0.62
            elif li==7:
                k=int(lt/0.7); u=(lt%0.7)/0.7*1.5; person(im,'mum',MX,P_swing(u,CLAY,t),0.68,t)
                e=(lt%0.7)/0.7; bx,by=ballxy((MX-60,1120),(160,1430),e,200); ball(im,bx,by,22,[ballxy((MX-60,1120),(160,1430),max(0,e-q*0.04),200) for q in range(8,0,-1)])
                person(im,'kid',KX,dict(RG.idle(t),lsh=-60,rsh=60,lel=0,rel=0),0.62,t,gy=GY-40); person(im,'dad',120,dict(RG.idle(t),lsh=-60,rsh=60),0.58,t,gy=GY-60)
                d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle([700,700,1000,800],20,fill=(0,0,0,170)); d.text((850,750),"MUM %d - 0"%min(6,k+1),font=FONT(56),fill=(255,230,120),anchor='mm')
            elif li==8:
                person(im,'mum',540,P_hold(t,CLAY,rsh=150,rel=-20),0.66,t); person(im,'dad',850,P_hold(t,MID,rsh=150,rel=-20),0.6,t); person(im,'kid',220,P_hold(t,MID,rsh=150,rel=-20),0.66,t)
        adpill(im)
        frm=cam(im,lt,ld,z0,z1,fx,fy)
        for h in hits: frm=hit(frm,lt,h,540,1000,seed=li+int(h*10),big=0.8)
        if stick: frm=sticker(frm,stick[0],stick[1],stick[2],stick[3],seed=li,col=(255,220,90),size=0.85)
        return frm,'mid'
    def reaction_small(f): return f
    sfx=[]
    for i,(m,txt) in enumerate(LINES):
        sfx.append((i,0.0,'whoosh',.3))
    if key=='A': sfx+=[(1,0.1,'shimmer',.8),(2,0.3,'pop',.6),(2,0.75,'pop',.6),(2,1.2,'pop',.6),(3,0.9,'whoosh2',1.0),(3,1.3,'boom',1.0),(4,0.8,'clap',.8),(5,0.2,'riser',.6),(5,1.6,'pop',.8),(6,0.7,'boom',1.0),(6,0.75,'womp',.7),(7,0.0,'clap',1.0),(7,0.1,'shimmer',.8),(8,0.4,'womp',.4),(9,0.1,'shimmer',.6),(10,0.2,'bell',.6),(10,0.25,'pop',1.0)]
    else: sfx+=[(2,0.1,'shimmer',.8),(3,0.3,'pop',.6),(3,0.75,'pop',.6),(3,1.2,'pop',.6),(4,0.6,'clap',.7),(4,1.1,'crack',.7),(4,1.6,'pop',1.0),(5,0.9,'whoosh2',.9),(5,1.0,'womp',.5),(6,0.2,'riser',.8)]+[(7,k*0.7+0.5,'clap',.7) for k in range(4)]+[(8,0.1,'shimmer',.6),(9,0.1,'shimmer',.6),(10,0.2,'bell',.6),(10,0.25,'pop',1.0)]
    return S7(LINES,['wide']*n,scene,None,sfx,lambda t:Image.new('RGB',(W,H)),0.0,seed=cfg['seed'],
              Y={'PADEL.','PADEL','RACKET.','THIS.','KID.','PRICE?','COURT.','MIDNIGHT','CLAY.','PRIMA'},R={'DAD','DAD.',"DAD'S",'SMASH.','FLOOR.','NOTHING.','MUM'},B={'CARBON','TEARDROP','360','GLASS...','GLASS.','DROP'},
              minD={n-1:3.4,n-2:3.0,3:2.2,6:2.6 if key=='A' else 2.4,7:3.2 if key=='B' else 2.0},fade=0.8)
def confetti(im,lt,seed=1,n=60):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for q in range(n):
        x=r.uniform(0,W)+40*math.sin(lt*3+q); y=-50+(lt*r.uniform(300,700)+r.uniform(0,600))
        if y>1450: continue
        d.rectangle([x-10,y-6,x+10,y+6],fill=r.choice([(255,80,80),(255,220,90),(120,200,255),(140,255,140)])+(255,))
