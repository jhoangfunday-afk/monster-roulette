from gen6 import *
from fx6 import *
from eng7 import S7, sheet
from shots import shade, closeup, reaction, sticker, house_front
from dualwheel import card, frame as dwframe, A, spin_pos_n
import rig as R, rigdemo as RD, rar as RR, intro6 as I6, sprites7 as M7, storyJ as Jj
from bg6 import bedroom
I6.ART.update({'wolf':M7.werewolf,'horse':M7.horseman,'ban':M7.banshee,'gasha':M7.gashadokuro,'moth':M7.mothman,'wen':M7.wendigo})
# ---------------- intro: dual wheel
REDS=[('wolf','WEREWOLF'),('silbon','EL SILBON'),('gasha','GASHADOKURO'),('krampus','KRAMPUS'),('ban','BANSHEE'),('wen','WENDIGO'),('moth','MOTHMAN'),('chupa','CHUPACABRA'),('reaper','GRIM REAPER'),('kappa','KAPPA')]
BLUES=[('mum','MUM'),('roomba','ROOMBA'),('reaper','GRIM REAPER'),('hut',"BABA YAGA'S HUT"),('dad','DAD'),('silbon','EL SILBON'),('krampus','KRAMPUS'),('shuck','BLACK SHUCK'),('static','STATIC MAN')]
RT,BT=4,6
RC=[card(shade(I6.ART[k]()),n,i+1,(255,80,80),(255,80,80)) for i,(k,n) in enumerate(REDS)]
BC=[card(shade(I6.ART[k]()),n,i+11,(90,150,255),(90,150,255)) for i,(k,n) in enumerate(BLUES)]
RLAND=(0.5,3.6); BLAND=(4.4,7.5); IL=9.6
def intro(t):
    frm=dwframe(t,BC,RC,BT,RT,BLAND,RLAND,"17 - KRAMPUS","05 - BANSHEE")
    if t>=RLAND[1]: frm=RR.rarity_fx(frm,'RARE',t-RLAND[1],cy=1120,seed=2,lab_y=1075) if t-RLAND[1]<2.0 else frm
    if t>=BLAND[1]: frm=RR.rarity_fx(frm,'LEGENDARY',t-BLAND[1],cy=520,seed=3,lab_y=400) if t-BLAND[1]<2.6 else frm
    return frm
def intro_events():
    ev=[('whoosh',0.4,.7),('whoosh',4.3,.7)]
    for (a,b),n,T in ((RLAND,len(RC),RT),(BLAND,len(BC),BT)):
        last=0
        for k in range(int((b-a)*30)):
            tt=a+k/30; p=spin_pos_n(tt,a,b,T,n)
            if int(p)>last: last=int(p); ev.append(('tick',tt,.5))
    for nm,off,g in RR.RSFX['RARE']: ev.append((nm,RLAND[1]+off,g))
    for nm,off,g in RR.RSFX['LEGENDARY']: ev.append((nm,BLAND[1]+off,g))
    ev+= [('riser',8.2,.6),('boom',IL-0.05,1.0)]
    return ev
