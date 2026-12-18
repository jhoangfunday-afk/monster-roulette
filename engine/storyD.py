from gen6 import *
from fx6 import *
from story import draw_hut
from chars3 import chain
cfg=dict(hk='hut',sk='dad',hname="BABA YAGA'S HUT",sname='DAD',ticker="HOUSE WITH LEGS SPOTTED  -  TIKTOK: 'IT'S WALKING'  -  ESTATE AGENTS: 'NO COMMENT'",
 joke="RARITY: ^UNRANKED. HE HAS A *TOOLBOX.",vs="*BABA *YAGA'S *HUT VERSUS *DAD. LET'S GO.")
LINES=[('calm', "Midnight. A kid can't sleep and looks out of the window."), ('ominous', 'Something huge stomps out of the forest.'), ('tense', 'A whole house, walking on giant chicken legs.'), ('fight', "Baba Yaga's hut kicks down the fence. It wants the kid."), ('tense', 'Dad steps outside in his slippers, holding a toolbox.'), ('fight', 'Round one. The hut kicks. Dad dodges.'), ('fight', "Dad throws a hammer. It hits the hut's shin."), ('chaos', 'The hut stomps so hard the garden shakes.'), ('chaos', 'It sits down right on top of Dad.'), ('tense', 'Round two. Dad remembers an old magic rhyme.'), ('calm', 'Hut, hut. Turn your back to the forest. Your front to me.'), ('whimsical', 'The hut must obey. It spins on the spot.'), ('whimsical', "It spins and spins. Now it's dizzy."), ('whimsical', 'Dad says it again by mistake. Now Dad is dizzy too.'), ('whimsical', 'Both of them fall over.'), ('calm', "Dad spots a splinter in the hut's chicken foot."), ('warm', 'He pulls it out. The hut purrs like a giant cat.'), ('warm', 'A draw. The hut sleeps in the garden now.'), ('warm', 'The kid goes back to bed. Safe.')]
HP=[(100,100),(100,100),(100,100),(100,100),(100,100),(100,100),(82,100),(82,85),(82,55),(82,55),(82,55),(60,55),(40,55),(40,35),(25,25),(25,25),(25,25),(25,25),(25,25)]
SFX=[(0,0.0,'shimmer',.4),(1,0.2,'boomS',.7),(1,0.9,'boomS',.7),(1,1.6,'boomS',.8),(2,0.3,'rumble',.6),(3,0.4,'crack',1.0),(3,0.4,'boom',.9),(4,0.6,'clink',.6),(5,0.2,'whoosh',.9),(5,0.9,'whoosh',.7),
 (6,0.4,'whoosh',.6),(6,0.9,'crack',1.0),(6,0.9,'pop',.7),(7,0.1,'boom',1.1),(7,0.7,'boom',1.0),(7,1.3,'boom',1.0),(8,0.5,'boom',1.2),(8,0.6,'womp',.8),(9,0.2,'riser',.7),(10,0.2,'shimmer',.8),(11,0.4,'whoosh2',.8),(12,0.0,'whoosh2',.8),(12,1.2,'whoosh2',.8),
 (13,0.8,'womp',.8),(14,0.6,'boom',.9),(14,0.9,'boomS',.6),(15,0.5,'bell',.5),(16,0.4,'pop',.7),(16,0.9,'shimmer',.7),(17,0.5,'shimmer',.6),(18,0.5,'bell',.4)]
D_=lambda tb=False: S_('dd',SP.dad,None)
KID=lambda e='calm': S_('kid'+e,kidA,e)
def toolbox(im,x,gy):
    d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle([x-60,gy-70,x+60,gy],8,fill=(200,40,40,255),outline=(40,10,10,255),width=5); d.arc([x-30,gy-110,x+30,gy-50],180,360,fill=(60,60,70,255),width=8)
def hammer(im,x,y,rot):
    s=SS(60,180); s.rr([24,40,36,176],5,(150,100,60)); s.rr([4,10,56,46],6,(170,170,185)); p=s.out().rotate(rot,expand=True,resample=Image.BICUBIC); im.alpha_composite(p,(int(x-p.width/2),int(y-p.height/2)))
