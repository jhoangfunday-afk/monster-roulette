from gen6 import *
from fx6 import *
import sprites7 as M7
from chars3 import mum
import intro6 as I6m
import storyB as Bb, storyE as Ee
cfg=dict(hk='wolf',sk='mum',hname='5 MONSTERS',sname='MUM',ticker="FIVE MONSTERS SPOTTED ON ONE STREET  -  NEIGHBOURS: 'LOCK THE DOORS'  -  MUM: 'NOT TONIGHT'",joke="",vs="")
MON=[('wolf','WEREWOLF',lambda:M7.werewolf()),('horse','HEADLESS HORSEMAN',lambda:M7.horseman()),('ban','BANSHEE',lambda:M7.banshee()),('gasha','GASHADOKURO',lambda:M7.gashadokuro()),('moth','MOTHMAN',lambda:M7.mothman())]
SP_={k:(lambda f=f,k=k: S_('m7'+k,f)) for k,_,f in MON}
MUMA=lambda: S_('mumA',mum); MUMC=lambda: S_('mumC',mum,440,820,True)
def fitsp(sp,h,maxw=None):
    k=h/sp.height
    if maxw: k=min(k,maxw/sp.width)
    return sp.resize((max(1,int(sp.width*k)),max(1,int(sp.height*k))),Image.LANCZOS)
