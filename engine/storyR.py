from gen6 import *
from fx6 import *
from eng7 import S7, sheet
from shots import shade, closeup, reaction, sticker, river_night, water_anim, fireflies
from dualwheel import card, frame as dwframe, A, spin_pos_n
import rig as R, rigdemo as RD, rar as RR, intro6 as I6, sprites7 as M7, storyF as Ff
I6.ART.update({'wolf':M7.werewolf,'horse':M7.horseman,'ban':M7.banshee,'gasha':M7.gashadokuro,'moth':M7.mothman,'wen':M7.wendigo})
REDS=[('wolf','WEREWOLF'),('silbon','EL SILBON'),('ban','BANSHEE'),('krampus','KRAMPUS'),('moth','MOTHMAN'),('wen','WENDIGO'),('chupa','CHUPACABRA'),('reaper','GRIM REAPER'),('kappa','KAPPA'),('horse','HEADLESS HORSEMAN')]
BLUES=[('mum','MUM'),('roomba','ROOMBA'),('reaper','GRIM REAPER'),('hut',"BABA YAGA'S HUT"),('dad','DAD'),('gasha','GASHADOKURO'),('krampus','KRAMPUS'),('shuck','BLACK SHUCK'),('static','STATIC MAN')]
RT,BT=1,5
RC=[card(shade(I6.ART[k]()),n,i+1,(255,80,80),(255,80,80)) for i,(k,n) in enumerate(REDS)]
BC=[card(shade(I6.ART[k]()),n,i+11,(90,150,255),(90,150,255)) for i,(k,n) in enumerate(BLUES)]
RLAND=(0.5,3.6); BLAND=(4.4,7.5); IL=9.6
def intro(t):
    frm=dwframe(t,BC,RC,BT,RT,BLAND,RLAND,"16 - GASHADOKURO","02 - EL SILBON")
    if t>=RLAND[1] and t-RLAND[1]<2.6: frm=RR.rarity_fx(frm,'MYTHIC',t-RLAND[1],cy=1120,seed=2,lab_y=1075)
    if t>=BLAND[1] and t-BLAND[1]<2.6: frm=RR.rarity_fx(frm,'LEGENDARY',t-BLAND[1],cy=520,seed=3,lab_y=400)
    return frm
def intro_events():
    ev=[('whoosh',0.4,.7),('whoosh',4.3,.7)]
    for (a,b),n,T in ((RLAND,len(RC),RT),(BLAND,len(BC),BT)):
        last=0
        for k in range(int((b-a)*30)):
            tt=a+k/30; p=spin_pos_n(tt,a,b,T,n)
            if int(p)>last: last=int(p); ev.append(('tick',tt,.5))
    for nm,off,g in RR.RSFX['MYTHIC']: ev.append((nm,RLAND[1]+off,g))
    for nm,off,g in RR.RSFX['LEGENDARY']: ev.append((nm,BLAND[1]+off,g))
    ev+=[('riser',8.2,.6),('boom',IL-0.05,1.0)]
    return ev
