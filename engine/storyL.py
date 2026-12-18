from gen6 import *
from fx6 import *
import storyB as Bb, storyF as Ff
cfg=dict(hk='silbon',sk='kappa',hname='EL SILBON',sname='KAPPA',ticker="WHISTLING HEARD IN HALLWAYS  -  PARENTS: 'IF IT SOUNDS FAR, IT'S CLOSE'",
 joke="THE *KAPPA IS HERE TO SAVE THE *KID.",vs="^EL ^SILBON VERSUS THE *KAPPA.")
LINES=[('calm',"A kid fills a glass of water before bed."),('ominous',"A whistle comes from the hallway. Do, re, mi."),('tense',"If the whistle sounds far, he's close. El Silbon is in the room."),
('ominous',"He opens his sack. He wants the kid for his collection."),('fight',"The bath gurgles. The Kappa bursts out of the bathroom to save the kid."),('whimsical',"He has a bowl of water on his head. That's where his power is."),
('fight',"The Kappa gets ready to fight. Then El Silbon bows."),('whimsical',"The Kappa is polite. He has to bow back."),('whimsical',"The water spills out of his head. All his power is gone."),
('whimsical',"El Silbon didn't even have to try."),('tense',"The Kappa lies on the floor in a puddle."),('ominous',"El Silbon turns to the kid."),('whimsical',"Now the kid has a new job."),
('whimsical',"Every night he counts Silbon's bones. There are 206."),('calm',"The Kappa mops the floor. The saviour lost.")]
HP=[(100,100)]*6+[(100,100),(100,100),(100,0)]+[(100,0)]*6
SFX=[(0,0.4,'splash',.4),(1,0.2,'bell',.6),(1,0.7,'bell',.5),(1,1.2,'bell',.4),(2,0.4,'heart',.7),(2,1.4,'heart',.7),(2,0.2,'boomS',.8),(3,0.3,'rumble',.6),(3,0.8,'clink',.6),(4,0.0,'splash',1.0),(4,0.3,'whoosh2',.9),(4,0.9,'boom',.9),
 (5,0.4,'shimmer',.5),(6,0.3,'riser',.6),(6,1.4,'bell',.6),(7,0.4,'whoosh',.6),(8,0.3,'splash',1.0),(8,0.6,'womp',.9),(9,0.4,'pop',.5),(10,0.3,'womp',.6),(11,0.2,'heart',.7),(11,1.0,'heart',.7),(12,0.3,'bell',.6),(13,0.3,'clink',.5),(13,1.0,'clink',.5),(13,1.7,'clink',.5),(14,0.3,'splash',.4)]
SB=lambda bag=True: S_('sb',elsilbon,420,900,False,bag); K_=lambda water=True,sad=False: S_('k',SP.kappa,420,640,water,sad)
def glass(im,x,y,full=True):
    d=ImageDraw.Draw(im,'RGBA'); d.polygon([(x-22,y-60),(x+22,y-60),(x+18,y),(x-18,y)],fill=(220,240,255,140),outline=(255,255,255,255))
    if full: d.polygon([(x-19,y-40),(x+19,y-40),(x+18,y-2),(x-18,y-2)],fill=(110,180,250,220))
def puddle(im,x,gy,k=1.0):
    d=ImageDraw.Draw(im,'RGBA'); d.ellipse([x-220*k,gy-30*k,x+220*k,gy+30*k],fill=(110,180,250,200))
def doorlight(im,k):
    d=ImageDraw.Draw(im,'RGBA'); d.rectangle([470,840,650,1410],fill=(20,14,30,int(255*k)))
