from gen6 import *
from fx6 import *
from eng7 import S7, sheet
from shots import shade, closeup, reaction, sticker, river_night, water_anim, fireflies
from dualwheel import card, frame as dwframe, A, spin_pos_n, BCY, RCY, BLAB, RLAB
import rig as R, rigdemo as RD, rar as RR, intro6 as I6, sprites7 as M7, sprites6 as SP, chars2 as C2
import numpy as np
I6.ART.update({'wolf':M7.werewolf,'horse':M7.horseman,'ban':M7.banshee,'gasha':M7.gashadokuro,'moth':M7.mothman,'wen':M7.wendigo})
# Grim Reaper (GODLY) vs Kappa (EPIC) at the river. STRONG LOSS: the Kappa is beaten.
# Surprise: the kid offers the Reaper hot cocoa; nobody has ever offered him anything. It pours out through his ribs,
# he flips the kid's hourglass (all the sand back), refills the Kappa's head and waves goodbye. Standalone: calm ending, no twist.
# Experiment: FASTER wheel intro (3.3 s instead of 5 s; story starts at 4.6 s).
REDS=[('wolf','WEREWOLF'),('silbon','EL SILBON'),('horse','HEADLESS HORSEMAN'),('krampus','KRAMPUS'),('moth','MOTHMAN'),('wen','WENDIGO'),('chupa','CHUPACABRA'),('reaper','GRIM REAPER'),('ban','BANSHEE'),('gasha','GASHADOKURO')]
BLUES=[('mum','MUM'),('roomba','ROOMBA'),('kappa','KAPPA'),('keys','THE KEYS'),('ban','BANSHEE'),('dad','DAD'),('silbon','EL SILBON'),('krampus','KRAMPUS'),('shuck','BLACK SHUCK'),('static','STATIC MAN')]
RT,BT=7,2
RC=[card(shade(I6.ART[k]()),n,i+1,(255,80,80),(255,80,80)) for i,(k,n) in enumerate(REDS)]
BC=[card(shade(I6.ART[k]()),n,i+11,(90,150,255),(90,150,255)) for i,(k,n) in enumerate(BLUES)]
TZ=1.3; RLAND=(1.35,2.9); BLAND=(1.45,3.6); IL=4.6
GK=17  # the big scythe hit (teaser source)
def teaser(t):
    lt0=1.0+t*0.45; li=GK
    frm=scene(li,lt0,ST.D[li],ST.L[li]+lt0)
    frm=safe_shift(frm); overlay(li,lt0,ST.D[li],ST.L[li]+lt0,frm,False)
    d=ImageDraw.Draw(frm,'RGBA'); pop=0.85+0.15*sm(clamp(t/0.12))
    for k,(txt,col) in enumerate((("CAN A KAPPA STOP",(255,255,255)),("THE GRIM REAPER?",(255,214,60)))):
        sz=int(104*pop)
        while d.textlength(txt,font=A(sz))>860: sz-=2
        d.text((W/2,1170+k*120),txt,font=A(sz),fill=col,anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
    if t<0.08: frm=flash(frm,1-t/0.08)
    return frm
def intro(t):
    if t<TZ: return teaser(t)
    frm=dwframe(t,BC,RC,BT,RT,BLAND,RLAND,"13 - KAPPA","8 - GRIM REAPER")
    if t<TZ+0.12: frm=flash(frm,1-(t-TZ)/0.12)
    if t>=RLAND[1] and t-RLAND[1]<2.6: frm=RR.rarity_fx(frm,'GODLY',t-RLAND[1],cy=RCY,seed=2,lab_y=RLAB)
    if t>=BLAND[1] and t-BLAND[1]<2.6: frm=RR.rarity_fx(frm,'EPIC',t-BLAND[1],cy=BCY,seed=3,lab_y=BLAB)
    return frm
def intro_events():
    ev=[('whoosh2',0.15,.9),('boom',0.44,1.3),('splash',0.46,1.0),('pop',0.05,.6),('whoosh',TZ-0.05,.8)]
    for (a,b),n,T in ((RLAND,len(RC),RT),(BLAND,len(BC),BT)):
        last=0
        for k in range(int((b-a)*30)):
            tt=a+k/30; p=spin_pos_n(tt,a,b,T,n)
            if int(p)>last: last=int(p); ev.append(('tick',tt,.45))
    for nm,off,g in RR.RSFX['GODLY']: ev.append((nm,RLAND[1]+off,g))
    for nm,off,g in RR.RSFX['EPIC']: ev.append((nm,BLAND[1]+off,g))
    ev+=[('riser',IL-0.9,.6),('boom',IL-0.05,1.0)]
    return ev
INTRO_CAPS=[(TZ+0.1,2.6,"Red wheel: the nightmare..."),(2.6,3.7,"Blue wheel: the saviour..."),(3.7,IL,"Can the kid survive?")]
INTRO_MOODS=[(0.0,'fight'),(TZ,'tense'),(2.9,'ominous'),(3.6,'fight')]
LINES=[('calm',"Saturday night. Nearly ten o'clock."),                 #0 clock
('calm',"The kid is night fishing by the river."),                     #1
('tense',"Keep watching. Nobody will guess how tonight ends."),        #2 open loop (no hint)
('ominous',"Then frost creeps across the river."),   #3
('ominous',"The kid's breath turns to mist."),                         #4 react
('ominous',"A dark shape glides over the river..."),                   #5
('ominous',"The Grim Reaper."),                                        #6 close
('tense',"He holds up an hourglass. Nearly empty."),        #7
('tense',"He raises his scythe toward the kid..."),                    #8
('ominous',"Then the river bubbles. Something pops up!"),              #9 react
('fight',"The Kappa. Here to save the kid."),                          #10 close
('whimsical',"He waves hello. The Reaper doesn't wave back."),        #11
('fight',"Round one. The Kappa fires a jet of water!"),                #12
('chaos',"The Reaper freezes it solid. It shatters."),                 #13
('fight',"Round two. A spinning shell attack!"),       #14
('chaos',"One swipe sends him skipping across the river."),            #15
('fight',"Final round. The Kappa spins up a giant whirlpool..."),      #16
('chaos',"The Reaper swings his scythe. One mighty blow!"),            #17 GK
('chaos',"The Kappa's head water spills. He's out."),         #18
('tense',"The Reaper glides toward the kid..."),                       #19
('tense',"The kid can't run. His legs won't move."),                   #20 react
('tense',"So he tries the only thing he can."),                #21
('whimsical',"He holds out his flask. \"Want some hot cocoa?\""),      #22
('whimsical',"The Reaper stops. Nobody ever offers him anything."),#23 close
('whimsical',"He sips. It pours straight out through his ribs."),#24
('warm',"He looks at his hourglass... and flips it over."),            #25 insert
('warm',"The sand is all back. Plenty of time."),         #26 insert
('warm',"He fills the Kappa's head with river water."),     #27
('warm',"The Kappa waves. This time, the Reaper waves back."),         #28
('calm',"He glides away into the mist. The frost melts."),             #29
('calm',"The kid and the Kappa share the last of the cocoa. Safe.")]   #30 end
SHOTS=['insert','wide','wide','wide','react','wide','close','wide','wide','react','close','wide']+['wide']*8+['react','wide','wide','close','wide','insert','insert','wide','wide','wide','end']
MIN={5:3.0,7:3.2,12:3.2,13:3.2,14:3.4,15:3.4,16:3.6,17:3.8,18:3.2,22:3.4,23:3.4,24:3.8,25:3.4,26:3.4,27:3.4,28:3.4,30:4.6}
HP=[(100,100)]*12+[(93,100),(93,92),(86,92),(86,55),(80,55),(80,6),(80,0)]+[(80,0)]*12
RX,RB,RS=300,1395,0.78; PX,PB,PS=570,1470,0.42; KX,KB,KS=830,1480,0.55; DX,DB=600,1585
def rp(P,t,item='scythe'):
    P=dict(P)
    if item: P['item']=item
    return shade(R.render('reaper',P,t))
def reap(im,x,base,t,P=None,item='scythe',face=1,a=1.0,s=RS,rot=0):
    sp=rp(P or R.idle(t),t,item)
    if a<1: sp.putalpha(sp.getchannel('A').point(lambda v:int(v*a)))
    halo(im,x,base-560*s,int(300*s),(140,255,170),int(40*a))
    RD.place(im,sp,x,base+8*math.sin(t*2.2),s,face=face,rot=rot)
K_=lambda water=True,sad=False: S_('kx'+str(water)+str(sad),lambda:shade(SP.kappa(420,640,water,sad)))
def kap(im,x,base,t,s=PS,rot=0,a=1.0,water=True,sad=False,dy=0):
    sp=K_(water,sad); w=int(sp.width*s); h=int(sp.height*s); p=sp.resize((w,h),Image.LANCZOS)
    if rot: p=p.rotate(rot,expand=True,resample=Image.BICUBIC)
    if a<1: p.putalpha(p.getchannel('A').point(lambda v:int(v*a)))
    im.alpha_composite(p,(int(x-p.width/2),int(base-h/2-p.height/2+dy)))
KIDS=lambda e: S_('kidX'+e,lambda:shade(kidA(e)))
def kid(im,t,x=KX,base=KB,s=KS,e='calm',shake=0,dy=0):
    put(im,KIDS(e),x+math.sin(t*50)*shake,base,s,dy=dy)
def flask(im,x,y,s=1.0,rot=0,steam=True,t=0):
    c=Image.new('RGBA',(int(80*s)+40,int(170*s)+40),(0,0,0,0)); d=ImageDraw.Draw(c); o=20
    d.rounded_rectangle([o,o+30*s,o+80*s,o+170*s],int(14*s),fill=(200,40,50,255),outline=(20,16,30,255),width=5)
    d.rectangle([o+10*s,o,o+70*s,o+34*s],fill=(220,220,230,255),outline=(20,16,30,255),width=5)
    d.rectangle([o,o+80*s,o+80*s,o+100*s],fill=(240,230,200,255))
    if rot: c=c.rotate(rot,expand=True,resample=Image.BICUBIC)
    im.alpha_composite(c,(int(x-c.width/2),int(y-c.height/2)))
    if steam:
        d=ImageDraw.Draw(im,'RGBA')
        for q in range(3):
            e=((t*0.7+q/3)%1); px=x+18*math.sin(t*3+q*2); py=y-100*s-e*140*s
            d.ellipse([px-14*s,py-14*s,px+14*s,py+14*s],fill=(240,240,250,int(150*math.sin(math.pi*e))))
def rod(im,x,base,t,frozen=0.0):
    d=ImageDraw.Draw(im,'RGBA'); hx,hy=x-80,base-150; tx,ty=x-330,base-560
    d.line([(hx+30,hy+40),(tx,ty)],fill=(90,60,36,255),width=10)
    lc=(int(lerp(220,255,frozen)),int(lerp(220,255,frozen)),255,255)
    d.line([(tx,ty),(tx-30,1330+6*math.sin(t*2))],fill=lc,width=4 if frozen<0.5 else 7)
    d.ellipse([tx-44,1322,tx-16,1340],fill=(255,80,80,255))
FROSTL=lambda: S_('frostL',lambda:_frost())
def _frost():
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay,'RGBA'); r=random.Random(4)
    for k in range(70):
        x=r.uniform(0,W); y=r.uniform(1010,1410); L=r.uniform(30,110)
        for a in range(3):
            ang=a*math.pi/3+r.uniform(0,.4); d.line([(x-math.cos(ang)*L/2,y-math.sin(ang)*L*0.25),(x+math.cos(ang)*L/2,y+math.sin(ang)*L*0.25)],fill=(225,240,255,170),width=3)
    d.rectangle([0,1000,W,1420],fill=(170,210,255,50))
    return lay
