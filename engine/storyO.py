from gen6 import *
from fx6 import *
import rig as R
import storyJ as Jj, storyB as Bb, rigdemo as RD
import sprites7 as M7
I6.ART.update({'wolf':M7.werewolf}); I6.CARD.update({'wolf':("WEREWOLF",'EPIC',"POWER 68")})
cfg=dict(hk='wolf',sk='reaper',hname='WEREWOLF',sname='GRIM REAPER',ticker="FULL MOON TONIGHT  -  HOWLING REPORTED ON EVERY STREET  -  LOCALS: 'LOCK THE DOORS'",joke="",vs="")
LINES=[('calm',"Full moon. A kid is reading in bed."),('ominous',"Scratching at the door. Then a long howl."),('tense',"The door bursts open. A werewolf!"),
('fight',"He runs at the bed with his claws out."),('ominous',"The lights flicker. The Grim Reaper rises from the floor."),('fight',"The werewolf leaps at him. The Reaper steps aside."),
('fight',"The werewolf slashes. The Reaper blocks with his scythe."),('chaos',"Clang! Sparks fly across the bedroom."),('tense',"The Reaper taps him once on the head."),
('whimsical',"The werewolf freezes. His fur starts falling out."),('whimsical',"His claws shrink. His ears shrink. He shrinks."),('whimsical',"It's Gary from next door. In his pyjamas."),
('whimsical',"Gary is very embarrassed. He walks home."),('warm',"The Reaper closes the curtains so the moon can't get in."),('warm',"The kid goes back to his book. Safe.")]
HP=[(100,100)]*5+[(100,100),(100,100),(85,100),(85,100),(40,100),(10,100),(0,100)]+[(0,100)]*3
SFX=[(0,0.3,'shimmer',.4),(1,0.2,'crack',.4),(1,0.6,'crack',.4),(1,1.2,'growl',.9),(2,0.1,'boom',1.1),(2,0.2,'crack',.9),(3,0.2,'growl',.8),(3,0.4,'whoosh2',.8),(4,0.0,'beep',.3),(4,0.4,'rumble',.8),(4,1.2,'riser',.6),
 (5,0.3,'whoosh2',1.0),(5,1.0,'boomS',.8),(6,0.2,'whoosh',.9),(6,0.8,'clink',1.0),(7,0.0,'clink',1.0),(7,0.0,'crack',1.0),(7,0.1,'boom',1.0),(8,0.9,'pop',1.0),(8,0.9,'bell',.8),(9,0.3,'sizzle',.7),(9,1.0,'womp',.6),
 (10,0.2,'womp',.8),(10,1.0,'pop',.6),(11,0.2,'shimmer',.8),(11,0.5,'pop',.6),(12,0.5,'womp',.5),(13,0.4,'whoosh',.5),(14,0.3,'shimmer',.6)]
gy=1740
def rp(P,t): P=dict(P); P['item']='scythe'; return R.render('reaper',P,t)
def fur(im,x,y,t,lt,n=30):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(9)
    for i in range(n):
        p=((lt*0.8+i*0.033)%1); px=x+r.uniform(-140,140)+math.sin(t*3+i)*20; py=y+r.uniform(-200,100)+p*400; d.ellipse([px-8,py-5,px+8,py+5],fill=(110,96,90,int(255*(1-p))))
def curtains(im,k):
    d=ImageDraw.Draw(im,'RGBA'); w=170*k
    d.rectangle([70,550,70+w,970],fill=(150,60,90,255)); d.rectangle([410-w,550,410,970],fill=(150,60,90,255))
