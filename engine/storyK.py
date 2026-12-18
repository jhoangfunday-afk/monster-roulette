from gen6 import *
from fx6 import *
from story import draw_hut
import storyA as Aa, storyD as Dd
cfg=dict(hk='hut',sk='chupa',hname="BABA YAGA'S HUT",sname='CHUPACABRA',ticker="HOUSE WITH CHICKEN LEGS SEEN IN GARDENS  -  NEIGHBOURS: 'IT KICKED MY BINS'",
 joke="THE *CHUPACABRA IS HERE TO SAVE THE *KID.",vs="^BABA ^YAGA'S ^HUT VERSUS THE *CHUPACABRA.")
LINES=[('calm',"Midnight. A kid hears thumping outside his bedroom window."),('ominous',"He looks out. A house on giant chicken legs is in the garden."),
('tense',"Baba Yaga's hut. Its door creaks open toward the kid's window."),('fight',"The Chupacabra jumps over the fence to protect the kid."),
('fight',"Round one. The hut kicks. The Chupacabra rolls away."),('fight',"He bites the hut's chicken leg. The hut hops in pain."),('chaos',"The hut stomps. The ground shakes. The Chupacabra flies."),
('tense',"Round two. The Chupacabra raises his red spikes."),('fight',"He charges and spikes the hut's front door."),('chaos',"The hut spins and knocks him into the barn."),
('tense',"Both are hurt. Both are tired. Final round."),('fight',"They run at each other one last time."),('whimsical',"And bump heads. Both fall over."),('calm',"A draw. Neither of them can get up."),
('warm',"The Chupacabra falls asleep on the hut's porch."),('warm',"The kid waves goodnight from his window. He's safe.")]
HP=[(100,100)]*4+[(100,100),(80,100),(80,70),(80,70),(55,70),(55,40),(55,40),(55,40),(10,10)]+[(10,10)]*3
SFX=[(0,0.3,'boomS',.5),(0,1.0,'boomS',.5),(0,1.7,'boomS',.5),(1,0.3,'heart',.7),(1,0.6,'boomS',.7),(2,0.3,'rumble',.6),(2,0.9,'womp',.5),(3,0.2,'whoosh2',.9),(3,1.0,'boom',.9),(3,1.1,'growl',.8),
 (4,0.3,'whoosh',.9),(4,0.6,'boomS',.8),(5,0.4,'crack',1.0),(5,0.4,'pop',.7),(5,1.0,'boomS',.6),(5,1.4,'boomS',.6),(6,0.1,'boom',1.2),(6,0.6,'whoosh2',.8),(7,0.2,'riser',.7),(7,0.9,'growl',.7),
 (8,0.3,'whoosh',.9),(8,0.8,'crack',1.0),(8,0.8,'boom',1.0),(9,0.2,'whoosh2',.9),(9,0.9,'boom',1.1),(9,0.9,'crack',.8),(10,0.3,'heart',.7),(10,1.3,'heart',.7),(11,0.2,'riser',.8),(11,0.6,'whoosh',.8),
 (12,0.4,'boom',1.2),(12,0.4,'crack',1.0),(12,0.9,'bell',.6),(13,0.4,'womp',.6),(14,0.4,'shimmer',.6),(15,0.4,'shimmer',.6)]
C_=lambda limp=False,mouth=True: S_('c',SP.chupacabra,460,660,limp,mouth)
def hut(im,x,s,t,**k): draw_hut(im,x,1740,s*1.3,t,**k)
def winview(im,t,scale=0.0,silh=True):
    # tiny hut seen through the bedroom window (window 70..410 x 560..960)
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); draw_hut(lay,250,940,0.28+scale,t,legsfast=0.8); 
    if silh: lay=silhouette(lay,(8,6,14))
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rectangle([86,576,394,944],fill=255); a=Image.composite(lay,Image.new('RGBA',(W,H),(0,0,0,0)),m); im.alpha_composite(a)
    d=ImageDraw.Draw(im); d.line([(240,560),(240,960)],fill=(220,210,230),width=12); d.line([(70,760),(410,760)],fill=(220,210,230),width=12)