def frost(im,k,left=None):
    if k<=0: return im
    im=TNT(im,(120,170,255),0.16*k); l=FROSTL().copy()
    if left is not None:
        m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rectangle([0,0,int(left),H],fill=255); m=m.filter(ImageFilter.GaussianBlur(40))
        l.putalpha(Image.fromarray((np.asarray(l.getchannel('A')).astype(float)*np.asarray(m)/255*k).astype(np.uint8)))
    else: l.putalpha(l.getchannel('A').point(lambda v:int(v*k)))
    im.alpha_composite(l); return im
def BG(t,fk=0.0,left=None,mist=0.0):
    im=river_night(); water_anim(im,t); fireflies(im,t)
    im=frost(im,fk,left)
    if mist>0: haze(im,t,1080,1460,(200,220,240),int(70*mist),n=5,seed=2)
    return im
def hourglass(top,s=1.0,glow=0.0,flow=True,t=0):
    w,h=int(300*s),int(460*s); c=Image.new('RGBA',(w+80,h+80),(0,0,0,0)); d=ImageDraw.Draw(c,'RGBA'); o=40
    cx=o+w/2; y0,y1=o+40*s,o+h-40*s; ym=(y0+y1)/2
    if glow>0: halo(c,cx,ym,int(w*0.9),(140,255,170),int(120*glow))
    d.polygon([(o+30*s,y0),(o+w-30*s,y0),(cx+12*s,ym),(cx-12*s,ym)],fill=(200,230,255,90),outline=(230,240,255,255))
    d.polygon([(o+30*s,y1),(o+w-30*s,y1),(cx+12*s,ym),(cx-12*s,ym)],fill=(200,230,255,90),outline=(230,240,255,255))
    sand=(240,200,90,255)
    if top>0.01:
        ty=lerp(ym-6*s,y0+6*s,top); hw=lerp(12*s,(w/2-36*s),(ym-ty)/(ym-y0))
        d.polygon([(cx-hw,ty),(cx+hw,ty),(cx+10*s,ym-4*s),(cx-10*s,ym-4*s)],fill=sand)
    bot=1-top; by=lerp(y1-4*s,ym+30*s,bot*0.9); d.polygon([(o+34*s,y1-4*s),(o+w-34*s,y1-4*s),(cx,by)],fill=sand)
    if flow and top>0.01: d.line([(cx,ym),(cx,y1-10*s)],fill=sand,width=max(2,int(5*s)))
    for yy in (o,o+h-40*s): d.rounded_rectangle([o,yy,o+w,yy+40*s],int(10*s),fill=(110,70,40,255),outline=(40,24,14,255),width=4)
    for xx in (o+12*s,o+w-30*s): d.rectangle([xx,o+30*s,xx+18*s,o+h-30*s],fill=(110,70,40,255),outline=(40,24,14,255),width=3)
    return c
