from gen6 import *
from fx6 import *
from eng7 import S7, sheet
from shots import shade, closeup, reaction, sticker, river_night, water_anim, fireflies, house_front
from dualwheel import card, frame as dwframe, A, spin_pos_n, BCY, RCY, BLAB, RLAB
import rig as R, rigdemo as RD, rar as RR, intro6 as I6, sprites7 as M7
I6.ART.update({'wolf':M7.werewolf,'horse':M7.horseman,'ban':M7.banshee,'gasha':M7.gashadokuro,'moth':M7.mothman,'wen':M7.wendigo})
# Gashadokuro (LEGENDARY) vs Banshee (RARE) at the river. STRONG LOSS: the Banshee loses the fight.
# Surprise: the giant's chattering teeth are shivering, the kid's red scarf calms it. Standalone: calm ending, no twist.
REDS=[('wolf','WEREWOLF'),('silbon','EL SILBON'),('horse','HEADLESS HORSEMAN'),('krampus','KRAMPUS'),('moth','MOTHMAN'),('wen','WENDIGO'),('chupa','CHUPACABRA'),('reaper','GRIM REAPER'),('kappa','KAPPA'),('gasha','GASHADOKURO')]
BLUES=[('mum','MUM'),('roomba','ROOMBA'),('reaper','GRIM REAPER'),('hut',"BABA YAGA'S HUT"),('ban','BANSHEE'),('dad','DAD'),('silbon','EL SILBON'),('krampus','KRAMPUS'),('shuck','BLACK SHUCK'),('static','STATIC MAN')]
RT,BT=9,4
RC=[card(shade(I6.ART[k]()),n,i+1,(255,80,80),(255,80,80)) for i,(k,n) in enumerate(REDS)]
BC=[card(shade(I6.ART[k]()),n,i+11,(90,150,255),(90,150,255)) for i,(k,n) in enumerate(BLUES)]
TZ=1.6; RLAND=(1.65,3.7); BLAND=(1.85,5.0); IL=6.5
def teaser(t):
    lt0=0.55+t*0.5; li=14
    frm=scene(li,lt0,ST.D[li],ST.L[li]+lt0); frm=safe_shift(frm); overlay(li,lt0,ST.D[li],ST.L[li]+lt0,frm,False)
    d=ImageDraw.Draw(frm,'RGBA'); pop=0.85+0.15*sm(clamp(t/0.12))
    for k,(txt,col) in enumerate((("CAN A BANSHEE STOP",(255,255,255)),("A GIANT SKELETON?",(255,214,60)))):
        sz=int(100*pop)
        while d.textlength(txt,font=A(sz))>880: sz-=2
        d.text((W/2,1170+k*118),txt,font=A(sz),fill=col,anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
    if t<0.08: frm=flash(frm,1-t/0.08)
    return frm
def intro(t):
    if t<TZ: return teaser(t)
    frm=dwframe(t,BC,RC,BT,RT,BLAND,RLAND,"15 - BANSHEE","10 - GASHADOKURO")
    if t<TZ+0.12: frm=flash(frm,1-(t-TZ)/0.12)
    if t>=RLAND[1] and t-RLAND[1]<2.6: frm=RR.rarity_fx(frm,'LEGENDARY',t-RLAND[1],cy=RCY,seed=2,lab_y=RLAB)
    if t>=BLAND[1] and t-BLAND[1]<2.6: frm=RR.rarity_fx(frm,'RARE',t-BLAND[1],cy=BCY,seed=3,lab_y=BLAB)
    return frm
def intro_events():
    ev=[('whoosh2',0.2,.9),('boom',0.4,1.2),('splash',0.45,1.0),('pop',0.05,.6),('whoosh',TZ-0.05,.8)]
    for (a,b),n,T in ((RLAND,len(RC),RT),(BLAND,len(BC),BT)):
        last=0
        for k in range(int((b-a)*30)):
            tt=a+k/30; p=spin_pos_n(tt,a,b,T,n)
            if int(p)>last: last=int(p); ev.append(('tick',tt,.45))
    for nm,off,g in RR.RSFX['LEGENDARY']: ev.append((nm,RLAND[1]+off,g))
    for nm,off,g in RR.RSFX['RARE']: ev.append((nm,BLAND[1]+off,g))
    ev+=[('riser',5.6,.6),('boom',IL-0.05,1.0)]
    return ev
INTRO_CAPS=[(TZ+0.1,3.7,"The red wheel picks the nightmare..."),(3.8,5.2,"The blue wheel picks the saviour..."),(5.3,IL,"Will the kid survive?")]
INTRO_MOODS=[(0.0,'fight'),(TZ,'tense'),(3.7,'ominous'),(5.0,'fight')]
LINES=[('calm',"It's 11:47 at night."),('calm',"A kid walks home along the river in a big red scarf."),('whimsical',"Remember that scarf. It's going to matter."),
('ominous',"Then the kid hears it. Clack. Clack. Clack."),('tense',"Teeth. Huge teeth, chattering in the dark."),('ominous',"A giant skeleton climbs out of the river."),
('ominous',"The Gashadokuro."),('tense',"Legend says it hunts anyone out alone at night."),('tense',"It reaches for the kid..."),
('ominous',"Then a scream splits the night."),('fight',"The Banshee. Here to save the kid."),('whimsical',"She's tiny next to it. Like, really tiny."),
('fight',"Round one. The Banshee screams with everything she's got."),('chaos',"The giant's ribs rattle... and it just shrugs."),
('chaos',"Round two. The Gashadokuro slams its fist into the river."),('chaos',"A wave throws the Banshee into the reeds."),
('fight',"Final round. She flies straight at its face, wailing."),('chaos',"It flicks her away with one finger."),
('ominous',"The Banshee crashes down. She can't get up."),('tense',"The Gashadokuro turns back to the kid..."),
('tense',"Clack. Clack. Clack. Its teeth won't stop chattering."),('whimsical',"Wait. The kid knows that sound. That's shivering."),
('whimsical',"The giant isn't hungry. It's freezing."),('whimsical',"The kid takes off the big red scarf..."),
('warm',"...and wraps it round the giant's finger. The shaking stops."),('warm',"The Gashadokuro lies down in the river and falls asleep."),
('warm',"The kid helps the Banshee up. She hums all the way home."),('calm',"The kid gets in just before midnight. Safe and warm.")]
SHOTS=['insert','wide','wide','wide','react','wide','close','wide','wide','react','close','wide']+['wide']*8+['close','react','wide','wide','wide','wide','wide','end']
MIN={5:3.0,12:3.4,13:3.2,14:3.6,15:3.2,16:3.4,17:3.4,18:3.0,20:3.2,22:3.0,23:3.2,24:3.8,25:3.8,26:3.8,27:4.6}
HP=[(100,100)]*12+[(97,100),(97,100),(97,62),(97,45),(88,45),(88,10),(88,0)]+[(88,0)]*9
WATER=1330; GX=420; GB=1420; GS=0.8; KX=790; KB=1470; KS=0.55
GA=lambda: S_('gash',lambda:shade(M7.gashadokuro()))
BAN=lambda scream=False: S_('ban'+str(scream),lambda:shade(M7.banshee(scream=scream)))
def kid_sp(e,scarf=True):
    def mk():
        sp=kidA(e).copy()
        if scarf:
            c=ImageDraw.Draw(sp); red=(214,40,46); dk=(140,20,30)
            c.rounded_rectangle([104,252,276,300],22,fill=red,outline=(20,16,30),width=6)
            c.rounded_rectangle([214,280,258,392],14,fill=red,outline=(20,16,30),width=6)
            for y in (306,330,354): c.line([(220,y),(252,y)],fill=dk,width=6)
            for x in (140,180,230): c.line([(x,258),(x,294)],fill=dk,width=5)
        return shade(sp)
    return S_('kidS'+e+str(scarf),mk)
def kid(im,t,x=KX,base=KB,s=KS,e='calm',scarf=True,dy=0,shake=0):
    put(im,kid_sp(e,scarf),x+(math.sin(t*50)*shake),base,s,dy=dy)
def scarf_held(im,x,y,t,s=1.0):
    d=ImageDraw.Draw(im,'RGBA'); pts=[(x+k*14*s,y+k*20*s+10*math.sin(t*6+k)*s) for k in range(8)]
    d.line(pts,fill=(214,40,46,255),width=int(34*s)); d.line(pts,fill=(140,20,30,255),width=int(6*s))
def giant(im,x,base,s,t,rot=0,a=1.0,shiver=0.0):
    sp=GA(); w=int(sp.width*s); h=int(sp.height*s); p=sp.resize((w,h),Image.BILINEAR)
    rot=rot+shiver*6*math.sin(t*47)
    if rot: p=p.rotate(rot,expand=True,resample=Image.BICUBIC)
    if a<1: p.putalpha(p.getchannel('A').point(lambda v:int(v*a)))
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); lay.alpha_composite(p,(int(x-p.width/2+shiver*10*math.sin(t*61)),int(base-p.height)))
    lay=lay.crop((0,0,W,WATER)); im.alpha_composite(lay,(0,0))
    halo(im,x,base-h*0.8,90,(255,60,40),int(60*a))
