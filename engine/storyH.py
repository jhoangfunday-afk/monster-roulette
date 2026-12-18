from gen6 import *
from fx6 import *
import storyA as Aa, storyB as Bb
cfg=dict(hk='reaper',sk='chupa',hname='GRIM REAPER',sname='CHUPACABRA',ticker="PLANTS WILTING ACROSS TOWN  -  LOCALS SPOT A BLACK HOOD  -  EXPERTS: 'STAY INSIDE'",
 joke="YOUR SAVIOUR IS THE *CHUPACABRA. RARITY: EPIC.",vs="^GRIM ^REAPER VERSUS *CHUPACABRA.")
LINES=[('calm',"A kid picks vegetables on the allotment at sunset."),('ominous',"The sky turns purple. Every plant wilts at once."),('tense',"A figure in a black hood floats toward the kid."),
('ominous',"It's the Grim Reaper. He reads the kid's name from his book."),('fight',"The Chupacabra leaps over the fence to save the kid."),('fight',"He raises his red spikes and charges."),
('tense',"The Reaper lifts one finger."),('chaos',"The Chupacabra freezes in mid-air."),('whimsical',"His spikes drop off, one by one."),('whimsical',"The Reaper flicks him into the compost heap."),
('tense',"Godly beats Epic. It was never close."),('ominous',"The Reaper floats over to the kid."),('whimsical',"He hands the kid his heavy scythe."),('whimsical',"The kid is now the Reaper's assistant."),
('whimsical',"The Chupacabra waves sadly from the compost."),('calm',"They float off into the sunset. The saviour lost.")]
HP=[(100,100)]*6+[(100,100),(100,70),(100,40),(100,0)]+[(100,0)]*6
SFX=[(0,0.0,'shimmer',.4),(1,0.2,'rumble',.7),(1,0.8,'womp',.5),(2,0.3,'heart',.7),(2,1.3,'heart',.7),(3,0.2,'boomS',.8),(3,0.9,'bell',.5),(4,0.2,'whoosh2',.9),(4,0.9,'boom',.9),(5,0.0,'growl',.9),(5,0.6,'whoosh',.8),
 (6,0.4,'bell',.7),(7,0.0,'crack',1.0),(7,0.0,'boom',1.1),(8,0.3,'pop',.6),(8,0.7,'pop',.6),(8,1.1,'pop',.6),(9,0.4,'whoosh',.9),(9,1.0,'splash',.8),(10,0.3,'boomS',.6),(11,0.3,'rumble',.6),(12,0.4,'clink',.6),(13,0.3,'shimmer',.6),(14,0.5,'womp',.6),(15,0.3,'shimmer',.7)]
RP=lambda: S_('rp',reaper); C_=lambda limp=False,mouth=True: S_('c',SP.chupacabra,460,660,limp,mouth)
def sunset(t,k=1.0):
    im=allotment().copy(); im=TNT(im,(120,40,140),0.35*k); halo(im,420,810,300,(255,140,90),150); return im
def wilt(im,k):
    if k>0: im.alpha_composite(Image.new('RGBA',(W,H),(60,40,20,int(70*k))))
def book(im,x,y,o=1.0):
    d=ImageDraw.Draw(im,'RGBA'); d.rectangle([x-70,y-50,x+70,y+50],fill=(80,20,30,255),outline=(20,0,0,255),width=5); d.line([(x,y-50),(x,y+50)],fill=(20,0,0,255),width=4)
    for k in range(3): d.line([(x+14,y-30+k*20),(x+56,y-30+k*20)],fill=(240,220,180,int(255*o)),width=4)
def scythe(im,x,y,rot):
    s=SS(240,420); s.rr([112,60,128,416],6,(110,80,50)); s.poly_o([(120,40),(230,10),(200,90),(126,90)],(200,205,215)); p=s.out().rotate(rot,expand=True,resample=Image.BICUBIC); im.alpha_composite(p,(int(x-p.width/2),int(y-p.height/2)))
