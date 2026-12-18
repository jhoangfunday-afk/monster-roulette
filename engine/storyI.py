from gen6 import *
from fx6 import *
import storyA as Aa, storyB as Bb
cfg=dict(hk='kappa',sk='roomba',hname='KAPPA',sname='ROOMBA',ticker="RIVER MONSTER SPOTTED AT PICNIC SPOT  -  LOCALS: 'HIDE THE CUCUMBERS'",
 joke="YOUR SAVIOUR IS A HAUNTED *ROOMBA. BATTERY: ^12%.",vs="^KAPPA VERSUS A *ROOMBA.")
LINES=[('calm',"A kid has a picnic by the river."),('ominous',"Bubbles rise from the water."),('tense',"A Kappa climbs out. He wants to pull the kid into the river."),
('fight',"The saviour rolls in. A haunted Roomba."),('whimsical',"It has 12 percent battery and a lot of confidence."),('fight',"The Roomba charges and bumps the Kappa's foot."),
('whimsical',"The Kappa looks down. It didn't hurt at all."),('fight',"The Roomba tries again. Same foot. Same result."),('chaos',"The Kappa picks it up and throws it into the river."),
('whimsical',"The Roomba sinks, beeping: low battery."),('tense',"The Kappa turns back to the kid."),('ominous',"He grabs the kid's hand and pulls him into the water."),
('whimsical',"Under the river, the Kappa makes him do sumo every day."),('whimsical',"And eat cucumbers for breakfast, lunch and dinner."),('calm',"The Roomba is still down there, beeping. The saviour lost.")]
HP=[(100,100)]*5+[(99,100),(99,100),(98,100),(98,0)]+[(98,0)]*6
SFX=[(0,0.0,'shimmer',.4),(1,0.2,'splash',.6),(1,1.0,'pop',.5),(1,1.4,'pop',.5),(2,0.2,'splash',.9),(2,0.8,'boomS',.6),(3,0.2,'whoosh',.8),(3,0.9,'beep',.7),(4,0.4,'beep',.6),(4,0.6,'beep',.6),(5,0.3,'whoosh',.8),(5,1.0,'clink',.8),
 (6,0.4,'womp',.7),(7,0.3,'whoosh',.8),(7,1.0,'clink',.8),(8,0.3,'whoosh2',.9),(8,1.3,'splash',1.0),(9,0.3,'beep',.6),(9,0.9,'beep',.5),(9,1.5,'beep',.4),(10,0.3,'heart',.7),(11,0.3,'whoosh',.8),(11,1.2,'splash',1.0),
 (12,0.4,'boomS',.6),(12,1.3,'boomS',.6),(13,0.5,'pop',.6),(14,0.4,'beep',.4),(14,1.6,'beep',.3)]
K_=lambda: S_('k',SP.kappa,420,640,True,False); RB=lambda: S_('rb',roomba)
def underwater(t):
    im=vgrad(W,H,(30,110,170),(10,40,80)).convert('RGBA'); d=ImageDraw.Draw(im,'RGBA')
    for k in range(6): x=100+k*190+math.sin(t+k)*30; d.polygon([(x-40,0),(x+40,0),(x+140,1400),(x+20,1400)],fill=(160,220,255,22))
    d.rectangle([0,1640,W,H],fill=(196,178,120,255)); d.ellipse([-200,1580,W+200,1720],fill=(196,178,120,255))
    for k in range(9):
        x=40+k*130; h=200+(k*53)%160
        pts=[(x+16*math.sin(t*2+k+j*0.6),1650-j*h/6) for j in range(7)]; d.line(pts,fill=(60,140,80,255),width=14)
    r=random.Random(3)
    for i in range(24): x=r.uniform(0,W); y=(r.uniform(0,H)-t*(80+i*4))%1700; rr=r.uniform(6,16); d.ellipse([x-rr,y-rr,x+rr,y+rr],outline=(220,240,255,180),width=3)
    return im
def battery(im,x,y,pct):
    d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle([x-60,y-26,x+50,y+26],8,fill=(20,20,30,230),outline=(255,255,255,255),width=4); d.rectangle([x+50,y-10,x+62,y+10],fill=(255,255,255,255))
    d.rectangle([x-54,y-20,x-54+98*pct/100,y+20],fill=(255,70,60,255)); d.text((x-4,y+50),f"{pct}%",font=font(34),fill=(255,90,80),anchor='mm',stroke_width=5,stroke_fill=(0,0,0))