INTRO_CAPS=[(0.4,3.8,"The red wheel chooses your nightmare..."),(4.2,7.8,"The blue wheel chooses your saviour..."),(7.9,IL,"Will the kid survive?")]
INTRO_MOODS=[(0.0,'tense'),(3.6,'ominous'),(4.4,'tense'),(7.5,'fight')]
LINES=[('calm',"It's 3:33 in the morning."),('calm',"A kid sneaks down to the river to go night fishing."),('ominous',"Then a whistle drifts over the water. Do, re, mi."),
('tense',"Legend says if it sounds far away, he's right behind you."),('ominous',"El Silbon."),('tense',"He drops his sack and starts counting his bones."),
('tense',"Then the kid's ears start ringing."),('ominous',"Something huge rises out of the river."),('fight',"The Gashadokuro. Here to save the kid."),
('fight',"Round one. Silbon throws a bone like a spear."),('fight',"It bounces right off the giant's ribs."),('chaos',"The Gashadokuro slams its fist into the river. A wave crashes over Silbon."),
('chaos',"Round two. Silbon whistles. The bones fly out of his sack..."),('chaos',"...and build a skeleton army on the riverbank."),('fight',"The giant swats them away like flies."),
('ominous',"Final round. Silbon climbs up the giant's arm."),('chaos',"He rips off a rib and swings it like a sword."),('chaos',"The giant grabs him. Both of them are nearly out."),
('tense',"Then the Gashadokuro looks at the sack."),('whimsical',"It's full of bones. And the Gashadokuro is made of bones."),('whimsical',"It eats the whole sack. Now it's twice as big..."),
('whimsical',"...and far too heavy. It sinks into the mud."),('whimsical',"Silbon has no bones left to count. He just sits down."),('warm',"A draw. Nobody wins. Nobody moves."),
('warm',"The kid catches a fish and walks home safe."),('whimsical',"Next morning, there's a brand new island in the river.")]
SHOTS=['insert','wide','wide','react','close','wide','react','wide','close','wide','wide','wide','wide','wide','wide','wide','wide','wide','wide','wide','wide','wide','wide','wide','wide','insert']
MIN={9:3.0,10:2.6,11:3.6,12:3.2,13:3.0,14:3.2,15:3.0,16:3.4,17:3.4,20:3.2,21:3.2}
HP=[(100,100)]*9+[(100,100),(100,92),(70,92),(70,92),(70,92),(70,74),(70,74),(70,46),(22,20)]+[(22,20)]*8
gy=1700; WATER=1330
GA=lambda: S_('gash',lambda:shade(M7.gashadokuro()))
def sb(P,t,item=None):
    P=dict(P)
    if item: P['item']=item
    return shade(R.render('silbon',P,t))
def giant(im,x,base,s,t,rot=0,a=1.0,clip=True,sx=1.0):
    sp=GA(); w=int(sp.width*s*sx); h=int(sp.height*s); p=sp.resize((w,h),Image.BILINEAR)
    if rot: p=p.rotate(rot,expand=True,resample=Image.BICUBIC)
    if a<1: p.putalpha(p.getchannel('A').point(lambda v:int(v*a)))
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); lay.alpha_composite(p,(int(x-p.width/2),int(base-p.height)))
    if clip: lay=lay.crop((0,0,W,WATER)); im.alpha_composite(lay,(0,0))
    else: im.alpha_composite(lay)
    halo(im,x,base-h*0.8,90,(255,60,40),int(60*a))
def ripples(im,x,t,w=260):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(3): e=((t*0.8+q*0.33)%1); d.ellipse([x-w*(0.6+e),WATER-14-10*e,x+w*(0.6+e),WATER+14+10*e],outline=(200,220,255,int(180*(1-e))),width=4)
def fist(im,x,y,s=1.0,rot=0,closed=True):
    c=SS(260,260); b=(236,228,206)
    c.ell([40,60,220,220],b)
    for k in range(4): c.rr([50+k*42,20 if not closed else 50,84+k*42,120 if not closed else 110],14,b)
    c.rr([150,180,190,260],14,b)
    p=c.out().rotate(rot,expand=True,resample=Image.BICUBIC); p=p.resize((int(p.width*s),int(p.height*s))); im.alpha_composite(p,(int(x-p.width/2),int(y-p.height/2)))
def bone(d,x,y,ang,L=40,w=12):
    d.line([(x-L*math.cos(ang),y-L*math.sin(ang)),(x+L*math.cos(ang),y+L*math.sin(ang))],fill=(236,232,216,255),width=w)
    for e in (-1,1): d.ellipse([x+e*L*math.cos(ang)-w,y+e*L*math.sin(ang)-w,x+e*L*math.cos(ang)+w,y+e*L*math.sin(ang)+w],fill=(236,232,216,255))
def sackS(im,x,y,s=1.0,full=True):
    d=ImageDraw.Draw(im,'RGBA'); d.ellipse([x-110*s,y-200*s,x+110*s,y],fill=(150,120,80,255),outline=(16,14,30,255),width=5)
    if full:
        for k in range(3): bone(d,x-40*s+k*40*s,y-210*s,-1.2+k*0.5,30*s,9)