def scene(li,lt,ld,t,st):
    gy=1740; fx,fy,z0,z1=0.5,0.62,1.0,1.05; k=1.0 if li>=1 else 0.4; im=sunset(t,k)
    if li>=1 and li<=11: wilt(im,clamp(lt/1.0) if li==1 else 1)
    float_=-40+20*math.sin(t*2)
    if li==0:
        you(im,520,gy,0.6,t); Aa.onions(im,700,gy,4); z1=1.08
    elif li==1:
        you(im,520,gy,0.6,t,e='shock'); d=ImageDraw.Draw(im,'RGBA')
        for q in range(8): p=((t*0.3+q*0.13)%1); x=90+q*120; d.ellipse([x-6,1300+p*300,x+6,1312+p*300],fill=(120,90,40,int(200*(1-p))))
    elif li==2:
        x=kf(lt,[(0,1150),(ld,840)]); you(im,300,gy,0.6,t,e='scared'); lay=Image.new('RGBA',(W,H),(0,0,0,0)); put(lay,RP(),x,gy,1.0,dy=float_,shadow=False); im.alpha_composite(silhouette(lay,(14,8,22)))
        for sg in(-1,1): halo(im,x+sg*36,gy-660+float_,24,(255,60,60),255)
    elif li==3:
        you(im,280,gy,0.6,t,e='scared'); put(im,RP(),780,gy,1.05,dy=float_); book(im,660,gy-430+float_); z0,z1,fx=1.0,1.18,0.6
    elif li==4:
        you(im,280,gy,0.6,t,e='scared'); put(im,RP(),820,gy,1.05,dy=float_); p=clamp(lt/1.0); put(im,C_(),lerp(-200,520,p),gy,0.85,dy=-420*math.sin(math.pi*p) if p<1 else 0)
    elif li==5:
        you(im,200,gy,0.6,t,e='shock'); put(im,RP(),820,gy,1.05,dy=float_); p=clamp(lt/1.6); put(im,C_(),lerp(450,620,p),gy,0.85,dy=-abs(math.sin(lt*10))*30); speedlines(im,t,620,1400,n=14,a=100) if False else None
    elif li==6:
        you(im,200,gy,0.6,t,e='shock'); put(im,RP(),820,gy,1.05,dy=float_); put(im,C_(),620,gy,0.85,dy=-200); halo(im,700,gy-760+float_,70,(200,220,255),200); z0,z1,fx,fy=1.0,1.25,0.66,0.5
    elif li==7:
        you(im,200,gy,0.6,t,e='shock'); put(im,RP(),820,gy,1.05,dy=float_); put(im,C_(mouth=False),620,gy,0.85,dy=-200); im=TNT(im,(150,200,255),0.25)
        d=ImageDraw.Draw(im,'RGBA')
        for q in range(10): a=q*0.63+t; d.line([(620+math.cos(a)*140,gy-480+math.sin(a)*200),(620+math.cos(a)*200,gy-480+math.sin(a)*260)],fill=(200,230,255,180),width=6)
    elif li==8:
        you(im,200,gy,0.6,t,e='shock'); put(im,RP(),820,gy,1.05,dy=float_); put(im,C_(limp=True,mouth=False),620,gy,0.85,dy=-200); d=ImageDraw.Draw(im,'RGBA')
        for q in range(int(clamp(lt/1.6)*7)):
            x=520+q*30; y=gy-700+min(500,(lt-q*0.2)*600); d.polygon([(x-14,y),(x,y-40),(x+14,y)],fill=(230,60,60,255),outline=(20,10,10,255))
    elif li==9:
        you(im,200,gy,0.6,t,e='shock'); put(im,RP(),820,gy,1.05,dy=float_); Aa.heap(im,240,gy,t) if False else None; Aa.heap(im,420,gy,t)
        p=clamp((lt-0.3)/0.8); put(im,C_(limp=True,mouth=False),lerp(620,420,p),gy,0.85*lerp(1,0.7,p),rot=360*p,dy=-200*(1-p)-300*math.sin(math.pi*p)+80*p)
    elif li==10:
        you(im,200,gy,0.6,t,e='shock'); put(im,RP(),820,gy,1.1,dy=float_); Aa.heap(im,420,gy,t); put(im,C_(limp=True,mouth=False),420,gy,0.6,rot=-90,dy=-20); rays_fx(im,820,1100,a=30,n=14,seed=5,col=(220,220,255))
    elif li==11:
        x=kf(lt,[(0,820),(ld,420)]); you(im,200,gy,0.6,t,e='scared'); put(im,RP(),x,gy,1.05,dy=float_); z0,z1,fx=1.0,1.15,0.35
    elif li==12:
        you(im,200,gy,0.6,t,e='shock'); put(im,RP(),440,gy,1.05,dy=float_); p=clamp(lt/1.2); scythe(im,lerp(560,260,p),gy-430,lerp(-10,20,p))
    elif li==13:
        put(im,RP(),560,gy,1.05,dy=float_); you(im,260,gy,0.6,t,rot=4*math.sin(t*3)); scythe(im,360,gy-430,20+4*math.sin(t*3)); d=ImageDraw.Draw(im,'RGBA')
        Bb.hearts(im,260,gy-520,t,2) if False else None
    elif li==14:
        Aa.heap(im,520,gy,t); put(im,C_(limp=True,mouth=False),520,gy,0.6,dy=-60,rot=8*math.sin(t*6)); d=ImageDraw.Draw(im,'RGBA'); d.ellipse([600,gy-420,640,gy-380],fill=(104,128,96,255)); z0,z1,fy=1.15,1.25,0.78
    else:
        p=clamp(lt/ld); put(im,RP(),lerp(560,900,p),gy,lerp(1.0,0.5,p),dy=-200*p+float_); you(im,lerp(330,780,p),gy,lerp(0.6,0.3,p),t,dy=-160*p); im=TNT(im,(255,150,100),0.15)
    haze(im,t,1100,1650,(200,150,200),45)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    if li==7: frm=hit(frm,lt,0.0,620,1250,seed=7,col=(200,230,255),big=1.2)
    if li==9: frm=hit(frm,lt,1.1,420,1450,seed=9,big=0.8)
    if li==5: speedlines(frm,t,560,1300,n=24,a=110)
    return frm
def overlay(li,lt,ld,t,frm):
    if 5<=li<=10:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"GRIM REAPER","CHUPACABRA",dl,dr)
    pills={5:("SPIKE CHARGE",(60,140,70)),6:("REAPER: ONE FINGER",(80,60,110)),9:("K.O.",(170,40,40)),10:("GODLY BEATS EPIC",(140,70,170))}
    if li in pills: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
ST=Story(cfg,LINES,scene,SFX,seed=93,Y=['CHUPACABRA','KID','ASSISTANT','SUNSET','SAVE'],R=['REAPER','HOOD','WILTS','FREEZES','LOST','SPIKES'],title='Grim Reaper vs Chupacabra',overlay=overlay)
ST.cap_y=660
if __name__=='__main__':
    ts=[13.2]+[ST.L[i]+ST.D[i]*0.6 for i in range(len(LINES))]
    sheet(ST,ts,'qH.jpg',cols=9); print(round(ST.END,1))