def scene(li,lt,ld,t,st):
    gy=1760; fx,fy,z0,z1=0.5,0.62,1.0,1.05
    if li<=11:
        im=river().copy(); river_anim(im,t); blanket(im)
    if li==0:
        you(im,560,1760,0.6,t); im.alpha_composite(S_('sa',SP.sandwich),(700,1640)); z1=1.08
    elif li==1:
        you(im,560,1760,0.6,t,e='shock'); d=ImageDraw.Draw(im,'RGBA')
        for q in range(8): p=((t*0.9+q*0.13)%1); x=220+q*25; d.ellipse([x-10,1220-p*240,x+10,1240-p*240],outline=(255,255,255,int(220*(1-p))),width=3)
    elif li==2:
        p=clamp(lt/1.2); clip_above(im,lambda L:put(L,K_(),260,lerp(1500,1290,sm(p)),0.7,shadow=False),1240) if p<1 else put(im,K_(),300,gy,0.95)
        you(im,640,1760,0.6,t,e='scared'); z1=1.1
    elif li==3:
        put(im,K_(),300,gy,0.95); you(im,640,1760,0.6,t,e='scared'); x=kf(lt,[(0,1200),(ld,820)]); put(im,RB(),x,gy,0.55); halo(im,x,gy-90,100,(255,255,255),60)
    elif li==4:
        put(im,K_(),300,gy,0.95); you(im,640,1760,0.6,t,e='scared'); put(im,RB(),820,gy,0.55,rot=3*math.sin(t*10)); battery(im,820,gy-260,12)
    elif li in (5,7):
        put(im,K_(),300,gy,0.95); you(im,820,1760,0.6,t,e='scared'); p=clamp(lt/0.9); x=lerp(820,420,p) if p<1 else 420+30*math.sin((lt-0.9)*20)*max(0,1-(lt-0.9)); put(im,RB(),x,gy,0.55)
        if p>=1: stars_burst(im,400,gy-60,clamp((lt-0.9)/0.6),6,(255,255,255))
    elif li==6:
        put(im,K_(),300,gy,0.95); you(im,820,1760,0.6,t,e='scared'); put(im,RB(),440,gy,0.55); z0,z1,fx,fy=1.0,1.25,0.35,0.7
    elif li==8:
        put(im,K_(),300,gy,0.95); you(im,820,1760,0.6,t,e='shock'); p=clamp((lt-0.3)/1.0)
        if lt<0.3: put(im,RB(),330,gy-260,0.55)
        else: put(im,RB(),lerp(330,240,p),lerp(gy-260,1150,p)-300*math.sin(math.pi*p),0.55*lerp(1,0.5,p),rot=p*540,shadow=False)
        if lt>1.3: d=ImageDraw.Draw(im,'RGBA'); e=clamp((lt-1.3)/0.6); d.ellipse([240-120*e,1150-20*e,240+120*e,1150+20*e],outline=(255,255,255,int(255*(1-e))),width=6)
    elif li==9:
        im=underwater(t); p=clamp(lt/ld); put(im,RB(),540,lerp(900,1650,p),0.7,rot=20*math.sin(t),shadow=False); battery(im,540,lerp(900,1650,p)-260,1 if lt>1 else 3)
    elif li==10:
        put(im,K_(),360,gy,0.95,flip=True); you(im,800,1760,0.6,t,e='scared'); z0,z1,fx=1.0,1.18,0.55
    elif li==11:
        p=clamp(lt/ld); put(im,K_(),lerp(360,180,p),gy,0.95); you(im,lerp(560,280,p),1760,0.6,t,e='shock',dy=lerp(0,-40,p))
        if p>0.8: d=ImageDraw.Draw(im,'RGBA'); d.ellipse([140,1180,420,1250],outline=(255,255,255,200),width=8)
    elif li==12:
        im=underwater(t); d=ImageDraw.Draw(im,'RGBA'); d.ellipse([200,1500,880,1700],outline=(250,240,200,255),width=10)
        ph=math.sin(t*5); put(im,K_(),420+20*ph,1650,0.95,shadow=False,rot=6*ph); you(im,680-20*ph,1650,0.6,t,e='shock',rot=-6*ph)
    elif li==13:
        im=underwater(t); put(im,K_(),340,1650,0.95,shadow=False); you(im,700,1650,0.6,t,e='shock'); 
        for q in range(4): im.alpha_composite(S_('cu',SP.cucumber),(820+(q%2)*30,1560-q*44))
    else:
        im=underwater(t); put(im,RB(),540,1680,0.7,rot=8,shadow=False); halo(im,640,1580,40,(255,60,60),200 if int(t*2)%2 else 60)
        put(im,K_(),760,1650,0.5,shadow=False); you(im,860,1650,0.32,t)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    if li in(5,7): frm=hit(frm,lt,0.9,400,1450,seed=li,big=0.6)
    if li==8: frm=hit(frm,lt,1.3,240,900,seed=8,col=(200,230,255),big=0.8)
    return frm
def overlay(li,lt,ld,t,frm):
    if 5<=li<=9:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"KAPPA","ROOMBA",dl,dr)
    pills={5:("ROOMBA: BUMP ATTACK",(60,90,170)),7:("BUMP ATTACK AGAIN",(60,90,170)),8:("KAPPA: RIVER THROW",(60,140,70)),9:("K.O.",(170,40,40))}
    if li in pills: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
ST=Story(cfg,LINES,scene,SFX,seed=104,Y=['ROOMBA','KID','PICNIC','CUCUMBERS','SUMO','SAVIOUR'],R=['KAPPA','RIVER','WATER','THROWS','LOST','SINKS','BATTERY'],title='Kappa vs Roomba',overlay=overlay)
ST.cap_y=660
if __name__=='__main__':
    ts=[13.2]+[ST.L[i]+ST.D[i]*0.6 for i in range(len(LINES))]
    sheet(ST,ts,'qI.jpg',cols=8); print(round(ST.END,1))