def moonlight(im,a):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(lay).polygon([(80,960),(400,960),(760,1740),(-200,1740)],fill=(200,210,255,int(a))); im.alpha_composite(lay)
def scene(li,lt,ld,t,st):
    fx,fy,z0,z1=0.5,0.62,1.0,1.05; im=bedroom(); halo(im,378,1060,90,(255,210,130),150)
    if li<13: moonlight(im,40)
    if li>=13: curtains(im,clamp(lt/1.2) if li==13 else 1)
    if li in (1,2): Jj.screen(im,t,'off')
    if li==0:
        Jj.bedkid(im,t); z0,z1,fx=1.0,1.1,0.7
    elif li==1:
        Jj.bedkid(im,t,e='shock'); d=ImageDraw.Draw(im,'RGBA')
        for q in range(3): e=((lt*1.2+q*0.33)%1); d.line([(560-40*e,1100+q*40),(600+40*e,1110+q*40)],fill=(255,255,255,int(200*(1-e))),width=5)
        z0,z1,fx,fy=1.0,1.2,0.5,0.55
    elif li==2:
        Jj.bedkid(im,t,e='scared'); p=clamp(lt/0.4); d=ImageDraw.Draw(im,'RGBA'); d.rectangle([470,840,650,1410],fill=(10,6,16,255))
        RD.place(im,R.render('wolf',R.idle(t),t),560,gy-20,0.8*lerp(0.7,1,p))
    elif li==3:
        Jj.bedkid(im,t,e='scared'); x=kf(lt,[(0,560),(ld,720)]); RD.place(im,R.render('wolf',R.run(t),t),x,gy,0.8)
    elif li==4:
        Jj.bedkid(im,t,e='shock'); RD.place(im,R.render('wolf',R.idle(t),t),420,gy,0.8,face=1); p=clamp(lt/1.4)
        lay=Image.new('RGBA',(W,H),(0,0,0,0)); RD.place(lay,rp(R.idle(t),t),800,gy+lerp(700,0,p),0.82,face=-1); clip_above(im,lambda L:L.alpha_composite(lay),gy+10)
        if int(t*8)%3==0: im=TNT(im,(0,0,0),0.4)
    elif li==5:
        Jj.bedkid(im,t,e='shock'); p=clamp((lt-0.2)/0.9); RD.place(im,R.render('wolf',R.run(t),t),lerp(420,920,p),gy-300*math.sin(math.pi*p),0.8,rot=-15*math.sin(math.pi*p))
        rx=kf(lt,[(0.2,800),(0.7,640)]); RD.place(im,rp(R.idle(t),t),rx,gy,0.82,face=-1)
    elif li==6:
        Jj.bedkid(im,t,e='scared'); u=lt/0.6; Pw=R.overhead(min(u,2.5),R.idle(t)); RD.place(im,R.render('wolf',Pw,t),880,gy,0.8,face=-1)
        Pr=R.idle(t); k=clamp((lt-0.5)/0.3); Pr['rsh']=8+110*k; Pr['rel']=-70*k; RD.place(im,rp(Pr,t),640,gy,0.82,face=1)
    elif li==7:
        Jj.bedkid(im,t,e='shock'); Pw=R.idle(t); Pw['rsh']=150; Pw['lean']=10; RD.place(im,R.render('wolf',Pw,t),880,gy,0.8,face=-1)
        Pr=R.idle(t); Pr['rsh']=118; Pr['rel']=-70; RD.place(im,rp(Pr,t),640,gy,0.82,face=1); halo(im,770,1180,120,(255,220,120),200*max(0,1-lt))
    elif li==8:
        Jj.bedkid(im,t,e='shock'); RD.place(im,R.render('wolf',R.idle(t),t),860,gy,0.8,face=-1)
        Pr=R.idle(t); k=sm(clamp((lt-0.2)/0.6)); Pr['rsh']=8+105*k; Pr['rel']=-10*k; Pr['lean']=8*k; RD.place(im,rp(Pr,t),620,gy,0.82,face=1)
        if lt>0.8: stars_burst(im,860,1160,clamp((lt-0.8)/0.6),6,(220,230,255))
    elif li==9:
        Jj.bedkid(im,t,e='shock'); RD.place(im,R.render('wolf',dict(R.idle(0)),t),860+3*math.sin(t*40),gy,0.8,face=-1); fur(im,860,1300,t,lt); RD.place(im,rp(R.idle(t),t),560,gy,0.82,face=1)
    elif li==10:
        Jj.bedkid(im,t,e='shock'); p=clamp(lt/ld); w=R.render('wolf',R.idle(0),t); g=R.render('gary',R.idle(t),t)
        s=lerp(0.8,0.62,p); w2=w.copy(); w2.putalpha(w.getchannel('A').point(lambda v:int(v*(1-p)))); g2=g.copy(); g2.putalpha(g.getchannel('A').point(lambda v:int(v*p)))
        RD.place(im,w2,860,gy,s,face=-1); RD.place(im,g2,860,gy,0.72,face=-1); fur(im,860,1300,t,lt,40); RD.place(im,rp(R.idle(t),t),560,gy,0.82,face=1)
        if 0.45<p<0.55: im=TNT(im,(255,255,255),0.4)
    elif li==11:
        Jj.bedkid(im,t,e='shock'); Pg=R.idle(t); Pg['lsh']=-40; Pg['lel']=-90; Pg['rsh']=40; Pg['rel']=90; RD.place(im,R.render('gary',Pg,t),860,gy,0.72,face=-1); RD.place(im,rp(R.idle(t),t),560,gy,0.82,face=1)
        d=ImageDraw.Draw(im,'RGBA'); d.ellipse([820,1110,900,1130],fill=(110,96,90,255)); z0,z1,fx,fy=1.0,1.18,0.75,0.6
    elif li==12:
        Jj.bedkid(im,t); f=R.render('gary',R.walk(t,0.8),t)
        if lt<0.3: x=860; face=math.cos(math.pi*lt/0.3)
        else: x=kf(lt,[(0.3,860),(ld,560)]); face=-1
        if lt>ld-0.6: d=ImageDraw.Draw(im,'RGBA'); d.rectangle([470,840,650,1410],fill=(10,6,16,255))
        RD.place(im,f,x,gy-int(clamp((x-560)/300)*0)*1,0.72,face=face if lt<0.3 else -1); RD.place(im,rp(R.idle(t),t),300,gy,0.82,face=1)
    elif li==13:
        Jj.bedkid(im,t); Pr=R.idle(t); Pr['rsh']=150; Pr['rel']=-20; Pr['lsh']=-150; Pr['lel']=20; RD.place(im,rp(Pr,t),240,gy,0.82,face=-1)
    else:
        Jj.bedkid(im,t); RD.place(im,rp(R.idle(t),t),300,gy,0.82,face=1); d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle([760,1330,860,1400],8,fill=(220,60,60,255),outline=(40,10,10,255),width=4)
        z0,z1,fx=1.0,1.1,0.6
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    if li==2 and lt<0.2: frm=flash(frm,0.5)
    if li==7: frm=hit(frm,lt,0.0,770,1180,seed=7,col=(255,220,120),big=1.3)
    if li==8: frm=hit(frm,lt,0.8,860,1160,seed=8,col=(220,230,255),big=0.8)
    if li in (3,5): speedlines(frm,t,700,1250,n=22,a=110)
    return frm
def overlay(li,lt,ld,t,frm):
    if 5<=li<=11:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"WEREWOLF","GRIM REAPER",dl,dr)
    pills={5:("WEREWOLF: POUNCE",(170,40,40)),6:("WEREWOLF: CLAW SLASH",(170,40,40)),7:("REAPER: SCYTHE BLOCK",(80,60,110)),8:("REAPER: ONE TAP",(80,60,110)),11:("PLOT TWIST",(140,70,170))}
    if li in pills: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
ST=Story(cfg,LINES,scene,SFX,seed=163,Y=['REAPER','KID','SCYTHE','GARY','PYJAMAS.','CURTAINS','SAFE.','BOOK.'],R=['WEREWOLF','WEREWOLF!','HOWL.','CLAWS','CLANG!','SLASHES.','FUR'],title='Werewolf vs Grim Reaper',overlay=overlay)
ST.cap_y=660
if __name__=='__main__':
    ts=[5.6,10.6]+[ST.L[i]+ST.D[i]*0.6 for i in range(len(LINES))]
    sheet(ST,ts,'qO.jpg',cols=9); print(round(ST.END,1))
