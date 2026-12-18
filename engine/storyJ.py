from gen6 import *
from fx6 import *
import storyB as Bb, storyE as Ee
cfg=dict(hk='static',sk='reaper',hname='STATIC MAN',sname='GRIM REAPER',ticker="TVS SWITCHING ON AT NIGHT  -  PARENTS: 'UNPLUG IT'  -  KIDS: 'ONE MORE GAME'",
 joke="THE *GRIM *REAPER IS HERE TO SAVE THE *KID.",vs="^STATIC ^MAN VERSUS THE *GRIM *REAPER.")
LINES=[('calm',"Bedtime. The kid sneaks one more game on his TV."),('ominous',"The game freezes. The screen fills with static."),('tense',"Static Man crawls out of the TV and into the bedroom."),
('fight',"He makes every light in the room flicker."),('tense',"He reaches for the kid with buzzing hands."),('ominous',"The room goes cold. A black hood rises from the floor."),
('fight',"The Grim Reaper is here to save the kid."),('chaos',"Static Man blasts him with electricity."),('whimsical',"The Reaper doesn't even notice."),
('fight',"He walks to the wall and pulls out the plug."),('whimsical',"Static Man gets sucked back into the screen. Gone."),('whimsical',"The Reaper picks up the controller."),
('party',"He and the kid play one game. Then another."),('whimsical',"The Reaper is terrible at it. He loses every round."),('warm',"At midnight, he tucks the kid into bed."),('calm',"The kid sleeps safe. The Reaper keeps practising.")]
HP=[(100,100)]*7+[(100,100),(100,100),(0,100)]+[(0,100)]*6
SFX=[(0,0.0,'shimmer',.4),(0,0.8,'beep',.4),(0,1.6,'beep',.4),(1,0.2,'sizzle',.9),(2,0.3,'sizzle',.8),(2,1.0,'boomS',.6),(3,0.2,'crack',.7),(3,0.8,'crack',.7),(3,1.4,'crack',.7),(4,0.3,'heart',.7),(4,1.2,'heart',.7),
 (5,0.2,'rumble',.8),(5,1.0,'riser',.6),(6,0.0,'boom',1.1),(6,0.2,'shimmer',.6),(7,0.0,'riser',.8),(7,1.0,'crack',1.0),(7,1.0,'sizzle',1.0),(8,0.5,'womp',.7),(9,0.6,'pop',.9),(9,0.6,'boom',1.0),(10,0.2,'whoosh2',.9),(10,0.9,'beep',.5),
 (11,0.4,'clink',.5),(12,0.2,'beep',.5),(12,0.5,'beep',.5),(12,0.8,'beep',.5),(12,1.6,'shimmer',.6),(13,0.4,'womp',.8),(13,1.4,'womp',.6),(14,0.3,'shimmer',.6),(15,0.3,'bell',.4)]
ST_=lambda: S_('st',statictv); RP=lambda: S_('rp',reaper)
TV=(110,970,310,1140)
def screen(im,t,mode):
    x0,y0,x1,y1=TV; d=ImageDraw.Draw(im,'RGBA')
    if mode=='game':
        d.rectangle(TV,fill=(60,150,230,255)); d.rectangle([x0,y1-40,x1,y1],fill=(70,190,90,255)); px=x0+40+((t*60)%120); d.rectangle([px,y1-80,px+24,y1-40],fill=(255,90,90,255)); halo(im,210,1055,110,(120,190,255),90)
    elif mode=='static': Ee.staticnoise(im,x0,y0,x1,y1,t); halo(im,210,1055,150,(200,220,255),120)
    elif mode=='off': d.rectangle(TV,fill=(16,18,30,255))