def scene(li,lt,ld,t,st):
    gy=1740; fx,fy,z0,z1=0.5,0.62,1.0,1.05; im=bedroom(); halo(im,378,1060,90,(255,210,130),150)
    if li==0:
        you(im,560,gy,0.6,t); glass(im,640,gy-250); z1=1.08
    elif li==1:
        doorlight(im,1.0); you(im,800,gy,0.6,t,e='shock'); glass(im,880,gy-250); d=ImageDraw.Draw(im,'RGBA')
        for n in range(4): p=((lt*0.7+n*0.25)%1); d.ellipse([560+p*200-12,1000-p*80-12,560+p*200+12,1000-p*80+12],fill=(255,255,255,int(230*(1-p))))
        z0,z1,fx=1.0,1.15,0.5
    elif li==2:
        doorlight(im,1.0); p=clamp(lt/1.4); put(im,SB(),lerp(560,420,p),lerp(1420,gy,p),lerp(0.6,1.0,p)); you(im,850,gy,0.6,t,e='scared'); im=TNT(im,(20,0,30),0.15)
    elif li==3:
        doorlight(im,1.0); put(im,SB(),420,gy,1.0); halo(im,420,gy-400,160,(160,255,160),110); you(im,850,gy,0.6,t,e='scared'); z0,z1,fx=1.0,1.15,0.6
    elif li==4:
        doorlight(im,1.0); put(im,SB(),300,gy,1.0); p=clamp(lt/0.9); put(im,K_(),lerp(1200,700,p),gy,0.95,dy=-300*math.sin(math.pi*p)); you(im,920,gy,0.55,t,e='shock')
        d=ImageDraw.Draw(im,'RGBA')
        for q in range(14): e=clamp(lt*1.2); d.ellipse([1000-q*30*e-12,1300+q*10*e-12-200*e,1000-q*30*e+12,1300+q*10*e+12-200*e],fill=(110,180,250,int(220*(1-e))))
    elif li==5:
        doorlight(im,1.0); put(im,SB(),300,gy,1.0); put(im,K_(),700,gy,0.95); you(im,930,gy,0.55,t); halo(im,700,gy-570,110,(120,200,255),120); z0,z1,fx,fy=1.0,1.1,0.6,0.55
    elif li==6:
        doorlight(im,1.0); b=sm(clamp((lt-0.9)/0.6)); put(im,SB(),300,gy,1.0,rot=-30*b); put(im,K_(),700,gy,0.95,sy=1+0.04*math.sin(t*20)); you(im,930,gy,0.55,t)
    elif li==7:
        doorlight(im,1.0); put(im,SB(),300,gy,1.0,rot=-30); b=sm(clamp((lt-0.2)/0.6)); put(im,K_(),700,gy,0.95,rot=35*b); you(im,930,gy,0.55,t,e='shock')
    elif li==8:
        doorlight(im,1.0); put(im,SB(),300,gy,1.0,rot=-30*(1-clamp(lt))); w_=lt<0.3; put(im,K_(water=w_,sad=not w_),700,gy,0.95,rot=35); you(im,930,gy,0.55,t,e='shock')
        if lt>0.3: puddle(im,640,gy,clamp((lt-0.3)/0.6)); d=ImageDraw.Draw(im,'RGBA')
        for q in range(10):
            p=(lt-0.3)*1.6-q*0.05
            if 0<p<1: d.ellipse([560-q*10-14,gy-600+p*560-14,560-q*10+14,gy-600+p*560+14],fill=(110,180,250,220))
    elif li==9:
        doorlight(im,1.0); put(im,SB(),300,gy,1.0); puddle(im,640,gy); put(im,K_(water=False,sad=True),700,gy,0.95,sy=lerp(1,0.85,clamp(lt))); you(im,930,gy,0.55,t,e='shock'); z0,z1,fx=1.0,1.15,0.3
    elif li==10:
        doorlight(im,1.0); put(im,SB(),260,gy,1.0); puddle(im,560,gy); put(im,K_(water=False,sad=True),560,gy,0.95,rot=-85,dy=-60); you(im,900,gy,0.55,t,e='scared')
    elif li==11:
        doorlight(im,1.0); puddle(im,560,gy); put(im,K_(water=False,sad=True),560,gy,0.95,rot=-85,dy=-60); x=kf(lt,[(0,260),(ld,640)]); put(im,SB(),x,gy,1.0); you(im,900,gy,0.55,t,e='scared'); z0,z1,fx=1.0,1.18,0.7
    elif li==12:
        put(im,SB(bag=False),400,gy,1.0); you(im,680,gy,0.6,t,e='shock'); d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle([780,gy-330,960,gy-230],14,fill=(250,245,220,255),outline=(60,40,20,255),width=4); d.text((870,gy-280),"BONE LIST",font=font(30),fill=(60,40,20),anchor='mm')
    elif li==13:
        put(im,SB(bag=False),400,gy,1.0); you(im,740,gy,0.6,t); n=int(lt*4); d=ImageDraw.Draw(im,'RGBA')
        for k in range(min(n,8)): d.line([(600+(k%4)*60-24,gy-110-(k//4)*30),(600+(k%4)*60+24,gy-110-(k//4)*30)],fill=(236,232,216,255),width=12)
        d.text((740,gy-640),str(min(206,1+int(lt*55))),font=font(80),fill=(255,214,60),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
    else:
        puddle(im,560,gy,1.1); put(im,K_(water=False,sad=True),560,gy,0.95,rot=6*math.sin(t*3)); s=SS(60,500); s.rr([26,0,34,420],6,(150,110,70)); s.rr([0,400,60,500],16,(220,220,230)); im.alpha_composite(s.out().rotate(15*math.sin(t*3),expand=True,resample=Image.BICUBIC),(680,gy-520))
        im=TNT(im,(0,0,30),0.15)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    if li==8: frm=hit(frm,lt,0.3,640,1350,seed=8,col=(150,210,255),big=0.9)
    if li==4: speedlines(frm,t,700,1300,n=20,a=100)
    return frm
def overlay(li,lt,ld,t,frm):
    if 6<=li<=10:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"EL SILBON","KAPPA",dl,dr)
    pills={6:("SPECIAL: THE BOW",(60,140,70)),8:("WATER SPILLED",(40,90,170)),9:("K.O.",(170,40,40))}
    if li in pills: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
ST=Story(cfg,LINES,scene,SFX,seed=133,Y=['KAPPA','KID','WATER','BOWS','POLITE','JOB'],R=['SILBON','WHISTLE','SACK','SPILLS','LOST','PUDDLE','BONES'],title='El Silbon vs Kappa',overlay=overlay)
ST.cap_y=660
if __name__=='__main__':
    ts=[13.2]+[ST.L[i]+ST.D[i]*0.6 for i in range(len(LINES))]
    sheet(ST,ts,'qL.jpg',cols=8); print(round(ST.END,1))