def hg_insert(lt,t,part):
    bg=BG(t,0.6).convert('RGB').resize((W//6,H//6)).filter(ImageFilter.GaussianBlur(3)).resize((W,H)).convert('RGBA')
    bg.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,110)))
    if part==25:
        e=sm(clamp((lt-1.2)/0.7)); top=0.04 if e<0.5 else 0.96; rot=180*e
        hg=hourglass(top,1.6,glow=0.6*e,flow=e<0.05 or e>0.99,t=t)
    else:
        top=0.96-0.04*clamp(lt/3); rot=0; hg=hourglass(top,1.6,glow=0.6+0.3*math.sin(lt*3),t=t)
    if rot: hg=hg.rotate(rot,expand=True,resample=Image.BICUBIC)
    bg.alpha_composite(hg,(int(540-hg.width/2),int(860-hg.height/2)))
    # bony fingers holding the frame
    d=ImageDraw.Draw(bg,'RGBA')
    if part==26:
        stars_burst(bg,540,860,(lt*0.6)%1,n=10,col=(255,230,120))
    return cam(bg,lt,3.0,1.0,1.08,0.5,0.5).convert('RGB')
def clock(lt):
    frm=Image.new('RGBA',(W,H),(6,8,14,255)); halo(frm,540,900,520,(120,200,255),80); d=ImageDraw.Draw(frm)
    d.rounded_rectangle([250,420,830,1500],70,fill=(18,18,26,255),outline=(70,70,84,255),width=12); d.rounded_rectangle([280,470,800,1450],50,fill=(30,40,70,255))
    d.text((540,560),"Saturday, December 19",font=A(46),fill=(220,226,240),anchor='mm'); d.text((540,760),"9:58",font=A(int(230*(1+0.03*lt))),fill=(240,244,255),anchor='mm')
    d.rounded_rectangle([320,960,760,1080],24,fill=(50,62,96,255)); d.text((540,1020),"TEMPERATURE: -2°C",font=A(40),fill=(230,230,240),anchor='mm')
    # little fish + hook icon
    d.ellipse([440,1180,600,1260],fill=(90,160,220,255)); d.polygon([(600,1220),(660,1180),(660,1260)],fill=(90,160,220,255)); d.ellipse([465,1205,485,1225],fill=(20,20,30,255))
    return frm.convert('RGB')
