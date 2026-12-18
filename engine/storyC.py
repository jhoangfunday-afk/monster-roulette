from gen6 import *
from story import draw_shuck
import storyA as A, storyB as B
cfg=dict(hk='shuck',sk='collie',hname='BLACK SHUCK',sname='BORDER COLLIE',ticker="BLACK SHUCK SIGHTED  -  TIKTOK: 'OH NO'  -  EXPERTS: 'ALSO OH NO'",
 joke="RARITY: ^RARE. SMARTEST DOG IN THE *COUNTY.",vs="*BLACK *SHUCK VERSUS THE *COLLIE. LET'S GO.")
LINES=[('calm', 'Midnight on a farm by the sea. A kid looks out of the window.'), ('ominous', 'A huge black dog with red eyes walks out of the fog.'), ('tense', "It's Black Shuck. Legend says if you see him, bad luck follows."), ('tense', 'He creeps toward the sheep and the farmhouse.'), ('fight', "Then the farm's border collie runs in."), ('tense', "She doesn't bark. She crouches low and stares."), ('ominous', 'Shuck growls so loud the ground shakes.'), ('tense', 'They circle each other. Neither one blinks.'), ('chaos', 'He lunges. She dodges and nips his ankle.'), ('whimsical', 'A ghost dog just got bitten by a collie.'), ('fight', 'Shuck is furious. He gets ready to attack.'), ('whimsical', "But she's herding him. Left. Left. Right."), ('whimsical', 'He walks exactly where she wants him to.'), ('whimsical', 'Into the barn. Gate shut. Locked.'), ('whimsical', 'Black Shuck is now the biggest sheep on the farm.'), ('warm', 'A fair fight, won with brains.'), ('warm', 'The farmer and the kid come out to see.'), ('warm', 'The kid hugs the collie. Good girl.')]
SFX=[(0,0.0,'rumble',.4),(1,0.5,'rumble',.7),(1,1.6,'heart',.7),(2,0.3,'boomS',.6),(3,0.6,'heart',.7),(4,0.0,'whoosh2',.9),(4,0.2,'bark',.8),(5,0.5,'growl',.5),(6,0.0,'growl',1.0),(6,0.3,'boom',.9),(7,0.3,'heart',.6),
 (8,0.2,'whoosh',.8),(8,1.4,'crack',.9),(8,1.4,'pop',.8),(9,0.4,'womp',.9),(10,0.0,'growl',1.0),(10,0.1,'boom',.9),(11,0.3,'bark',.7),(11,1.0,'bark',.7),(11,1.9,'bark',.7),(12,0.5,'womp',.7),(13,1.2,'crack',.9),(13,1.8,'boom',.9),
 (14,0.4,'womp',.9),(14,1.0,'bell',.5),(15,0.5,'shimmer',.6),(16,0.5,'clink',.5),(17,0.5,'shimmer',.7)]
CO=lambda crouch=False: S_('co',SP.collie,560,420,crouch)
SH=lambda: S_('sh',SP.sheep); FA=lambda: S_('fa',SP.farmer)
def wool(im,x,gy,s):
    d=ImageDraw.Draw(im,'RGBA')
    for (dx,dy,r) in [(-190,-230,90),(-80,-330,100),(60,-340,100),(180,-270,90),(-150,-120,80),(90,-160,90),(200,-140,70),(-30,-210,90)]:
        d.ellipse([x+(dx-r)*s,gy+(dy-r)*s,x+(dx+r)*s,gy+(dy+r)*s],fill=(250,250,248,255),outline=(200,200,210,255),width=3)
def sheepflock(im,t,x0=90,y=1560,s=0.6,scared=0):
    for k,x in enumerate([x0,x0+170,x0+330]):
        put(im,SH(),x,y+(k%2)*60,s,dy=-abs(math.sin(t*9+k))*18*scared,shadow=False)
def gate(im,x,p):
    d=ImageDraw.Draw(im,'RGBA'); x0=lerp(1100,770,sm(p)); d.rectangle([x0,1130,x0+200,1340],outline=(180,150,100,255),width=10); 
    for k in range(5): d.line([(x0+k*50,1130),(x0+k*50,1340)],fill=(180,150,100,255),width=8)
    d.line([(x0,1235),(x0+200,1235)],fill=(180,150,100,255),width=10)
    if p>=1: d.ellipse([x0+80,1220,x0+120,1260],fill=(250,210,60,255),outline=(60,40,10,255),width=5)