def face_xy(x=GX,base=GB,s=GS): return x,base-1300*s+250*s
def chatter(im,x,y,lt,a=230):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(3):
        e=((lt*1.8+q/3)%1); r=60+140*e
        for sg in (-1,1): d.arc([x-r,y-r*0.6,x+r,y+r*0.6],-40 if sg>0 else 140,40 if sg>0 else 220,fill=(255,255,255,int(a*(1-e))),width=6)
def ripples(im,x,t,w=260):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(3): e=((t*0.8+q*0.33)%1); d.ellipse([x-w*(0.6+e),WATER-14-10*e,x+w*(0.6+e),WATER+14+10*e],outline=(200,220,255,int(180*(1-e))),width=4)
def fist(im,x,y,s=1.0,rot=0,closed=True):
    c=SS(260,260); b=(236,228,206)
    c.ell([40,60,220,220],b)
    for k in range(4): c.rr([50+k*42,20 if not closed else 50,84+k*42,120 if not closed else 110],14,b)
    c.rr([150,180,190,260],14,b)
    p=c.out().rotate(rot,expand=True,resample=Image.BICUBIC); p=p.resize((int(p.width*s),int(p.height*s))); im.alpha_composite(shade(p),(int(x-p.width/2),int(y-p.height/2)))
def wave(im,x,lt,k=1.0):
    d=ImageDraw.Draw(im,'RGBA'); e=clamp(lt/1.2)
    for q in range(46):
        r=random.Random(q); a=r.uniform(-2.8,-0.3); v=r.uniform(300,800)*k; px=x+math.cos(a)*v*e; py=WATER+math.sin(a)*v*e+900*e*e
        s=r.uniform(10,26); d.ellipse([px-s,py-s,px+s,py+s],fill=(150,200,255,int(220*(1-e))))