def jet(im,x0,y0,x1,y1,e,col=(120,190,255),w=1.0,ice=0.0):
    d=ImageDraw.Draw(im,'RGBA'); xe,ye=lerp(x0,x1,e),lerp(y0,y1,e)
    c=tuple(int(lerp(a,b,ice)) for a,b in zip(col,(235,245,255)))
    halo(im,(x0+xe)/2,(y0+ye)/2,int(200*w),c,90)
    d.line([(x0,y0),(xe,ye)],fill=c+(220,),width=int(46*w)); d.line([(x0,y0),(xe,ye)],fill=(255,255,255,230),width=int(14*w))
    r=random.Random(int(e*40))
    for q in range(10): px=lerp(x0,xe,r.random()); py=lerp(y0,ye,r.random())+r.uniform(-40,40); s=r.uniform(6,14); d.ellipse([px-s,py-s,px+s,py+s],fill=c+(200,))
def splash_ring(im,x,y,e,w=160):
    if 0<e<1:
        d=ImageDraw.Draw(im,'RGBA'); r=w*(0.4+e); d.ellipse([x-r,y-r*0.25,x+r,y+r*0.25],outline=(220,235,255,int(220*(1-e))),width=6)
        for q in range(8):
            a=math.pi*(0.1+0.8*q/7); v=120*e; d.ellipse([x+math.cos(a)*v*1.4-8,y-math.sin(a)*v*1.6+260*e*e-8,x+math.cos(a)*v*1.4+8,y-math.sin(a)*v*1.6+260*e*e+8],fill=(170,210,255,int(230*(1-e))))
def whirl(im,x,y,lt,k=1.0):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(6):
        r=(40+q*55)*k; a0=(lt*300*(1+q*0.15))%360
        d.arc([x-r*1.6,y-r*0.45,x+r*1.6,y+r*0.45],a0,a0+220,fill=(190,225,255,int(220-q*25)),width=8)
def drips(im,x0,y0,x1,y1,lt,col=(140,200,255),n=6):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*1.4+q/n)%1); px=lerp(x0,x1,e)+8*math.sin(q); py=lerp(y0,y1,e*e)
        d.ellipse([px-9,py-12,px+9,py+12],fill=col+(int(240*(1-e*0.5)),))
def hearts(im,x,y,lt,n=5):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*0.6+q/n)%1); px=x+(q-n/2)*50+20*math.sin(lt*3+q); py=y-e*260; s=18+10*e; al=int(255*math.sin(math.pi*e))
        d.ellipse([px-s,py-s,px,py],fill=(255,90,120,al)); d.ellipse([px,py-s,px+s,py],fill=(255,90,120,al)); d.polygon([(px-s,py-s/2),(px+s,py-s/2),(px,py+s)],fill=(255,90,120,al))
def wavelines(im,x,y,lt,a=230):
    d=ImageDraw.Draw(im,'RGBA')
    for sg in (-1,1):
        for q in range(2): r=40+q*30; d.arc([x-r,y-r,x+r,y+r],(-60 if sg>0 else 200)+20*math.sin(lt*10),(-20 if sg>0 else 240)+20*math.sin(lt*10),fill=(255,255,255,a),width=6)
def bang(im,x,y,lt,ch="!"):
    d=ImageDraw.Draw(im,'RGBA'); s=1+0.08*math.sin(lt*6)
    d.ellipse([x-55*s,y-55*s,x+55*s,y+55*s],fill=(255,230,90,255),outline=(0,0,0,255),width=6); d.text((x,y),ch,font=A(int(84*s)),fill=(30,20,10),anchor='mm')