def scene(li,lt,ld,t,st):
    u=lt/ld; im=coast().copy(); gy=1700; fx,fy,z0,z1=0.5,0.6,1.0,1.05
    def shuck(x,gyy=gy,s=0.8,face_left=True,**k):
        lay=Image.new('RGBA',(W,H),(0,0,0,0)); draw_shuck(lay,x,gyy,s,t,flip=face_left,**k); bb=lay.getbbox()
        if bb:
            bb=(max(0,bb[0]-50),max(0,bb[1]-50),min(W,bb[2]+50),min(H,bb[3]+50)); sub=lay.crop(bb); a=sub.getchannel('A'); o=a.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(5))
            rim=Image.new('RGBA',sub.size,(150,190,255,0)); rim.putalpha(o.point(lambda v:int(v*0.85))); im.alpha_composite(rim,bb[:2]); im.alpha_composite(sub,bb[:2])
    if li==0:
        particles(im,t,14,5,(255,255,230),(2,4),(8,20))
    elif li==1:
        x=kf(lt,[(0,1300),(ld,760)]); shuck(x,alpha=clamp(lt/1.5)); fx=0.6
    elif li==2:
        k=kf(lt,[(0,0.9),(ld,1.2)]); shuck(620,1760,k); z0,z1,fx,fy=1.0,1.14,0.55,0.62; im=TNT(im,(120,0,0),0.1*(0.5+0.5*math.sin(t*5)))
    elif li==3:
        sheepflock(im,t,scared=1); x=kf(lt,[(0,780),(ld,560)]); shuck(x,1700,0.8); d=ImageDraw.Draw(im,'RGBA'); d.ellipse([100,1100,180,1190],fill=(255,206,110,60))
        if lt>1.5: 
            d.rectangle([190,1125,235,1215],fill=(0,0,0,170))
        fx=0.45
    elif li==4:
        sheepflock(im,t,scared=0.3); shuck(720,1700,0.8)
        p=clamp(lt/0.6); x=lerp(-320,280,1-(1-p)**3); put(im,CO(),x,gy,0.85,rot=-6*(1-p),flip=False)
        d=ImageDraw.Draw(im,'RGBA')
        if p<1:
            for k in range(6): d.line([(x-300-k*40,gy-120-k*14),(x-60,gy-120-k*14)],fill=(255,255,255,int(180*(1-p))),width=6)
        if lt<0.2: im=TNT(im,(255,255,255),0.5*(1-lt/0.2))
        z0,z1=1.0,1.08
    elif li==5:
        sheepflock(im,t); put(im,CO(True),300,gy,0.85); shuck(720,1700,0.8); z0,z1,fx=1.0,1.14,0.5
        d=ImageDraw.Draw(im,'RGBA'); d.line([(420,gy-170),(600,gy-300)],fill=(255,255,255,90),width=3)
    elif li==6:
        k=1.0+0.06*math.sin(t*30); sheepflock(im,t,scared=1); put(im,CO(True),300,gy,0.85); shuck(720,1700,0.8*k)
        d=ImageDraw.Draw(im,'RGBA')
        for r in range(3):
            e=((t*1.2+r*0.33)%1); d.ellipse([720-420*e,gy-45*e,720+420*e,gy+45*e],outline=(255,255,255,int(220*(1-e))),width=6)
        im=cam(im,lt,ld,1.0,1.04,0.5,0.6,shake=28,sd=2).convert('RGBA')
    elif li==7:
        th=lt*1.8; cx,rx,ry=520,230,60
        xc=cx+rx*math.cos(th); yc=gy+ry*math.sin(th); xs=cx-rx*math.cos(th); ys=gy-ry*math.sin(th)
        items=[('c',xc,yc),('s',xs,ys)]; items.sort(key=lambda a:a[2])
        for nm,x,y in items:
            sc=0.8+0.1*(y-gy)/ry*0.5
            if nm=='c': put(im,CO(True),x,y,0.85*sc/0.85*0.85,flip=(xc>xs))
            else: shuck(x,y,0.8*sc,face_left=(xs>xc))
        z0,z1=1.0,1.1
    elif li==8:
        xc=300; pc=0
        if lt<0.9: xs=kf(lt,[(0,720),(0.9,420)]); dy=-260*math.sin(math.pi*clamp(lt/0.9)); xc=300+(-100*sm(clamp((lt-0.5)/0.5)))
        else: xs=kf(lt,[(0.9,420),(1.5,640)]); dy=0; xc=kf(lt,[(0.9,200),(1.3,640)])
        shuck(xs,1700,0.8,dy=dy); put(im,CO(),xc,gy,0.85,flip=False,dy=-abs(math.sin(lt*14))*10 if lt>0.9 else 0)
        if lt>1.4: stars_burst(im,680,gy-120,clamp((lt-1.4)/0.7),8)
        if 1.4<lt<1.9: 
            pass
        z1=1.1; fx=0.55
    elif li==9:
        shuck(640,1700,0.8,rot=8*math.sin(t*12),dy=-abs(math.sin(t*6))*40,ghost=2 if int(t*6)%2 else 0); put(im,CO(),300,gy,0.85,dy=-abs(math.sin(t*5))*8); fx=0.5
    elif li==10:
        k=1.15+0.03*math.sin(t*25); shuck(660,1730,0.8*k); put(im,CO(True),280,gy,0.8); im=TNT(im,(255,0,0),0.18*(0.5+0.5*math.sin(t*10))); z0,z1=1.0,1.1
        d=ImageDraw.Draw(im,'RGBA')
        for q in range(5):
            p=((t*0.9+q*0.2)%1); d.ellipse([560+q*40-20,1250-p*200,560+q*40+20,1290-p*200],fill=(230,230,240,int(110*(1-p))))
        im=cam(im,lt,ld,1.0,1.08,0.5,0.6,shake=20,sd=4).convert('RGBA')
    elif li==11:
        steps=[0,0.7,1.4,2.1]; n=sum(1 for s_ in steps if lt>=s_)-1; xs=lerp(520,780,clamp((n+clamp((lt-steps[n])/0.4))/4)); xc=xs-330
        shuck(xs,1700,0.8); put(im,CO(),xc,gy,0.85,flip=False,dy=-abs(math.sin((lt-steps[n])*8))*30*(1 if (lt-steps[n])<0.4 else 0))
    elif li==12:
        p=clamp(lt/ld); xs=lerp(780,860,p); ys=lerp(1700,1580,p); s_=lerp(0.8,0.65,p)
        put(im,CO(),xs-340,lerp(1700,1600,p),0.85*lerp(1,0.75,p),flip=False); shuck(xs,ys,s_,rot=3*math.sin(t*5)); z0,z1,fx,fy=1.0,1.15,0.65,0.62
    elif li==13:
        p=kf(lt,[(0,0),(1.6,1)]); xs=lerp(860,870,p); ys=lerp(1580,1360,p); s_=lerp(0.65,0.42,p)
        put(im,CO(),500,1560,0.85*0.7,flip=False); shuck(xs,ys,s_); gp=clamp((lt-1.6)/0.8); gate(im,870,gp); z0,z1,fx,fy=1.05,1.5,0.78,0.72
    elif li==14:
        shuck(870,1360,0.42,rot=0); wool(im,870,1340,0.42); d=ImageDraw.Draw(im,'RGBA'); 
        for q,x in enumerate((690,740)): put(im,SH(),x+0,1380,0.25,shadow=False)
        gate(im,870,1.0); eyeglow(im,845,1210,0.5); put(im,CO(),500,1560,0.6,flip=False); z0,z1,fx,fy=1.5,1.7,0.78,0.72
    elif li==15:
        put(im,CO(),400,gy,kf(lt,[(0,0.9),(ld,0.95)]),rot=1.5*math.sin(t*8),flip=False); gate(im,870,1.0); sheepflock(im,t,90,1500,0.45); z0,z1=1.1,1.0
    elif li==16:
        x=kf(lt,[(0,120),(ld,300)]); put(im,CO(),480,gy,0.9,flip=False); put(im,FA(),x,1700,0.85,rot=0); cl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(cl).polygon([(80,1100),(300,1100),(640,1700),(-80,1700)],fill=(255,214,120,70)); im.alpha_composite(cl)
    else:
        put(im,CO(),520,gy,0.95,flip=False,rot=1.5*math.sin(t*8)); put(im,FA(),300,1700,0.85,rot=-10); B.hearts(im,540,gy-420,t,5); im=TNT(im,(255,210,130),0.1+0.1*u)
    fog(im,t,50 if li not in(13,14) else 25)
    KIDP(im,li,lt,t)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    if li==0: pill(frm,W/2,560,"MIDNIGHT",(40,50,110),40)
    return frm
KIDP=kid_hook({0: 'win', 1: 'win', 2: 'win', 3: 'win', 4: 'win', 5: 'win', 16: (330, 1700, 0.5, 'calm'), 17: (700, 1720, 0.55, 'calm')})
ST=Story(cfg,LINES,scene,SFX,seed=47,Y=['SHUCK','COLLIE','BARN','GATE','FARMER','SHEEP','GOOD'],R=['KILL','LUNGES','GROWLS','ANGRY','RED','MORNING'],title='Black Shuck vs Border Collie')
ST.cap_y=660
if __name__=='__main__':
    ts=[1,4,7,9,11.5,13.2]+[ST.L[i]+ST.D[i]*0.6 for i in range(len(LINES))]
    sheet(ST,ts,'qC.jpg',cols=12); print(round(ST.END,1))
