from gen6 import *
import storyA as A
cfg=dict(hk='kappa',sk='dad',hname='KAPPA',sname='DAD',ticker="KAPPA SPOTTED  -  TIKTOK: 'NOT THE CUCUMBERS'  -  EXPERTS: 'BOW'",
 joke="RARITY: ^UNRANKED. HE HAS A *CUCUMBER.",vs="*KAPPA VERSUS *DAD. LET'S GO.")
LINES=[('calm', 'A sunny picnic by the river. Dad, a kid and a cool box.'), ('ominous', 'Something green rises out of the water.'), ('tense', 'A Kappa. If the water on his head spills, he loses his power.'), ('fight', 'He grabs the kid and drags the cool box to the river.'), ('tense', 'Dad slowly puts his sandwich down.'), ('tense', 'Dad is about to get serious.'), ('calm', 'Dad bows politely. The Kappa has to bow back.'), ('whimsical', "The water spills out of the Kappa's head."), ('whimsical', 'Without his water, the Kappa has no power.'), ('whimsical', 'He falls over. Weak and embarrassed.'), ('warm', 'Dad offers him a cucumber. Peace treaty.'), ('whimsical', 'The Kappa gives back the kid, the cool box and a fish.'), ('party', 'Barbecue, music and a paddling pool.'), ('warm', 'The Kappa refills his head and floats in the pool.'), ('party', 'Best picnic ever.'), ('warm', 'Dad saved the kid without a single punch.'), ('warm', 'Now pass the ketchup.')]
SFX=[(0,0.0,'shimmer',.4),(1,0.3,'rumble',.5),(1,1.6,'splash',.8),(2,0.3,'boomS',.6),(3,0.3,'whoosh',.9),(4,0.4,'clink',.5),(5,0.0,'heart',.7),(6,0.7,'bell',.5),(7,0.5,'splash',.9),(8,0.3,'womp',.8),(10,0.8,'pop',.6),
 (11,0.5,'whoosh',.6),(11,1.8,'splash',.7),(12,0.0,'sizzle',.7),(12,0.5,'shimmer',.7),(13,0.5,'splash',.5),(14,0.5,'clink',.6),(15,0.3,'shimmer',.7),(16,0.5,'pop',.6)]
K_=lambda water=True,sad=False: S_('k',SP.kappa,420,640,water,sad)
D_=lambda: S_('d',SP.dad,'cuc')
D0=lambda: S_('d0',SP.dad,None)
KID=lambda e='calm': S_('kid'+e,kidA,e)
SAND=lambda: S_('sa',SP.sandwich); CB=lambda: S_('cb',SP.coolbox); FI=lambda: S_('fi',SP.fish); CU=lambda: S_('cu',SP.cucumber)
def hearts(im,x,y,t,n=4):
    d=ImageDraw.Draw(im,'RGBA')
    for i in range(n):
        p=((t*0.7+i*0.25)%1); px=x+math.sin(t*3+i*2)*50+(i-1.5)*30; py=y-p*200; r=14
        d.ellipse([px-r,py-r,px,py+r*0.4],fill=(255,90,130,int(255*(1-p)))); d.ellipse([px,py-r,px+r,py+r*0.4],fill=(255,90,130,int(255*(1-p)))); d.polygon([(px-r,py),(px+r,py),(px,py+r*1.3)],fill=(255,90,130,int(255*(1-p))))
