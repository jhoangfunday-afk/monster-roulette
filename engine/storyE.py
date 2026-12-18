from gen6 import *
from fx6 import *
from chars3 import chain
import storyD as Dd
cfg=dict(hk='static',sk='krampus',hname='STATIC MAN',sname='KRAMPUS',ticker="TVS TURNING ON BY THEMSELVES  -  TIKTOK: 'UNPLUG EVERYTHING'  -  EXPERTS: 'TOO LATE'",
 joke="RARITY: *LEGENDARY. HE IS ON YOUR SIDE. FOR ONCE.",vs="*STATIC *MAN VERSUS *KRAMPUS. LET'S GO.")
LINES=[('calm', 'A farm by the sea at night. An old TV sits in the barn.'), ('ominous', 'The screen flickers on by itself.'), ('tense', 'Static Man crawls out. A TV for a head and pure noise.'), ('fight', 'He jumps through the wires and blows every light on the farm.'), ('tense', 'The farm goes dark. The kid in the farmhouse wakes up.'), ('ominous', 'Then chains rattle on the road.'), ('fight', 'Krampus has come to save the kid. Legendary rarity.'), ('chaos', 'Static Man fires his strongest attack. A million volts.'), ('whimsical', "Krampus's fur just goes fluffy."), ('whimsical', 'That was the whole attack. One percent damage.'), ('fight', 'Krampus swings his birch. One hit.'), ('whimsical', 'The static clears. The screen shows a cooking show.'), ('whimsical', 'Static Man is now a normal TV.'), ('party', 'Krampus carries him into the farmhouse.'), ('party', 'Snacks, blankets, and Krampus brought a sofa.'), ('warm', 'The farmer, the kid and Krampus watch the bake-off.'), ('warm', 'Best night in ever.')]
HP=[(100,100)]*7+[(100,99),(100,99),(100,99),(0,99)]+[(0,99)]*6
SFX=[(0,0.0,'shimmer',.4),(1,0.2,'sizzle',.8),(2,0.2,'sizzle',.9),(2,0.8,'boomS',.7),(3,0.3,'crack',.9),(3,0.9,'crack',.8),(3,1.5,'crack',.8),(4,0.2,'rumble',.6),(4,1.0,'heart',.7),(5,0.2,'clink',.6),(5,0.6,'clink',.6),(5,1.0,'clink',.6),
 (6,0.0,'boom',1.1),(6,0.2,'shimmer',.6),(7,0.0,'riser',.8),(7,1.2,'crack',1.0),(7,1.2,'sizzle',1.0),(8,0.4,'pop',.7),(9,0.3,'womp',.9),(10,0.2,'whoosh',1.0),(10,0.55,'boom',1.4),(10,0.55,'crack',1.0),(11,0.4,'bell',.6),(11,0.8,'shimmer',.6),
 (12,0.5,'pop',.6),(13,0.3,'boomS',.5),(13,1.0,'boomS',.5),(14,0.2,'shimmer',.8),(14,0.9,'pop',.6),(15,0.4,'clink',.5),(16,0.3,'shimmer',.7)]
ST_=lambda: S_('st',statictv); KR=lambda: S_('kr',krampus); KID=lambda e='calm': S_('kid'+e,kidA,e); FA=lambda: S_('fa',SP.farmer)
def staticnoise(im,x0,y0,x1,y1,t,a=255):
    r=random.Random(int(t*30)); d=ImageDraw.Draw(im,'RGBA')
    for i in range(140): x=r.uniform(x0,x1); y=r.uniform(y0,y1); c=r.randint(40,255); d.rectangle([x,y,x+12,y+7],fill=(c,c,c,a))
def tv(im,x,gy,s,t,mode='static'):
    d=ImageDraw.Draw(im,'RGBA'); w=200*s; h=160*s; y=gy-h-60*s
    d.rounded_rectangle([x-w/2,y,x+w/2,y+h],20*s,fill=(60,56,70,255),outline=(16,14,30,255),width=6); d.rectangle([x-w/2+18*s,y+16*s,x+w/2-18*s,y+h-16*s],fill=(20,20,30,255))
    for sg in(-1,1): d.line([(x+sg*40*s,gy-60*s),(x+sg*60*s,gy)],fill=(40,40,50,255),width=8)
    sx0,sy0,sx1,sy1=x-w/2+18*s,y+16*s,x+w/2-18*s,y+h-16*s
    if mode=='off': pass
    elif mode=='static': staticnoise(im,sx0,sy0,sx1,sy1,t); halo(im,x,y+h/2,int(160*s),(200,220,255),90)
    elif mode=='cook':
        d.rectangle([sx0,sy0,sx1,sy1],fill=(255,230,190,255)); cx=(sx0+sx1)/2; d.ellipse([cx-40*s,sy1-50*s,cx+40*s,sy1-10*s],fill=(200,140,80,255)); d.ellipse([cx-30*s,sy1-70*s,cx+30*s,sy1-40*s],fill=(255,250,250,255))
        d.rectangle([cx-55*s,sy0+8*s,cx+55*s,sy0+30*s],fill=(255,120,160,255)); halo(im,x,y+h/2,int(140*s),(255,220,160),80)