def ban(im,x,yb,s,t,scream=False,a=1.0,rot=0,glow=True):
    sp=BAN(scream); w=int(sp.width*s); h=int(sp.height*s); p=sp.resize((w,h),Image.BILINEAR)
    if rot: p=p.rotate(rot,expand=True,resample=Image.BICUBIC)
    if a<1: p.putalpha(p.getchannel('A').point(lambda v:int(v*a)))
    if glow: halo(im,x,yb-h*0.55,int(h*0.45),(170,220,255),int(70*a))
    im.alpha_composite(p,(int(x-p.width/2),int(yb-p.height/2-h/2)))
def wail(im,x,y,lt,dirx=-1,n=4,a=230,spread=60):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*2.2+q/n)%1); r=50+420*e; ang=0 if dirx>0 else 180
        d.arc([x-r,y-r,x+r,y+r],ang-spread,ang+spread,fill=(200,235,255,int(a*(1-e))),width=int(14*(1-e))+4)
def zzz(im,x,y,lt):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(3):
        e=((lt*0.5+q/3)%1); d.text((x+e*120+q*10,y-e*220),"z",font=A(int(60+40*e)),fill=(220,230,255,int(255*math.sin(math.pi*e))),anchor='mm',stroke_width=4,stroke_fill=(20,30,60))