INTRO_CAPS=[(0.4,3.8,"The red wheel chooses your nightmare..."),(4.2,7.8,"The blue wheel chooses your saviour..."),(7.9,IL,"Will the kid survive?")]
INTRO_MOODS=[(0.0,'tense'),(3.6,'ominous'),(4.4,'tense'),(7.5,'fight')]
# ---------------- story
LINES=[('calm',"It's 2:11 in the morning."),('ominous',"The kid wakes up. Someone outside is crying."),('ominous',"A woman in white floats over the front lawn."),
('tense',"Legend says if a banshee wails at your house..."),('tense',"...someone inside won't see the morning."),('ominous',"The Banshee."),
('chaos',"She screams. Every window on the street shatters."),('tense',"The kid hides under the covers."),('ominous',"Then, bells. And chains dragging down the street."),
('fight',"Krampus kicks the gate off its hinges."),('fight',"Krampus. Here to save the kid."),('fight',"Round one. The Banshee screams straight at him."),
('whimsical',"Krampus doesn't even blink. He rings his bells louder."),('fight',"She dives at him with her long claws."),('chaos',"He grabs her by the hair and spins her round and round."),
('chaos',"Then throws her straight through the hedge."),('ominous',"Round two. She rises from the mist, taller than the house."),('chaos',"Her final wail. The ground cracks open."),
('fight',"Krampus raises his birch."),('chaos',"One hit. The wailing stops dead."),('tense',"She shrinks back to normal size, coughing."),
('whimsical',"Krampus pulls out his list. Banshee: naughty."),('whimsical',"Into the sack she goes."),('tense',"Then Krampus turns to the kid's window."),
('tense',"He checks the list one more time."),('warm',"Nice list. He leaves a present on the doorstep."),('whimsical',"Next morning, it's in the paper."),('warm',"The kid survived. The windows did not.")]
SHOTS=['insert','react','wide','wide','wide','close','wide','bed','wide','wide','close','wide','wide','wide','wide','wide','wide','wide','wide','wide','wide','insert','wide','wide','react','wide','insert','wide']
MIN={6:3.2,11:3.2,12:3.4,13:3.0,14:3.6,15:3.2,16:3.4,17:3.6,18:2.8,19:3.2,22:2.8}
HP=[(100,100)]*11+[(100,94),(84,94),(84,94),(84,94),(56,94),(56,94),(56,72),(56,72),(0,72),(0,72)]+[(0,72)]*7
gy=1740; WIN=(712,512,898,728)
BAN=lambda scream=False: S_('ban'+str(scream),lambda:shade(M7.banshee(scream=scream)))
def kr(P,t,item=None):
    P=dict(P)
    if item: P['item']=item
    return shade(R.render('krampus',P,t))
def ban(im,x,yb,s,t,scream=False,a=1.0,rot=0,glow=True):
    sp=BAN(scream); w=int(sp.width*s); h=int(sp.height*s); p=sp.resize((w,h),Image.BILINEAR)
    # flowing hem: slight wobble
    if rot: p=p.rotate(rot,expand=True,resample=Image.BICUBIC)
    if a<1: p.putalpha(p.getchannel('A').point(lambda v:int(v*a)))
    if glow: halo(im,x,yb-h*0.55,int(h*0.45),(170,220,255),int(70*a))
    im.alpha_composite(p,(int(x-p.width/2),int(yb-p.height)))
def shards(im,lt,seed=1,n=60):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    srcs=[(275,620),(805,620),(520,1130)]
    for i in range(n):
        sx,sy=srcs[i%3]; a=r.uniform(-3.0,0.0); v=r.uniform(200,700); e=min(1.5,lt*1.2)
        x=sx+math.cos(a)*v*e; y=sy+math.sin(a)*v*e+700*e*e; s=r.uniform(8,22)
        d.polygon([(x,y-s),(x+s*0.7,y+s*0.4),(x-s*0.5,y+s*0.6)],fill=(200,230,255,int(230*max(0,1-e/1.5))),outline=(255,255,255,180))
def broken_windows(im):
    d=ImageDraw.Draw(im,'RGBA')
    for x0,y0,x1,y1 in ((170,500,380,740),(700,500,910,740)):
        cx,cy=(x0+x1)/2,(y0+y1)/2; r=random.Random(int(x0))
        for k in range(9): a=k*0.7; d.line([(cx,cy),(cx+math.cos(a)*120,cy+math.sin(a)*120)],fill=(230,240,255,200),width=3)
def sack(im,x,y,s=1.0,fill=0.0):
    d=ImageDraw.Draw(im,'RGBA'); d.ellipse([x-150*s,y-260*s,x+150*s,y],fill=(130,100,64,255),outline=(16,14,30,255),width=6)
    d.polygon([(x-60*s,y-250*s),(x+60*s,y-250*s),(x+30*s,y-300*s),(x-30*s,y-300*s)],fill=(120,90,56,255),outline=(16,14,30,255))
    d.line([(x-60*s,y-250*s),(x+60*s,y-250*s)],fill=(200,40,40,255),width=8)
