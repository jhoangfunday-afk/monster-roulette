from gen6 import *
from fx6 import *
import storyG as Gg, storyJ as Jj, storyE as Ee, storyI as Ii
cfg=dict(hk='shuck',sk='roomba',hname='BLACK SHUCK',sname='ROOMBA',ticker="GIANT BLACK DOG SEEN ON THE STREET  -  LOCALS: 'DON'T MAKE EYE CONTACT'",joke="",vs="")
LINES=[('calm',"Bedtime. A kid's Roomba cleans his bedroom floor."),('ominous',"A howl outside. The window creaks open."),('tense',"Black Shuck climbs in. Red eyes. Huge paws."),
('fight',"The Roomba spins round to protect the kid."),('fight',"It switches to turbo mode. Dogs hate hoovers. Shuck jumps back."),('whimsical',"For a moment, the Roomba is winning."),
('tense',"Then Shuck stops and sniffs it."),('chaos',"He grabs it in his teeth and shakes it like a chew toy."),('whimsical',"The Roomba's last beep. Battery: zero."),
('ominous',"Shuck turns to the kid and walks slowly toward the bed."),('tense',"The kid shuts his eyes. This is it."),('whimsical',"Shuck climbs into the bed and lies down."),
('whimsical',"He never wanted the kid. He wanted the bed."),('whimsical',"He takes everything. The pillow, the blanket, the teddy."),('calm',"The kid sleeps on the floor next to the Roomba. The saviour lost.")]
HP=[(100,100)]*3+[(100,100),(70,100),(70,100),(70,100),(70,30),(70,0)]+[(70,0)]*6
SFX=[(0,0.3,'beep',.4),(1,0.0,'growl',.6),(1,0.8,'crack',.5),(1,1.0,'whoosh',.6),(2,0.3,'boomS',.8),(2,0.9,'growl',.8),(2,1.6,'heart',.7),(3,0.2,'whoosh',.7),(3,0.8,'beep',.7),(3,1.0,'beep',.7),
 (4,0.2,'riser',.7),(4,0.6,'sizzle',1.0),(4,0.9,'bark',.9),(4,1.4,'whoosh2',.8),(5,0.4,'shimmer',.6),(6,0.4,'heart',.8),(6,1.4,'heart',.8),(7,0.2,'growl',1.0),(7,0.5,'crack',1.0),(7,0.6,'boom',1.0),(7,1.1,'clink',.8),(7,1.6,'clink',.8),
 (8,0.4,'beep',.6),(8,1.0,'womp',.9),(9,0.3,'heart',.8),(9,1.2,'heart',.8),(9,2.1,'heart',.9),(10,0.0,'riser',.8),(11,0.3,'whoosh',.6),(11,0.9,'pop',.7),(12,0.3,'womp',.8),(13,0.4,'pop',.6),(13,0.9,'pop',.6),(13,1.4,'pop',.6),(14,0.4,'beep',.3)]
RB=lambda: S_('rb',roomba)
def bedcover(im,a=255):
    d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle([690,1360,1045,1560],24,fill=(90,130,210,a),outline=(30,40,80,a),width=6)
def teddy(im,x,y,s=1.0):
    d=ImageDraw.Draw(im,'RGBA')
    for dx,dy,r in [(0,0,46),(-38,-40,18),(38,-40,18),(0,-50,34)]: d.ellipse([x+(dx-r)*s,y+(dy-r)*s,x+(dx+r)*s,y+(dy+r)*s],fill=(170,110,60,255),outline=(60,30,10,255),width=4)
    d.ellipse([x-8*s,y-56*s,x+8*s,y-44*s],fill=(30,20,10,255))