def notes(im,x0,y0,x1,y1,lt,n=4,a=220):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*0.45+q/n)%1); x=lerp(x0,x1,e)+30*math.sin(lt*3+q); y=lerp(y0,y1,e)+40*math.sin(lt*2+q*1.3); al=int(a*math.sin(math.pi*e))
        d.ellipse([x-18,y-12,x+18,y+12],fill=(255,255,255,al)); d.line([(x+16,y),(x+16,y-60)],fill=(255,255,255,al),width=6); d.line([(x+16,y-60),(x+40,y-44)],fill=(255,255,255,al),width=6)
def hearts(im,x,y,lt,n=5):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*0.6+q/n)%1); px=x+(q-n/2)*50+20*math.sin(lt*3+q); py=y-e*260; s=18+10*e; al=int(255*math.sin(math.pi*e))
        d.ellipse([px-s,py-s,px,py],fill=(255,90,120,al)); d.ellipse([px,py-s,px+s,py],fill=(255,90,120,al)); d.polygon([(px-s,py-s/2),(px+s,py-s/2),(px,py+s)],fill=(255,90,120,al))
def arrow(im,x,y,lt):
    d=ImageDraw.Draw(im,'RGBA'); b=14*math.sin(lt*8)
    x1,y1=x-40+b,y-40+b; d.line([(x1-200,y1-200),(x1,y1)],fill=(255,214,60,255),width=22); d.polygon([(x1+20,y1+20),(x1-60,y1+0),(x1+0,y1-60)],fill=(255,214,60,255),outline=(0,0,0,255))
def clock(lt):
    frm=Image.new('RGBA',(W,H),(6,8,14,255)); halo(frm,540,900,520,(120,200,255),80); d=ImageDraw.Draw(frm)
    d.rounded_rectangle([250,420,830,1500],70,fill=(18,18,26,255),outline=(70,70,84,255),width=12); d.rounded_rectangle([280,470,800,1450],50,fill=(30,40,70,255))
    d.text((540,560),"Friday, December 18",font=A(46),fill=(220,226,240),anchor='mm'); d.text((540,760),"11:47",font=A(int(230*(1+0.03*lt))),fill=(240,244,255),anchor='mm')
    d.rounded_rectangle([320,960,760,1080],24,fill=(50,62,96,255)); d.text((540,1020),"TEMPERATURE: -3°C",font=A(40),fill=(230,230,240),anchor='mm')
    return frm.convert('RGB')
def BG(t):
    im=river_night(); water_anim(im,t); fireflies(im,t); return im
def home(lt,t):
    im=house_front(True); d=ImageDraw.Draw(im,'RGBA'); p=clamp(lt/2.4)
    kid(im,t,lerp(300,560,sm(p)),1640,0.55,'calm',dy=-abs(math.sin(t*7))*8*(p<1))
    ban(im,lerp(150,330,sm(p)),1480+12*math.sin(t*2),0.5,t)
    notes(im,330,1100,560,800,lt,n=4,a=200)
    return im