def scene(li,lt0,ld,t):
    HITS={12:[1.1],13:[0.9],14:[1.4],15:[0.8],17:[1.2]}
    hs=HITS.get(li,[]); lt=remap(lt0,hs); fx,fy,z0,z1=0.5,0.62,1.0,1.06
    if li==0: return clock(lt),True
    if li==4:
        f=reaction(BG(t,0.6),KIDS('scared'),lt,shake=4); f=f.convert('RGBA'); d=ImageDraw.Draw(f,'RGBA')
        for q in range(3):
            e=((lt*0.8+q/3)%1); d.ellipse([560+e*160-40-30*e,1180-e*120-30-20*e,560+e*160+40+30*e,1180-e*120+30+20*e],fill=(235,240,255,int(170*(1-e))))
        return f.convert('RGB'),True
    if li==6:
        fh=shade(C2.reaper()).crop((0,0,420,470)); return closeup(BG(t,0.8),fh,None,lt,col=(140,255,170)),True
    if li==9:
        f=reaction(BG(t,0.8),KIDS('shock'),lt,shake=7).convert('RGBA'); d=ImageDraw.Draw(f,'RGBA')
        for q in range(7): e=((lt*1.2+q/7)%1); x=200+q*110; d.ellipse([x-16-10*e,1650-e*200-16-10*e,x+16+10*e,1650-e*200+16+10*e],outline=(200,230,255,int(230*(1-e))),width=5)
        return f.convert('RGB'),True
    if li==10:
        fh=K_().crop((0,0,420,330)); return closeup(BG(t,0.8),fh,None,lt,col=(120,230,140)),True
    if li==20:
        f=reaction(BG(t,0.9,mist=0.6),KIDS('scared'),lt,shake=8); return f,True
    if li==23:
        fh=shade(C2.reaper()).crop((0,0,420,470)); f=closeup(BG(t,0.9),fh,None,lt,col=(255,200,120)).convert('RGBA'); bang(f,800,620,lt,"?")
        return f.convert('RGB'),True
    if li in (25,26): return hg_insert(lt,t,li),True
    # ---- wide river shots
    fk={1:0,2:0,3:sm(clamp(lt/ld)),29:1-sm(clamp(lt/ld)),30:0}.get(li,1.0)
    left=lerp(0,W+200,sm(clamp(lt/(ld*0.9)))) if li==3 else None
    mist=1.0 if 5<=li<=28 else (1-sm(clamp(lt/ld)) if li==29 else 0.0)
    im=BG(t,fk,left,mist); d=ImageDraw.Draw(im,'RGBA')
    showr=5<=li<=29; rx,rb,rP,ritem,rface,ra,rrot=RX,RB,None,'scythe',1,1.0,0
    showp=li>=11; px,pb,prot,pwater,psad,pa,pdy=PX,PB,0,True,False,1.0,0
    ke,kshake,kdy=('calm' if li<3 else 'scared'),0,0; showrod=li<=8; fl=('ground',None)  # flask state
    if li==1:
        z0,z1,fx,fy=1.15,1.0,0.6,0.62
    elif li==2:
        z0,z1,fx,fy=1.0,1.18,0.68,0.66
    elif li==3:
        z0,z1,fx,fy=1.0,1.1,0.5,0.62; ke='calm' if lt<1.4 else 'scared'
    elif li==5:
        p=sm(clamp(lt/(ld*0.8))); rx=lerp(-160,RX,p); ra=clamp(lt/1.0); kshake=3; z0,z1,fx,fy=1.0,1.1,0.4,0.62
        if p<1: speedlines(im,t,rx,RB-400,n=8,a=60)
    elif li==7:
        z0,z1,fx,fy=1.05,1.25,0.4,0.58; kshake=2
        rP=dict(R.idle(t)); rP['rsh']=105; rP['rel']=-25; ritem=None
        hg=hourglass(0.05,0.55,glow=0.8,t=t); im.alpha_composite(hg,(int(RX+215-hg.width/2),int(RB-560-hg.height/2)))
    elif li==8:
        p=clamp(lt/ld); rP=R.overhead(0.9*sm(p)); rx=lerp(RX,RX+60,p); kshake=4; z0,z1,fx,fy=1.0,1.14,0.6,0.62
        if lt>1.0: halo(im,rx,RB-700,int(200),(140,255,170),int(80*sm(clamp((lt-1.0)/1.0))))
    elif li==11:
        z0,z1,fx,fy=1.0,1.1,0.5,0.62; pdy=-abs(math.sin(t*6))*12; ke='shock'; wavelines(im,PX+70,PB-260,lt)
    elif li==12:
        z0,z1,fx,fy=1.0,1.08,0.45,0.62
        if 0.6<lt<1.8: jet(im,PX-80,PB-200,RX+60,RB-420,clamp((lt-0.6)/0.5),w=1.0)
        if lt>1.1: rP=dict(R.idle(t)); rP['lean']=-5
    elif li==13:
        z0,z1,fx,fy=1.0,1.08,0.45,0.62; rP=dict(R.idle(t)); rP['rsh']=60; rP['rel']=-30
        if lt<0.9: jet(im,PX-80,PB-200,RX+60,RB-420,1.0,w=1.0,ice=clamp(lt/0.9))
        else:
            e=clamp((lt-0.9)/1.2); debris(im,(PX+RX)/2,(PB+RB)/2-310,e,seed=13,n=30,col=(225,240,255)); shock_ring(im,(PX+RX)/2,(PB+RB)/2-310,clamp((lt-0.9)/0.6),col=(225,240,255),rmax=420)
    elif li==14:
        z0,z1,fx,fy=1.0,1.1,0.45,0.62
        sp_=lt*900; e=sm(clamp((lt-0.4)/1.0)); px=lerp(PX,RX+120,e); prot=sp_; pb=PB-30
        if lt>0.4 and e<1: afterimage(im,K_().resize((170,260)),[(lerp(PX,px,q/4),pb-130) for q in range(1,4)],70); speedlines(im,t,px,pb-150,n=10,a=100)
        if lt>1.4: e2=clamp((lt-1.4)/0.6); px=lerp(RX+120,PX-40,sm(e2)); rP=dict(R.idle(t)); rP['lean']=-8
    elif li==15:
        z0,z1,fx,fy=1.0,1.06,0.5,0.6; rP=R.throw(clamp(lt/0.8)*1.2 if lt<0.8 else 1.2+(lt-0.8)) if True else None
        if lt<0.8: px=RX+150; pb=PB-40
        else:
            e=clamp((lt-0.8)/(ld-1.2)); hops=[(RX+150,PB-40),(480,1300),(640,1260),(780,1240),(900,1235)]
            seg=min(3,int(e*4)); u=e*4-seg; (ax,ay),(bx,by)=hops[seg],hops[seg+1]; px=lerp(ax,bx,u); pb=lerp(ay,by,u)-160*math.sin(math.pi*u)*(1-seg*0.2)
            prot=e*720; pdy=0
            for k2 in range(1,seg+1): splash_ring(im,hops[k2][0],hops[k2][1],clamp(u+(seg-k2)) if k2==seg else 0.99,w=110)
            if lt>ld-0.4: px,pb=900,1235
        ps_=PS*(1-0.3*clamp((lt-0.8)/(ld-1.2)))
    elif li==16:
        z0,z1,fx,fy=1.0,1.15,0.4,0.62; whirl(im,RX,RB-20,lt,k=0.4+0.8*sm(clamp(lt/2.0))); aura(im,PX,PB-150,int(170),t,(120,200,255),k=sm(clamp(lt/1.5)))
        rP=dict(R.idle(t)); rP['sway']=20*math.sin(t*5); rP['lean']=6*math.sin(t*3)
        if lt>0.5: speedlines(im,t,RX,RB-300,n=8,a=70)
    elif li==17:
        z0,z1,fx,fy=1.0,1.06,0.45,0.62
        rP=R.overhead(clamp(lt/1.0)) if lt<1.0 else R.overhead(1+(lt-1.0)/0.25*0.25 if lt<1.25 else 1.25+min(0.5,(lt-1.25)))
        rx=lerp(RX,RX+90,sm(clamp(lt/1.0)))
        if lt<1.2: whirl(im,RX,RB-20,lt,k=1.2*(1-clamp(lt/1.2))); aura(im,rx,RB-700,int(180),t,(140,255,170),k=sm(clamp(lt/1.2)))
        else:
            e=clamp((lt-1.2)/0.8); px=lerp(PX,DX,e); pb=lerp(PB,DB,e)-320*math.sin(math.pi*e); prot=-450*sm(e); pwater=e<0.15; psad=e>0.3
            if e<1: speedlines(im,t,px,pb-120,n=14,a=130); afterimage(im,K_().resize((170,260)),[(lerp(PX,px,q/5),lerp(PB,pb,q/5)-130) for q in range(1,5)],80)
            shock_ring(im,PX-30,PB-200,clamp((lt-1.2)/0.6),rmax=700,col=(200,255,210)); debris(im,PX,PB-60,clamp((lt-1.2)/1.2),seed=17,n=24,col=(60,90,60)); ground_crack(im,PX,PB+20,clamp((lt-1.2)/0.4),seed=18)
            drips(im,px,pb-200,px+140,pb+60,lt,n=8)
    elif li==18:
        z0,z1,fx,fy=1.1,1.3,0.56,0.68; px,pb,prot,pwater,psad=DX,DB,-90,False,True; ke='shock'
        d.ellipse([DX+40,DB-30,DX+260,DB+20],fill=(120,180,255,170))
        stars_burst(im,DX,DB-200,(lt*0.8)%1,n=6)
    elif 19<=li<=28:
        px,pb,prot,pwater,psad=DX,DB,-90,False,True
        if li==19:
            p=sm(clamp(lt/(ld*0.85))); rx=lerp(RX,520,p); rP=R.walk(t,0.6,0.3) if p<1 else R.idle(t); z0,z1,fx,fy=1.0,1.15,0.62,0.62; kshake=4
        else: rx=520
        if li==21:
            ke='determined'; fl=('hold',(KX-70,KB-140)) if lt>1.0 else ('ground',None); z0,z1,fx,fy=1.05,1.2,0.7,0.64
        if li==22:
            ke='determined'; e=sm(clamp(lt/0.8)); fl=('hold',(lerp(KX-70,KX-170,e),lerp(KB-140,KB-250,e))); z0,z1,fx,fy=1.0,1.1,0.6,0.62
            rP=dict(R.idle(t)); rP['head']=-8*sm(clamp((lt-1.2)/0.6))
        if li==24:
            ke='calm'; fl=('none',None); rP=dict(R.idle(t)); ritem='scythe'; z0,z1,fx,fy=1.1,1.25,0.48,0.56
            pour=True
            if False:
                e=clamp((lt-0.6)/0.3); dd=ImageDraw.Draw(im,'RGBA'); y0=RB-470; y1=lerp(y0,RB,e)
                for q in range(3): dd.line([(rx-10+q*12,y0),(rx-14+q*12+6*math.sin(t*20+q),y1)],fill=(190,120,60,240),width=9)
                if e>=1: dd.ellipse([rx-90,RB-14,rx+90,RB+16],fill=(120,70,40,200)); splash_ring(im,rx,RB,(lt*1.5)%1,w=70)
        if li==27:
            ke='calm'; fl=('none',None); rx=lerp(520,470,sm(clamp(lt/1.0))); rP=dict(R.idle(t)); rP['rsh']=70; rP['rel']=-10; rP['lean']=8; ritem=None
            if 0.6<lt<2.2: drips(im,DX+40,DB-260,DX+90,DB-60,lt,n=6)
            if lt>2.0: pwater=True; psad=False; stars_burst(im,DX+90,DB-60,clamp((lt-2.0)/1.0),n=10,col=(150,220,255))
            z0,z1,fx,fy=1.05,1.2,0.5,0.66
        if li==28:
            ke='calm'; fl=('none',None); rx=470; ritem=None; rP=R.wave(t); px,pb,prot,pwater,psad=660,PB+10,8*math.sin(t*9),True,False
            wavelines(im,560,RB-760,lt); wavelines(im,660,PB-300,lt+0.3); hearts(im,560,RB-800,lt,n=3)
            z0,z1,fx,fy=1.0,1.08,0.5,0.62
        if li in (25,26,23): fl=('none',None)
        if li==20: ke='scared'
        if li==19: ke='scared'
    elif li==29:
        ke='calm'; fl=('none',None); p=sm(clamp(lt/(ld*0.9))); rx=lerp(470,120,p); rb=lerp(RB,RB-60,p); rface=-1; ra=1-clamp((lt-ld*0.5)/(ld*0.45)); ritem='scythe'; rP=R.wave(t)
        px,pb,pwater=660,PB+10,True; z0,z1,fx,fy=1.0,1.05,0.45,0.62
    elif li==30:
        ke='calm'; fl=('steam',(745,KB-90)); px,pb=640,PB+10; kshake=0; showr=False; z0,z1,fx,fy=1.0,1.16,0.62,0.64
        hearts(im,700,1100,lt,n=4)
    # ---- draw
    if showr and ra>0: reap(im,rx,rb,t,rP,ritem,face=rface,a=ra,rot=rrot)
    if li==24:
        flask(im,rx+58,RB-540,0.7,rot=60,steam=False)
        if lt>0.6:
            e=clamp((lt-0.6)/0.3); dd=ImageDraw.Draw(im,'RGBA'); y0=RB-330; y1=lerp(y0,RB,e)
            for q in range(3): dd.line([(rx-10+q*12,y0),(rx-14+q*12+6*math.sin(t*20+q),y1)],fill=(190,120,60,240),width=9)
            if e>=1: dd.ellipse([rx-90,RB-14,rx+90,RB+16],fill=(150,90,45,220)); splash_ring(im,rx,RB,(lt*1.5)%1,w=70)
    if li in (12,13,15,17): z0=z1=punch(lt0,hs,0.13)
    if showp:
        sc=PS*(1-0.3*clamp((lt-0.8)/(ld-1.2))) if li==15 else PS
        kap(im,px,pb,t,sc,rot=prot,water=pwater,sad=psad,dy=pdy)
        if li==18 or (li==17 and lt>1.6):
            dd=ImageDraw.Draw(im,'RGBA'); dd.text((px,pb-200),"x  x",font=A(40),fill=(255,255,255,200),anchor='mm') if False else None
    if li>=1:
        if showrod: rod(im,KX,KB,t,frozen=1.0 if li>3 else (clamp(lt/ld) if li==3 else 0.0))
        kid(im,t,KX,KB,KS,ke,shake=kshake)
        if fl[0]=='ground': flask(im,KX+120,KB-60,0.6,t=t,steam=li<5)
        elif fl[0] in ('hold','steam'): flask(im,fl[1][0],fl[1][1],0.7,t=t,steam=True)
    if li==30:
        dd=ImageDraw.Draw(im,'RGBA'); dd.ellipse([700,KB-200,740,KB-170],fill=(120,70,40,255),outline=(20,16,30,255),width=3)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    hp={12:(RX+60,RB-420),13:((PX+RX)/2,(PB+RB)/2-310),14:(RX+150,RB-200),15:(RX+150,PB-120),17:(PX-20,PB-180)}
    for h in hs: frm=hit(frm,lt0,h,*hp[li],seed=li+int(h*10),big=1.6 if li==17 else 0.9)
    if li==9: pass
    if li==12: frm=sticker(frm,"SPLOOSH!",560,800,lt0-1.1,seed=12,col=(120,190,255),size=0.85)
    if li==13: frm=sticker(frm,"KRSSH!",420,800,lt0-0.9,seed=13,col=(225,240,255),size=0.85)
    if li==14: frm=sticker(frm,"WHIRRR!",560,800,lt-0.3,seed=14,col=(120,230,140),size=0.8)
    if li==15: frm=sticker(frm,"PLIP! PLIP!",620,820,lt-1.0,seed=15,col=(120,190,255),size=0.8)
    if li==16: frm=sticker(frm,"WHOOOSH!",520,800,lt-0.8,seed=16,col=(120,190,255),size=0.8)
    if li==17: frm=sticker(frm,"WHAM!",460,780,lt0-1.2,seed=17,col=(255,110,90),size=1.0)
    if li==18: frm=sticker(frm,"DRIP...",560,880,lt-0.4,seed=18,col=(150,210,255),size=0.75)
    if li==24: frm=sticker(frm,"GLUG GLUG!",640,760,lt-0.7,seed=24,col=(230,170,110),size=0.8)
    return frm