def gate(im,ang):
    lay=Image.new('RGBA',(400,200),(0,0,0,0)); d=ImageDraw.Draw(lay)
    for x in range(0,300,50): d.polygon([(x,60),(x+22,30),(x+44,60),(x+44,190),(x,190)],fill=(235,235,240,255),outline=(16,14,30,255))
    d.rectangle([0,90,300,104],fill=(220,220,228,255)); d.rectangle([0,150,300,164],fill=(220,220,228,255))
    return lay.rotate(ang,expand=True,resample=Image.BICUBIC)
def present(im,x,y,s=1.0):
    d=ImageDraw.Draw(im,'RGBA'); d.rectangle([x-60*s,y-110*s,x+60*s,y],fill=(60,140,220,255),outline=(16,14,30,255),width=5); d.rectangle([x-12*s,y-110*s,x+12*s,y],fill=(255,214,60,255))
    d.rectangle([x-60*s,y-70*s,x+60*s,y-50*s],fill=(255,214,60,255)); d.ellipse([x-40*s,y-140*s,x,y-105*s],outline=(255,214,60,255),width=8); d.ellipse([x,y-140*s,x+40*s,y-105*s],outline=(255,214,60,255),width=8)
def clock_insert(t,lt):
    frm=Image.new('RGB',(W,H),(6,6,12)); d=ImageDraw.Draw(frm); frm=frm.convert('RGBA')
    halo(frm,540,900,520,(255,40,40),90)
    d=ImageDraw.Draw(frm); d.rounded_rectangle([140,660,940,1160],50,fill=(22,20,26,255),outline=(60,56,66,255),width=10)
    s=1.0+0.04*lt; on=True
    d.text((540,910),"2:11",font=A(int(300*s)),fill=(255,50,40),anchor='mm')
    d.text((850,1100),"AM",font=A(60),fill=(255,50,40),anchor='mm')
    d.rectangle([0,1160,W,H],fill=(40,30,26,255))
    return frm.convert('RGB')
def list_insert(lt):
    frm=Image.new('RGBA',(W,H),(30,16,12,255)); halo(frm,540,960,600,(255,200,120),80); d=ImageDraw.Draw(frm)
    pap=Image.new('RGBA',(760,1200),(0,0,0,0)); dp=ImageDraw.Draw(pap); dp.rectangle([0,0,760,1200],fill=(244,234,206,255),outline=(120,90,60,255),width=10)
    dp.text((380,90),"THE LIST",font=A(110),fill=(120,20,20),anchor='mm')
    names=["TIMMY ............ NICE","GRANDAD ......... NICE","GARY ................. NAUGHTY","BANSHEE ............ ","THE KID ........... ?"]
    for k,n in enumerate(names): dp.text((60,250+k*150),n,font=A(62),fill=(40,30,30),anchor='lm')
    p=pap.rotate(-4,expand=True,resample=Image.BICUBIC); frm.alpha_composite(p,(int(540-p.width/2),int(960-p.height/2+ (1-sm(clamp(lt/0.4)))*400)))
    if lt>0.9:
        st=Image.new('RGBA',(520,180),(0,0,0,0)); ds=ImageDraw.Draw(st); ds.rounded_rectangle([0,0,519,179],20,outline=(220,30,30,255),width=14); ds.text((260,92),"NAUGHTY",font=A(120),fill=(220,30,30),anchor='mm')
        sc=1.6-0.6*sm(clamp((lt-0.9)/0.15)); st=st.rotate(12,expand=True,resample=Image.BICUBIC).resize((int(560*sc),int(260*sc)))
        frm.alpha_composite(st,(int(720-st.width/2),int(1050-st.height/2)))
    return frm.convert('RGB')