def dizzy(im,x,y,t):
    d=ImageDraw.Draw(im,'RGBA')
    for i in range(4):
        a=t*7+i*1.57; px=x+math.cos(a)*70; py=y+math.sin(a)*22; d.polygon([(px,py-14),(px+4,py-4),(px+14,py),(px+4,py+4),(px,py+14),(px-4,py+4),(px-14,py),(px-4,py-4)],fill=(255,230,80,255))
def night(t,moon=True):
    im=coast().copy(); 
    if moon: halo(im,780,390,240,(220,220,255),110)
    halo(im,160,1165,120,(255,190,90),120)
    return im
def hut(im,x,s,t,**k): draw_hut(im,x+90,1740,s*1.3,t,**k)
def scene(li,lt,ld,t,st):
    im=night(t); gy=1740; fx,fy,z0,z1=0.5,0.62,1.0,1.05
    dad=lambda x,**k: put(im,D_(),x,gy,0.8,**k)
    if li==0:
        d=ImageDraw.Draw(im,'RGBA'); halo(im,160,1165,160,(255,200,100),160); particles(im,t,14,5,(255,255,230),(2,4),(8,20)); z1=1.1; fx=0.2
    elif li==1:
        # silhouette reveal against the moon
        x=kf(lt,[(0,1250),(ld,880)]); lay=Image.new('RGBA',(W,H),(0,0,0,0)); hut(lay,x-90,0.7,t,legsfast=0.6); sil=silhouette(lay,(10,6,18))
        im.alpha_composite(sil); d=ImageDraw.Draw(im,'RGBA')
        for wx in (x-60,x+40): d.rectangle([wx,1740-0.91*1020*0.62,wx+34,1740-0.91*1020*0.62+40],fill=(255,190,80,255)); halo(im,wx+17,1740-0.91*1020*0.62+20,40,(255,180,80),160)
        im=cam(im,lt,ld,1.0,1.0).convert('RGBA') if False else im; fx=0.7
    elif li==2:
        s=kf(lt,[(0,0.6),(ld,0.85)]); hut(im,700,s,t,legsfast=0.6); z0,z1,fx,fy=1.0,1.18,0.62,0.55
    elif li==3:
        x=kf(lt,[(0,760),(ld,620)]); hut(im,x,0.8,t,legsfast=1.6,rot=-8*math.sin(math.pi*clamp((lt-0.2)/0.5)) if lt<0.7 else 0)
        d=ImageDraw.Draw(im,'RGBA')
        if lt>0.4:
            for k in range(5): p=clamp((lt-0.4)*1.4); d.rectangle([380+k*50+p*-200*k/4,1240-p*300*math.sin(1+k),400+k*50+p*-200*k/4,1330-p*300*math.sin(1+k)],fill=(140,120,96,255))
    elif li==4:
        x=kf(lt,[(0,40),(ld,300)]); dad(x); toolbox(im,x+90,gy-30); hut(im,800,0.8,t,legsfast=0.4); z1=1.08; fx=0.4
    elif li==5:
        k=clamp(lt/0.6); dodge=kf(lt,[(0.5,0),(0.9,1)]); dad(300-140*dodge,dy=-120*math.sin(math.pi*clamp((lt-0.5)/0.6))); hut(im,780,0.8,t,legsfast=2,rot=18*math.sin(math.pi*clamp((lt-0.4)/0.6)))
    elif li==6:
        dad(230); p=clamp((lt-0.3)/0.6); hammer(im,lerp(320,680,p),lerp(1300,1520,p)-200*math.sin(math.pi*p),p*720); hut(im,780,0.8,t,legsfast=0.5,dy=-30*(lt>0.9 and lt<1.3))
        if lt>0.9: dizzy(im,640,1500,t) if lt<2.0 else None
    elif li==7:
        hut(im,700,0.82,t,legsfast=2.4,dy=-80*abs(math.sin(lt*5))); dad(260,dy=-abs(math.sin(lt*10))*40)
        d=ImageDraw.Draw(im,'RGBA')
        for r in range(3):
            e=((lt*1.6+r*0.33)%1); d.ellipse([700-500*e,gy-50*e,700+500*e,gy+50*e],outline=(255,255,255,int(200*(1-e))),width=6)
    elif li==8:
        p=kf(lt,[(0,0),(0.5,1)]); dad(330,a=1-p*0.0); hut(im,lerp(700,350,p),0.82,t,legsfast=0.3,dy=lerp(0,140,p)); 
        if lt>0.6:
            d=ImageDraw.Draw(im,'RGBA'); d.ellipse([150,1690,280,1760],fill=(236,190,150,255),outline=(20,10,20,255),width=4)
    elif li==9:
        dad(300); hut(im,750,0.8,t,legsfast=0.4); halo(im,300,1340,180,(255,230,150),90); z0,z1,fx=1.0,1.18,0.3
    elif li==10:
        dad(300,rot=-4); hut(im,750,0.8,t,legsfast=0.2); rays_fx(im,300,1300,a=40,n=12,seed=4,col=(255,230,160)); particles(im,t,30,8,(255,230,150),(2,5),(20,60))
    elif li==11:
        hut(im,720,0.8,t,legsfast=1.5,sx=math.cos(lt*6)); dad(260)
    elif li==12:
        hut(im,720,0.8,t,legsfast=3,sx=math.cos(lt*12),rot=6*math.sin(t*4)); dad(260); dizzy(im,720,1060,t)
    elif li==13:
        hut(im,720,0.8,t,legsfast=1,rot=8*math.sin(t*3)); dad(260,rot=12*math.sin(t*6)); dizzy(im,720,1060,t); dizzy(im,260,1150,t+1)
    elif li==14:
        p=kf(lt,[(0.4,0),(0.9,1)]); hut(im,720,0.8,t,legsfast=0,rot=-70*p); dad(260,rot=80*p); stars_burst(im,500,gy-60,clamp((lt-0.9)/0.6),8)
    elif li==15:
        hut(im,720,0.8,t,legsfast=0,rot=-70); dad(400); z0,z1,fx,fy=1.0,1.3,0.58,0.82
        d=ImageDraw.Draw(im,'RGBA'); d.polygon([(560,1690),(600,1670),(604,1680)],fill=(150,110,70,255)); halo(im,580,1680,60,(255,240,160),120)
    elif li==16:
        hut(im,720,0.8,t,legsfast=0.3,rot=-70+70*sm(clamp(lt/1.2))); dad(380); 
        import storyB as B; B.hearts(im,720,1100,t,5)
    elif li==17:
        hut(im,760,0.75,t,legsfast=0.2,dy=60); dad(360); put(im,KID(),200,gy,0.5); z0,z1=1.08,1.0
    else:
        im=night(t); d=ImageDraw.Draw(im,'RGBA'); hut(im,760,0.75,t,legsfast=0.0,dy=60); halo(im,160,1165,160,(255,200,100),160*(1-sm(clamp((lt-1.0)/0.6))))
        if lt>1.0: d.rectangle([110,1110,210,1220],fill=(40,40,60,255))
        z0,z1,fx=1.0,1.1,0.5
    haze(im,t,1150,1700,(150,170,220),45)
    KIDP(im,li,lt,t)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    if li in (3,6,8,14):
        frm=hit(frm,lt,{3:0.4,6:0.9,8:0.5,14:0.9}[li],{3:540,6:640,8:330,14:500}[li],1450,seed=li)
    if li==5: speedlines(frm,t,560,1300)
    return frm