def scene(li,lt,ld,t,st):
    gy=1740; fx,fy,z0,z1=0.5,0.62,1.0,1.05
    if li in (0,1,15):
        im=bedroom(); halo(im,378,1060,90,(255,210,130),150)
        if li==0: you(im,560,gy,0.6,t,e='calm'); z0,z1=1.0,1.08
        elif li==1: winview(im,t,0.05*lt/ld,silh=False); halo(im,250,860,90,(255,190,90),90); you(im,560,gy,0.6,t,e='shock'); z0,z1,fx,fy=1.0,1.15,0.3,0.5
        else:
            winview(im,t,0,silh=False); you(im,240,gy,0.6,t,rot=6*math.sin(t*6)); z0,z1,fx=1.05,1.0,0.3
        frm=cam(im,lt,ld,z0,z1,fx,fy); return frm
    im=Dd.night(t); window_kid(im,t)
    if li==2:
        hut(im,720,0.8,t,legsfast=0.3,openm=lt>0.6); z0,z1,fx=1.0,1.15,0.4
    elif li==3:
        hut(im,780,0.8,t,legsfast=0.4); p=clamp(lt/1.0); put(im,C_(),lerp(-200,340,p),gy,0.85,dy=-420*math.sin(math.pi*p) if p<1 else 0)
    elif li==4:
        p=clamp((lt-0.2)/0.5); hut(im,780,0.8,t,legsfast=2,rot=16*math.sin(math.pi*p)); put(im,C_(),lerp(340,180,clamp((lt-0.5)/0.6)),gy,0.85,rot=-360*clamp((lt-0.5)/0.6))
    elif li==5:
        hut(im,760,0.8,t,legsfast=3,dy=-60*abs(math.sin(lt*6)) if lt>0.4 else 0); put(im,C_(),560,gy,0.85,rot=-10)
        if lt>0.4: stars_burst(im,640,gy-80,clamp((lt-0.4)/0.6),6,(255,255,255))
    elif li==6:
        hut(im,720,0.82,t,legsfast=2.4,dy=-80*abs(math.sin(lt*5))); p=clamp((lt-0.4)/1.0); put(im,C_(),lerp(420,120,p),gy,0.85,dy=-500*math.sin(math.pi*p),rot=-300*p)
        d=ImageDraw.Draw(im,'RGBA')
        for r in range(3): e=((lt*1.6+r*0.33)%1); d.ellipse([720-500*e,gy-50*e,720+500*e,gy+50*e],outline=(255,255,255,int(200*(1-e))),width=6)
    elif li==7:
        hut(im,780,0.8,t,legsfast=0.6); put(im,C_(),300,gy,0.9+0.04*math.sin(t*20)); halo(im,300,gy-520,220,(255,60,60),int(60+60*clamp(lt))); z0,z1,fx=1.0,1.2,0.3
    elif li==8:
        p=clamp(lt/0.8); hut(im,780,0.8,t,legsfast=0.6,dy=-30*(0.8<lt<1.2)); put(im,C_(),lerp(300,600,p),gy,0.9)
    elif li==9:
        p=clamp((lt-0.2)/0.7); hut(im,760,0.8,t,legsfast=3,sx=math.cos(p*6.28)); q=clamp((lt-0.6)/0.8); put(im,C_(limp=q>0.9),lerp(600,880,q),lerp(gy,1340,q),lerp(0.9,0.5,q),rot=200*q,dy=-300*math.sin(math.pi*q))
    elif li==10:
        hut(im,780,0.8,t,legsfast=0.3,rot=4*math.sin(t*2)); put(im,C_(limp=True),300,gy,0.85,rot=-4*math.sin(t*2)); Aa.bubble_sweat(im,300,gy-560,t) if hasattr(Aa,'bubble_sweat') else bubble_sweat(im,300,gy-560,t); bubble_sweat(im,780,gy-900,t)
    elif li==11:
        p=clamp(lt/1.4); hut(im,lerp(780,620,p),0.8,t,legsfast=2.5); put(im,C_(),lerp(260,430,p),gy,0.85,dy=-abs(math.sin(lt*10))*30)
    elif li==12:
        k=clamp((lt-0.4)/0.5); hut(im,640,0.8,t,legsfast=0,rot=-60*k); put(im,C_(limp=True,mouth=False),440,gy,0.85,rot=70*k,dy=-60*k); stars_burst(im,540,1300,clamp((lt-0.4)/0.7),10)
    elif li==13:
        hut(im,660,0.8,t,legsfast=0,rot=-60); put(im,C_(limp=True,mouth=False),420,gy,0.85,rot=70,dy=-60); z0,z1=1.1,1.0
    else:
        hut(im,720,0.8,t,legsfast=0.1); put(im,C_(limp=True,mouth=False),540,gy-60,0.6,rot=80,dy=-40); d=ImageDraw.Draw(im,'RGBA')
        for n in range(3): p=((t*0.5+n*0.33)%1); d.text((560+n*24+p*30,1460-p*140),"Z",font=font(int(38+n*12)),fill=(255,255,255,int(230*(1-p))),anchor='mm',stroke_width=3,stroke_fill=(40,40,90))
    haze(im,t,1150,1700,(150,170,220),40)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    if li==5: frm=hit(frm,lt,0.4,640,1450,seed=5,big=0.8)
    if li==8: frm=hit(frm,lt,0.8,640,1300,seed=8,big=1.0)
    if li==9: frm=hit(frm,lt,0.9,700,1300,seed=9,big=1.0)
    if li==12: frm=hit(frm,lt,0.4,540,1250,seed=12,big=1.5)
    if li==11: speedlines(frm,t,540,1200,n=26,a=110)
    return frm
def overlay(li,lt,ld,t,frm):
    if 4<=li<=13:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"THE HUT","CHUPACABRA",dl,dr)
    pills={4:("ROUND 1",(170,40,40)),5:("LEG BITE",(60,140,70)),7:("ROUND 2",(40,90,170)),8:("SPIKE CHARGE",(60,140,70)),9:("SPIN KICK",(170,40,40)),10:("FINAL ROUND",(120,60,170)),12:("DOUBLE K.O.",(120,90,40))}
    if li in pills: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
ST=Story(cfg,LINES,scene,SFX,seed=122,Y=['CHUPACABRA','KID','SPIKES','DRAW','SAFE','PORCH'],R=['HUT','KICKS','STOMPS','CHICKEN','LEGS','THUMPING'],title="Baba Yaga's Hut vs Chupacabra",overlay=overlay)
ST.cap_y=660
if __name__=='__main__':
    ts=[13.2]+[ST.L[i]+ST.D[i]*0.6 for i in range(len(LINES))]
    sheet(ST,ts,'qK.jpg',cols=9); print(round(ST.END,1))