def paper_insert(lt):
    frm=Image.new('RGBA',(W,H),(20,20,26,255)); pap=Image.new('RGBA',(820,1100),(240,236,224,255)); d=ImageDraw.Draw(pap)
    d.text((410,80),"THE DAILY HOWL",font=A(96),fill=(20,20,20),anchor='mm'); d.line([(30,150),(790,150)],fill=(20,20,20),width=6)
    d.text((410,260),"BANSHEE BAGGED",font=A(110),fill=(20,20,20),anchor='mm'); d.text((410,380),"BY KRAMPUS",font=A(110),fill=(20,20,20),anchor='mm')
    d.rectangle([60,460,760,860],fill=(200,196,186,255),outline=(20,20,20,255),width=4)
    sp=shade(R.render('krampus',dict(R.idle(0),item='list'),0)); k=380/sp.height; sp=sp.resize((int(sp.width*k),380)).convert('L').convert('RGBA'); pap.alpha_composite(sp,(int(410-sp.width/2),470))
    for k in range(5): d.line([(60,900+k*34),(760,900+k*34)],fill=(120,120,120),width=8)
    rot=8-10*sm(clamp(lt/0.5)); s=1.6-0.6*sm(clamp(lt/0.5)); p=pap.rotate(rot*20 if lt<0.5 else rot,expand=True,resample=Image.BICUBIC); p=p.resize((int(p.width*s*0.9),int(p.height*s*0.9)))
    frm.alpha_composite(p,(int(540-p.width/2),int(960-p.height/2))); return frm.convert('RGB')