def overlay(li,lt,ld,t,frm):
    if 5<=li<=17:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"THE HUT","DAD",dl,dr)
    pills={5:("ROUND 1",(170,40,40)),6:("HAMMER TOSS",(190,120,20)),8:("BODY SLAM",(170,40,40)),9:("ROUND 2",(40,90,170)),10:("SPECIAL: THE OLD WORDS",(120,60,170)),15:("SPLINTER SPOTTED",(40,130,80))}
    if li in pills: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
KIDP=kid_hook({0: 'win', 1: 'win', 2: 'win', 3: 'win', 4: 'win', 5: 'win', 6: 'win', 7: 'win', 8: 'win', 9: 'win', 10: 'win', 11: 'win', 12: 'win', 13: 'win', 14: 'win', 15: 'win', 16: 'win'})
ST=Story(cfg,LINES,scene,SFX,seed=58,Y=['DAD','TOOLBOX','HAMMER','HUT','SPLINTER','DRAW','BED'],R=['KICKS','STOMPS','SITS','DIZZY','SHAKES'],title="Baba Yaga's Hut vs Dad",overlay=overlay)
ST.cap_y=660
if __name__=='__main__':
    ts=[13.2]+[ST.L[i]+ST.D[i]*0.55 for i in range(len(LINES))]
    sheet(ST,ts,'qD.jpg',cols=10); print(round(ST.END,1))