def scene(li,lt0,ld,t):
    HITS={12:[1.2],14:[0.8],15:[0.5],16:[1.3],17:[0.5]}
    hs=HITS.get(li,[]); lt=remap(lt0,hs); fx,fy,z0,z1=0.5,0.62,1.0,1.06
    if li==0: return clock(lt),True
    if li==4:
        f=reaction(BG(t),kid_sp('scared'),lt,shake=6); d=ImageDraw.Draw(f,'RGBA'); chatter(f,540,520,lt); return f,True
    if li==6:
        fh=GA().crop((150,0,850,700)); return closeup(BG(t),fh,"GASHADOKURO",lt,col=(255,80,60)),True
    if li==9:
        f=reaction(BG(t),kid_sp('shock'),lt,shake=8); wail(f,0,900,lt,dirx=1,n=5,spread=50); return f,True
    if li==10:
        fh=BAN(True).crop((0,40,460,640)); return closeup(BG(t),fh,"BANSHEE",lt,col=(150,200,255)),True
    if li==20:
        sp=GA(); fh=sp.crop((150,0,850,560)); j=Image.new('RGBA',fh.size,(0,0,0,0)); j.alpha_composite(fh.rotate(3*math.sin(t*50),resample=Image.BICUBIC),(int(6*math.sin(t*61)),0))
        f=closeup(BG(t),j,None,lt,col=(150,200,255)); chatter(f,540,1150,lt); return f,True
    if li==21:
        f=reaction(BG(t),kid_sp('determined'),lt); d=ImageDraw.Draw(f,'RGBA'); s=1+0.08*math.sin(lt*6)
        d.ellipse([840-50*s,420-50*s,840+50*s,420+50*s],fill=(255,230,90,255),outline=(0,0,0,255),width=6); d.text((840,420),"!",font=A(int(80*s)),fill=(30,20,10),anchor='mm')
        return f,True
    if li==27: return cam(home(lt,t),lt,ld,1.0,1.2,0.4,0.66)
    im=BG(t); d=ImageDraw.Draw(im,'RGBA')
    gx,gb,gs,grot,gsh=GX,GB,GS,0,0.0; showg=li>=5
    kx,kb,ks,ke,kscarf,kshake,kdy=KX,KB,KS,'scared',True,0,0
    bx=by=None; bs=0.45; bscr=False; brot=0; ba=1.0
    fists=[]  # (x,y,s,rot,closed,front)
    if li==1:
        p=clamp(lt/ld); kx=lerp(120,KX,p); ke='calm'; kdy=-abs(math.sin(t*7))*10; z0,z1,fx,fy=1.15,1.05,0.5,0.62
    elif li==2:
        ke='calm'; halo(im,KX+10,KB-KS*290,120,(255,90,90),90); z0,z1,fx,fy=1.25,1.45,0.72,0.66
    elif li==3:
        ke='calm' if lt<1.0 else 'scared'; ripples(im,GX,t,200)
        for q in range(6): e=((lt*0.9+q/6)%1); d.ellipse([GX-120+q*45-10,WATER-30-e*60-10,GX-120+q*45+10,WATER-30-e*60+10],fill=(200,230,255,int(200*(1-e))))
        chatter(im,GX,WATER-120,lt,a=200); z0,z1,fx,fy=1.0,1.12,0.5,0.62
    elif li==5:
        p=sm(clamp(lt/2.2)); gb=lerp(2500,GB,p); wave(im,GX,lt*0.6,0.7); kshake=3; z0,z1,fx,fy=1.0,1.1,0.5,0.55
    elif li==7:
        grot=-8*sm(clamp(lt/1.5)); kshake=3; z0,z1,fx,fy=1.0,1.15,0.45,0.62
    elif li==8:
        grot=-8; p=sm(clamp(lt/ld)); fists.append((lerp(520,700,p),lerp(760,1180,p),1.1,-30,False,True)); kshake=4; z0,z1,fx,fy=1.0,1.12,0.6,0.62
    elif li==11:
        bx,by=740,1020+14*math.sin(t*2.5); bs=0.5; z0,z1,fx,fy=1.25,1.0,0.6,0.62
        fists.append((700,1130,1.0,-30,False,True))
    elif li==12:
        bx,by=740,1020+8*math.sin(t*2.5); bs=0.5; bscr=lt>0.4
        if lt>0.4: wail(im,bx-60,by-140,lt,dirx=-1,n=5,spread=40);
        if lt>1.2: gsh=0.5
        z0,z1,fx,fy=1.0,1.1,0.5,0.62
    elif li==13:
        bx,by=740,1020+8*math.sin(t*2.5); bs=0.5; e=clamp((lt-1.2)/0.6); grot=6*math.sin(math.pi*e); gb=GB-30*math.sin(math.pi*e)
        gsh=0.3 if lt<1.0 else 0; z0,z1,fx,fy=1.0,1.15,0.4,0.62
    elif li==14:
        p=clamp(lt/0.8); fists.append((lerp(520,640,p),lerp(560,1270,p*p),1.4,-20,True,True)); grot=-6*p
        if lt<0.8: bx,by=740+20*math.sin(t*9),1020; bs=0.5
        else:
            e=clamp((lt-0.8)/0.9); wave(im,640,lt-0.8,1.4); bx=lerp(740,150,e); by=lerp(1020,1380,e)-220*math.sin(math.pi*e); brot=200*e; bs=0.42
            if e<1: speedlines(im,t,bx,by,n=10,a=110)
    elif li==15:
        bx,by,brot=150,1420,70+6*math.sin(t*3); bs=0.42; fists.append((640,1290,1.4,-20,True,True))
        if lt>0.5: debris(im,150,1420,clamp((lt-0.5)/1.0),seed=15,n=22,col=(60,110,60))
        z0,z1,fx,fy=1.1,1.25,0.2,0.66
    elif li==16:
        fx_,fy_=face_xy(); p=sm(clamp(lt/1.3)); bx=lerp(150,fx_+150,p); by=lerp(1420,fy_+200,p); brot=lerp(70,-30,p); bs=0.42; bscr=True
        if p<1: speedlines(im,t,bx,by,n=14,a=120); afterimage(im,BAN(True).resize((150,280)),[(lerp(150,bx,q/4),lerp(1420,by,q/4)+140) for q in range(1,4)],70)
        else: wail(im,bx-40,by-120,lt,dirx=-1,n=4,spread=45)
        z0,z1,fx,fy=1.0,1.1,0.5,0.62
    elif li==17:
        fx_,fy_=face_xy()
        if lt<0.5: bx,by,bs,bscr,brot=fx_+150,fy_+200,0.42,True,-30; fists.append((lerp(760,700,lt/0.5),fy_+280,1.0,-90,False,True))
        else:
            e=clamp((lt-0.5)/1.1); bx=lerp(fx_+150,180,e); by=lerp(fy_+200,1500,e)-200*math.sin(math.pi*e); brot=-30+540*e; bs=0.42
            fists.append((700,fy_+260,1.0,-60,False,True))
            if e<1: speedlines(im,t,bx,by,n=12,a=120)
        z0,z1,fx,fy=1.0,1.08,0.5,0.62
    elif li==18:
        bx,by,brot,bs=200,1500,90,0.42; ba=0.75+0.25*math.sin(t*5); z0,z1,fx,fy=1.15,1.35,0.25,0.68
        if lt<0.6: debris(im,200,1480,clamp(lt/0.6),seed=18,n=18,col=(60,110,60))
    elif li==19:
        bx,by,brot,bs,ba=200,1500,90,0.42,0.7; grot=-8*sm(clamp(lt/1.2)); p=sm(clamp(lt/ld)); fists.append((lerp(560,690,p),lerp(800,1150,p),1.1,-30,False,True)); kshake=5
        z0,z1,fx,fy=1.0,1.15,0.62,0.62
    elif li==22:
        bx,by,brot,bs,ba=200,1500,90,0.42,0.7; gsh=1.0; grot=-6; ke='determined'; fists.append((660,1170,1.1,-30,False,True))
        for q in range(14):
            r=random.Random(q); sx_=(r.uniform(0,W)+lt*40)%W; sy_=(r.uniform(300,1300)+lt*160*r.uniform(0.6,1.2))%1300+200
            d.text((sx_,sy_),"*",font=A(int(r.uniform(40,70))),fill=(230,240,255,200),anchor='mm')
        fxy=face_xy(); [d.ellipse([fxy[0]-40+q*30-20*e,fxy[1]+160-e*90-20*e,fxy[0]-40+q*30+20*e,fxy[1]+160-e*90+20*e],fill=(230,240,255,int(150*(1-e)))) for q in range(3) for e in [((lt*0.8+q/3)%1)]]
        z0,z1,fx,fy=1.0,1.12,0.45,0.62
    elif li==23:
        bx,by,brot,bs,ba=200,1500,90,0.42,0.7; gsh=0.8; grot=-6; ke='determined'; kscarf=lt<0.6; fists.append((640,1220,1.1,-30,False,True))
        p=sm(clamp((lt-0.8)/(ld-0.8))); kx=lerp(KX,760,p)
        z0,z1,fx,fy=1.1,1.3,0.66,0.66
    elif li==24:
        bx,by,brot,bs,ba=200,1500,90,0.42,0.7; ke='calm'; kscarf=False; kx=760; e=clamp(lt/1.0); gsh=0.8*(1-clamp((lt-1.2)/0.5)); grot=-6
        fists.append((640,1220,1.1,-30,False,True))
        z0,z1,fx,fy=1.15,1.3,0.62,0.66
    elif li==25:
        bx,by,brot,bs,ba=200,1500,90,0.42,0.8; ke='calm'; kscarf=False; p=sm(clamp(lt/2.4)); gb=lerp(GB,GB+620,p); grot=lerp(-6,18,p)
        ripples(im,GX,t,320); z0,z1,fx,fy=1.05,1.0,0.5,0.62
    elif li==26:
        p=sm(clamp(lt/ld)); kscarf=False; ke='calm'; gb=GB+620; grot=18
        e=sm(clamp(lt/1.0)); bx=lerp(200,lerp(500,860,p),e); by=lerp(1500,1250,e)+12*math.sin(t*2.5); brot=lerp(90,0,e); bs=0.42
        kx=lerp(KX-150,980,p) if lt>1.0 else KX-150; kdy=-abs(math.sin(t*7))*8*(lt>1.0)
        if lt>1.0: notes(im,bx,by-300,bx+200,by-600,lt,n=3,a=200)
        z0,z1,fx,fy=1.0,1.05,0.55,0.62
    # ---- draw
    if showg and gb<GB+700: giant(im,gx,gb,gs,t,rot=grot+1.5*math.sin(t*1.5),shiver=gsh)
    if showg: ripples(im,gx,t,300)
    if li in (25,26): zzz(im,gx+60,WATER-120,lt)
    if li==26: d2=ImageDraw.Draw(im,'RGBA'); d2.rounded_rectangle([gx+80,WATER-22,gx+200,WATER+6],12,fill=(214,40,46,255),outline=(20,16,30,255),width=4)
    for (fx0,fy0,fs,fr,fc,_) in fists:
        fist(im,fx0,fy0,fs,rot=fr,closed=fc)
        if li in (24,25) or (li==23 and lt>ld-0.3): pass
    if li==24:
        e=clamp(lt/1.0); x0,y0=760-60,KB-KS*330; x1,y1=630,1180
        if e<1: scarf_held(im,lerp(x0,x1,e),lerp(y0,y1,e)-140*math.sin(math.pi*e),t,1.0)
        else: d3=ImageDraw.Draw(im,'RGBA'); d3.rounded_rectangle([590,1150,690,1200],16,fill=(214,40,46,255),outline=(20,16,30,255),width=5); d3.rounded_rectangle([660,1180,700,1260],12,fill=(214,40,46,255),outline=(20,16,30,255),width=5)
        if lt>1.2: hearts(im,620,1050,lt-1.2)
        if 1.0<lt<2.2: stars_burst(im,640,1170,clamp((lt-1.0)/1.0),n=10)
    if li==25 and lt<1.4: d3=ImageDraw.Draw(im,'RGBA'); d3.rounded_rectangle([590,1150+300*sm(clamp(lt/1.4)),690,1200+300*sm(clamp(lt/1.4))],16,fill=(214,40,46,int(255*(1-clamp(lt/1.4)))))
    if bx is not None: ban(im,bx,by,bs,t,scream=bscr,rot=brot,a=ba)
    if li>=1:
        kid(im,t,kx,kb,ks,ke,kscarf,dy=kdy,shake=kshake)
        if li==23 and not kscarf: scarf_held(im,kx+50,kb-ks*330,t,0.8)
    if li==2: arrow(im,KX-30,KB-KS*290,lt)
    if li in (12,14,15,16,17): z0=z1=punch(lt0,hs,0.13)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    fxy=face_xy()
    hp={12:(fxy[0],fxy[1]+200),14:(640,1300),15:(150,1420),16:(fxy[0]+100,fxy[1]+150),17:(fxy[0]+150,fxy[1]+200)}
    for h in hs: frm=hit(frm,lt0,h,*hp[li],seed=li+int(h*10),big=1.4 if li in(14,17) else 0.9)
    if li==14: frm=sticker(frm,"KA-SPLOOSH!",560,820,lt0-0.8,seed=14,col=(120,190,255),size=0.85)
    if li==15: frm=sticker(frm,"SQUELCH!",330,1050,lt0-0.5,seed=15,col=(120,220,120),size=0.75)
    if li==17: frm=sticker(frm,"PING!",620,760,lt0-0.5,seed=17,col=(255,214,60))
    if li==18: frm=sticker(frm,"THUD!",360,1150,lt0,seed=18,col=(230,230,230),size=0.7)
    return frm