def scene(li,lt0,ld,t):
    HITS={15:[0.75],19:[0.25],12:[],17:[1.6]}
    hs=HITS.get(li,[]); lt=remap(lt0,hs)
    fx,fy,z0,z1=0.5,0.62,1.0,1.06
    if li==0: return clock_insert(t,lt),True
    if li==1:
        bg=bedroom(); return reaction(bg,shade(kidA('shock')),lt,shake=3),True
    if li==5:
        face=BAN(False).crop((0,0,460,560)); return closeup(house_front(),face,"BANSHEE",lt,col=(150,200,255)),True
    if li==10:
        face=shade(R.render('krampus',R.idle(t),t)); fh=face.crop((face.width//2-330,360,face.width//2+330,1100)); return closeup(house_front(),fh,"KRAMPUS",lt,col=(255,170,60)),True
    if li==21: return list_insert(lt),'low'
    if li==24:
        bg=bedroom(); return reaction(bg,shade(kidA('scared')),lt,shake=6),True
    if li==26: return paper_insert(lt),'low'
    if li==7:
        im=bedroom(); Jj.bedkid(im,t,e='scared'); d=ImageDraw.Draw(im,'RGBA'); sh=4*math.sin(t*40)
        d.rounded_rectangle([700+sh,1180,1045+sh,1560],40,fill=(90,130,210,255),outline=(30,40,80,255),width=6)
        return cam(im,lt,ld,1.0,1.15,0.75,0.6)
    im=house_front(); fl=float(math.sin(t*2)*16)
    winkid=li<27 and li not in (7,)
    if li>=6 and li<25: broken_windows(im)
    if winkid: window_kid(im,t,WIN)
    if li==2:
        x=kf(lt,[(0,-120),(ld,300)]); lay=Image.new('RGBA',(W,H),(0,0,0,0)); ban(lay,x,1620+fl,0.8,t,glow=False); im.alpha_composite(silhouette(lay,(200,220,240)) if False else lay)
        haze(im,t,1300,1750,(180,200,240),70)
    elif li==3:
        ban(im,330,1620+fl,0.85,t); haze(im,t,1300,1750,(180,200,240),70); z0,z1,fx,fy=1.0,1.18,0.32,0.6
    elif li==4:
        ban(im,330,1620+fl,0.85,t); z0,z1,fx,fy=1.25,1.45,0.75,0.33
    elif li==6:
        ban(im,330,1620+fl,0.9,t,scream=True); shards(im,lt,seed=2); d=ImageDraw.Draw(im,'RGBA')
        for q in range(4): e=((lt*1.4+q*0.25)%1); d.ellipse([330-520*e,1150-300*e,330+520*e,1150+300*e],outline=(200,230,255,int(230*(1-e))),width=8)
    elif li==8:
        ban(im,300,1620+fl,0.85,t,rot=6*math.sin(t)); d=ImageDraw.Draw(im,'RGBA'); cx=lerp(1200,900,clamp(lt/ld))
        for k in range(10): x=cx+k*40; d.ellipse([x-18,1752-10,x+18,1752+10],outline=(170,170,186,255),width=6)
        haze(im,t,1300,1750,(180,200,240),60)
    elif li==9:
        ban(im,250,1620+fl,0.8,t); p=clamp(lt/1.0); RD.place(im,kr(R.walk(t),t),lerp(1250,760,p),gy,0.95,face=-1)
        if lt>1.0:
            g=gate(im,(lt-1.0)*500); e=clamp((lt-1.0)/0.8); im.alpha_composite(g,(int(lerp(380,-200,e)-g.width/2),int(lerp(1620,1300,e)-500*math.sin(math.pi*e)-g.height/2)))
        else: im.alpha_composite(gate(im,0),(400-150,1690-100))
    elif li in (11,12,13,14,15,16,17,18,19,20,22,23,25,27):
        kx,bx=760,300; Pk=R.idle(t); bs=0.85; brot=0; bscream=False; ba=1.0; byb=1620+fl; kface=-1; kitem=None; kdy=0
        if li==11:
            bscream=True; Pk=dict(Pk,lean=-8); d=ImageDraw.Draw(im,'RGBA')
            for q in range(6): e=((lt*1.8+q*0.17)%1); x=lerp(360,720,e); d.ellipse([x-40-60*e,1180-90-80*e,x+40+60*e,1180+90+80*e],outline=(200,230,255,int(230*(1-e))),width=7)
        elif li==12:
            Pk=dict(Pk,rsh=130+20*math.sin(t*20),rel=-30); kitem='bells'; brot=10*math.sin(t*14); d=ImageDraw.Draw(im,'RGBA')
            for q in range(4): e=((lt*1.6+q*0.25)%1); d.ellipse([kx+100-300*e,1020-200*e,kx+100+300*e,1020+200*e],outline=(255,220,100,int(220*(1-e))),width=7)
        elif li==13:
            p=clamp((lt-0.3)/0.9); bx=lerp(300,640,p); byb=lerp(1620,1400,p)+fl; brot=-25*p; bscream=True
            if p>0: afterimage(im,BAN(True).resize((int(BAN(True).width*0.6),int(BAN(True).height*0.6))),[(lerp(300,bx,q/4),byb) for q in range(1,4)],90)
        elif li==14:
            a=lt*9; bx=kx-30+math.cos(a)*300; byb=1350+math.sin(a)*120; brot=math.degrees(-a)%360; Pk=dict(Pk,rsh=150,rel=-20); bs=0.7; bscream=True
            speedlines(im,t,kx,1250,n=24,a=110)
        elif li==15:
            p=clamp(lt/0.75); bx=lerp(kx-100,90,p); byb=lerp(1300,1560,p); brot=-200*p; Pk=dict(Pk,rsh=lerp(150,20,p),rel=0,lean=10*p); bs=0.7
            if lt>0.75: debris(im,120,1480,clamp((lt-0.75)/1.0),seed=5,n=26,col=(40,90,50)); bx=100; byb=1560; brot=-90
            afterimage(im,BAN(True).resize((int(BAN(True).width*0.55),int(BAN(True).height*0.55))),[(lerp(kx-100,bx,q/4),lerp(1300,byb,q/4)) for q in range(1,4)],80) if p<1 else None
        elif li==16:
            p=sm(clamp(lt/2.0)); bs=lerp(0.85,1.6,p); bx=300; ba=0.92; byb=lerp(1620,1700,p)+fl; im=TNT(im,(10,20,50),0.35*p); haze(im,t,1100,1750,(180,200,240),90); aura(im,bx,1100,330,t,(160,210,255),p)
        elif li==17:
            bs=1.6; byb=1700+fl; bx=300; ba=0.92; bscream=True; im=TNT(im,(10,20,50),0.35); k=clamp(lt/1.6); aura(im,bx,1050,360,t,(180,220,255),1.0)
            if lt>1.6: ground_crack(im,520,1735,clamp((lt-1.6)/0.4)*1.8,seed=11); debris(im,520,1720,clamp((lt-1.6)/1.2),seed=12,n=30,col=(60,50,40))
            Pk=dict(Pk,lean=-10,head=-8)
        elif li==18:
            bs=1.6; byb=1700+fl; bx=300; ba=0.92; im=TNT(im,(10,20,50),0.3); Pk=R.overhead(min(1.0,lt/1.2),Pk); kitem='birch'; aura(im,kx,1250,260,t,(255,140,60),clamp(lt))
        elif li==19:
            bs=1.6 if lt<0.25 else lerp(1.6,1.2,clamp((lt-0.25)/0.6)); byb=1700+fl; bx=300; ba=0.92; Pk=R.overhead(1.0+clamp(lt/0.25)*0.25 if lt<1.5 else 2.5,Pk); kitem='birch'
            if lt>0.25:
                d=ImageDraw.Draw(im,'RGBA'); e=clamp((lt-0.25)/0.4); d.arc([kx-700,600,kx+300,1600],200,300,fill=(255,200,120,int(255*(1-e))),width=int(36*(1-e))+2)
        elif li==20:
            p=sm(clamp(lt/1.2)); bs=lerp(1.2,0.6,p); bx=300; Pk=dict(Pk,item=None); bubble_sweat(im,bx,1620-bs*860*0.9,t)
        elif li==22:
            p=clamp((lt-0.3)/1.0); bs=lerp(0.6,0.15,p); bx=lerp(300,600,p); byb=lerp(1620,1500,p)-120*math.sin(math.pi*p); sack(im,620,1740); Pk=dict(Pk,rsh=60,rel=-20)
        elif li==23:
            bs=0; sack(im,620,1740)
            if lt<0.35: kface=math.cos(math.pi*lt/0.35)*-1
            else: kface=1
            kx=760; Pk=dict(R.idle(t),head=-10)
        elif li==25:
            bs=0; present(im,520,1425); p=clamp((lt-0.8)/(ld-0.8)); kx=lerp(760,1250,p); Pk=R.walk(t) if lt>0.8 else R.idle(t); kface=1; sack(im,kx-150,1740,0.8)
        elif li==27:
            bs=0; im=TNT(im,(255,190,130),0.18); broken_windows(im); you(im,520,1440,0.42,t); present(im,620,1440,0.6); kx=-500
        if bs>0: ban(im,bx,byb,bs,t,scream=bscream,a=ba,rot=brot)
        if kx>-400: RD.place(im,kr(Pk,t,kitem),kx,gy+kdy,0.95,face=kface)
        if li in (15,19,17): z0=z1=punch(lt0,hs,0.14)
        if li==16: z0,z1,fx,fy=1.0,1.12,0.35,0.5
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    hp={15:(150,1300),19:(420,1000),17:(520,1500)}
    for h in hs: frm=hit(frm,lt0,h,*hp[li],seed=li,big=1.6 if li==19 else 1.1)
    if li==6: frm=chroma(frm,int(10*max(0,1-lt/1.2))); frm=sticker(frm,"CRASH!",800,700,lt-0.4,seed=6)
    if li==9: frm=sticker(frm,"BAM!",420,1150,lt-1.0,seed=9,col=(255,120,60))
    if li==12: frm=sticker(frm,"DING DONG!",780,760,lt-0.5,seed=12,size=0.9)
    if li==15: frm=sticker(frm,"CRASH!",250,1100,lt0-0.8,seed=15)
    if li==19: frm=sticker(frm,"THWACK!",620,800,lt0-0.4,seed=19,col=(255,120,60),size=1.1)
    if li==22: frm=sticker(frm,"YOINK!",700,1000,lt-0.6,seed=22)
    if li in (13,14): speedlines(frm,t,560,1300,n=20,a=90)
    return frm
def overlay(li,lt,ld,t,frm,full):
    if 11<=li<=20 and not full:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"BANSHEE","KRAMPUS",dl,dr)
    pills={11:("BANSHEE: DEATH WAIL",(60,110,200)),12:("KRAMPUS: SLEIGH BELLS",(170,90,30)),14:("KRAMPUS: HAIR SPIN",(170,90,30)),16:("BANSHEE: GIANT FORM",(60,110,200)),
           17:("BANSHEE: FINAL WAIL",(60,110,200)),18:("KRAMPUS: BIRCH WHIP",(170,90,30)),19:("K.O.",(170,40,40))}
    if li in pills and not full: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
SFX=[(0,0.1,'beep',.6),(0,0.6,'beep',.6),(0,1.1,'beep',.6),(1,0.3,'heart',.6),(2,0.2,'shimmer',.5),(2,0.8,'whoosh2',.5),(3,0.5,'heart',.7),(4,0.4,'heart',.8),(4,1.3,'heart',.8),
 (5,0.0,'boom',1.0),(5,0.1,'riser',.4),(6,0.0,'ring',1.0),(6,0.2,'crack',1.0),(6,0.3,'clink',1.0),(6,0.5,'clink',1.0),(6,0.7,'clink',.9),(6,0.9,'clink',.9),(7,0.2,'heart',.9),(7,1.0,'heart',.9),
 (8,0.0,'bell',.8),(8,0.5,'bell',.7),(8,0.9,'clink',.6),(8,1.3,'clink',.6),(9,0.2,'boomS',.6),(9,0.6,'boomS',.6),(9,1.0,'crack',1.0),(9,1.0,'boom',1.0),(10,0.0,'boom',1.2),(10,0.1,'shimmer',.8),
 (11,0.1,'ring',1.0),(11,0.3,'whoosh2',.8),(12,0.3,'bell',1.0),(12,0.6,'bell',1.0),(12,0.9,'bell',1.0),(12,1.2,'bell',.9),(13,0.3,'whoosh2',1.0),(14,0.2,'whoosh',.8),(14,0.7,'whoosh',.8),(14,1.2,'whoosh',.8),(14,1.7,'whoosh',.8),
 (15,0.6,'whoosh2',.9),(15,0.75,'crack',1.1),(15,0.75,'boom',1.2),(16,0.0,'rumble',1.0),(16,0.4,'riser',.9),(17,0.0,'ring',1.0),(17,0.2,'riser',.9),(17,1.6,'crack',1.2),(17,1.6,'boom',1.4),(17,1.8,'rumble',1.0),
 (18,0.2,'riser',.8),(18,1.0,'whoosh',.6),(19,0.2,'whoosh2',1.0),(19,0.25,'crack',1.3),(19,0.25,'boom',1.5),(19,0.6,'bell',.7),(20,0.4,'womp',.7),(21,0.3,'whoosh',.6),(21,0.9,'boomS',.9),
 (22,0.6,'pop',.9),(22,1.0,'whoosh',.6),(23,0.2,'heart',.8),(23,1.0,'heart',.8),(24,0.3,'heart',.9),(25,0.2,'shimmer',.9),(25,0.6,'bell',.6),(26,0.1,'whoosh',.8),(26,0.4,'pop',.6),(27,0.3,'shimmer',.6)]
ST=S7(LINES,SHOTS,scene,overlay,SFX,intro,IL,seed=181,Y={'KID','KRAMPUS','BELLS','BIRCH','NICE','LIST','PRESENT','SURVIVED.','SAVIOUR...','SURVIVE?','LIST.'},
      R={'BANSHEE','BANSHEE.','SCREAMS.','WAILS','WAIL.','NIGHTMARE...','CRYING.','NAUGHTY.','SHATTERS.','DEAD.'},B={'2:11','MORNING.','WHITE','MIST,'},minD=MIN,intro_caps=INTRO_CAPS)
if __name__=='__main__':
    ts=[1.0,2.4,3.9,5.0,7.8,9.0]+[ST.L[i]+ST.D[i]*0.55 for i in range(len(LINES))]
    sheet(ST,ts,'qQ.jpg',cols=12); print(round(ST.END,1))