def kid_fishing(im,t,x=930,base=1305,s=0.42,e='calm'):
    p=you(im,x,base,s,t,e=e); d=ImageDraw.Draw(im,'RGBA'); hx=x-40; hy=base-150
    d.line([(hx,hy),(hx-230,hy-200)],fill=(90,60,40,255),width=6); d.line([(hx-230,hy-200),(hx-260,WATER+20+6*math.sin(t*2))],fill=(230,230,230,160),width=2)
def wave(im,x,lt,k=1.0):
    d=ImageDraw.Draw(im,'RGBA'); e=clamp(lt/1.2)
    for q in range(40):
        r=random.Random(q); a=r.uniform(-2.8,-0.3); v=r.uniform(300,800)*k; px=x+math.cos(a)*v*e; py=WATER+math.sin(a)*v*e+900*e*e
        s=r.uniform(10,24); d.ellipse([px-s,py-s,px+s,py+s],fill=(150,200,255,int(220*(1-e))))
def clock(lt,txt="3:33"):
    frm=Image.new('RGBA',(W,H),(6,8,14,255)); halo(frm,540,900,520,(120,200,255),80); d=ImageDraw.Draw(frm)
    d.rounded_rectangle([250,420,830,1500],70,fill=(18,18,26,255),outline=(70,70,84,255),width=12); d.rounded_rectangle([280,470,800,1450],50,fill=(30,40,70,255))
    d.text((540,560),"Saturday, December 19",font=A(46),fill=(220,226,240),anchor='mm'); d.text((540,760),txt,font=A(int(250*(1+0.03*lt))),fill=(240,244,255),anchor='mm')
    d.rounded_rectangle([320,960,760,1080],24,fill=(50,62,96,255)); d.text((540,1020),"FISHING TRIP: DON'T TELL MUM",font=A(34),fill=(230,230,240),anchor='mm')
    return frm.convert('RGB')
def island(lt):
    im=river_night(); im=TNT(im,(255,200,140),0.45); d=ImageDraw.Draw(im,'RGBA')
    d.ellipse([260,1180,900,1380],fill=(110,96,70,255),outline=(40,30,20,255),width=6)
    sk=GA().crop((250,0,750,500)); sk=sk.resize((300,300)); im.alpha_composite(sk,(430,1000))
    for x in (330,820): d.polygon([(x,1260),(x+30,1130),(x+60,1260)],fill=(40,110,60,255))
    ff=im.crop((0,0,W,H)); return cam(ff,lt,3,1.0,1.08,0.5,0.62),False