def scene(li,lt,ld,t,st):
    u=lt/ld; im=river().copy(); river_anim(im,t); gy=1760; fx,fy,z0,z1=0.5,0.6,1.0,1.05
    blanket(im); 
    def dad(x,rot=0,item=True,s=0.85,**k): return put(im,D_() if item else D0(),x,gy,s,rot=rot,**k)
    if li==0:
        dad(800); im.alpha_composite(SAND(),(740,gy-340+int(8*math.sin(t*4)))); put(im,KID(),420,gy-20,0.6,dy=-abs(math.sin(t*3))*10); put(im,CB(),560,gy-10,0.8)
    elif li==1:
        p=clamp(lt/ld); xk=230
        clip_above(im,lambda L:put(L,K_(),xk,lerp(1500,1260,sm(p)),0.55,shadow=False),1230)
        d=ImageDraw.Draw(im,'RGBA')
        for r in range(3):
            e=((t*0.8+r*0.33)%1); d.ellipse([xk-80-e*120,1230-14-e*14,xk+80+e*120,1230+14+e*14],outline=(255,255,255,int(200*(1-e))),width=5)
        dad(800); im.alpha_composite(SAND(),(740,gy-340)); put(im,KID(),420,gy-20,0.6); put(im,CB(),560,gy-10,0.8)
    elif li==2:
        put(im,K_(),300,gy,kf(lt,[(0,0.8),(ld,1.0)])); put(im,KID(),700,gy-20,0.6); put(im,CB(),620,gy-10,0.8); z1,fx=1.12,0.35
        if lt>1.0: pill(im,W/2,590,"BOWL WATER 100%",(40,110,200),36)
    elif li==3:
        xk=kf(lt,[(0,520),(ld,230)]); put(im,K_(),xk,gy,0.95,rot=6*math.sin(t*9)); put(im,KID('scared'),xk+130,gy-10,0.55,dy=-280); put(im,CB(),xk+200,gy-10,0.8); dad(800); im.alpha_composite(SAND(),(740,gy-340)); stars_burst(im,800,gy-760,clamp(lt/1.0),4,(255,80,80)); fx,fy=0.45,0.6
    elif li==4:
        p=kf(lt,[(0.4,0),(1.8,1)]); xk=230; put(im,K_(),xk,gy,0.95); put(im,KID('scared'),xk+130,gy-10,0.55,dy=-280); dad(700); sx=lerp(640,690,p); sy=lerp(gy-340,gy-90,p); im.alpha_composite(SAND(),(int(sx),int(sy))); z0,z1,fx=1.0,1.18,0.6
    elif li==5:
        put(im,K_(),230,gy,0.95); put(im,KID('scared'),360,gy-10,0.55,dy=-280); dad(700); z0,z1,fx,fy=1.0,1.35,0.8,0.62; im=TNT(im,(0,0,20),0.25)
    elif li==6:
        p=math.sin(math.pi*clamp(lt/ld)); put(im,K_(),330,gy,0.95,rot=-26*p); put(im,KID('scared'),460,gy-10,0.55,dy=-280*(1-p*0.0)); dad(720,rot=26*p); fx=0.5
    elif li==7:
        w_=lt<0.5; put(im,K_(water=w_,sad=not w_),330,gy,0.95); d=ImageDraw.Draw(im,'RGBA')
        if lt>0.5:
            for q in range(14):
                p=((lt-0.5)*1.5-q*0.05)
                if 0<p<1: d.ellipse([330-30+q*5-p*90,gy-0.95*640*0.9+p*620-8,330+q*5-p*90,gy-0.95*640*0.9+p*620+10],fill=(90,160,240,220))
        put(im,KID('shock'),500+ 0,gy-10,0.55,dy=-max(0,280*(1-clamp((lt-0.6)/0.5)))); dad(720); z1,fx=1.15,0.4
    elif li==8:
        put(im,K_(water=False,sad=True),330,gy,0.95,sy=kf(lt,[(0,1.0),(1.2,0.86)])); put(im,KID('shock'),500,gy-10,0.55); dad(720); bubble_sweat(im,330,gy-540,t); z1,fx=1.2,0.4
    elif li==9:
        p=kf(lt,[(0,0),(1.0,1)]); put(im,K_(water=False,sad=True),340,gy,0.95,rot=-78*p); put(im,KID('shock'),560,gy-10,0.55); dad(740); bubble_sweat(im,420,gy-300,t); fx=0.5
    elif li==10:
        p=kf(lt,[(0,0),(1.4,1)]); sit=kf(lt,[(1.2,0),(2.0,1)]); put(im,K_(water=False,sad=sit<0.5),340,gy,0.95,rot=-78*(1-sit)); put(im,KID(),560,gy-10,0.55); dad(740)
        im.alpha_composite(CU(),(int(lerp(780,430,p)),int(gy-280+20*math.sin(t*6)))); 
        if sit>0.5: hearts(im,340,gy-560,t)
    elif li==11:
        put(im,K_(water=False),300,gy,0.95,sy=1.0+0.03*math.sin(t*5)); put(im,KID(),lerp(480,600,clamp(lt/1.2)),gy-10,0.55,dy=-280*(1-clamp(lt/0.8))); put(im,CB(),lerp(420,560,clamp(lt/1.4)),gy-10,0.8); dad(780)
        p=clamp((lt-1.2)/1.2)
        if 0<p<1: im.alpha_composite(FI(),(int(lerp(360,760,p)),int(gy-500-260*math.sin(math.pi*p))))
    elif li==12:
        bunting(im,430,t); A.grill(im,900,gy,t); d=ImageDraw.Draw(im,'RGBA'); d.ellipse([120,1640,520,1800],fill=(110,190,250,255),outline=(60,120,200,255),width=8); d.ellipse([140,1650,500,1700],fill=(150,215,255,255))
        put(im,KID(),330,1720,0.45,dy=-abs(math.sin(t*5))*16,shadow=False); dad(720,dy=-abs(math.sin(t*6))*14); confetti(im,t,40,5)
        for q in range(3): 
            p=((t*0.4+q*0.33)%1); d.text((780+q*30,gy-640-p*200),"♪" if False else "",font=font(40),fill=(255,255,255,255))
    elif li==13:
        bunting(im,430,t); A.grill(im,900,gy,t); d=ImageDraw.Draw(im,'RGBA'); d.ellipse([60,1590,560,1800],fill=(110,190,250,255),outline=(60,120,200,255),width=8)
        put(im,K_(),310,1740+math.sin(t*2)*8,0.7,shadow=False); d.ellipse([60,1690,560,1800],fill=(110,190,250,210),outline=(60,120,200,255),width=8); d.arc([60,1690,560,1800],0,180,fill=(240,250,255,255),width=6)
        dad(720); fx=0.4
    elif li==14:
        bunting(im,430,t); A.grill(im,900,gy,t); d=ImageDraw.Draw(im,'RGBA'); d.ellipse([60,1590,560,1800],fill=(110,190,250,255),outline=(60,120,200,255),width=8)
        put(im,K_(),230,1740,0.55,shadow=False); d.ellipse([60,1690,560,1800],fill=(110,190,250,210),outline=(60,120,200,255),width=8); put(im,KID(),430,1700,0.4,shadow=False)
        dad(720,dy=-abs(math.sin(t*6))*18); confetti(im,t,60,6); z0,z1=1.1,1.0
    elif li==15:
        rays_fx(im,540,1000,a=int(18+22*u),n=14,seed=3,col=(255,230,150)); bunting(im,430,t); dad(560,s=1.0); put(im,K_(),180,1740,0.5,dy=0,shadow=False) if False else None
        z0,z1,fx,fy=1.0,1.14,0.52,0.7; im=TNT(im,(255,210,120),0.12)
    else:
        A.grill(im,900,gy,t); dad(600,s=0.9); 
        s_=SS(80,170); s_.rr([20,40,60,160],14,(210,30,30)); s_.rr([28,0,52,50],6,(250,250,250)); s_.rr([22,80,58,120],4,(250,240,220),None)
        bt=s_.out(); im.alpha_composite(bt,(int(lerp(1100,760,sm(clamp(lt/1.4)))),gy-420)); z1=1.08
    KIDP(im,li,lt,t)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    if li==0: pill(frm,W/2,560,"SUNDAY PICNIC",(40,130,200),40)
    return frm
KIDP=kid_hook({15: (250, 1760, 0.55, 'calm'), 16: (300, 1760, 0.55, 'calm')})
ST=Story(cfg,LINES,scene,SFX,seed=34,Y=['KAPPA','DAD','CUCUMBER','SANDWICH','BARBECUE','PICNIC','FISH','KETCHUP'],R=['BOWL','DIES','SPILLS','EMBARRASSED','WEAK'],title='Kappa vs Dad')
ST.cap_y=660
if __name__=='__main__':
    ts=[1,4,7,9,11.5,13.2]+[ST.L[i]+ST.D[i]*0.6 for i in range(len(LINES))]
    sheet(ST,ts,'qB.jpg',cols=12); print(round(ST.END,1))