def overlay(li,lt,ld,t,frm,full):
    if 12<=li<=18 and not full:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"GASHADOKURO","BANSHEE",dl,dr)
    pills={12:("BANSHEE: WAIL",(60,110,200)),14:("GASHADOKURO: RIVER SLAM",(170,40,40)),16:("BANSHEE: DIVE SCREAM",(60,110,200)),17:("GASHADOKURO: FINGER FLICK",(170,40,40))}
    if li in pills and not full: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
SFX=[(0,0.2,'beep',.5),(1,0.4,'splash',.3),(1,1.4,'shimmer',.4),(2,0.2,'pop',.7),(2,0.5,'shimmer',.6),(3,0.6,'clink',.8),(3,1.2,'clink',.8),(3,1.8,'clink',.8),(3,1.0,'heart',.7),
 (4,0.1,'womp',.6),(4,0.3,'clink',.9),(4,0.9,'clink',.9),(4,1.5,'clink',.9),(5,0.2,'rumble',1.0),(5,0.6,'splash',1.0),(5,1.8,'boom',1.0),(6,0.0,'boom',1.2),(6,0.1,'shimmer',.8),
 (7,0.3,'heart',.8),(7,1.2,'heart',.9),(8,0.2,'rumble',.7),(8,0.4,'riser',.6),(9,0.0,'ring',1.0),(9,0.2,'whoosh2',.7),(10,0.0,'boom',1.1),(10,0.1,'shimmer',.8),(11,0.4,'pop',.6),
 (12,0.4,'ring',1.0),(12,0.5,'riser',.6),(12,1.2,'boomS',.9),(13,0.3,'clink',.7),(13,0.6,'clink',.7),(13,1.3,'womp',.7),(14,0.2,'whoosh2',.9),(14,0.8,'boom',1.4),(14,0.8,'splash',1.2),(14,1.1,'splash',.9),
 (15,0.5,'boomS',.9),(15,0.6,'splash',.6),(16,0.2,'whoosh2',1.0),(16,0.4,'ring',.8),(16,1.3,'boom',1.0),(17,0.45,'whoosh',.8),(17,0.5,'pop',1.2),(17,0.5,'boomS',.9),(18,0.0,'boom',.9),(18,0.6,'womp',.7),
 (19,0.3,'heart',.9),(19,1.2,'heart',.9),(19,0.2,'rumble',.6),(20,0.2,'clink',.9),(20,0.6,'clink',.9),(20,1.0,'clink',.9),(21,0.3,'pop',.8),(22,0.4,'shimmer',.5),(23,0.4,'whoosh',.5),
 (24,0.5,'whoosh',.6),(24,1.0,'pop',1.0),(24,1.1,'shimmer',.9),(25,0.4,'splash',.6),(25,1.6,'womp',.4),(26,0.6,'bell',.4),(26,1.6,'bell',.4),(26,2.6,'bell',.4),(27,0.3,'shimmer',.6)]
ST=S7(LINES,SHOTS,scene,overlay,SFX,intro,IL,seed=311,Y={'KID','KID.',"KID...",'SAVE','SAFE.','WARM.','SAVIOUR...','SURVIVE?','SCARF','SCARF.','SCARF...','BANSHEE.','BANSHEE','SHIVERING.','FREEZING.','RED'},
      R={'GASHADOKURO','GASHADOKURO.','GIANT',"GIANT'S",'SKELETON','NIGHTMARE...','TEETH.','TEETH','CLACK.','HUNTS'},B={'11:47','RIVER','RIVER.','NIGHT.','REEDS.','MIDNIGHT.'},minD=MIN,intro_caps=INTRO_CAPS)
if __name__=='__main__':
    ts=[0.5,2.5,5.6]+[ST.L[i]+ST.D[i]*0.55 for i in range(len(LINES))]
    sheet(ST,ts,'q_storyU.jpg',cols=8); print(round(ST.END,1))