def scene(li,lt0,ld,t):
    HITS={11:[1.0],14:[0.8,1.2,1.6],16:[1.0],17:[0.5]}
    hs=HITS.get(li,[]); lt=remap(lt0,hs); fx,fy,z0,z1=0.5,0.62,1.0,1.06
    if li==0: return clock(lt),True
    if li==3:
        bg=river_night(); return reaction(bg,shade(kidA('scared')),lt,shake=4),True
    if li==4:
        face=shade(R.render('silbon',R.idle(t),t)); fh=face.crop((face.width//2-330,180,face.width//2+330,1000)); return closeup(river_night(),fh,"EL SILBON",lt,col=(255,60,60)),True
    if li==6:
        bg=river_night(); f=reaction(bg,shade(kidA('shock')),lt,shake=8); d=ImageDraw.Draw(f,'RGBA')
        for q in range(4): e=((lt*1.5+q*0.25)%1); 
        for sg in(-1,1):
            for q in range(3): e=((lt*1.5+q*0.33)%1); d.arc([540+sg*330-80-120*e,820-80-120*e,540+sg*330+80+120*e,820+80+120*e],-60 if sg>0 else 120,60 if sg>0 else 240,fill=(255,255,255,int(220*(1-e))),width=6)
        return f,True
    if li==8:
        fh=GA().crop((150,0,850,700)); return closeup(river_night(),fh,"GASHADOKURO",lt,col=(170,210,255)),True
    if li==25: return island(lt)
    im=river_night(); water_anim(im,t); fireflies(im,t)
    kidshow=li not in (24,)
    sx,sbase,sc=260,gy,0.95; Ps=R.idle(t); sitem=None; srot=0; sface=1
    gx,gbase,gs,grot,ga=640,1420,0.8,0,1.0; showg=li>=7; showS=li>=2
    kid_e='calm' if li<2 else 'scared'
    if li==1:
        showS=False; z0,z1,fx=1.0,1.1,0.8
    elif li==2:
        sx=kf(lt,[(0,-200),(ld,200)]); Ps=R.walk(t); d=ImageDraw.Draw(im,'RGBA')
        for n in range(4): p=((lt*0.7+n*0.25)%1); d.ellipse([sx+120+p*200-12,1050-p*80-12,sx+120+p*200+12,1050-p*80+12],fill=(255,255,255,int(230*(1-p))))
        lay=Image.new('RGBA',(W,H),(0,0,0,0)); RD.place(lay,sb(Ps,t),sx,gy,0.95); im.alpha_composite(silhouette(lay,(10,8,20))); showS=False
    elif li==5:
        Ps=dict(R.idle(t),rsh=40,rel=-40,head=10); sackS(im,420,gy,0.9); d=ImageDraw.Draw(im,'RGBA')
        for k in range(min(6,int(lt*2.5))): bone(d,470+k*40,gy-20,0.2*k,26,9)
    elif li==7:
        p=sm(clamp(lt/2.2)); gbase=lerp(2400,1420,p); ripples(im,gx,t); wave(im,gx,lt*0.6,0.6); Ps=dict(R.idle(t),lean=-8)
        z0,z1,fx,fy=1.0,1.1,0.55,0.45
    elif li==9:
        Ps=R.throw(min(2.0,lt/0.6)); d=ImageDraw.Draw(im,'RGBA')
        if 0.65<lt<1.3: p=(lt-0.65)/0.65; bone(d,lerp(330,620,p),lerp(1250,900,p),-0.3,60,16); speedlines(im,t,lerp(330,620,p),lerp(1250,900,p),n=10,a=100)
    elif li==10:
        d=ImageDraw.Draw(im,'RGBA'); p=clamp(lt/1.4); bone(d,lerp(620,330,p),lerp(880,1450,p)-200*math.sin(math.pi*p),lt*10,60,16); Ps=dict(R.idle(t),head=-10)
    elif li==11:
        p=clamp(lt/1.0); fist(im,lerp(560,340,p),lerp(700,1330,p**2),1.2,rot=-20)
        if lt>1.0: wave(im,340,lt-1.0,1.3); Ps=dict(R.idle(t),lean=-20); srot=-30*clamp((lt-1.0)/0.6); sx=lerp(260,150,clamp((lt-1.0)/0.6))
        grot=-6*p
    elif li==12:
        Ps=dict(R.idle(t),head=14,rsh=50,rel=-100); sackS(im,420,gy,0.9,full=lt<0.8); d=ImageDraw.Draw(im,'RGBA')
        for q in range(14):
            e=clamp(lt-0.6-q*0.04); 
            if e>0: bone(d,420+math.cos(q)*300*e,gy-200-400*math.sin(math.pi*min(1,e))-q*10,t*8+q,30,10)
    elif li==13:
        Ff.army(im,t,[440,560,680],gy+40,1.1,rise=clamp(lt/0.8)); sackS(im,140,gy,0.8,full=False); sx=200
    elif li==14:
        sx=200; xs=[440,560,680]
        for j,h in enumerate([0.8,1.2,1.6]):
            if lt<h: Ff.army(im,t,[xs[j]],gy+40,1.1)
            else: d=ImageDraw.Draw(im,'RGBA'); e=lt-h; bone(d,xs[j]+e*700,gy-400-300*math.sin(min(3,e*4)),e*9,34,12); bone(d,xs[j]-e*500,gy-300-200*math.sin(min(3,e*4)),-e*7,28,10)
        fist(im,lerp(800,300,(lt*1.25)%1),1450,1.0,rot=90)
    elif li==15:
        p=clamp(lt/ld); sx=lerp(260,470,p); sbase=lerp(gy,1060,p); sc=lerp(0.95,0.62,p); Ps=R.walk(t,1.4); srot=-20*p
    elif li==16:
        sx=470; sbase=1060; sc=0.62; Ps=R.overhead(lt/0.8 if lt<2.2 else 2.5); sitem='bone'
        if lt>1.0: d=ImageDraw.Draw(im,'RGBA'); e=clamp((lt-1.0)/0.4); d.arc([300,700,800,1200],200,330,fill=(255,240,200,int(255*(1-e))),width=int(24*(1-e))+2)
    elif li==17:
        sx=470; sbase=lerp(1060,900,clamp(lt/0.5)); sc=0.62; Ps=dict(R.idle(t),lsh=-120,rsh=120,lel=-30,rel=30)
    elif li==18:
        sx=470; sbase=900; sc=0.62; Ps=dict(R.idle(t),lsh=-120,rsh=120); sackS(im,200,gy,0.9); z0,z1,fx,fy=1.0,1.18,0.25,0.72
    elif li==19:
        sx=470; sbase=900; sc=0.62; Ps=dict(R.idle(t),head=10); sackS(im,200,gy,0.9); z0,z1,fx,fy=1.0,1.12,0.55,0.45
    elif li==20:
        p=clamp(lt/1.2); sackS(im,lerp(200,640,p),lerp(gy,700,p)-300*math.sin(math.pi*p),lerp(0.9,0.4,p)) if p<1 else None
        gs=lerp(0.8,1.05,sm(clamp((lt-1.2)/0.8))); sx=260; sbase=gy; sc=0.95; Ps=dict(R.idle(t),head=12)
    elif li==21:
        p=sm(clamp(lt/2.0)); gs=1.05; gbase=lerp(1420,2050,p); grot=8*math.sin(t*3)*(1-p); sx=260; Ps=dict(R.idle(t),head=8); ripples(im,gx,t,340)
        d=ImageDraw.Draw(im,'RGBA')
        for q in range(8): bx=gx-240+q*70; d.ellipse([bx-30,WATER-10-p*30,bx+30,WATER+10],fill=(90,70,50,220))
    elif li in (22,23):
        gs=1.05; gbase=2050; sx=300; Ps=dict(R.idle(t),lhip=-80,rhip=80,lkn=90,rkn=-90,bob=150,head=-6 if li==22 else 4,lsh=-30,rsh=30)
        d=ImageDraw.Draw(im,'RGBA'); d.ellipse([gx-300,WATER-40,gx+300,WATER+40],fill=(110,96,70,255),outline=(40,30,20,255),width=5)
        if li==23: z0,z1=1.1,1.0
    elif li==24:
        gs=1.05; gbase=2050; showS=True; sx=300; Ps=dict(R.idle(t),lhip=-80,rhip=80,lkn=90,rkn=-90,bob=150)
        d=ImageDraw.Draw(im,'RGBA'); d.ellipse([gx-300,WATER-40,gx+300,WATER+40],fill=(110,96,70,255),outline=(40,30,20,255),width=5)
        p=clamp(lt/ld); you(im,lerp(930,1250,p),1305,0.42,t)
        fx_=lerp(930,1250,p)-40; d.polygon([(fx_-30,1150),(fx_+30,1150),(fx_+10,1190)],fill=(120,170,220,255))
    if showg and gbase<2000: giant(im,gx,gbase,gs,t,rot=grot+2*math.sin(t*1.5),a=ga)
    if li==17: fist(im,470,880,1.25,rot=0,closed=False)
    if showg and li>=7: ripples(im,gx,t,300)
    if kidshow and li>=1 and li!=24: kid_fishing(im,t,e=kid_e)
    if showS: RD.place(im,sb(Ps,t,sitem),sx,sbase,sc,face=sface,rot=srot)
    if li==17: fist(im,470,950,1.0,rot=180,closed=True)
    if li in (11,14,16,17): z0=z1=punch(lt0,hs,0.13)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    hp={11:(340,1330),14:(560,1500),16:(560,900),17:(470,900)}
    for h in hs: frm=hit(frm,lt0,h,*hp[li],seed=li+int(h*10),big=1.4 if li in(11,16) else 0.9)
    if li==10: frm=sticker(frm,"TING!",620,850,lt-0.1,seed=10,col=(150,210,255))
    if li==11: frm=sticker(frm,"SPLASH!",360,1000,lt0-1.0,seed=11,col=(120,190,255))
    if li==14: combo(frm,3,lt0-1.6)
    if li==20: frm=sticker(frm,"GULP!",660,700,lt-1.1,seed=20)
    if li==21: frm=sticker(frm,"SPLOOSH!",640,1000,lt-1.6,seed=21,col=(150,120,80),size=0.9)
    return frm
def overlay(li,lt,ld,t,frm,full):
    if 9<=li<=17 and not full:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"EL SILBON","GASHADOKURO",dl,dr)
    pills={9:("SILBON: BONE SPEAR",(170,40,40)),11:("GASHADOKURO: RIVER SLAM",(60,110,200)),12:("SILBON: BONE CALL",(170,40,40)),14:("GASHADOKURO: SWAT",(60,110,200)),
           16:("SILBON: RIB SWORD",(170,40,40)),17:("GASHADOKURO: BONE GRIP",(60,110,200))}
    if li in pills and not full: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
SFX=[(0,0.2,'beep',.5),(1,0.4,'splash',.3),(1,1.4,'shimmer',.4),(2,0.2,'bell',.7),(2,0.7,'bell',.6),(2,1.2,'bell',.5),(3,0.2,'heart',.8),(3,1.1,'heart',.8),(4,0.0,'boom',1.1),(4,0.1,'riser',.4),
 (5,0.3,'clink',.6),(5,0.8,'clink',.6),(5,1.3,'clink',.6),(5,1.8,'clink',.6),(6,0.0,'ring',1.0),(6,0.8,'heart',.8),(7,0.2,'rumble',1.0),(7,0.8,'splash',1.0),(7,1.6,'boom',1.0),(8,0.0,'boom',1.2),(8,0.1,'shimmer',.8),
 (9,0.6,'whoosh2',.9),(10,0.1,'clink',1.0),(10,0.2,'pop',.6),(11,0.3,'whoosh2',.9),(11,1.0,'boom',1.4),(11,1.0,'splash',1.2),(11,1.3,'splash',.9),(12,0.3,'bell',.8),(12,0.7,'bell',.7),(12,0.9,'rumble',.8),
 (13,0.2,'clink',.8),(13,0.5,'clink',.8),(13,0.8,'boomS',.7),(14,0.8,'boom',.9),(14,1.2,'boom',.9),(14,1.6,'boom',1.0),(15,0.3,'whoosh',.6),(15,1.4,'whoosh',.6),(16,0.4,'riser',.8),(16,1.0,'crack',1.2),(16,1.0,'boom',1.3),
 (17,0.4,'crack',1.0),(17,0.5,'boom',1.1),(17,1.4,'heart',.9),(18,0.3,'heart',.9),(18,1.2,'heart',.9),(19,0.5,'pop',.6),(20,0.4,'whoosh',.8),(20,1.1,'pop',1.0),(20,1.3,'womp',.6),(20,2.0,'rumble',.8),
 (21,0.2,'womp',.9),(21,1.6,'splash',1.0),(21,1.8,'boomS',.7),(22,0.6,'womp',.6),(23,0.3,'shimmer',.5),(24,0.5,'splash',.5),(24,0.8,'pop',.5),(25,0.2,'shimmer',.8)]
ST=S7(LINES,SHOTS,scene,overlay,SFX,intro,IL,seed=193,Y={'KID','GASHADOKURO','GASHADOKURO.','GIANT','GIANT\'S','SAVE','FISH','ISLAND','SAFE.','SAVIOUR...','SURVIVE?'},
      R={'SILBON','SILBON.','BONES','BONES.','BONE','RIB','NIGHTMARE...','WHISTLE','WHISTLES.','RINGING.'},B={'3:33','RIVER','RIVER.','WAVE','MUD.','WATER.'},minD=MIN,intro_caps=INTRO_CAPS)
if __name__=='__main__':
    ts=[7.8]+[ST.L[i]+ST.D[i]*0.55 for i in range(len(LINES))]
    sheet(ST,ts,'qR.jpg',cols=9); print(round(ST.END,1))