def scene(li,lt,ld,t,st):
    gy=1740; fx,fy,z0,z1=0.5,0.62,1.0,1.05; im=bedroom(); halo(im,378,1060,90,(255,210,130),150)
    sh=lambda x,s=0.95,**k: Gg.shuck(im,x,gy,s,t,**k)
    if li==0:
        Jj.bedkid(im,t); put(im,RB(),kf(lt,[(0,200),(ld,520)]),gy,0.5,rot=3*math.sin(t*6))
    elif li==1:
        Jj.bedkid(im,t,e='shock'); put(im,RB(),520,gy,0.5); d=ImageDraw.Draw(im,'RGBA'); p=clamp(lt/1.0)
        d.polygon([(86,576),(86+150*p,560),(86+150*p,960),(86,944)],fill=(30,30,60,255)); halo(im,240,760,int(80+60*p),(150,170,255),80)
    elif li==2:
        Jj.bedkid(im,t,e='scared'); p=clamp(lt/1.2); sh(lerp(240,330,p),lerp(0.4,0.95,p),dy=lerp(-760,0,p)); put(im,RB(),560,gy,0.5)
        im=TNT(im,(80,0,0),0.12*p)
    elif li==3:
        Jj.bedkid(im,t,e='scared'); sh(300); x=kf(lt,[(0,600),(0.8,520)]); put(im,RB(),x,gy,0.5,rot=360*clamp(lt/0.8))
    elif li==4:
        Jj.bedkid(im,t,e='shock'); p=clamp((lt-0.8)/0.6); sh(lerp(300,170,p),dy=-200*math.sin(math.pi*p)); put(im,RB(),520+6*math.sin(t*60),gy,0.5)
        d=ImageDraw.Draw(im,'RGBA')
        for q in range(3): e=((lt*2+q*0.33)%1); d.ellipse([520-260*e,gy-60-90*e,520+260*e,gy-60+90*e],outline=(160,220,255,int(220*(1-e))),width=6)
        halo(im,520,gy-90,140,(160,220,255),int(120*clamp(lt*2)))
    elif li==5:
        Jj.bedkid(im,t); sh(170,rot=4*math.sin(t*8)); put(im,RB(),kf(lt,[(0,520),(ld,440)]),gy,0.5,dy=-abs(math.sin(t*8))*12); Gg.bubble_sweat(im,170,gy-560,t) if hasattr(Gg,'bubble_sweat') else bubble_sweat(im,170,gy-560,t)
    elif li==6:
        Jj.bedkid(im,t,e='scared'); p=clamp(lt/1.0); sh(lerp(170,300,p)); put(im,RB(),440,gy,0.5); z0,z1,fx=1.0,1.2,0.35
    elif li==7:
        Jj.bedkid(im,t,e='shock'); sh(300,rot=8*math.sin(t*20)); a=math.sin(t*22)*25; put(im,RB(),460+math.cos(t*22)*40,gy-230,0.45,rot=a,shadow=False)
        d=ImageDraw.Draw(im,'RGBA')
        for q in range(4): d.line([(400-q*20,gy-260+q*16),(340-q*30,gy-240+q*20)],fill=(255,255,255,140),width=5)
    elif li==8:
        Jj.bedkid(im,t,e='shock'); sh(300); put(im,RB(),480,gy,0.5,rot=170,shadow=False); Ii.battery(im,480,gy-260,0) if hasattr(Ii,'battery') else None
        if lt<0.6: halo(im,480,gy-60,40,(255,60,60),200)
    elif li==9:
        Jj.bedkid(im,t,e='scared'); x=kf(lt,[(0,300),(ld,560)]); sh(x); put(im,RB(),220,gy,0.5,rot=170,shadow=False); z0,z1,fx=1.0,1.15,0.65
        im=TNT(im,(40,0,20),0.15)
    elif li==10:
        Jj.bedkid(im,t,e='scared'); sh(600,s=1.05); put(im,RB(),220,gy,0.5,rot=170,shadow=False); im=TNT(im,(0,0,0),0.35*clamp(lt/1.0)); z0,z1,fx,fy=1.0,1.25,0.7,0.62
    elif li==11:
        p=clamp(lt/1.2); you(im,lerp(830,580,p),gy,0.55,t,e='shock',dy=-200*math.sin(math.pi*p) if p<1 else 0)
        Gg.shuck(im,lerp(600,870,p),lerp(gy,1430,p)-200*math.sin(math.pi*p),lerp(0.95,0.8,p),t); bedcover(im); put(im,RB(),220,gy,0.5,rot=170,shadow=False)
    elif li==12:
        Gg.shuck(im,870,1430,0.8,t); bedcover(im); you(im,520,gy,0.55,t,e='shock'); put(im,RB(),220,gy,0.5,rot=170,shadow=False); d=ImageDraw.Draw(im,'RGBA')
        for n in range(3): p=((t*0.5+n*0.33)%1); d.text((920+n*26+p*30,1150-p*140),"Z",font=font(int(38+n*12)),fill=(255,255,255,int(230*(1-p))),anchor='mm',stroke_width=3,stroke_fill=(40,40,90))
        z0,z1,fx=1.0,1.12,0.6
    elif li==13:
        Gg.shuck(im,870,1430,0.8,t); bedcover(im); teddy(im,lerp(560,930,clamp(lt/1.2)),lerp(1640,1330,clamp(lt/1.2)),0.9); you(im,520,gy,0.55,t,e='shock')
        put(im,RB(),220,gy,0.5,rot=170,shadow=False)
    else:
        Gg.shuck(im,870,1430,0.8,t); bedcover(im); teddy(im,930,1330,0.9); you(im,380,gy,0.55,t,rot=88,dy=-60); put(im,RB(),660,gy,0.5,shadow=False)
        halo(im,660,gy-90,40,(255,60,60),200 if int(t*2)%2 else 60); im=TNT(im,(0,0,40),0.25)
        d=ImageDraw.Draw(im,'RGBA')
        for n in range(3): p=((t*0.5+n*0.33)%1); d.text((470+n*26+p*30,1500-p*140),"Z",font=font(int(34+n*10)),fill=(255,255,255,int(230*(1-p))),anchor='mm',stroke_width=3,stroke_fill=(40,40,90))
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    if li==7: frm=hit(frm,lt,0.5,460,1250,seed=7,big=1.2)
    if li==4: frm=hit(frm,lt,0.9,300,1300,seed=4,col=(160,220,255),big=0.7)
    if li==11 and lt<0.15: frm=flash(frm,0.3)
    return frm
def overlay(li,lt,ld,t,frm):
    if 3<=li<=9:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"BLACK SHUCK","ROOMBA",dl,dr)
    pills={4:("ROOMBA: TURBO MODE",(60,110,200)),7:("SHUCK: CHEW TOY",(170,40,40)),8:("K.O.",(170,40,40)),11:("PLOT TWIST",(140,70,170))}
    if li in pills: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
ST=Story(cfg,LINES,scene,SFX,seed=151,Y=['ROOMBA','KID','TURBO','HOOVERS.','WINNING.','BED','BED.','TEDDY.','PILLOW,','BLANKET,'],R=['SHUCK','HOWL','RED','TEETH','ZERO.','LOST.'],title='Black Shuck vs Roomba',overlay=overlay)
ST.cap_y=660
if __name__=='__main__':
    ts=[5.5,6.5,10.5,11.2,13.2]+[ST.L[i]+ST.D[i]*0.6 for i in range(len(LINES))]
    sheet(ST,ts,'qN.jpg',cols=10); print(round(ST.END,1))
