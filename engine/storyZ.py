from gen6 import *
from fx6 import *
from eng7 import S7, sheet
from shots import shade, closeup, reaction, sticker, river_night, water_anim, fireflies
from dualwheel import card, frame as dwframe, A, spin_pos_n, BCY, RCY, BLAB, RLAB
from bg6 import fog
import rig as R, rar as RR, intro6 as I6, sprites7 as M7, family
import numpy as np
I6.ART.update({'wolf':M7.werewolf,'horse':M7.horseman,'ban':M7.banshee,'gasha':M7.gashadokuro,'moth':M7.mothman,'wen':M7.wendigo})
# Wendigo (EPIC) vs Dad (UNRANKED saviour) at the river campsite, winter night. Dad wins.
# Surprise: the beaten Wendigo was never after the kid - its tummy rumbles, it is just starving. The kid gives it a sausage,
# its icy eyes go warm, and they all toast marshmallows. Standalone: calm ending, no twist.
# Experiment: FAST SAVIOUR - Dad is on screen by ~11 s and the first hit lands by ~17 s (previous videos: ~20-25 s).
REDS=[('wolf','WEREWOLF'),('silbon','EL SILBON'),('horse','HEADLESS HORSEMAN'),('krampus','KRAMPUS'),('moth','MOTHMAN'),('wen','WENDIGO'),('chupa','CHUPACABRA'),('reaper','GRIM REAPER'),('ban','BANSHEE'),('gasha','GASHADOKURO')]
BLUES=[('mum','MUM'),('roomba','ROOMBA'),('kappa','KAPPA'),('keys','THE KEYS'),('static','STATIC MAN'),('dad','DAD'),('silbon','EL SILBON'),('krampus','KRAMPUS'),('shuck','BLACK SHUCK'),('hut',"BABA YAGA'S HUT")]
RT,BT=5,5
RC=[card(shade(I6.ART[k]()),n,i+1,(255,80,80),(255,80,80)) for i,(k,n) in enumerate(REDS)]
BC=[card(shade(I6.ART[k]()),n,i+11,(90,150,255),(90,150,255)) for i,(k,n) in enumerate(BLUES)]
TZ=1.3; RLAND=(1.35,2.9); BLAND=(1.45,3.3); IL=5.0
GK=11  # the umbrella bounce (teaser source)
GY=1475; DX,DS=300,0.42; KX,KB,KS=150,1500,0.47; WX,WS=760,0.62; FX,FY=470,1478; TX=120
def teaser(t):
    lt0=0.7+t*0.5; li=GK
    frm=scene(li,lt0,ST.D[li],ST.L[li]+lt0)
    frm=safe_shift(frm); overlay(li,lt0,ST.D[li],ST.L[li]+lt0,frm,False)
    d=ImageDraw.Draw(frm,'RGBA'); pop=0.85+0.15*sm(clamp(t/0.12))
    for k,(txt,col) in enumerate((("CAN AN UMBRELLA STOP",(255,255,255)),("A WENDIGO?",(255,214,60)))):
        sz=int(104*pop)
        while d.textlength(txt,font=A(sz))>860: sz-=2
        d.text((W/2,1170+k*120),txt,font=A(sz),fill=col,anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
    if t<0.08: frm=flash(frm,0.45*(1-t/0.08))
    return frm
def intro(t):
    if t<TZ: return teaser(t)
    frm=dwframe(t,BC,RC,BT,RT,BLAND,RLAND,"16 - DAD","6 - WENDIGO")
    if t<TZ+0.12: frm=flash(frm,1-(t-TZ)/0.12)
    if t>=RLAND[1] and t-RLAND[1]<2.6: frm=RR.rarity_fx(frm,'EPIC',t-RLAND[1],cy=RCY,seed=2,lab_y=RLAB)
    if t>=BLAND[1] and t-BLAND[1]<2.4: frm=RR.rarity_fx(frm,'UNRANKED',t-BLAND[1],cy=BCY,seed=3,lab_y=BLAB)
    return frm
def intro_events():
    ev=[('whoosh2',0.1,.9),('boom',0.35,1.3),('pop',0.05,.6),('whoosh',TZ-0.05,.8)]
    for (a,b),n,T in ((RLAND,len(RC),RT),(BLAND,len(BC),BT)):
        last=0
        for k in range(int((b-a)*30)):
            tt=a+k/30; p=spin_pos_n(tt,a,b,T,n)
            if int(p)>last: last=int(p); ev.append(('tick',tt,.45))
    for nm,off,g in RR.RSFX['EPIC']: ev.append((nm,RLAND[1]+off,g))
    for nm,off,g in RR.RSFX['UNRANKED']: ev.append((nm,BLAND[1]+off,g))
    ev+=[('riser',IL-0.9,.6),('boom',IL-0.05,1.0)]
    return ev
INTRO_CAPS=[(TZ+0.1,2.6,"Red wheel: the nightmare..."),(2.6,3.4,"Blue wheel: the saviour..."),(3.4,IL,"Wait... who is that?")]
INTRO_MOODS=[(0.0,'fight'),(TZ,'tense'),(2.9,'ominous'),(3.3,'whimsical')]
LINES=[('ominous',"A Wendigo climbs out of the frozen river."),      #0 threat first
('ominous',"Antlers. Bones. And always hungry."),                    #1 close
('tense',"It's heading for the kid by the campfire."),               #2 react
('tense',"Then the tent unzips..."),                                 #3 Dad fast
('fight',"It's Dad. In socks and sandals."),                         #4 close
('tense',"Keep watching. Nobody will guess how tonight ends."),      #5 open loop (no hint)
('fight',"Round one. The Wendigo slashes!"),                         #6
('chaos',"Dad blocks it with a folding chair."),                     #7
('fight',"It blasts a freezing wind!"),                              #8
('chaos',"Dad zips up his coat. Didn't feel a thing."),              #9
('fight',"Round two. An antler charge!"),                            #10
('chaos',"Dad pops open his umbrella."),                             #11 GK
('chaos',"The Wendigo bounces into the river!"),                     #12
('ominous',"Now it's really angry."),                                #13 close
('fight',"Final round. It leaps with every claw out!"),              #14
('tense',"Dad charges up his ultimate move..."),                     #15
('whimsical',"\"Why don't skeletons fight? They don't have the guts!\""), #16 insert
('chaos',"The Wendigo groans so hard it topples into the river!"),   #17 KO
('tense',"It crawls out. Slowly. Towards the kid..."),               #18
('tense',"Then... a loud rumble."),                                  #19
('whimsical',"It's the Wendigo's tummy."),                           #20 close
('whimsical',"It wasn't after the kid. It's just starving."),        #21
('warm',"The kid holds out a hot sausage."),                         #22 react
('warm',"The Wendigo sniffs it... and eats it in one bite."),        #23
('warm',"Its icy eyes turn warm. The frost melts away."),            #24 close
('warm',"Dad hands it the whole tray."),                             #25
('warm',"Now everyone is toasting marshmallows."),                   #26
('calm',"The kid is safe. And the Wendigo isn't hungry anymore.")]   #27 end
SHOTS=['wide','close','react','wide','close','wide']+['wide']*7+['close','wide','wide','insert','wide','wide','wide','close','wide','react','wide','close','wide','wide','end']
MIN={0:3.4,3:2.6,4:2.8,6:3.2,7:3.2,8:3.0,9:3.4,10:3.0,11:3.2,12:3.6,14:3.4,15:3.2,16:4.4,17:4.2,18:3.4,19:2.8,20:2.8,22:3.0,23:3.8,24:3.6,25:3.2,26:3.6,27:4.8}
HP=[(100,100)]*6+[(100,94),(100,94),(100,86),(100,86),(100,86),(84,86),(66,86),(66,86),(66,78),(66,78),(66,78),(0,78)]+[(0,78)]*10
# ---------- characters
FROSTP=(120,200,255)
def person(im,key,x,P,s,t,flip=False,gy=GY,rot=0,a=1.0,tint=None):
    sp=R.render(key,P,t); foot=sp.info.get('foot',(sp.width//2,sp.height)); sp=shade(sp)
    if flip: sp=sp.transpose(Image.FLIP_LEFT_RIGHT)
    bb=sp.getbbox() or (0,0,sp.width,sp.height); fx=foot[0] if not flip else sp.width-foot[0]; fy=bb[3]; s=s*1.3
    sp2=sp.resize((int(sp.width*s),int(sp.height*s)),Image.BILINEAR)
    if tint: sp2=TNT(sp2,tint[0],tint[1])
    if rot: sp2=sp2.rotate(rot,resample=Image.BICUBIC,expand=False)
    if a<1: sp2.putalpha(sp2.getchannel('A').point(lambda v:int(v*a)))
    g=Image.new('RGBA',(int(160*s/0.585),40),(0,0,0,0)); ImageDraw.Draw(g).ellipse([0,5,g.width,35],fill=(0,0,0,90)); g=g.filter(ImageFilter.GaussianBlur(6)); im.alpha_composite(g,(int(x-g.width/2),int(gy-20)))
    im.alpha_composite(sp2,(int(x-fx*s),int(gy-fy*s)))
def hand(x,gy,key,P,s,side='r',flip=False):
    c=R.CH[key]; k=s*1.3; L=P.get('lean',0)*2; sg=1 if side=='r' else -1
    sh=(c['sh_dx']*sg+L, -(c['H']+30-c['sh_y'])+P.get('bob',0))
    a=P.get(side+'sh',0); e=P.get(side+'el',0)
    el=R.fk(sh,a,c['ua']); hd=R.fk(el,a+e,c['la'])
    hx=hd[0]*(-1 if flip else 1); return (x+hx*k,gy+hd[1]*k)
def dad(im,x,t,P=None,s=DS,gy=GY,rot=0): person(im,'dad2',x,P or R.idle(t),s,t,gy=gy,rot=rot)
def wen(im,x,t,P=None,s=WS,gy=GY,rot=0,a=1.0,eyes='red',tint=None):
    person(im,'wendigo',x,P or R.creep(t),s,t,flip=True,gy=gy,rot=rot,a=a,tint=tint)
    if not rot:
        c=R.CH['wendigo']; k=s*1.3; P=P or R.creep(t); hy=gy-(c['H']+30-c['neck_y'])*k+P.get('bob',0)*k; hxx=x-P.get('lean',0)*2*1.2*k
        col={'red':(255,40,40),'ice':(150,220,255),'warm':(255,200,90),'sad':(150,220,255)}[eyes]
        halo(im,hxx,hy-150*k,int(140*k),col,90 if eyes!='sad' else 40)
KIDS=lambda e: S_('kidZ'+e,lambda:shade(kidA(e)))
def kid(im,t,x=KX,base=KB,s=KS,e='calm',shake=0,dy=0):
    put(im,KIDS(e),x+math.sin(t*50)*shake,base,s,dy=dy)
def wface(eyes='red'):
    def f():
        h=M7.wendigo().crop((0,0,480,340)).copy(); d=ImageDraw.Draw(h); cx=240
        for sg in(-1,1):
            ex=cx+sg*30
            if eyes=='red': d.ellipse([ex-24,170,ex+24,226],fill=(20,8,10)); d.ellipse([ex-12,186,ex+12,210],fill=(255,50,40))
            elif eyes=='warm': d.ellipse([ex-24,170,ex+24,226],fill=(40,24,10)); d.ellipse([ex-14,184,ex+14,212],fill=(255,210,90)); d.ellipse([ex-6,186,ex+2,196],fill=(255,255,255))
            elif eyes=='sad':
                d.ellipse([ex-24,170,ex+24,226],fill=(20,16,24)); d.ellipse([ex-12,190,ex+8,214],fill=(150,220,255)); d.line([(ex-30,166-sg*8),(ex+26,160+sg*8)],fill=(236,230,214),width=7)
        if eyes=='red':
            for sg in(-1,1): d.polygon([(cx+sg*6,150),(cx+sg*62,140),(cx+sg*58,158)],fill=(20,8,10))
        return shade(h)
    return S_('wface'+eyes,f)
def dface(kind='calm'):
    def f():
        h=family.dad_head(); d=ImageDraw.Draw(h); cx,cy=170,165
        if kind=='wink':
            d.rectangle([cx+20,cy-44,cx+84,cy+30],fill=family.SKIN); d.arc([cx+26,cy-20,cx+80,cy+16],200,340,fill=(26,26,40),width=8)
        if kind=='brave':
            for sg in(-1,1): d.line([(cx+sg*24,cy-50),(cx+sg*84,cy-70)],fill=(60,40,30),width=12)
        return shade(h)
    return S_('dface'+kind,f)
# ---------- props
def tent(im,openk=0.0,t=0):
    d=ImageDraw.Draw(im,'RGBA'); x=TX
    d.polygon([(x-130,1440),(x+10,1150),(x+150,1440)],fill=(230,120,50,255),outline=(40,20,10,255))
    d.line([(x+10,1150),(x+10,1440)],fill=(150,70,30,255),width=5)
    if openk>0:
        halo(im,x+10,1360,int(200*openk),(255,210,120),int(130*openk)); d=ImageDraw.Draw(im,'RGBA')
        d.polygon([(x+10,1250),(x-40+lerp(50,0,openk),1440),(x+60-lerp(50,0,openk),1440)],fill=(255,220,140,255))
    for k in range(4): d.line([(x-130+k*6,1440),(x-160+k*6,1460)],fill=(60,50,40,255),width=3)
def campfire(im,t,k=1.0):
    d=ImageDraw.Draw(im,'RGBA'); x,y=FX,FY
    halo(im,x,y-80,int(280*k),(255,150,60),int(150*k)); d=ImageDraw.Draw(im,'RGBA')
    for sg in(-1,1): d.line([(x-70*sg,y+10),(x+60*sg,y-20)],fill=(110,70,40,255),width=18)
    for q in range(5):
        ph=t*9+q*1.7; hgt=(90+40*math.sin(ph))*k; w=26+q%2*10; cx=x-40+q*20
        d.polygon([(cx-w,y-10),(cx,y-10-hgt),(cx+w,y-10)],fill=(255,int(120+60*(q%2)),40,230))
        d.polygon([(cx-w*0.5,y-10),(cx,y-10-hgt*0.6),(cx+w*0.5,y-10)],fill=(255,230,120,240))
    # grill with sausages (just part of the camp)
    d.line([(x-90,y-60),(x+90,y-60)],fill=(70,70,80,255),width=6)
    for sg in(-1,1): d.line([(x+sg*90,y-60),(x+sg*96,y+14)],fill=(70,70,80,255),width=6)
    for q in range(4): sx=x-66+q*44; d.rounded_rectangle([sx-16,y-74,sx+16,y-58],8,fill=(170,80,60,255),outline=(60,24,20,255),width=3)
def sausage(im,x,y,s=1.0,stick=None):
    d=ImageDraw.Draw(im,'RGBA')
    if stick: d.line([stick,(x,y)],fill=(120,80,44,255),width=int(8*s))
    d.rounded_rectangle([x-34*s,y-14*s,x+34*s,y+14*s],int(14*s),fill=(190,90,60,255),outline=(60,24,20,255),width=4)
    for q in range(3): d.line([(x-16*s+q*14*s,y-8*s),(x-10*s+q*14*s,y+6*s)],fill=(120,50,30,255),width=3)
def steam(im,x,y,t):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(3):
        e=((t*0.8+q/3)%1); d.line([(x-14+q*14+10*math.sin(t*4+q),y-e*70),(x-14+q*14+10*math.sin(t*4+q+1),y-e*70-22)],fill=(255,255,255,int(160*(1-e))),width=5)
def tray(im,x,y,s=1.0):
    d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle([x-90*s,y-14*s,x+90*s,y+14*s],int(8*s),fill=(200,206,214,255),outline=(40,40,50,255),width=4)
    for q in range(4): sausage(im,x-60*s+q*40*s,y-20*s,0.6*s)
def marsh(im,x0,y0,x1,y1,toast=0.0):
    d=ImageDraw.Draw(im,'RGBA'); d.line([(x0,y0),(x1,y1)],fill=(120,80,44,255),width=7)
    c=(int(lerp(250,210,toast)),int(lerp(250,150,toast)),int(lerp(245,90,toast)))
    d.rounded_rectangle([x1-18,y1-16,x1+18,y1+16],8,fill=c+(255,),outline=(60,40,30,255),width=3)
def chair(im,x,y,rot=0,s=1.0):
    c=Image.new('RGBA',(int(260*s),int(300*s)),(0,0,0,0)); d=ImageDraw.Draw(c); w,h=c.size
    d.line([(20*s,20*s),(w-20*s,h-20*s)],fill=(180,186,196,255),width=int(12*s)); d.line([(w-20*s,20*s),(20*s,h-20*s)],fill=(180,186,196,255),width=int(12*s))
    d.rounded_rectangle([20*s,30*s,w-20*s,170*s],int(18*s),fill=(40,140,90,255),outline=(10,30,20,255),width=6)
    for q in range(3): d.line([(40*s,60*s+q*40*s),(w-40*s,60*s+q*40*s)],fill=(30,110,70,255),width=4)
    c=c.rotate(rot,expand=True,resample=Image.BICUBIC); im.alpha_composite(c,(int(x-c.width/2),int(y-c.height/2)))
def umbrella(im,x,y,k=1.0,rot=0,s=1.0):
    c=Image.new('RGBA',(int(520*s),int(520*s)),(0,0,0,0)); d=ImageDraw.Draw(c); cx,cy=c.width/2,c.height/2; r=230*s*max(0.15,k)
    d.line([(cx-200*s,cy),(cx+10*s,cy)],fill=(60,40,30,255),width=int(12*s)); d.arc([cx-230*s,cy-10*s,cx-170*s,cy+50*s],90,270,fill=(60,40,30,255),width=int(10*s))
    for q in range(8):
        a0=-90+q*22.5; a1=a0+22.5; col=(220,40,50,255) if q%2==0 else (250,246,240,255)
        d.pieslice([cx-r*0.55,cy-r,cx+r*0.55,cy+r],a0,a1,fill=col,outline=(30,10,10,255),width=4)
    c=c.rotate(rot,expand=True,resample=Image.BICUBIC); im.alpha_composite(c,(int(x-c.width/2),int(y-c.height/2)))
def splash(im,x,y,e,big=1.0):
    if not 0<=e<1: return
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(int(x))
    for q in range(26):
        a=r.uniform(-2.8,-0.35); v=r.uniform(250,700)*big; px=x+math.cos(a)*v*e; py=y+math.sin(a)*v*e+800*e*e; s=r.uniform(10,24)*big
        d.ellipse([px-s,py-s,px+s,py+s],fill=(200,230,255,int(230*(1-e))))
    col_h=520*big*math.sin(math.pi*min(1,e*1.4))
    for q in range(9):
        f=q/8; cy=y-col_h*f; rr=(70-40*f)*big*(1+0.3*math.sin(q*2.1)); ox=math.sin(q*1.7)*18*big
        d.ellipse([x+ox-rr,cy-rr,x+ox+rr,cy+rr],fill=(225,242,255,int(210*(1-e))))
    d.ellipse([x-200*big*(0.5+e),y-30,x+200*big*(0.5+e),y+30],outline=(230,245,255,int(220*(1-e))),width=8)
def snow(im,t,k=1.0,seed=5,n=60):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for q in range(n):
        x=(r.uniform(0,W)+t*30+math.sin(t+q)*20)%W; y=(r.uniform(0,H)+t*r.uniform(40,90))%H; s=r.uniform(2,5)
        d.ellipse([x-s,y-s,x+s,y+s],fill=(255,255,255,int(200*k)))
def wind(im,t,x0,x1,y,k=1.0):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(int(t*20))
    for q in range(22):
        yy=y+r.uniform(-260,200); L=r.uniform(120,320); xx=lerp(x0,x1,r.random())
        d.line([(xx,yy),(xx-L,yy+r.uniform(-20,20))],fill=(200,235,255,int(200*k)),width=int(r.uniform(4,10)))
    snow(im,t*3,k,seed=int(t*4)%7,n=40)
def bang(im,x,y,lt,ch="!"):
    d=ImageDraw.Draw(im,'RGBA'); s=1+0.08*math.sin(lt*6)
    d.ellipse([x-55*s,y-55*s,x+55*s,y+55*s],fill=(255,230,90,255),outline=(0,0,0,255),width=6); d.text((x,y),ch,font=A(int(84*s)),fill=(30,20,10),anchor='mm')
def shock_ring(im,x,y,e,col=(255,240,200),rmax=520):
    if 0<e<1:
        d=ImageDraw.Draw(im,'RGBA'); r=rmax*e; d.ellipse([x-r,y-r*0.35,x+r,y+r*0.35],outline=col+(int(230*(1-e)),),width=int(18*(1-e))+2)
def hearts(im,x,y,lt,n=4):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*0.6+q/n)%1); hx=x+(q-n/2)*40+20*math.sin(lt*3+q); hy=y-e*220; s=14+10*e; a=int(255*math.sin(math.pi*e))
        d.ellipse([hx-s,hy-s,hx,hy],fill=(255,90,120,a)); d.ellipse([hx,hy-s,hx+s,hy],fill=(255,90,120,a)); d.polygon([(hx-s,hy-s/2),(hx+s,hy-s/2),(hx,hy+s)],fill=(255,90,120,a))
def rumble_lines(im,x,y,lt):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(3):
        r=50+q*34+8*math.sin(lt*20); d.arc([x-r,y-r,x+r,y+r],-40,40,fill=(255,255,255,200),width=6); d.arc([x-r,y-r,x+r,y+r],140,220,fill=(255,255,255,200),width=6)
def BG(t,frost=1.0,fire=1.0,tentk=0.0):
    im=river_night(); water_anim(im,t); fireflies(im,t,n=8)
    if frost>0:
        d=ImageDraw.Draw(im,'RGBA'); d.rectangle([0,1000,W,1420],fill=(200,230,255,int(90*frost)))
        r=random.Random(4)
        for q in range(30): x=r.uniform(0,W); y=r.uniform(1010,1410); d.line([(x,y),(x+r.uniform(30,90),y+r.uniform(-6,6))],fill=(240,250,255,int(160*frost)),width=3)
        im.alpha_composite(Image.new('RGBA',(W,H),(60,120,200,int(34*frost))))
        snow(im,t,frost*0.8)
    tent(im,tentk,t); campfire(im,t,fire)
    return im
def ice_debris(im,x,y,e,seed=1,n=20): debris(im,x,y,e,seed=seed,n=n,col=(200,236,255))
# ---------- scenes
def scene(li,lt0,ld,t):
    HITS={6:[1.0],7:[0.4],8:[0.8],10:[1.0],11:[0.5],12:[0.4],17:[1.4]}
    hs=HITS.get(li,[]); lt=remap(lt0,hs); z0,z1,fx,fy,shk=1.0,1.06,0.5,0.62,0
    frost=1.0 if li<=23 else (1-sm(clamp(lt/2.0)) if li==24 else 0.0)
    if li==1: return closeup(BG(t),wface('red'),None,lt,col=(120,200,255)),True
    if li==2:
        f=reaction(BG(t),KIDS('shock'),lt,shake=6).convert('RGBA'); snow(f,t,1.0); return f.convert('RGB'),True
    if li==4:
        f=closeup(BG(t,tentk=1.0),dface('brave'),None,lt,col=(255,180,90)).convert('RGBA'); return f.convert('RGB'),True
    if li==13:
        f=closeup(BG(t),wface('red'),None,lt,col=(255,40,30),tilt=-6).convert('RGBA'); snow(f,t*2,1.0); bang(f,860,620,lt,"!")
        d=ImageDraw.Draw(f,'RGBA')
        for q in range(8): e=((lt*1.2+q/8)%1); d.line([(200+q*90,900-e*300),(200+q*90+10,860-e*300)],fill=(255,255,255,int(200*(1-e))),width=6)
        return f.convert('RGB'),True
    if li==16:
        f=closeup(BG(t),dface('wink'),None,lt,col=(255,200,90)).convert('RGBA'); stars_burst(f,540,700,(lt*0.6)%1,n=10,col=(255,230,90))
        f=f.convert('RGB')
        if lt>3.3: f=sticker(f,"BA-DUM-TSS!",540,1150,lt-3.3,seed=16,col=(255,140,190),size=0.75)
        return f,True
    if li==20:
        f=closeup(BG(t),wface('sad'),None,lt,col=(150,200,255)).convert('RGBA'); rumble_lines(f,540,1280,lt); f=f.convert('RGB')
        f=sticker(f,"GRRRBLE!",760,880,lt-0.3,seed=20,col=(255,214,60),size=0.7); return f,True
    if li==22:
        f=reaction(BG(t),KIDS('determined'),lt,shake=0).convert('RGBA'); sausage(f,870,600,2.0,stick=(1070,880)); steam(f,870,550,t); return f.convert('RGB'),True
    if li==24:
        f=closeup(BG(t,frost=frost),wface('warm'),None,lt,col=(255,190,90)).convert('RGBA'); hearts(f,540,760,lt,5)
        if frost>0: snow(f,t,frost)
        return f.convert('RGB'),True
    # ---- wide campsite shots
    im=BG(t,frost,tentk=1.0 if 3<=li<=4 else 0.0); d=ImageDraw.Draw(im,'RGBA')
    wx,wgy,wP,wrot,wa,weyes,wtint,wsc=WX,GY,None,0,1.0,('red' if li<=18 else 'sad' if li<=23 else 'warm'),None,WS
    showd=li>=3; dx,dgy,dP,dsc,drot=DX,GY,None,DS,0
    ke,kshake,kitem=('scared' if li<=19 else 'calm'),(3 if 2<=li<=19 else 0),None
    showw=True; props=[]
    if li==0:
        p=sm(clamp(lt/(ld*0.8))); wgy=lerp(1300,GY,p); wa=clamp(lt/0.6); wP=R.creep(t); shk=5*(1-p); z0,z1,fx,fy=1.12,1.0,0.62,0.62; ke='shock'
        if lt<1.6: splash(im,WX,1320,lt/1.6,0.8)
        ice_debris(im,WX,1300,clamp(lt/1.4),seed=3,n=18)
    elif li==3:
        wx=WX-60; wP=R.creep(t); z0,z1,fx,fy=1.0,1.08,0.35,0.62
        p=sm(clamp((lt-0.3)/(ld-0.6))); dx=lerp(TX+10,DX,p); dsc=lerp(0.3,DS,p); dgy=lerp(1440,GY,p); dP=R.walk(t,1.2,0.9) if p<1 else R.idle(t)
        showd=lt>0.3
    elif li==5:
        wx=WX-60; wP=R.creep(t); z0,z1,fx,fy=1.0,1.14,0.5,0.62
        dP=R.idle(t); dP.update(lsh=-30,lel=-80,rsh=30,rel=80)  # hands on hips
        bang(im,WX-60,GY-940,lt,"?") if lt>1.8 else None
    elif li==6:  # slash
        wx=lerp(WX-60,DX+300,sm(clamp(lt/0.6))); u=clamp(lt/1.0)*1.0 if lt<1.0 else 1.0+(lt-1.0)/0.25*0.25 if lt<1.25 else 1.25+(lt-1.25)
        wP=R.overhead(min(u,1.75),R.creep(t)); dP=R.idle(t); dP['lean']=-6*sm(clamp((lt-0.8)/0.3)); z0,z1,fx,fy=1.0,1.1,0.42,0.62
        if lt>1.0:
            for q in range(3): d.line([(DX+160,GY-560+q*50),(DX+330,GY-420+q*50)],fill=(255,255,255,int(255*clamp(1-(lt-1.0)/0.5))),width=10)
            shock_ring(im,DX+170,GY-420,clamp((lt-1.0)/0.5),rmax=380)
    elif li==7:  # chair block
        wx=DX+300; wP=R.creep(t); wP.update(rsh=-60,rel=-20); dP=R.idle(t); dP.update(rsh=95,rel=-20,lsh=60,lel=40)
        cx,cy=hand(DX,GY,'dad2',dP,DS); props.append(('chair',cx+30,cy-10,-8 if lt<0.4 else -8+6*math.sin(lt*30)*max(0,1-(lt-0.4)*2)))
        if lt>0.4: debris(im,cx+80,cy-30,clamp((lt-0.4)/1.0),seed=7,n=18,col=(255,230,150)); shock_ring(im,cx+60,cy,clamp((lt-0.4)/0.5),rmax=420)
        z0,z1,fx,fy=1.0,1.12,0.42,0.62
    elif li==8:  # freezing wind
        wx=DX+360; wP=R.idle(t); wP.update(rsh=-100,rel=0,lsh=-100,lel=0); dP=R.idle(t); dP['lean']=-8
        if lt>0.5: wind(im,t,DX-40,wx-120,GY-420,k=clamp((lt-0.5)/0.3)); shk=6
        aura(im,wx,GY-560,240,t,(150,220,255),k=sm(clamp(lt/0.6))); z0,z1,fx,fy=1.0,1.08,0.45,0.62
        drot=0
    elif li==9:  # zips coat
        wx=DX+360; wP=R.idle(t); wP.update(rsh=-100,rel=0,lsh=-100,lel=0)
        dP=R.idle(t); zz=sm(clamp((lt-0.3)/0.8)); dP.update(rsh=lerp(10,-30,zz),rel=lerp(-10,-150,zz),lsh=lerp(-10,30,zz),lel=lerp(10,150,zz))
        wind(im,t,DX-40,wx-120,GY-420,k=0.5*(1-sm(clamp((lt-1.6)/0.8)))); z0,z1,fx,fy=1.0,1.16,0.32,0.64
        if lt>1.6: bang(im,wx,GY-950,lt,"?")
        if lt>1.0: stars_burst(im,DX,GY-420,clamp((lt-1.0)/1.2),n=8,col=(255,214,90))
    elif li==10:  # antler charge
        e=sm(clamp((lt-0.3)/0.7)); wx=lerp(WX+60,DX+260,e); wP=R.run(t,1.3); wP['lean']=-14; z0,z1,fx,fy=1.0,1.1,0.5,0.62
        if lt>0.3: speedlines(im,t,wx,GY-500,n=14,a=120); aura(im,wx,GY-500,220,t,(150,220,255))
        if lt>0.3 and e<1: afterimage(im,R.render('wendigo',R.creep(0),0).resize((160,240)),[(lerp(WX+60,wx,q/4),GY-80) for q in range(1,4)],70)
        if lt>1.0: shk=8*(1-clamp((lt-1.0)/0.6))
        dP=R.idle(t); dP['lean']=-4
    elif li==11:  # umbrella pops
        wx=DX+300; wP=R.run(t,0.6); wP['lean']=-14
        dP=R.idle(t); dP.update(rsh=90,rel=-10,lsh=40,lel=40); hx,hy=hand(DX,GY,'dad2',dP,DS)
        k=sm(clamp((lt-0.2)/0.3)); props.append(('umb',hx+70,hy-30,k))
        if lt>0.5:
            e=clamp((lt-0.5)/1.2); wx=lerp(DX+300,WX+120,sm(e)); wrot=-25*sm(e); shock_ring(im,hx+120,hy,clamp((lt-0.5)/0.5),rmax=520,col=(255,210,210))
            debris(im,hx+120,hy,e,seed=11,n=20,col=(255,255,255))
        z0,z1,fx,fy=1.0,1.1,0.42,0.62
    elif li==12:  # bounce into river
        e=clamp(lt/1.0); wx=lerp(WX+120,860,e); wgy=lerp(GY,1330,e)-500*math.sin(math.pi*e); wrot=-25-260*e if lt<1.0 else 0; wa=1.0 if lt<1.0 else 0.0
        if lt>0.4: splash(im,860,1330,clamp((lt-0.4)/1.6),1.3); shock_ring(im,860,1330,clamp((lt-0.4)/0.8),rmax=600,col=(220,240,255))
        if lt>1.2:
            dd=ImageDraw.Draw(im,'RGBA')
            for q in range(4): dd.ellipse([860-30+q*20,1284-((lt*90+q*40)%140),860-14+q*20,1300-((lt*90+q*40)%140)],outline=(230,245,255,200),width=4)
        dP=R.idle(t); dP.update(rsh=150,rel=-30) if lt>1.6 else None; 
        z0,z1,fx,fy=1.0,1.06,0.55,0.62
    elif li==14:  # leap
        e=sm(clamp((lt-0.4)/1.6)); wx=lerp(WX,DX+330,e); wgy=GY-560*math.sin(math.pi*e*0.9) if lt>0.4 else GY+20*math.sin(lt*40)
        wP=R.overhead(min(1.0,lt/1.2),R.creep(t)); wP.update(lsh=-150,lel=-20)
        aura(im,wx,wgy-500,260,t,(150,220,255),k=sm(clamp(lt/0.4))); speedlines(im,t,wx,wgy-400,n=14,a=110); ice_debris(im,WX,GY,clamp((lt-0.4)/1.2),seed=14)
        dP=R.idle(t); dP['lean']=-6; z0,z1,fx,fy=1.0,1.14,0.5,0.6; shk=4
    elif li==15:  # charge up (wendigo frozen mid-air in slow-mo)
        wx=DX+360; wgy=GY-420+20*lt; wP=R.overhead(0.9,R.creep(0)); wP.update(lsh=-150,lel=-20)
        im.alpha_composite(Image.new('RGBA',(W,H),(60,40,0,60)))
        dP=R.idle(t); dP.update(rsh=lerp(8,150,sm(clamp(lt/0.8))),rel=-20); aura(im,DX,GY-300,int(230),t,(255,210,90),k=sm(clamp(lt/1.0))); speedlines(im,t,DX,GY-300,n=14,a=90)
        z0,z1,fx,fy=1.0,1.2,0.38,0.62
    elif li==17:  # KO
        if lt<1.4: wx=DX+360; wgy=GY-400+30*math.sin(lt*30)*clamp(lt-0.4); wP=R.overhead(0.9,R.creep(0)); wP.update(lsh=-150,lel=-20)
        else:
            e=clamp((lt-1.4)/1.0); wx=lerp(DX+360,860,sm(e)); wgy=lerp(GY-400,1330,e)-200*math.sin(math.pi*e); wrot=lerp(0,-120,sm(e)); wP=R.idle(t); wa=1.0 if e<1 else 0.0
            if lt>2.2: splash(im,860,1330,clamp((lt-2.2)/1.6),1.6); shock_ring(im,860,1330,clamp((lt-2.2)/0.9),rmax=800,col=(220,240,255)); ice_debris(im,860,1300,clamp((lt-2.2)/1.4),seed=17,n=30)
            if e<1: afterimage(im,R.render('wendigo',R.creep(0),0).resize((180,270)),[(lerp(DX+360,wx,q/5),wgy+60) for q in range(1,5)],80)
        dP=R.idle(t); dP.update(rsh=150,rel=-20) if lt<2.0 else dP.update(lsh=-30,lel=-80,rsh=30,rel=80)
        if lt<1.4:
            dd=ImageDraw.Draw(im,'RGBA')
            for q in range(5): e2=((lt*1.5+q/5)%1); dd.text((wx+math.cos(q)*120,GY-800-e2*120),"~",font=A(80),fill=(255,255,255,int(255*(1-e2))),anchor='mm')
        z0,z1,fx,fy=1.0,1.04,0.55,0.62
    elif li==18:  # crawls out
        p=sm(clamp(lt/(ld*0.9))); wx=lerp(860,WX-80,p); wgy=lerp(1360,GY,p); wP=R.creep(t); wP['lean']=12; wsc=WS*0.92
        dd=ImageDraw.Draw(im,'RGBA')
        for q in range(6): dd.ellipse([wx-60+q*24,wgy-200+((lt*200+q*50)%200),wx-50+q*24,wgy-186+((lt*200+q*50)%200)],fill=(180,220,255,200))
        dx=lerp(DX,DX-60,p); dP=R.idle(t); dP.update(lsh=-70,lel=0,rsh=70,rel=0)
        z0,z1,fx,fy=1.0,1.1,0.5,0.62
    elif li==19:  # rumble
        wx=WX-80; wP=R.idle(t); wP['lean']=8; dx=DX-60; dP=R.idle(t); dP.update(lsh=-70,lel=0,rsh=70,rel=0); shk=6 if lt<1.4 else 0
        rumble_lines(im,wx,GY-430,lt)
        if lt>1.2: bang(im,DX-60,GY-680,lt,"?")
        z0,z1,fx,fy=1.0,1.1,0.55,0.62
    elif li==21:
        wx=WX-80; wgy=GY; wP=R.idle(t); wP.update(lsh=40,lel=-110,rsh=-40,rel=110,lean=10); dx=DX-60; dP=R.idle(t)
        rumble_lines(im,wx,GY-430,lt); bubble_sweat(im,wx+140,GY-860,t)
        z0,z1,fx,fy=1.0,1.12,0.55,0.62
    elif li==23:  # eats sausage
        wx=WX-120; wP=R.idle(t); wP.update(lean=16 if lt<1.6 else 0); dx=DX-60; dP=R.idle(t)
        kx=lerp(KX,KX+260,sm(clamp(lt/1.0)))
        if lt<1.8: kitem=('saus',kx)
        if 0.8<lt<1.8: dd=ImageDraw.Draw(im,'RGBA'); [dd.text((wx-100-q*30,GY-830+q*20),"?",font=A(50),fill=(255,255,255,200),anchor='mm') for q in range(2)]
        if lt>1.8: hearts(im,wx,GY-900,lt,4)
        z0,z1,fx,fy=1.0,1.12,0.45,0.62; ke='calm'
    elif li==25:  # tray
        wx=WX-120; wP=R.idle(t); wP.update(rsh=-60,rel=-40) if lt>1.4 else None
        p=sm(clamp(lt/1.4)); dx=lerp(DX-60,WX-330,p); dP=R.walk(t,0.8,0.7) if p<1 else R.idle(t); dP=dict(dP); dP.update(rsh=70,rel=-40)
        hx,hy=hand(dx,GY,'dad2',dP,DS); props.append(('tray',hx+20,hy-10,0)); hearts(im,wx,GY-900,lt,4)
        z0,z1,fx,fy=1.0,1.1,0.5,0.62
    elif li in (26,27):
        wx=WX-120; wgy=GY; wP=R.idle(t); wP.update(rsh=-55,rel=-15); dx=DX-90; dP=R.idle(t); dP.update(rsh=55,rel=20)
        hx,hy=hand(wx,wgy,'wendigo',wP,wsc,flip=True); props.append(('marshW',hx,hy,0))
        dhx,dhy=hand(dx,GY,'dad2',dP,DS); props.append(('marshD',dhx,dhy,0))
        if li==27:
            fog(im,t,30); z0,z1,fx,fy=1.12,1.0,0.45,0.62
            if lt>2.4: wP=R.wave(t,wP); wP['rsh']=-150
        else: z0,z1,fx,fy=1.0,1.1,0.42,0.62
        kitem=('marsh',KX); ke='calm'
    # ---- draw (wendigo behind the people)
    if showw and wa>0: wen(im,wx,t,wP,wsc,wgy,wrot,wa,weyes,wtint)
    for pr in props:
        if pr[0]=='umbg': umbrella(im,pr[1],pr[2],1.0,rot=-80,s=0.55)
    if showd: dad(im,dx,t,dP,dsc,dgy,drot)
    for pr in props:
        if pr[0]=='chair': chair(im,pr[1],pr[2],pr[3],0.9)
        elif pr[0]=='umb': umbrella(im,pr[1]+120,pr[2],pr[3],s=1.0)
        elif pr[0]=='tray': tray(im,pr[1],pr[2],1.0)
        elif pr[0]=='marshW': marsh(im,pr[1],pr[2],FX+40,FY-150,toast=clamp(t-ST.L[26]))
        elif pr[0]=='marshD': marsh(im,pr[1],pr[2],FX-40,FY-140,toast=clamp((t-ST.L[26])*0.6))
    kid(im,t,KX if not kitem or kitem[0]!='saus' else kitem[1],KB,KS,ke,shake=kshake)
    if kitem and kitem[0]=='saus': sausage(im,kitem[1]+150,KB-200,0.8,stick=(kitem[1]+40,KB-120)); steam(im,kitem[1]+150,KB-220,t)
    if kitem and kitem[0]=='marsh': marsh(im,KX+50,KB-130,FX-100,FY-120,toast=0.5)
    if li in (6,7,8,10,11,12,17): z0=z1=punch(lt0,hs,0.12)
    frm=cam(im,lt,ld,z0,z1,fx,fy,shake=shk,sd=li)
    hp={6:(DX+200,GY-460),7:(DX+260,GY-420),8:(DX+60,GY-420),10:(DX+260,GY-440),11:(DX+300,GY-400),12:(860,1300),17:(DX+360,GY-600)}
    for h in hs: frm=hit(frm,lt0,h,*hp[li],seed=li+int(h*10),big=1.6 if li in (17,11) else 0.9)
    if li==0: frm=sticker(frm,"CRRRACK!",640,820,lt-0.2,seed=30,col=(150,220,255),size=0.8)
    if li==3: frm=sticker(frm,"ZZZIP!",300,900,lt-0.3,seed=3,col=(255,214,60),size=0.7)
    if li==6: frm=sticker(frm,"SKREEE!",620,800,lt0-1.0,seed=6,col=(150,220,255),size=0.85)
    if li==7: frm=sticker(frm,"CLANG!",560,800,lt0-0.4,seed=7,col=(255,214,60),size=0.9)
    if li==8: frm=sticker(frm,"WHOOOSH!",560,800,lt0-0.8,seed=8,col=(150,220,255),size=0.85)
    if li==9: frm=sticker(frm,"TOASTY!",420,780,lt-1.2,seed=9,col=(255,160,60),size=0.75)
    if li==10: frm=sticker(frm,"STAMPEDE!",560,800,lt0-0.3,seed=10,col=(255,90,90),size=0.75)
    if li==11: frm=sticker(frm,"BOING!",560,780,lt0-0.5,seed=11,col=(255,120,190),size=1.05)
    if li==12: frm=sticker(frm,"SPLOOSH!",640,780,lt0-0.4,seed=12,col=(120,200,255),size=0.9)
    if li==14: frm=sticker(frm,"HIIISSS!",560,780,lt-0.3,seed=14,col=(150,220,255),size=0.75)
    if li==17: frm=sticker(frm,"KER-SPLASH!",560,760,lt0-2.2,seed=17,col=(120,200,255),size=1.0)
    if li==23: frm=sticker(frm,"GULP!",620,800,lt-1.8,seed=23,col=(255,214,60),size=0.9)
    return frm
def overlay(li,lt,ld,t,frm,full):
    if 6<=li<=17 and not full:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"WENDIGO","DAD",dl,dr)
    pills={6:("ICE CLAW",(170,40,40)),7:("CHAIR BLOCK",(60,110,200)),8:("FROST BREATH",(170,40,40)),9:("COAT ZIP",(60,110,200)),10:("ANTLER RAM",(170,40,40)),
           11:("UMBRELLA BOUNCE",(60,110,200)),14:("CLAW STORM",(170,40,40)),15:("DAD JOKE",(60,110,200))}
    if li in pills and not full: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