def intro(t):
    if t<1.8:
        frm=vgrad(W,H,(10,6,24),(40,10,40)).convert('RGBA'); d=ImageDraw.Draw(frm); s=0.7+0.3*sm(clamp(t/0.4))
        d.text((W/2,820),"1 VS 5",font=font(int(220*s)),fill=(255,214,60),anchor='mm',stroke_width=14,stroke_fill=(0,0,0))
        d.text((W/2,1040),"YOUR HUNTERS ARE...",font=font(64),fill=(255,255,255),anchor='mm',stroke_width=8,stroke_fill=(0,0,0)); return frm.convert('RGB')
    if t<7.6:
        k=min(4,int((t-1.8)/1.15)); u=(t-1.8)-k*1.15
        frm=vgrad(W,H,(90,10,24),(30,4,10)).convert('RGBA'); rays_fx(frm,W/2,900,a=40,n=16,seed=k,col=(255,120,90))
        key,name,_=MON[k]; sp=fitsp(SP_[key](),760,900); s=1.25-0.25*sm(clamp(u/0.18)); p=sp.resize((int(sp.width*s),int(sp.height*s)))
        frm.alpha_composite(p,(int(W/2-p.width/2),int(1350-p.height)))
        d=ImageDraw.Draw(frm); d.text((W/2,1450),name,font=font(86 if len(name)<10 else 64),fill=(255,214,60),anchor='mm',stroke_width=10,stroke_fill=(0,0,0))
        d.text((W/2,330),f"HUNTER {k+1} OF 5",font=font(54),fill=(255,255,255),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
        for j in range(k+1):
            ic=fitsp(SP_[MON[j][0]](),120,130); frm.alpha_composite(ic,(int(W/2-320+j*160-ic.width/2),1560))
        frm=frm.convert('RGB')
        if u<0.12: frm=flash(frm,0.6*(1-u/0.12))
        return frm
    if t<10.2:
        frm=vgrad(W,H,(8,14,40),(20,40,90)).convert('RGBA'); d=ImageDraw.Draw(frm)
        d.text((W/2,700),"YOUR SAVIOUR IS...",font=font(70),fill=(255,255,255),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
        for j in range(5):
            ic=fitsp(SP_[MON[j][0]](),150,170); frm.alpha_composite(ic,(int(W/2-360+j*180-ic.width/2),1000))
        d.text((W/2,1300),"?",font=font(int(200+20*math.sin(t*8))),fill=(110,190,255),anchor='mm',stroke_width=12,stroke_fill=(0,0,0)); return frm.convert('RGB')
    if t<12.0:
        u=t-10.2; frm=vgrad(W,H,(20,50,130),(8,16,50)).convert('RGBA'); rays_fx(frm,W/2,900,a=50,n=18,seed=9,col=(150,200,255))
        sp=fitsp(MUMA(),820); s=1.25-0.25*sm(clamp(u/0.18)); p=sp.resize((int(sp.width*s),int(sp.height*s))); frm.alpha_composite(p,(int(W/2-p.width/2),int(1380-p.height)))
        d=ImageDraw.Draw(frm); d.text((W/2,1480),"MUM",font=font(130),fill=(110,190,255),anchor='mm',stroke_width=12,stroke_fill=(0,0,0))
        d.text((W/2,330),"ONE MUM. FIVE MONSTERS.",font=font(54),fill=(255,255,255),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
        frm=frm.convert('RGB'); return flash(frm,0.6*(1-u/0.12)) if u<0.12 else frm
    u=t-12.0; sl=sm(clamp(u/0.35))
    R=vgrad(W,H,(20,50,130),(50,120,220)); Lg=vgrad(W,H,(90,10,24),(190,36,56)); out=R.copy().convert('RGBA'); m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([(0,0),(W/2+120,0),(W/2-120,H),(0,H)],fill=255); out.paste(Lg,(0,0),m)
    for j,(x,y,h) in enumerate([(130,1260,420),(330,1180,440),(200,1580,430),(420,1560,470),(300,880,380)]):
        ic=fitsp(SP_[MON[j][0]](),h,330); out.alpha_composite(ic,(int(lerp(-500,x-ic.width/2,sl)),int(y-ic.height)))
    mp=fitsp(MUMA(),980); out.alpha_composite(mp,(int(lerp(1500,790-mp.width/2,sl)),int(1590-mp.height)))
    d=ImageDraw.Draw(out); pts=[(W/2+120,0)]; r=random.Random(3)
    for i in range(1,10): f=i/10; pts.append((lerp(W/2+120,W/2-120,f)+r.uniform(-30,30),f*H))
    pts.append((W/2-120,H)); d.line(pts,fill=(255,255,255),width=10)
    d.ellipse([W/2-80,H/2-80,W/2+80,H/2+80],fill=(255,255,255),outline=(0,0,0),width=8); d.text((W/2,H/2+4),"VS",font=font(84),fill=(10,10,30),anchor='mm')
    d.text((280,390),"5 MONSTERS",font=font(70),fill=(255,214,60),anchor='mm',stroke_width=9,stroke_fill=(0,0,0)); d.text((800,390),"MUM",font=font(110),fill=(110,190,255),anchor='mm',stroke_width=10,stroke_fill=(0,0,0))
    frm=out.convert('RGB'); return flash(frm,0.6*(1-u/0.12)) if u<0.12 else frm
_orig_intro=I6m.intro_frame
I6m.ART.update({'wolf':M7.werewolf,'horse':M7.horseman,'ban':M7.banshee,'gasha':M7.gashadokuro,'moth':M7.mothman,'wen':M7.wendigo})
I6m.CARD.update({'wolf':("WEREWOLF",'EPIC',"POWER 68"),'horse':("HEADLESS HORSEMAN",'EPIC',"POWER 70"),'ban':("BANSHEE",'RARE',"POWER 55"),'gasha':("GASHADOKURO",'LEGENDARY',"POWER 92"),'moth':("MOTHMAN",'EPIC',"POWER 74"),'wen':("WENDIGO",'EPIC',"POWER 71")})
def hazard(frm,y,h,off):
    d=ImageDraw.Draw(frm); d.rectangle([0,y,W,y+h],fill=(255,200,0))
    for k in range(-2,24): x=k*90+off%180; d.polygon([(x,y),(x+45,y),(x+45-h,y+h),(x-h,y+h)],fill=(20,20,20))
def calamity(t):
    if t<4.6:
        frm=_orig_intro(t)
        g=clamp((t-2.8)/1.8)
        if g>0:
            frm=glitch(frm,int(40*g*(0.5+0.5*math.sin(t*37))),int(t*30)); frm=chroma(frm,int(18*g))
            if int(t*6)%2: frm=Image.blend(frm,Image.new('RGB',(W,H),(255,0,0)),0.25*g)
            d=ImageDraw.Draw(frm)
            if g>0.3:
                hazard(frm,140,70,int(t*400)); d.text((W/2,1480),"WARNING: WHEEL MALFUNCTION",font=font(46),fill=(255,60,60),anchor='mm',stroke_width=6,stroke_fill=(0,0,0))
            if g>0.6 and int(t*10)%3: d.text((W/2+random.Random(int(t*20)).uniform(-30,30),560),"ERROR",font=font(150),fill=(255,40,40),anchor='mm',stroke_width=10,stroke_fill=(0,0,0))
        return frm
    if t<5.2:
        u=t-4.6; r=random.Random(int(t*30)); frm=Image.new('RGB',(W,H),(0,0,0)); d=ImageDraw.Draw(frm)
        for k in range(40): y=r.uniform(0,H); d.rectangle([0,y,W,y+r.uniform(4,40)],fill=(r.randint(0,255),0,r.randint(0,80)))
        d.text((W/2,H/2),"SYSTEM FAILURE",font=font(90),fill=(255,255,255),anchor='mm',stroke_width=8,stroke_fill=(255,0,0))
        return chroma(frm,20)
    if t<8.1:
        u=t-5.2; frm=vgrad(W,H,(60,0,10),(10,0,4)).convert('RGBA'); rays_fx(frm,W/2,1100,a=int(40+20*math.sin(t*10)),n=18,seed=3,col=(255,60,40))
        for k in range(5):
            if u>k*0.35:
                key=MON[k][0]; e=u-k*0.35; s_=1.3-0.3*sm(clamp(e/0.15)); sp=fitsp(SP_[key](),440 if key!='moth' else 300,300)
                p=sp.resize((int(sp.width*s_),int(sp.height*s_))); x=[230,820,540,300,760][k]; y=[1060,1060,1470,1470,1470][k] if key!='moth' else 820
                if key=='moth': x=540
                frm.alpha_composite(p,(int(x-p.width/2),int(y-p.height)))
        frm=frm.convert('RGB'); hazard(frm,150,70,int(t*400)); hazard(frm,1700,70,-int(t*400)); d=ImageDraw.Draw(frm)
        on=int(t*4)%2==0
        d.rounded_rectangle([60,250,W-60,470],30,fill=(200,20,30) if on else (120,10,20),outline=(255,255,255),width=8)
        d.text((W/2,320),"⚠ CALAMITY EVENT ⚠" if False else "! CALAMITY EVENT !",font=font(84),fill=(255,255,255),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
        d.text((W/2,415),"THE WHEEL BROKE. 5 HUNTERS CHOSEN.",font=font(42),fill=(255,214,60),anchor='mm',stroke_width=6,stroke_fill=(0,0,0))
        for k in range(5):
            if u>k*0.35 and u-k*0.35<0.1: frm=flash(frm,0.5)
        return frm
    if t<12.0: return _orig_intro(t)
    return intro(t)
I6m.intro_frame=calamity
LINES=[('calm',"Midnight. A kid is at home with his mum."),('ominous',"Five monsters walk out of the dark."),('tense',"A werewolf. A headless horseman. A banshee. A giant skeleton. And Mothman."),
('tense',"They are all coming for the kid."),('fight',"The front door opens. Mum steps out in her dressing gown."),('fight',"Round one. The werewolf howls and charges."),
('whimsical',"Mum rolls up a newspaper. Bad dog."),('whimsical',"The werewolf runs off with his tail between his legs."),('fight',"Round two. The horseman throws his flaming pumpkin head."),
('fight',"Mum blocks it with the bin lid and bats it straight back."),('chaos',"Round three. The banshee screams. Every window on the street shatters."),('whimsical',"Mum screams back even louder: bedtime!"),
('ominous',"Round four. Mum's ears start ringing. A giant skeleton appears."),('chaos',"The Gashadokuro grabs Mum in its bony hand. Her health drops."),('fight',"She pulls out the hoover and sucks up its bones one by one."),
('whimsical',"The giant skeleton falls apart into a pile of bones."),('ominous',"Final round. Mothman swoops down from the sky."),('chaos',"He knocks Mum to the ground. She's almost out."),
('tense',"Mum reaches for the porch light switch."),('whimsical',"Click. Mothman stares at the light. He can't look away."),('warm',"Five monsters. One mum. Mum wins."),('warm',"The kid runs out and hugs her. Then she sends him straight to bed.")]
HP=[(100,100)]*5+[(100,90),(100,90),(80,90),(80,80),(60,80),(60,70),(40,70),(40,55),(40,25),(40,25),(20,25),(20,25),(20,6),(20,6),(0,6),(0,6),(0,6)]
SFX=[(0,-11.2,'siren',.7),(0,-10.4,'glitchs',.8),(0,-9.6,'siren',.9),(0,-9.4,'glitchs',1.0),(0,-8.8,'boom',1.3),(0,-8.8,'siren',1.0),(0,-8.5,'boom',.9),(0,-8.15,'boom',.9),(0,-7.8,'boom',.9),(0,-7.45,'boom',.9),(0,-6.4,'siren',.7),(0,0.0,'shimmer',.4),(1,0.2,'rumble',.8),(1,0.8,'heart',.6),(1,1.8,'heart',.6),(2,0.0,'boomS',.6),(2,0.8,'boomS',.6),(2,1.6,'boomS',.6),(2,2.4,'boomS',.6),(2,3.2,'boom',.9),(3,0.3,'riser',.7),
 (4,0.2,'crack',.6),(4,0.8,'boom',1.0),(4,0.9,'shimmer',.6),(5,0.0,'growl',1.0),(5,0.7,'whoosh2',.9),(6,0.6,'whoosh',.8),(6,0.9,'crack',1.0),(6,0.9,'pop',.8),(7,0.3,'womp',.9),(7,1.2,'whoosh',.6),
 (8,0.3,'riser',.6),(8,0.8,'whoosh2',.9),(9,0.3,'clink',1.0),(9,0.3,'boom',1.0),(9,1.1,'boom',1.1),(9,1.1,'crack',.9),(10,0.0,'riser',.6),(10,0.4,'crack',1.0),(10,0.5,'clink',.9),(10,0.7,'clink',.9),(10,0.9,'clink',.9),
 (11,0.3,'boom',1.2),(11,0.5,'whoosh2',1.0),(12,0.0,'ring',.8),(12,1.4,'rumble',.9),(12,2.2,'boom',1.1),(13,0.2,'crack',1.0),(13,0.3,'boom',1.2),(13,0.8,'heart',.8),(14,0.2,'sizzle',1.0),(14,0.6,'clink',.6),(14,1.0,'clink',.6),(14,1.4,'clink',.6),(15,0.3,'clink',.9),(15,0.6,'clink',.9),(15,0.9,'boom',1.0),(15,1.4,'womp',.7),
 (16,0.0,'riser',.8),(16,1.0,'whoosh2',1.0),(17,0.2,'boom',1.4),(17,0.2,'crack',1.0),(17,0.9,'heart',.9),(17,1.8,'heart',.9),(18,0.4,'heart',.9),(18,1.4,'heart',.9),(19,0.0,'beep',.8),(19,0.1,'shimmer',1.0),(19,0.6,'bell',.6),
 (20,0.2,'boom',1.0),(20,0.4,'shimmer',.9),(21,0.3,'pop',.6),(21,1.0,'shimmer',.6)]
WIN=(660,1060,820,1200); gy=1740
def kidwin(im,t): window_kid(im,t,WIN)
def newspaper(im,x,y,rot):
    s=SS(70,260); s.rr([8,0,62,260],26,(230,230,220)); 
    for k in range(5): s.line([(14,30+k*44),(56,30+k*44)],(120,120,120),4)
    p=s.out().rotate(rot,expand=True,resample=Image.BICUBIC); im.alpha_composite(p,(int(x-p.width/2),int(y-p.height/2)))
def icefloor(im,k):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); d.rectangle([0,1480,W,H],fill=(170,220,255,int(170*k))); d.rectangle([0,0,W,H],fill=(150,200,255,int(40*k))); im.alpha_composite(lay)
def porchlamp(im,on):
    d=ImageDraw.Draw(im,'RGBA'); d.rectangle([1030,1130,1060,1190],fill=(40,30,40,255)); d.ellipse([1020,1110,1070,1150],fill=(255,230,140,255) if on else (90,80,70,255))
    if on: halo(im,1045,1130,170,(255,220,140),200)
def sw(t,a=6,f=3): return a*math.sin(t*f)
def scene(li,lt,ld,t,st):
    fx,fy,z0,z1=0.5,0.62,1.0,1.05; im=street(); porchlamp(im,li>=19)
    if li<=20: kidwin(im,t)
    def mon(k,x,s,**kw): return put(im,SP_[k](),x,gy+kw.pop('gyo',0),s,**kw)
    if li==0: z0,z1,fx,fy=1.0,1.12,0.68,0.55
    elif li==1:
        p=clamp(lt/ld); lay=Image.new('RGBA',(W,H),(0,0,0,0))
        for j,(k,x,s) in enumerate([('wolf',100,0.5),('horse',250,0.5),('ban',390,0.5),('gasha',540,0.42),('moth',300,0.45)]):
            put(lay,SP_[k](),x-300*(1-p),gy-(500 if k=='moth' else 0),s,shadow=False)
        im.alpha_composite(silhouette(lay,(10,6,20)))
        for x in (100,250,540): halo(im,x-300*(1-p),gy-300,22,(255,50,50),220)
    elif li in (2,3):
        for j,(k,x,s,yo) in enumerate([('moth',540,0.5,-650),('wolf',110,0.62,0),('horse',300,0.62,0),('ban',490,0.62,-60),('gasha',760,0.5,0)]):
            put(im,SP_[k](),x+(20*clamp(lt) if li==3 else 0),gy+yo+sw(t+j,8,4),s,shadow=yo==0)
        if li==2: z0,z1,fx=1.15,1.0,0.4
        else: z0,z1,fx,fy=1.0,1.15,0.68,0.55
    else:
        # standard fight layout: mum right at 820, current monster left
        mx=820; mdy=0; mrot=0; mum_s=0.85; mumsp=MUMA()
        done=lambda k: {'wolf':7,'horse':9,'ban':11,'gasha':15,'moth':99}[k]
        if li==4:
            p=clamp(lt/1.0); mum_s=lerp(0.5,0.85,p); mx=lerp(945,820,p)
            for j,(k,x) in enumerate([('wolf',110),('horse',290),('ban',460),('gasha',660)]): mon(k,x,0.62,gyo=(-60 if k=='ban' else 0))
            mon('moth',360,0.45,gyo=-700)
        else:
            # waiting monsters in the background (smaller)
            wait=[k for k in ['horse','ban','gasha'] if li<done(k) and not (li==8 and k=='horse') and not(li==9 and k=='horse') and not(li in(10,11) and k=='ban') and not(li in(12,13,14,15) and k=='gasha')]
            for j,k in enumerate(wait): put(im,SP_[k](),60+j*120,1480-(40 if k=='ban' else 0),0.34,shadow=False)
            if li<16: put(im,SP_['moth'](),180,900+sw(t,20,2),0.3,shadow=False)
        if li==5:
            p=clamp(lt/1.4); mon('wolf',lerp(200,520,p),0.75,dy=-abs(math.sin(lt*10))*30)
        elif li==6:
            mon('wolf',540,0.75,sy=1.0 if lt<0.9 else 0.88); newspaper(im,lerp(760,620,clamp((lt-0.5)/0.4)),gy-600,lerp(-30,60,clamp((lt-0.5)/0.4)))
            if lt>0.9: stars_burst(im,540,gy-640,clamp((lt-0.9)/0.6),6)
        elif li==7:
            p=clamp(lt/ld); mon('wolf',lerp(540,-200,p),0.75,flip=True,rot=-6,dy=-abs(math.sin(lt*12))*20)
        elif li==8:
            mon('horse',300,0.78); p=clamp((lt-0.6)/1.0)
            if p>0: pk=fitsp(S_('pk',M7.pumpkin),150); x=lerp(420,700,p); y=lerp(1250,1180,p)-250*math.sin(math.pi*p); halo(im,x,y,90,(255,140,40),200); im.alpha_composite(pk.rotate(p*400),(int(x-75),int(y-70)))
        elif li==9:
            mon('horse',300,0.78,rot=(-80*clamp((lt-1.1)/0.4)),dy=-170*clamp((lt-1.1)/0.4)); bl=fitsp(S_('bl',M7.binlid),160); im.alpha_composite(bl,(700,gy-620))
            p=clamp((lt-0.3)/0.8); pk=fitsp(S_('pk',M7.pumpkin),150); x=lerp(690,320,p); y=lerp(1180,1150,p)-200*math.sin(math.pi*p)
            if lt<1.2: halo(im,x,y,90,(255,140,40),200); im.alpha_composite(pk,(int(x-75),int(y-70)))
            else: stars_burst(im,300,gy-560,clamp((lt-1.1)/0.6),8,(255,160,60))
        elif li==10:
            mon('ban',340,0.78,gyo=-60+int(sw(t,10,3))); d=ImageDraw.Draw(im,'RGBA'); r=random.Random(int(t*10))
            for q in range(3): e=((lt*1.4+q*0.33)%1); d.ellipse([340-420*e,1050-200*e,340+420*e,1050+200*e],outline=(200,230,255,int(220*(1-e))),width=6)
            for q in range(30): x=r.uniform(0,W); y=r.uniform(900,1500); d.polygon([(x,y),(x+14,y+6),(x+4,y+22)],fill=(200,230,255,220))
        elif li==11:
            p=clamp((lt-0.6)/1.2); mon('ban',lerp(340,-300,p),0.78,gyo=-60,rot=-30*p); d=ImageDraw.Draw(im,'RGBA')
            for q in range(4): e=((lt*1.8+q*0.25)%1); d.ellipse([800-700*e,1000-300*e,800+700*e,1000+300*e],outline=(255,214,60,int(240*(1-e))),width=10)
        elif li==12:
            p=clamp(lt/ld); put(im,SP_['gasha'](),300,gy,0.8,a=p*0.9,shadow=False); d=ImageDraw.Draw(im,'RGBA')
            for q in range(4): e=((lt*1.5+q*0.25)%1); d.ellipse([820-60-200*e,1080-60-80*e,820+60+200*e,1080+60+80*e],outline=(255,255,255,int(200*(1-e))),width=4)
            im=TNT(im,(20,0,30),0.2*p)
        elif li==13:
            put(im,SP_['gasha'](),300,gy,0.8,shadow=False); mdy=-320*sm(clamp(lt/0.6)); mx=700
        elif li==14:
            p=clamp(lt/ld); put(im,SP_['gasha'](),300,gy,0.8,a=1-0.5*p,shadow=False); hv=fitsp(S_('hv',M7.hoover),300); im.alpha_composite(hv,(600,gy-300)); d=ImageDraw.Draw(im,'RGBA'); r=random.Random(int(t*12))
            for q in range(14):
                u=((lt*1.2+q*0.07)%1); x0,y0=r.uniform(150,450),r.uniform(800,1500); x=lerp(x0,660,u); y=lerp(y0,gy-240,u); ang=r.uniform(0,6)+t*9
                d.line([(x-30*math.cos(ang),y-30*math.sin(ang)),(x+30*math.cos(ang),y+30*math.sin(ang))],fill=(236,228,206,255),width=10)
        elif li==15:
            p=clamp(lt/1.2); put(im,SP_['gasha'](),300,gy,0.8,sy=lerp(1,0.12,p),a=1-0.3*p,shadow=False); hv=fitsp(S_('hv',M7.hoover),300); im.alpha_composite(hv,(600,gy-300)); d=ImageDraw.Draw(im,'RGBA'); r=random.Random(4)
            for q in range(int(40*p)):
                x=300+r.uniform(-260,260); y=gy-r.uniform(0,90); ang=r.uniform(0,3.1); d.line([(x-34*math.cos(ang),y-34*math.sin(ang)),(x+34*math.cos(ang),y+34*math.sin(ang))],fill=(236,228,206,255),width=12)
        elif li==16:
            p=clamp(lt/ld); put(im,SP_['moth'](),lerp(200,600,p),lerp(900,1500,p**2),0.6,shadow=False,rot=lerp(0,-30,p))
            for sg in(-1,1): halo(im,lerp(200,600,p)+sg*20,lerp(900,1500,p**2)-0.6*820*0.78,20,(255,40,40),200)
        elif li==17:
            put(im,SP_['moth'](),420,1500+sw(t,20,3),0.6,shadow=False); mdy=0; mrot=88*sm(clamp(lt/0.4)); mdy=-100*sm(clamp(lt/0.4)); mx=700
        elif li==18:
            put(im,SP_['moth'](),420,1500+sw(t,20,3),0.6,shadow=False); mrot=88; mdy=-100; mx=700
            d=ImageDraw.Draw(im,'RGBA'); d.rectangle([980,1250,1020,1300],fill=(240,240,240,255))
        elif li==19:
            p=clamp(lt/1.0); put(im,SP_['moth'](),lerp(420,940,p),lerp(1500,1260,p)+sw(t,8,4),0.45,shadow=False,rot=sw(t,4,6)); mrot=88*(1-p); mdy=-100*(1-p); mx=lerp(700,820,p)
        elif li==20:
            put(im,SP_['moth'](),940,1260+sw(t,8,4),0.45,shadow=False); mumsp=MUMC(); mx=640; mdy=-abs(math.sin(t*5))*16
            rays_fx(im,640,1100,a=30,n=14,seed=6,col=(255,220,150))
        elif li==21:
            put(im,SP_['moth'](),940,1260+sw(t,8,4),0.45,shadow=False); mumsp=MUMC(); mx=600; you(im,lerp(940,760,clamp(lt/0.8)),gy,0.55,t); Bb.hearts(im,680,gy-760,t,5)
        put(im,mumsp,mx,gy,mum_s,rot=mrot,dy=mdy)
        if li==13:
            d=ImageDraw.Draw(im,'RGBA'); hy=gy+mdy-360
            for k in range(4): d.line([(mx-260,hy-40+k*10),(mx-20+k*14,hy+40+k*60)],fill=(236,228,206,255),width=26)
            d.ellipse([mx-320,hy-90,mx-180,hy+50],fill=(236,228,206,255),outline=(60,50,40,255),width=5)
        if li in(5,6): pass
    haze(im,t,1150,1700,(170,130,200),45)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    hits={6:(0.9,560,1200),9:(1.15,320,1250),11:(0.6,500,1100),15:(0.3,320,1300),17:(0.2,760,1300),19:(0.05,900,1050)}
    if li in hits: a_,x_,y_=hits[li]; frm=hit(frm,lt,a_,x_,y_,seed=li,big=1.0 if li!=17 else 1.6)
    if li in(5,16): speedlines(frm,t,560,1250,n=26,a=110)
    if li==10: frm=chroma(frm,8)
    if li==19 and lt<0.2: frm=flash(frm,0.7*(1-lt/0.2))
    return frm
ICON={}
def overlay(li,lt,ld,t,frm):
    if 5<=li<=20:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"MONSTERS","MUM",dl,dr)
        beaten={'wolf':7,'horse':9,'ban':11,'gasha':15,'moth':19}; d=ImageDraw.Draw(frm)
        for j,(k,_,_) in enumerate(MON):
            ic=fitsp(SP_[k](),70,80); x=60+j*84; frm.paste(ic,(int(x),330),ic)
            if li>=beaten[k] and not(li==beaten[k] and lt<1.0): d.line([(x,335),(x+70,395)],fill=(255,40,40),width=8); d.line([(x+70,335),(x,395)],fill=(255,40,40),width=8)
    pills={5:("ROUND 1: WEREWOLF",(170,40,40)),6:("MUM: BAD DOG",(60,110,200)),8:("ROUND 2: HORSEMAN",(170,40,40)),9:("MUM: BIN LID BLOCK",(60,110,200)),10:("ROUND 3: BANSHEE",(170,40,40)),11:("MUM: BEDTIME SHOUT",(60,110,200)),
           12:("ROUND 4: GASHADOKURO",(170,40,40)),13:("BONE GRIP: CRITICAL HIT",(170,40,40)),14:("MUM: THE HOOVER",(60,110,200)),16:("FINAL ROUND: MOTHMAN",(170,40,40)),17:("MUM: 6% HEALTH",(170,40,40)),19:("MUM: PORCH LIGHT",(60,110,200)),20:("MUM WINS",(40,140,70))}
    if li in pills: movepill(frm,pills[li][0],pills[li][1],lt,y=470)
ST=Story(cfg,LINES,scene,SFX,seed=147,Y=['MUM','KID','NEWSPAPER','BIN','LID','HAIRDRYER','LIGHT','WINS','BEDTIME!','BED','HOOVER'],R=['WEREWOLF','HORSEMAN','BANSHEE','GASHADOKURO','SKELETON','MOTHMAN','MONSTERS','RINGING.','SCREAMS','BONES'],title='Mum vs 5 Monsters',overlay=overlay)
ST.cap_y=660
I6m.ORD['red']=['roomba','ban','sock','horse','keys','moth','gasha','wolf','static']
I6m.ORD['blue']=['sock','hut','static','keys','shuck','reaper','silbon','mum','roomba']
ST.D=[clamp(d*0.85,2.2,4.6) for d in ST.D]; ST.L=[]; _c=INTRO_END
for _d in ST.D: ST.L.append(_c); _c+=_d
ST.END=_c+1.4
if __name__=='__main__':
    ts=[0.8,3,6.5,9,11,13.2]+[ST.L[i]+ST.D[i]*0.6 for i in range(len(LINES))]
    sheet(ST,ts,'qM.jpg',cols=14); print(round(ST.END,1))