def shock_ring(im,x,y,e,col=(255,240,200),rmax=520):
    if 0<e<1:
        d=ImageDraw.Draw(im,'RGBA'); r=rmax*e; d.ellipse([x-r,y-r*0.6,x+r,y+r*0.6],outline=col+(int(230*(1-e)),),width=int(18*(1-e))+2)
def overlay(li,lt,ld,t,frm,full):
    if 12<=li<=18 and not full:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"GRIM REAPER","KAPPA",dl,dr)
    pills={12:("HYDRO CANNON",(60,110,200)),13:("DEEP FREEZE",(170,40,40)),14:("TURBO SHELL",(60,110,200)),15:("SOUL SWIPE",(170,40,40)),16:("RIVER VORTEX",(60,110,200)),17:("FINAL HARVEST",(170,40,40))}
    if li in pills and not full: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
SFX=[(0,0.2,'beep',.5),(1,0.4,'splash',.3),(1,1.4,'shimmer',.3),(2,0.2,'pop',.7),(2,0.5,'shimmer',.6),(3,0.3,'clink',.6),(3,1.0,'crack',.5),(3,1.6,'clink',.6),(3,2.2,'crack',.5),
 (4,0.1,'heart',.8),(4,0.9,'heart',.8),(5,0.2,'whoosh2',.8),(5,0.8,'rumble',.7),(5,1.8,'boomS',.6),(6,0.0,'boom',1.2),(6,0.1,'shimmer',.8),
 (7,0.3,'shimmer',.6),(7,1.0,'heart',.9),(7,1.8,'heart',.9),(8,0.3,'riser',.7),(8,0.4,'whoosh',.5),(9,0.0,'splash',1.0),(9,0.3,'pop',.6),(9,0.6,'pop',.6),(9,0.9,'pop',.6),
 (10,0.0,'boom',1.1),(10,0.1,'splash',.8),(11,0.3,'pop',.6),(11,1.2,'womp',.6),
 (12,0.5,'riser',.5),(12,0.6,'splash',.9),(12,1.1,'boomS',.9),(12,1.1,'splash',.8),(13,0.2,'sizzle',.7),(13,0.9,'crack',1.1),(13,0.95,'clink',.9),(13,1.0,'boomS',.8),
 (14,0.2,'whoosh2',.9),(14,0.6,'whoosh',.7),(14,1.4,'boom',1.0),(15,0.5,'whoosh',.8),(15,0.8,'boomS',1.0),(15,1.3,'splash',.7),(15,1.8,'splash',.6),(15,2.3,'splash',.6),(15,2.8,'splash',.5),
 (16,0.1,'riser',.9),(16,0.4,'rumble',.8),(16,1.0,'splash',.6),(16,2.0,'whoosh2',.8),(17,0.3,'whoosh2',1.0),(17,1.2,'boom',1.4),(17,1.22,'crack',1.1),(17,1.4,'whoosh',.8),(17,2.0,'splash',.8),
 (18,0.0,'boomS',.9),(18,0.4,'splash',.4),(18,1.2,'womp',.6),(19,0.2,'heart',.8),(19,1.0,'heart',.8),(19,0.3,'rumble',.5),(20,0.2,'heart',.9),(20,1.0,'heart',.9),
 (21,0.4,'whoosh',.4),(21,1.0,'pop',.6),(22,0.4,'pop',.7),(22,1.2,'shimmer',.5),(23,0.3,'womp',.5),(23,1.0,'pop',.8),(24,0.4,'whoosh',.4),(24,0.7,'splash',.7),(24,1.2,'splash',.5),
 (25,0.4,'clink',.6),(25,1.2,'whoosh2',.7),(25,1.9,'shimmer',.9),(26,0.4,'shimmer',.7),(26,1.6,'bell',.5),(27,0.6,'splash',.4),(27,2.0,'shimmer',.9),(27,2.1,'pop',.7),
 (28,0.3,'pop',.6),(28,0.9,'bell',.5),(29,0.4,'whoosh',.4),(29,1.6,'shimmer',.5),(30,0.6,'bell',.4),(30,2.0,'bell',.3)]
ST=S7(LINES,SHOTS,scene,overlay,SFX,intro,IL,seed=523,
      Y={'KID','KID.',"KID'S",'SAVE','SAVIOUR...','SURVIVE?','KAPPA','KAPPA.',"KAPPA'S",'COCOA?"','COCOA.','SAFE.','WAVES','BACK.','TIME.','FLASK.','SAND'},
      R={'GRIM','REAPER.','REAPER','NIGHTMARE...','SCYTHE','HOURGLASS.','HOURGLASS...','BLOW!','EMPTY.','FREEZES','OUT.'},
      B={'NIGHT.','RIVER.','RIVER','WATER','WATER!','WATER.','FROST','MIST.','MIST','WHIRLPOOL...','RIBS.'},minD=MIN,intro_caps=INTRO_CAPS,fade=0.01)
if __name__=='__main__':
    print(round(ST.END,1),[round(x,1) for x in ST.L])