def bolt(im,x0,y0,x1,y1,t,w=10,col=(180,230,255)):
    r=random.Random(int(t*30)); pts=[(x0,y0)]
    for i in range(1,9): f=i/9; pts.append((lerp(x0,x1,f)+r.uniform(-40,40),lerp(y0,y1,f)+r.uniform(-40,40)))
    pts.append((x1,y1)); d=ImageDraw.Draw(im,'RGBA'); d.line(pts,fill=col+(255,),width=w); d.line(pts,fill=(255,255,255,255),width=max(2,w//3)); halo(im,x1,y1,70,col,160)
def fluff(im,x,gy,s,t):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(5)
    for i in range(40):
        a=r.uniform(0,6.28); rr=r.uniform(230,330)*s; px=x+math.cos(a)*rr*0.8; py=gy-380*s+math.sin(a)*rr; q=24+8*math.sin(t*9+i)
        d.ellipse([px-q,py-q,px+q,py+q],fill=(150,108,78,255),outline=(60,40,30,255))
def birch(im,x,y,rot):
    s=SS(140,420)
    for i in range(9): s.line([(70,400),(70+(i-4)*12,10+abs(i-4)*10)],(120,80,50),7)
    s.line([(40,300),(100,300)],(200,40,40),10); p=s.out().rotate(rot,expand=True,resample=Image.BICUBIC); im.alpha_composite(p,(int(x-p.width/2),int(y-p.height/2)))
def sofa(im,x0,x1,y):
    d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle([x0,y-200,x1,y+40],36,fill=(90,50,120,255),outline=(30,16,40,255),width=6); d.rounded_rectangle([x0-30,y-60,x1+30,y+180],36,fill=(120,70,150,255),outline=(30,16,40,255),width=6)
def indoor():
    im=Image.new('RGBA',(W,H),(0,0,0,255)); im.paste(vgrad(W,1400,(40,34,60),(70,50,70)),(0,0)); d=ImageDraw.Draw(im); d.rectangle([0,1400,W,H],fill=(90,60,50)); d.rectangle([0,1380,W,1410],fill=(120,90,70))
    d.rectangle([680,600,980,900],fill=(20,30,60),outline=(80,60,50),width=14); d.ellipse([800,640,860,700],fill=(240,240,255)); return im
def scene(li,lt,ld,t,st):
    gy=1740; fx,fy,z0,z1=0.5,0.62,1.0,1.05
    if li<=12: im=Dd.night(t) if li not in(4,) else Dd.night(t)
    if li==0: tv(im,820,1330,0.7,t,'off') ; z1=1.1; fx=0.7
    elif li==1:
        tv(im,820,1330,0.7+0.5*sm(clamp(lt/ld)),t,'static'); z0,z1,fx,fy=1.0,1.25,0.75,0.6
    elif li==2:
        p=clamp(lt/1.2); put(im,ST_(),680,gy,0.95*p+0.05,a=p,rot=(1-p)*30); tv(im,850,1330,0.7,t,'static'); staticnoise(im,560,gy-720,800,gy-560,t,90)
        if int(t*10)%3==0: halo(im,680,gy-600,200,(200,220,255),120)
    elif li==3:
        x=kf(lt,[(0,680),(0.6,420),(1.2,240)]); put(im,ST_(),x,gy,0.95,dy=-200*abs(math.sin(lt*5)),rot=10*math.sin(lt*8))
        for k,(bx,by) in enumerate([(160,1165),(730,810),(400,1250)]):
            if lt>0.3+k*0.5: bolt(im,x,gy-500,bx,by,t+k)
    elif li==4:
        put(im,ST_(),400,gy,0.95); im=TNT(im,(0,0,10),0.7); staticnoise(im,300,gy-700,500,gy-520,t); halo(im,400,gy-600,240,(200,220,255),130)
        for sg in(-1,1): halo(im,400+sg*40,gy-560,30,(255,60,60),255)
    elif li==5:
        put(im,ST_(),360,gy,0.95,flip=True); im=TNT(im,(0,0,10),0.6); x=kf(lt,[(0,1260),(ld,900)])
        lay=Image.new('RGBA',(W,H),(0,0,0,0)); put(lay,KR(),x,gy,1.0,shadow=False); im.alpha_composite(silhouette(lay,(8,4,10)))
        for sg in(-1,1): halo(im,x+sg*50,gy-1.0*760*0.75,28,(255,80,50),255)
    elif li==6:
        put(im,ST_(),300,gy,0.95,flip=True); put(im,KR(),780,gy,kf(lt,[(0,1.0),(0.3,1.12)])); im=TNT(im,(0,0,10),0.35); rays_fx(im,780,1200,a=40,n=14,seed=6,col=(255,120,80))
    elif li==7:
        e=clamp((lt-1.0)/1.4); put(im,ST_(),300,gy,0.95,flip=True,dy=-60*clamp(lt/1.0)); put(im,KR(),780,gy,1.12)
        if lt<1.0: halo(im,320,gy-560,int(80+260*lt),(180,220,255),200)
        else:
            for k in range(4): bolt(im,320,gy-560,700+k*40,gy-500+k*60,t+k,w=16)
        im=TNT(im,(120,180,255),0.2*e)
    elif li==8:
        put(im,ST_(),300,gy,0.95,flip=True); fluff(im,780,gy,1.12,t); put(im,KR(),780,gy,1.12); z0,z1,fx=1.0,1.2,0.72
    elif li==9:
        put(im,ST_(),300,gy,0.95,flip=True,rot=4*math.sin(t*12)); fluff(im,780,gy,1.12,t); put(im,KR(),780,gy,1.12); z0,z1,fx=1.15,1.0,0.5
        d=ImageDraw.Draw(im,'RGBA'); d.text((780,gy-900),"-1%",font=font(80),fill=(255,80,80),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
    elif li==10:
        p=kf(lt,[(0.2,0),(0.55,1)]); put(im,KR(),lerp(780,560,p),gy,1.12); birch(im,lerp(700,420,p),lerp(gy-1000,gy-560,p),lerp(-60,80,p))
        if lt<0.55: put(im,ST_(),300,gy,0.95,flip=True)
        else: put(im,ST_(),300,gy,0.95,flip=True,rot=-80*clamp((lt-0.55)/0.3))
    elif li==11:
        put(im,KR(),640,gy,1.0); tv(im,300,gy,1.7,t,'cook')
    elif li==12:
        put(im,KR(),640,gy,1.0); tv(im,300,gy,1.7,t,'cook'); import storyB as B; B.hearts(im,640,gy-800,t,4)
    elif li==13:
        im=Dd.night(t); x=kf(lt,[(0,700),(ld,240)]); put(im,KR(),x,gy,0.95,dy=-abs(math.sin(lt*6))*14); tv(im,x+40,gy-700,0.9,t,'cook'); halo(im,160,1165,200,(255,200,100),170)
    else:
        im=indoor(); d0=ImageDraw.Draw(im); d0.rectangle([60,1380,300,1440],fill=(110,80,60)); tv(im,180,1440,1.15,t,'cook'); sofa(im,400,960,1620)
        if li==14:
            put(im,KR(),820,1700,0.85,dy=-abs(math.sin(t*4))*8); d=ImageDraw.Draw(im,'RGBA'); d.rectangle([420,1560,640,1620],fill=(230,90,90,255)); confetti(im,t,30,4)
        elif li==15:
            put(im,KR(),840,1700,0.85); put(im,KID(),480,1640,0.55); put(im,FA(),640,1700,0.7)
        else:
            put(im,KR(),840,1700,0.85,rot=-4); put(im,KID(),480,1640,0.55); put(im,FA(),640,1700,0.7); im=TNT(im,(255,200,120),0.12); z0,z1=1.0,1.1
        halo(im,540,1300,300,(255,220,170),60)
    if li<=13: Dd.haze if False else haze(im,t,1150,1700,(150,170,220),40)
    KIDP(im,li,lt,t)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    if li==7 and lt>1.0: frm=chroma(frm,10); frm=flash(frm,0.3*max(0,1-(lt-1.0)/0.3))
    if li==10: frm=hit(frm,lt,0.55,420,1300,seed=3,big=1.6)
    if li==3: speedlines(frm,t,400,1300,n=20,a=110)
    return frm
def overlay(li,lt,ld,t,frm):
    if 6<=li<=11:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"STATIC MAN","KRAMPUS",dl,dr)
    pills={3:("SPECIAL: POWER SURGE",(60,90,170)),7:("ULTIMATE: A MILLION VOLTS",(60,90,170)),10:("ONE HIT",(170,40,40)),11:("K.O.",(170,40,40))}
    if li in pills: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
KIDP=kid_hook({0: 'win', 1: 'win', 2: 'win', 3: 'win', 4: 'win', 5: 'win', 6: 'win', 13: 'win'})
ST=Story(cfg,LINES,scene,SFX,seed=63,Y=['KRAMPUS','BIRCH','SOFA','SNACKS','TELLY','BAKE-OFF','FLUFFY'],R=['STATIC','VOLTS','NOISE','DARKNESS','FRIES'],title='Static Man vs Krampus',overlay=overlay)
ST.cap_y=660
if __name__=='__main__':
    ts=[13.2]+[ST.L[i]+ST.D[i]*0.6 for i in range(len(LINES))]
    sheet(ST,ts,'qE.jpg',cols=9); print(round(ST.END,1))