def bedkid(im,t,e='calm',sleep=False):
    you(im,830,1490,0.5,t,e=e); d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle([690,1360,1045,1560],24,fill=(90,130,210,255),outline=(30,40,80,255),width=6)
    if sleep:
        for n in range(3): p=((t*0.5+n*0.33)%1); d.text((900+n*26+p*30,1160-p*140),"Z",font=font(int(38+n*12)),fill=(255,255,255,int(230*(1-p))),anchor='mm',stroke_width=3,stroke_fill=(40,40,90))
def controller(im,x,y,rot=0):
    s=SS(150,90); s.rr([10,10,140,80],34,(40,40,50)); s.ell([28,34,48,54],(220,60,60),None); s.ell([102,30,118,46],(80,200,90),None); s.ell([116,44,132,60],(80,140,240),None)
    p=s.out().rotate(rot,expand=True,resample=Image.BICUBIC); im.alpha_composite(p,(int(x-p.width/2),int(y-p.height/2)))
def scene(li,lt,ld,t,st):
    gy=1760; fx,fy,z0,z1=0.5,0.62,1.0,1.05; im=bedroom(); halo(im,378,1060,90,(255,210,130),150)
    if li==0:
        screen(im,t,'game'); you(im,300,gy,0.6,t); controller(im,320,gy-175); z0,z1,fx=1.0,1.1,0.3
    elif li==1:
        screen(im,t,'static'); you(im,300,gy,0.6,t,e='shock'); z0,z1,fx,fy=1.0,1.2,0.2,0.55
    elif li==2:
        screen(im,t,'static'); p=clamp(lt/1.4); put(im,ST_(),lerp(210,420,p),lerp(1200,gy,p),lerp(0.3,0.9,p),rot=(1-p)*40); you(im,760,gy,0.6,t,e='scared')
    elif li==3:
        screen(im,t,'static'); put(im,ST_(),440,gy,0.9,dy=-abs(math.sin(lt*6))*20); you(im,760,gy,0.6,t,e='scared')
        if int(t*8)%2: im=TNT(im,(0,0,10),0.5)
        Ee.bolt(im,440,gy-560,378,1060,t,w=8)
    elif li==4:
        screen(im,t,'static'); x=kf(lt,[(0,440),(ld,580)]); put(im,ST_(),x,gy,0.9); you(im,820,gy,0.6,t,e='scared'); halo(im,x+120,gy-420,80,(200,220,255),160); im=TNT(im,(0,0,20),0.3)
    elif li==5:
        screen(im,t,'static'); put(im,ST_(),560,gy,0.9); you(im,840,gy,0.6,t,e='shock'); im=TNT(im,(40,60,120),0.35)
        p=clamp(lt/ld); lay=Image.new('RGBA',(W,H),(0,0,0,0)); put(lay,RP(),220,gy,1.05,shadow=False); lay=silhouette(lay,(10,6,16)); cut=int(gy-lay.getbbox()[1] if lay.getbbox() else 0)
        clip_above(im,lambda L:L.alpha_composite(lay,(0,int((1-p)*800))),gy+10)
        for sg in(-1,1): halo(im,220+sg*36,gy-700+int((1-p)*800),22,(255,60,60),255)
    elif li==6:
        screen(im,t,'static'); put(im,ST_(),560,gy,0.9,flip=True); put(im,RP(),220,gy,1.05); you(im,860,gy,0.6,t,e='shock'); rays_fx(im,220,1150,a=34,n=14,seed=4,col=(200,200,255))
    elif li==7:
        screen(im,t,'static'); put(im,ST_(),560,gy,0.9,flip=True,dy=-40*clamp(lt/1.0)); put(im,RP(),220,gy,1.05); you(im,860,gy,0.6,t,e='shock')
        if lt<1.0: halo(im,500,gy-560,int(60+200*lt),(180,220,255),200)
        else:
            for k in range(4): Ee.bolt(im,500,gy-560,260+k*20,gy-700+k*80,t+k,w=14)
    elif li==8:
        screen(im,t,'static'); put(im,ST_(),560,gy,0.9,flip=True); put(im,RP(),220,gy,1.05); you(im,860,gy,0.6,t); d=ImageDraw.Draw(im,'RGBA'); d.text((220,gy-900),"0",font=font(90),fill=(255,255,255),anchor='mm',stroke_width=8,stroke_fill=(0,0,0)); z0,z1,fx=1.0,1.2,0.25
    elif li==9:
        screen(im,t,'static' if lt<0.6 else 'off'); p=clamp(lt/0.6); put(im,RP(),lerp(220,80,p),gy,1.05); put(im,ST_(),560,gy,0.9,flip=True,a=1 if lt<0.6 else max(0,1-(lt-0.6)*3)); you(im,860,gy,0.6,t,e='shock')
        d=ImageDraw.Draw(im,'RGBA'); d.rectangle([30,1300,70,1360],fill=(240,240,240,255)); d.line([(70,1330),(lerp(70,130,p),lerp(1330,1250,p))],fill=(40,40,40,255),width=8)
    elif li==10:
        screen(im,t,'off'); p=clamp(lt/0.8); put(im,ST_(),lerp(560,210,p),lerp(gy,1060,p),lerp(0.9,0.05,p),rot=p*360,shadow=False) if p<1 else None; put(im,RP(),120,gy,1.05); you(im,860,gy,0.6,t)
    elif li==11:
        screen(im,t,'off'); put(im,RP(),360,gy,1.05); controller(im,lerp(700,430,clamp(lt/1.0)),gy-420); you(im,760,gy,0.6,t)
    elif li in (12,13):
        screen(im,t,'game'); put(im,RP(),300,gy,1.0,rot=(6*math.sin(t*9) if li==13 else 0)); you(im,620,gy,0.6,t,dy=-abs(math.sin(t*6))*(14 if li==12 else 0)); controller(im,360,gy-420,8*math.sin(t*8)); controller(im,640,gy-175,-8*math.sin(t*8))
        if li==13:
            d=ImageDraw.Draw(im,'RGBA'); d.text((210,1000),"LOSE",font=font(46),fill=(255,80,80),anchor='mm',stroke_width=5,stroke_fill=(0,0,0)); Bb.hearts(im,620,gy-520,t,2) if False else None
        else: confetti(im,t,25,4)
    elif li==14:
        screen(im,t,'off'); bedkid(im,t,sleep=lt>1.5); put(im,RP(),560,gy,1.0); im=TNT(im,(0,0,30),0.2)
    else:
        screen(im,t,'game'); bedkid(im,t,sleep=True); put(im,RP(),300,gy,0.95); controller(im,360,gy-420,6*math.sin(t*8)); im=TNT(im,(0,0,30),0.25)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    if li==9: frm=hit(frm,lt,0.6,100,1330,seed=9,big=0.8)
    if li==7 and lt>1.0: frm=chroma(frm,10); frm=flash(frm,0.3*max(0,1-(lt-1.0)/0.3))
    return frm
def overlay(li,lt,ld,t,frm):
    if 6<=li<=10:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"STATIC MAN","GRIM REAPER",dl,dr)
    pills={7:("SPECIAL: POWER SURGE",(60,90,170)),8:("0 DAMAGE",(80,60,110)),9:("UNPLUGGED",(170,40,40)),10:("K.O.",(170,40,40))}
    if li in pills: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
ST=Story(cfg,LINES,scene,SFX,seed=111,Y=['REAPER','KID','PLUG','CONTROLLER','GAME','BED','SAFE'],R=['STATIC','ELECTRICITY','FLICKER','BUZZING','COLD'],title='Static Man vs Grim Reaper',overlay=overlay)
ST.cap_y=660
if __name__=='__main__':
    ts=[13.2]+[ST.L[i]+ST.D[i]*0.6 for i in range(len(LINES))]
    sheet(ST,ts,'qJ.jpg',cols=9); print(round(ST.END,1))