SFX=[(0,0.0,'crack',1.0),(0,0.1,'splash',1.0),(0,0.4,'growl',.9),(0,1.2,'boomS',.6),(0,2.2,'boomS',.5),(1,0.0,'boom',1.1),(1,0.15,'growl',1.0),(1,1.2,'sizzle',.5),
 (2,0.1,'heart',.8),(2,0.9,'heart',.8),(2,1.6,'heart',.8),(3,0.3,'sizzle',.7),(3,0.4,'pop',.7),(3,1.2,'pop',.5),(4,0.0,'boom',1.0),(4,0.2,'ring',.5),(4,1.0,'clap',.5),
 (5,0.3,'shimmer',.6),(5,1.2,'boomS',.4),(5,1.8,'pop',.6),(6,0.2,'growl',.8),(6,0.9,'whoosh2',.9),(6,1.0,'boom',1.2),(6,1.02,'crack',.9),
 (7,0.1,'whoosh',.7),(7,0.4,'clink',1.0),(7,0.42,'boom',1.1),(7,0.5,'clink',.7),(8,0.3,'riser',.7),(8,0.8,'whoosh2',1.0),(8,1.0,'rumble',.8),(8,1.6,'whoosh2',.7),
 (9,0.4,'sizzle',.6),(9,1.0,'pop',.7),(9,1.6,'womp',.6),(10,0.3,'growl',.9),(10,0.4,'rumble',.8),(10,0.6,'boomS',.6),(10,0.9,'boomS',.6),(10,1.0,'boom',1.2),
 (11,0.2,'whoosh',.8),(11,0.5,'boom',1.4),(11,0.55,'pop',1.0),(11,0.6,'clap',.8),(11,1.0,'whoosh2',.8),(12,0.4,'splash',1.3),(12,0.42,'boom',1.0),(12,1.4,'pop',.5),(12,1.8,'pop',.5),
 (13,0.0,'growl',1.2),(13,0.4,'sizzle',.8),(13,1.2,'boomS',.6),(14,0.2,'riser',.9),(14,0.4,'whoosh2',1.0),(14,0.5,'growl',1.0),(14,1.6,'rumble',.7),
 (15,0.1,'riser',1.0),(15,0.6,'shimmer',.8),(15,1.6,'heart',.8),(15,2.4,'heart',.8),(16,0.1,'boomS',.8),(16,1.0,'pop',.5),(16,3.3,'clap',.9),(16,3.45,'clink',.8),(16,3.6,'bell',.5),
 (17,0.3,'womp',1.0),(17,0.9,'growl',.6),(17,1.4,'boom',1.4),(17,1.45,'crack',1.0),(17,1.6,'whoosh2',.8),(17,2.2,'splash',1.4),(17,2.25,'boom',1.0),
 (18,0.3,'splash',.5),(18,1.0,'heart',.6),(18,1.9,'heart',.6),(18,2.8,'heart',.7),(19,0.0,'rumble',1.2),(19,0.2,'growl',.6),(19,1.2,'pop',.6),
 (20,0.0,'boomS',.6),(20,0.2,'rumble',1.0),(20,0.4,'growl',.5),(21,0.5,'womp',.6),(21,1.6,'pop',.4),(22,0.2,'shimmer',.7),(22,0.8,'sizzle',.4),
 (23,0.4,'whoosh',.4),(23,1.8,'pop',1.0),(23,1.85,'womp',.5),(23,2.2,'shimmer',.8),(24,0.1,'shimmer',.9),(24,1.0,'bell',.5),(25,0.5,'pop',.4),(25,1.5,'shimmer',.6),
 (26,0.5,'sizzle',.3),(26,1.5,'bell',.4),(27,0.6,'bell',.4),(27,2.0,'bell',.3)]
ST=S7(LINES,SHOTS,scene,overlay,SFX,intro,IL,seed=733,
      Y={'KID','KID.','KID...','KID!','DAD.','DAD','SANDALS.','UMBRELLA.','CHAIR.','SAUSAGE.','TRAY.','SAFE.','MARSHMALLOWS.','GUTS!','WARM.','THAT?','SAVIOUR...','COAT.'},
      R={'WENDIGO','HUNGRY.','RIVER.','SLASHES!','WIND!','CHARGE!','ANGRY.','OUT!','NIGHTMARE...','TUMMY.',"WENDIGO'S"},
      B={'CAMPFIRE.','THING.','STARVING.','BITE.','AWAY.','ANYMORE.','RUMBLE.','TONIGHT'},minD=MIN,intro_caps=INTRO_CAPS,fade=0.01)
if __name__=='__main__':
    print(round(ST.END,1),[round(x,1) for x in ST.L])
