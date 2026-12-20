from gen6 import *
from fx6 import *
from eng7 import S7, sheet
from shots import shade, closeup, reaction, sticker
from dualwheel import card, frame as dwframe, A, spin_pos_n, BCY, RCY, BLAB, RLAB
from bg6 import coast, fog
from story import HUT0, HUT1, HUTO, HUTO1
import rig as R, rar as RR, intro6 as I6, sprites7 as M7, family
import numpy as np
I6.ART.update({'wolf':M7.werewolf,'horse':M7.horseman,'ban':M7.banshee,'gasha':M7.gashadokuro,'moth':M7.mothman,'wen':M7.wendigo})
# Baba Yaga's Hut (EPIC) vs Mum (UNRANKED saviour) on the farm by the sea. Mum wins.
# Surprise: Mum makes the beaten hut wipe its feet; it sits down and lays a giant golden egg. Standalone: calm ending, no twist.
# Experiment: THREAT-FIRST opening - no clock / setup lines; the monster is on screen from the first story second.
REDS=[('wolf','WEREWOLF'),('silbon','EL SILBON'),('hut',"BABA YAGA'S HUT"),('krampus','KRAMPUS'),('moth','MOTHMAN'),('wen','WENDIGO'),('chupa','CHUPACABRA'),('reaper','GRIM REAPER'),('ban','BANSHEE'),('gasha','GASHADOKURO')]
BLUES=[('mum','MUM'),('roomba','ROOMBA'),('kappa','KAPPA'),('keys','THE KEYS'),('ban','BANSHEE'),('dad','DAD'),('silbon','EL SILBON'),('krampus','KRAMPUS'),('shuck','BLACK SHUCK'),('static','STATIC MAN')]
RT,BT=2,0
RC=[card(shade(I6.ART[k]()),n,i+1,(255,80,80),(255,80,80)) for i,(k,n) in enumerate(REDS)]
BC=[card(shade(I6.ART[k]()),n,i+11,(90,150,255),(90,150,255)) for i,(k,n) in enumerate(BLUES)]
TZ=1.3; RLAND=(1.35,2.9); BLAND=(1.45,3.3); IL=5.0
GK=19  # the slipper throw (teaser source)
GY=1530; MX,MS=300,0.45; KX,KB,KS=120,1555,0.42; HX,HS=700,0.7; MATX=520
def teaser(t):
    lt0=0.85+t*0.4; li=GK
    frm=scene(li,lt0,ST.D[li],ST.L[li]+lt0)
    frm=safe_shift(frm); overlay(li,lt0,ST.D[li],ST.L[li]+lt0,frm,False)
    d=ImageDraw.Draw(frm,'RGBA'); pop=0.85+0.15*sm(clamp(t/0.12))
    for k,(txt,col) in enumerate((("CAN A SLIPPER STOP",(255,255,255)),("A HOUSE WITH LEGS?",(255,214,60)))):
        sz=int(104*pop)
        while d.textlength(txt,font=A(sz))>860: sz-=2
        d.text((W/2,1170+k*120),txt,font=A(sz),fill=col,anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
    if t<0.08: frm=flash(frm,0.45*(1-t/0.08))
    return frm
def intro(t):
    if t<TZ: return teaser(t)
    frm=dwframe(t,BC,RC,BT,RT,BLAND,RLAND,"11 - MUM","3 - BABA YAGA'S HUT")
    if t<TZ+0.12: frm=flash(frm,1-(t-TZ)/0.12)
    if t>=RLAND[1] and t-RLAND[1]<2.6: frm=RR.rarity_fx(frm,'EPIC',t-RLAND[1],cy=RCY,seed=2,lab_y=RLAB)
    if t>=BLAND[1] and t-BLAND[1]<2.4: frm=RR.rarity_fx(frm,'UNRANKED',t-BLAND[1],cy=BCY,seed=3,lab_y=BLAB)
    return frm
def intro_events():
    ev=[('whoosh2',0.1,.9),('boom',0.3,1.3),('pop',0.05,.6),('whoosh',TZ-0.05,.8)]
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
LINES=[('ominous',"A house on chicken legs stomps up the coast road."),   #0 threat first
('ominous',"Baba Yaga's hut. And it wants the kid."),                     #1 close
('tense',"Keep watching. This won't end how anyone thinks."),            #2 open loop (no hint)
('ominous',"Its windows glow red. The door opens like a mouth."),        #3
('tense',"The kid drops his basket of eggs."),                           #4 react
('tense',"The hut crouches down... ready to pounce!"),                    #5
('tense',"Then the farmhouse door bangs open."),                         #6
('fight',"It's Mum. And she's on the phone."),                           #7 close
('whimsical',"She walks out. She doesn't even look up."),                #8
('fight',"Round one. The hut stomps. The ground cracks!"),               #9
('whimsical',"Mum steps aside. Still chatting."),                        #10
('fight',"Round two. A flying chicken kick!"),                           #11
('chaos',"Mum blocks it with the laundry basket."),                      #12
('fight',"The hut snaps its door at her!"),                              #13
('chaos',"She shuts it with one finger. Click."),                        #14
('ominous',"Now the hut is really angry."),                              #15 close
('fight',"Final round. It charges at full speed!"),                      #16
('tense',"Mum hangs up the phone."),                                     #17 insert
('tense',"She takes off her slipper..."),                                #18
('chaos',"One mighty slipper throw!"),                                   #19 GK
('chaos',"The hut flips over. Its legs kick the air."),                  #20
('tense',"Mum walks up to it. Slowly."),                                 #21
('tense',"She points at the doormat."),                                  #22
('whimsical',"\"Wipe. Your. Feet.\""),                                   #23 close
('whimsical',"The hut wipes its muddy feet. Very carefully."),           #24
('whimsical',"Then it sits down... and lays a giant golden egg!"),       #25 surprise
('warm',"The kid can't believe his eyes."),                              #26 react
('warm',"Mum hands the golden egg to the kid."),                         #27
('warm',"The hut tucks in its legs and falls asleep."),                  #28
('calm',"The kid is safe. And breakfast is sorted.")]                    #29 end
SHOTS=['wide','close','wide','wide','react','wide','wide','close','wide']+['wide']*6+['close','wide','insert','wide','wide','wide','wide','wide','close','wide','wide','react','wide','wide','end']
MIN={0:3.4,3:3.4,5:3.0,6:2.8,8:3.0,9:3.2,11:3.0,12:3.2,13:3.0,14:3.2,16:3.0,17:2.8,18:3.2,19:3.6,20:3.4,22:2.8,23:2.8,24:3.4,25:4.2,26:2.6,27:3.2,28:3.4,29:4.6}
HP=[(100,100)]*12+[(90,100),(90,100),(82,100),(82,100),(82,100),(82,100),(82,100),(4,100),(0,100)]+[(0,100)]*9
# ---------- characters
_hc={}
WIN=((252,470),(508,470))
def hutsp(openm,ph,eyes,sleep=False):
    k=(openm,ph,eyes,sleep)
    if k not in _hc:
        sp=(HUTO1() if ph else HUTO()) if openm else (HUT1() if ph else HUT0()); sp=sp.copy(); d=ImageDraw.Draw(sp)
        for i,(wx,wy) in enumerate(WIN):
            if eyes:
                d.rectangle([wx-44,wy-44,wx+44,wy+44],fill=(255,50,40)); d.ellipse([wx-20,wy-20,wx+20,wy+20],fill=(255,230,120))
                sg=1 if i==0 else -1; d.polygon([(wx-56,wy-70+sg*20),(wx+56,wy-70-sg*20),(wx+56,wy-50-sg*20),(wx-56,wy-50+sg*20)],fill=(40,24,14))
            if sleep:
                d.rectangle([wx-44,wy-44,wx+44,wy+44],fill=(70,50,40)); d.arc([wx-30,wy-20,wx+30,wy+20],10,170,fill=(255,214,120),width=8)
        _hc[k]=shade(sp)
    return _hc[k]
def hut(im,x,gy,t,s=HS,rot=0,openm=False,legs=1.0,dy=0,eyes=False,sy=1.0,sit=0.0,sleep=False,a=1.0,shadow=True):
    ph=int(t*3.2*legs)%2 if legs>0 else 0
    sp=hutsp(openm,ph,eyes,sleep)
    if sit>0: cut=int(lerp(1020,700,sit)); sp=sp.crop((0,0,760,cut))
    w=int(sp.width*s); h=int(sp.height*s*sy); p=sp.resize((w,h),Image.BILINEAR)
    bob=-abs(math.sin(t*3.2*legs*math.pi*0.5))*24*s if legs>0 else 0
    if shadow:
        g=Image.new('RGBA',(int(w*0.9),70),(0,0,0,0)); ImageDraw.Draw(g).ellipse([0,10,int(w*0.9),60],fill=(0,0,0,100)); g=g.filter(ImageFilter.GaussianBlur(10)); im.alpha_composite(g,(int(x-g.width/2),int(gy-35)))
    top=gy-0.9*h if sit<=0 else gy-h+int(lerp(0.1*h,10,sit))
    cy=top+h/2+bob+dy
    if rot: p=p.rotate(rot,expand=True,resample=Image.BICUBIC)
    if a<1: p.putalpha(p.getchannel('A').point(lambda v:int(v*a)))
    im.alpha_composite(p,(int(x-p.width/2),int(cy-p.height/2)))
    if eyes and not rot:
        for wx,wy in WIN: halo(im,x+(wx-380)*s,top+bob+dy+wy*s*sy,int(150*s),(255,60,40),90)
    return top+bob+dy
def person(im,key,x,P,s,t,flip=False,gy=GY,rot=0):
    sp=R.render(key,P,t); foot=sp.info.get('foot',(sp.width//2,sp.height)); sp=shade(sp)
    if flip: sp=sp.transpose(Image.FLIP_LEFT_RIGHT)
    bb=sp.getbbox() or (0,0,sp.width,sp.height); fx=foot[0] if not flip else sp.width-foot[0]; fy=bb[3]; s=s*1.3
    sp2=sp.resize((int(sp.width*s),int(sp.height*s)),Image.BILINEAR)
    if rot: sp2=sp2.rotate(rot,resample=Image.BICUBIC,expand=False)
    g=Image.new('RGBA',(int(160*s/0.585),40),(0,0,0,0)); ImageDraw.Draw(g).ellipse([0,5,g.width,35],fill=(0,0,0,90)); g=g.filter(ImageFilter.GaussianBlur(6)); im.alpha_composite(g,(int(x-g.width/2),int(gy-20)))
    im.alpha_composite(sp2,(int(x-fx*s),int(gy-fy*s)))
def PH(t): P=R.idle(t); P.update(item='phone',rsh=130,rel=110); return P
def mum(im,x,t,P=None,s=MS,gy=GY,rot=0): person(im,'mum2',x,P or PH(t),s,t,gy=gy,rot=rot)
KIDS=lambda e: S_('kidY'+e,lambda:shade(kidA(e)))
def kid(im,t,x=KX,base=KB,s=KS,e='calm',shake=0,dy=0):
    put(im,KIDS(e),x+math.sin(t*50)*shake,base,s,dy=dy)
def basket(im,x,y,s=1.0,eggs=True):
    d=ImageDraw.Draw(im,'RGBA')
    if eggs:
        for k,c in enumerate(((250,246,236),(236,200,150),(250,246,236))): ex=x-36*s+k*36*s; d.ellipse([ex-18*s,y-34*s,ex+18*s,y+10*s],fill=c+(255,),outline=(40,30,20,255),width=3)
    d.rounded_rectangle([x-60*s,y-14*s,x+60*s,y+50*s],int(14*s),fill=(190,140,80,255),outline=(40,26,14,255),width=4)
    for k in range(3): d.line([(x-52*s,y+2*s+k*16*s),(x+52*s,y+2*s+k*16*s)],fill=(140,96,50,255),width=3)
    d.arc([x-50*s,y-70*s,x+50*s,y+20*s],200,340,fill=(120,80,40,255),width=6)
def splats(im,x,y):
    d=ImageDraw.Draw(im,'RGBA')
    for dx,dy in ((-40,0),(30,10),(70,-4)): d.ellipse([x+dx-30,y+dy-10,x+dx+30,y+dy+12],fill=(250,250,240,255)); d.ellipse([x+dx-12,y+dy-6,x+dx+12,y+dy+8],fill=(255,190,40,255))
def egg(im,x,y,s=1.0,t=0,glow=True):
    if glow: halo(im,x,y,int(170*s),(255,220,90),int(110+40*math.sin(t*4)))
    d=ImageDraw.Draw(im,'RGBA'); d.ellipse([x-62*s,y-80*s,x+62*s,y+70*s],fill=(250,200,50,255),outline=(90,60,10,255),width=6)
    d.ellipse([x-34*s,y-56*s,x-6*s,y-14*s],fill=(255,246,190,230))
def slipper(im,x,y,rot=0,s=1.0):
    c=Image.new('RGBA',(int(170*s)+20,int(90*s)+20),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle([10,10,10+170*s,10+80*s],int(38*s),fill=(240,200,220,255),outline=(30,20,30,255),width=5)
    d.rounded_rectangle([10+20*s,10+16*s,10+100*s,10+64*s],int(24*s),fill=(200,60,100,255))
    c=c.rotate(rot,expand=True,resample=Image.BICUBIC); im.alpha_composite(c,(int(x-c.width/2),int(y-c.height/2)))
def mat(im):
    d=ImageDraw.Draw(im,'RGBA'); d.polygon([(MATX-80,GY-14),(MATX+86,GY-20),(MATX+96,GY+18),(MATX-74,GY+24)],fill=(150,100,50,255),outline=(50,30,14,255))
    for k in range(5): x=MATX-60+k*34; d.line([(x,GY-10),(x+6,GY+18)],fill=(120,76,36,255),width=4)
def door(im,k):
    d=ImageDraw.Draw(im,'RGBA')
    if k<=0: d.rectangle([250,1180,330,1330],fill=(90,56,40,255),outline=(20,14,20,255),width=5); d.ellipse([312,1250,322,1260],fill=(240,200,90,255))
    else:
        d.rectangle([250,1180,330,1330],fill=(255,214,130,255)); halo(im,290,1260,int(260*k),(255,210,120),int(120*k))
        d.polygon([(250,1180),(215,1170),(215,1340),(250,1330)],fill=(90,56,40,255),outline=(20,14,20,255))
def BG(t,lit=0.0,red=0.0):
    im=coast().copy(); door(im,lit); mat(im)
    if red>0: im.alpha_composite(Image.new('RGBA',(W,H),(255,30,30,int(40*red))))
    return im
def puffs(im,x,y,lt,col=(230,230,230),n=4,up=True):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*1.1+q/n)%1); px=x+(q-n/2)*30+20*e*(1 if q%2 else -1); py=y-(e*160 if up else -e*30); r=20+30*e
        d.ellipse([px-r,py-r,px+r,py+r],fill=col+(int(200*(1-e)),))
def zzz(im,x,y,lt):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(3):
        e=((lt*0.5+q/3)%1); d.text((x+e*90+q*10,y-e*200),"Z",font=A(int(50+40*e)),fill=(255,255,255,int(255*math.sin(math.pi*e))),anchor='mm',stroke_width=4,stroke_fill=(0,0,0,int(255*math.sin(math.pi*e))))
def bang(im,x,y,lt,ch="!"):
    d=ImageDraw.Draw(im,'RGBA'); s=1+0.08*math.sin(lt*6)
    d.ellipse([x-55*s,y-55*s,x+55*s,y+55*s],fill=(255,230,90,255),outline=(0,0,0,255),width=6); d.text((x,y),ch,font=A(int(84*s)),fill=(30,20,10),anchor='mm')
def shock_ring(im,x,y,e,col=(255,240,200),rmax=520):
    if 0<e<1:
        d=ImageDraw.Draw(im,'RGBA'); r=rmax*e; d.ellipse([x-r,y-r*0.35,x+r,y+r*0.35],outline=col+(int(230*(1-e)),),width=int(18*(1-e))+2)
def stern_head():
    def f():
        h=family.mum_head(); d=ImageDraw.Draw(h); cx,cy=190,160
        d.ellipse([cx-46,cy+34,cx+46,cy+92],fill=family.SKIN); d.line([(cx-30,cy+64),(cx+30,cy+64)],fill=(120,40,50),width=9)
        for sg in (-1,1): d.line([(cx+sg*90,cy-52),(cx+sg*22,cy-28)],fill=(110,60,36),width=14)
        return shade(h)
    return S_('mumstern',f)
def phone_head():
    def f():
        h=family.mum_head(); c=Image.new('RGBA',(h.width+120,h.height),(0,0,0,0)); c.alpha_composite(h,(0,0)); d=ImageDraw.Draw(c)
        d.rounded_rectangle([350,120,420,290],14,fill=(40,44,60),outline=(20,16,30),width=6); d.rounded_rectangle([362,136,408,272],8,fill=(120,200,255))
        d.ellipse([400,270,470,330],fill=family.SKIN,outline=(20,16,30),width=5)
        return shade(c)
    return S_('mumphone',f)
def phone_insert(lt,t):
    bg=BG(t).convert('RGB').resize((W//6,H//6)).filter(ImageFilter.GaussianBlur(3)).resize((W,H)).convert('RGBA')
    bg.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,120))); d=ImageDraw.Draw(bg,'RGBA')
    d.rounded_rectangle([330,560,750,1380],60,fill=(36,40,56,255),outline=(10,10,16,255),width=10); d.rounded_rectangle([356,610,724,1330],36,fill=(30,60,110,255))
    ended=lt>1.2
    d.ellipse([480,660,600,780],fill=(250,200,170,255)); d.text((540,840),"AUNTIE SUE",font=A(54),fill=(255,255,255),anchor='mm')
    d.text((540,910),"CALL ENDED" if ended else "47:%02d"%(12+int(lt)),font=A(44),fill=(255,120,120) if ended else (200,220,255),anchor='mm')
    press=lt>0.8; r=78 if not press else 70
    d.ellipse([540-r,1180-r,540+r,1180+r],fill=(230,50,60,255)); d.text((540,1180),"END",font=A(40),fill=(255,255,255),anchor='mm')
    if 0.5<lt<1.1:  # finger
        e=sm(clamp((lt-0.5)/0.3)); fy=lerp(1500,1200,e); d.rounded_rectangle([500,fy,580,fy+400],40,fill=(244,214,190,255),outline=(40,30,30,255),width=6)
    if 0.8<lt<1.3: d.ellipse([540-130,1180-130,540+130,1180+130],outline=(255,255,255,int(255*(1-(lt-0.8)/0.5))),width=8)
    return cam(bg,lt,2.8,1.0,1.1,0.5,0.5).convert('RGB')
# ---------- scenes
def scene(li,lt0,ld,t):
    HITS={9:[0.9],12:[0.5],13:[0.8],14:[1.0],19:[1.0]}
    hs=HITS.get(li,[]); lt=remap(lt0,hs); z0,z1,fx,fy,shk=1.0,1.06,0.5,0.62,0
    if li==1:
        fh=hutsp(False,0,True).crop((0,0,760,700)); return closeup(BG(t,red=0.5),fh,None,lt,col=(255,60,40)),True
    if li==4:
        f=reaction(BG(t,red=0.6),KIDS('shock'),lt,shake=6).convert('RGBA')
        e=clamp(lt/0.6); basket(f,700,lerp(1450,1750,e*e),2.0); d=ImageDraw.Draw(f,'RGBA')
        for q in range(3): ex=560+q*130; ey=lerp(1400,1820,clamp((lt-0.1*q)/0.7)**2); d.ellipse([ex-34,ey-46,ex+34,ey+40],fill=(250,246,236,255),outline=(40,30,20,255),width=5)
        return f.convert('RGB'),True
    if li==7:
        return closeup(BG(t,lit=1.0),phone_head(),None,lt,col=(255,140,190)),True
    if li==15:
        fh=hutsp(True,int(t*8)%2,True).crop((0,0,760,700)); f=closeup(BG(t,red=1.0),fh,None,lt,col=(255,40,30),tilt=-6).convert('RGBA')
        puffs(f,400,520,lt,col=(220,220,220),n=6); bang(f,860,620,lt,"!")
        return f.convert('RGB'),True
    if li==17: return phone_insert(lt,t),True
    if li==23:
        f=closeup(BG(t,lit=1.0),stern_head(),None,lt,col=(255,120,160)); return f,True
    if li==26:
        f=reaction(BG(t,lit=1.0),KIDS('shock'),lt,shake=2).convert('RGBA'); stars_burst(f,540,560,(lt*0.7)%1,n=10,col=(255,220,90)); return f.convert('RGB'),True
    # ---- wide farm shots
    red=1.0 if 3<=li<=5 else (0.6 if 9<=li<=19 else 0.0); lit=1.0 if 6<=li<=29 else 0.0
    if li==6: lit=sm(clamp((lt-0.5)/0.3))
    im=BG(t,lit,red); d=ImageDraw.Draw(im,'RGBA')
    hx,hgy,hrot,hopen,hlegs,hdy,heyes,hsy,hsit,hsleep=HX,GY,0,False,1.0,0,li>=3 and li<=20,1.0,0.0,False
    showm=li>=6; mx,mgy,mP,msc,mrot=MX,GY,None,MS,0
    ke,kshake,kbasket,ksplat,kegg=('scared' if li>=1 else 'shock'),0,li<4,li>=4,None
    if li==0:
        p=sm(clamp(lt/(ld*0.85))); hx=lerp(960,HX+60,p); hlegs=1.6 if p<1 else 0.4; shk=6*(1-p); z0,z1,fx,fy=1.08,1.0,0.6,0.62; ke='shock'; kshake=3
        if p<1: puffs(im,hx,GY,lt,col=(160,150,140),n=3,up=True)
    elif li==2:
        p=sm(clamp(lt/ld)); hx=lerp(HX+60,HX,p); hlegs=0.8; z0,z1,fx,fy=1.0,1.16,0.42,0.64; kshake=3
    elif li==3:
        hopen=lt>1.0; z0,z1,fx,fy=1.05,1.2,0.62,0.6; hlegs=0.3; kshake=4
    elif li==5:
        e=sm(clamp(lt/1.2)); hsy=1-0.18*e; hdy=60*e; hlegs=0.0 if lt>1.2 else 0.5; hopen=True; kshake=6; z0,z1,fx,fy=1.0,1.12,0.55,0.62
        if lt>1.2: aura(im,HX,GY-300,int(260),t,(255,60,40),k=sm(clamp((lt-1.2)/0.8)))
    elif li==6:
        hsy=0.82; hdy=60; hlegs=0; hopen=True; z0,z1,fx,fy=1.0,1.08,0.35,0.62
        mx,mgy,msc=290,1336,0.24; showm=lt>0.6
    elif li==8:
        p=sm(clamp(lt/(ld*0.9))); mx=lerp(290,MX,p); mgy=lerp(1336,GY,p); msc=lerp(0.24,MS,p); mP=PH(t); mP.update({k:v for k,v in R.walk(t,0.8,0.7).items() if k in('lhip','rhip','lkn','rkn','bob','lsh')}) if p<1 else None
        hlegs=0.4; z0,z1,fx,fy=1.0,1.06,0.45,0.62
        if lt>1.6: bang(im,HX,GY-760,lt,"?")
    elif li==9:
        hj=-260*math.sin(math.pi*clamp(lt/0.9)) if lt<0.9 else 0; hdy=hj; hlegs=2.0 if lt<0.9 else 0.2; z0,z1,fx,fy=1.0,1.04,0.5,0.62
        if lt>0.9:
            e=clamp((lt-0.9)/0.8); ground_crack(im,HX-120,GY+10,clamp((lt-0.9)/0.4),seed=9); ground_crack(im,HX-300,GY+20,clamp((lt-1.0)/0.5),seed=19)
            shock_ring(im,HX,GY,clamp((lt-0.9)/0.6),rmax=640,col=(255,220,160)); debris(im,HX-80,GY-40,e,seed=9,n=26,col=(90,80,70)); shk=10*(1-e)
    elif li==10:
        e=sm(clamp((lt-0.2)/0.5)); mx=lerp(MX,MX-70,e) if lt<1.6 else lerp(MX-70,MX,sm(clamp((lt-1.6)/0.5))); hlegs=0.3
        ground_crack(im,HX-120,GY+10,1.0,seed=9); ground_crack(im,HX-300,GY+20,1.0,seed=19); ground_crack(im,MX-60,GY+24,clamp((lt-0.3)/0.6),seed=29)
        z0,z1,fx,fy=1.0,1.08,0.4,0.62
        dd=ImageDraw.Draw(im,'RGBA'); bx,by=mx+40,GY-640; dd.rounded_rectangle([bx-10,by-60,bx+200,by+20],26,fill=(255,255,255,235),outline=(0,0,0,255),width=4); dd.polygon([(bx+20,by+18),(bx+50,by+18),(bx+10,by+60)],fill=(255,255,255,235)); dd.text((bx+95,by-20),"Mm-hmm...",font=A(36),fill=(30,30,40),anchor='mm')
    elif li==11:
        e=sm(clamp((lt-0.3)/0.9)); hx=lerp(HX,MX+300,e); hrot=-18*e; hdy=-140*math.sin(math.pi*e); hlegs=3.0; z0,z1,fx,fy=1.0,1.1,0.45,0.62
        if lt>0.3: speedlines(im,t,hx,GY-400,n=12,a=110); afterimage(im,hutsp(False,0,True).resize((150,200)),[(lerp(HX,hx,q/4),GY-380) for q in range(1,4)],70)
        mP=PH(t)
    elif li==12:
        mP=R.idle(t); mP.update(item='basket',rsh=100,rel=-40,lean=-6 if lt>0.5 else 0)
        if lt<0.5: hx=MX+300; hrot=-18
        else:
            e=sm(clamp((lt-0.5)/0.9)); hx=lerp(MX+300,HX,e); hrot=lerp(-18,10,e)*(1-e); hdy=-120*math.sin(math.pi*e); hlegs=2.5
            debris(im,MX+120,GY-380,clamp((lt-0.5)/1.2),seed=12,n=16,col=(120,190,255)); debris(im,MX+120,GY-380,clamp((lt-0.5)/1.2),seed=13,n=12,col=(255,140,160))
            shock_ring(im,MX+130,GY-360,clamp((lt-0.5)/0.6),rmax=420)
        z0,z1,fx,fy=1.0,1.06,0.4,0.62
    elif li==13:
        e=sm(clamp(lt/0.6)); hx=lerp(HX,MX+290,e); hopen=(int(lt/0.15)%2==0) if lt>0.2 else False; hrot=-10*e; hlegs=1.5
        mP=PH(t); mP['lean']=-10*sm(clamp((lt-0.6)/0.3)); z0,z1,fx,fy=1.0,1.1,0.45,0.62
    elif li==14:
        hx=MX+290; hopen=lt<0.9; hrot=-10; hlegs=0.5
        mP=PH(t)
        if lt>0.4: mP=R.idle(t); mP.update(lsh=-60,lel=-20); mP.update(item='phone',rsh=130,rel=110)
        if lt>1.0:
            e=sm(clamp((lt-1.0)/0.8)); hx=lerp(MX+290,HX,e); hrot=-10+14*e; bang(im,hx,GY-780,lt,"!")
        z0,z1,fx,fy=1.0,1.08,0.4,0.62
    elif li==16:
        e=sm(clamp((lt-0.3)/(ld-0.6))); hx=lerp(HX+80,MX+330,e); hlegs=4.0; hrot=-8; shk=8; z0,z1,fx,fy=1.0,1.12,0.45,0.62; hopen=True
        hx=hx if lt>0.3 else HX+80-40*lt
        speedlines(im,t,hx,GY-400,n=16,a=130); aura(im,hx,GY-320,int(260),t,(255,60,40)); puffs(im,hx+160,GY,lt,col=(160,150,140),n=4)
    elif li in (18,19):
        hx=MX+330 if li==18 else MX+330; hlegs=0.2; hrot=-8; hopen=True
        if li==18:
            im.alpha_composite(Image.new('RGBA',(W,H),(60,0,80,50))); hx=lerp(MX+340,MX+320,clamp(lt/ld))
            mP=R.idle(t); mP.update(item='slipper',rsh=lerp(10,160,sm(clamp(lt/0.8))),rel=-20,lsh=-20); aura(im,MX,GY-260,int(200),t,(255,120,190),k=sm(clamp(lt/1.2))); speedlines(im,t,MX,GY-300,n=10,a=80)
            z0,z1,fx,fy=1.0,1.18,0.38,0.62
        else:
            u=clamp(lt/0.6)*1.0 if lt<0.6 else 1.0+(lt-0.6)/0.15*0.2 if lt<0.75 else 1.2+(lt-0.75)
            mP=R.throw(min(u,1.7)); mP['item']='slipper' if lt<0.62 else None
            if 0.62<=lt<1.0:
                e=clamp((lt-0.62)/0.38); slipper(im,lerp(MX+90,hx-60,e),lerp(GY-430,GY-380,e)-60*math.sin(math.pi*e),rot=-lt*900,s=1.0+0.4*e)
                speedlines(im,t,lerp(MX+90,hx-60,e),GY-400,n=10,a=120)
            if lt>=1.0:
                e=clamp((lt-1.0)/1.0); hx=lerp(MX+330,HX+80,sm(e)); hrot=-8+190*sm(e); hdy=-300*math.sin(math.pi*e); hlegs=5.0; heyes=e<0.3
                slipper(im,lerp(hx-60,MX+120,e),GY-380-420*math.sin(math.pi*e*0.9),rot=lt*700,s=1.2)
                shock_ring(im,MX+300,GY-380,clamp((lt-1.0)/0.6),rmax=760,col=(255,170,210)); debris(im,MX+320,GY-380,clamp((lt-1.0)/1.3),seed=19,n=34,col=(200,160,90))
                if e<1: afterimage(im,hutsp(False,0,False).resize((180,240)),[(lerp(MX+330,hx,q/5),GY-400+hdy*q/5) for q in range(1,5)],80)
            z0=z1=1.0; fx,fy=0.5,0.62
    elif li==20:
        hx=HX+80; hrot=180; hdy=-40; hlegs=5.0; heyes=False; z0,z1,fx,fy=1.0,1.1,0.55,0.62
        stars_burst(im,hx,GY-560,(lt*0.8)%1,n=7); slipper(im,MX+110,GY-20,rot=8,s=0.9)
        if lt<0.4: shk=8
    elif li==21:
        p=sm(clamp(lt/(ld*0.9))); mx=lerp(MX,MX+110,p); mP=R.walk(t,0.5,0.5) if p<1 else R.idle(t); hx=HX+80; hsy=0.9; hdy=30; hlegs=0.0
        hx+=math.sin(t*40)*4; bubble_sweat(im,hx+200,GY-700,t); z0,z1,fx,fy=1.0,1.1,0.5,0.62
    elif li==22:
        mx=MX+110; mP=R.idle(t); mP.update(rsh=lerp(8,50,sm(clamp(lt/0.4))),rel=0); hx=HX+80; hsy=0.9; hdy=30; hlegs=0.0; hx+=math.sin(t*40)*3
        z0,z1,fx,fy=1.0,1.14,0.48,0.64
    elif li==24:
        mx=MX-60; mP=R.idle(t); mP.update(lsh=40,lel=-110,rsh=-40,rel=110)
        e=sm(clamp(lt/0.9)); hx=lerp(HX+80,MATX+60,e); hlegs=3.0 if lt>0.9 else 1.0; hdy=-14*abs(math.sin(t*14)) if lt>0.9 else 0
        if lt>0.9: puffs(im,MATX,GY-10,lt,col=(130,100,70),n=4,up=False); stars_burst(im,MATX,GY-40,((lt-0.9)*1.2)%1,n=6,col=(255,255,255))
        z0,z1,fx,fy=1.0,1.1,0.42,0.64
    elif li==25:
        mx=MX-60; mP=R.idle(t); mP.update(lsh=40,lel=-110,rsh=-40,rel=110); hx=MATX+60; hlegs=0.0
        hsit=sm(clamp((lt-0.2)/0.8)); hsy=1-0.08*math.sin(math.pi*clamp((lt-1.2)/0.5))
        if lt>1.6:
            e=sm(clamp((lt-1.6)/0.8)); egg(im,lerp(MATX+60,MATX-110,e),GY-70-90*math.sin(math.pi*e),0.9,t); stars_burst(im,MATX-110,GY-120,clamp((lt-2.2)/1.0),n=12,col=(255,220,90))
        z0,z1,fx,fy=1.0,1.14,0.4,0.64; ke='shock'
    elif li==27:
        mx=MX-60; hx=MATX+60; hsit=1.0; hlegs=0.0
        e=sm(clamp((lt-0.3)/1.4)); mP=R.idle(t); mP.update(lsh=-20,rsh=lerp(10,60,e),rel=lerp(0,-30,e))
        ex,ey=lerp(MATX-110,KX+40,e),lerp(GY-70,KB-150,e)-120*math.sin(math.pi*e); kegg=(ex,ey); ke='calm'
        z0,z1,fx,fy=1.0,1.1,0.32,0.64
    elif li==28:
        mx=MX-60; mP=R.idle(t); hx=MATX+60; hsit=1.0; hlegs=0.0; hsleep=True; kegg=(KX+40,KB-150); ke='calm'
        zzz(im,hx+120,GY-560,lt); z0,z1,fx,fy=1.0,1.12,0.55,0.62
    elif li==29:
        mx=MX-60; mP=R.wave(t) if lt<1.5 else R.idle(t); hx=MATX+60; hsit=1.0; hlegs=0.0; hsleep=True; kegg=(KX+40,KB-150); ke='calm'
        zzz(im,hx+120,GY-560,lt); fog(im,t,40); z0,z1,fx,fy=1.15,1.0,0.45,0.62
    if li>=27 or li==26: ksplat=True
    # ---- draw (hut behind the people)
    if li==6: hx=HX
    hut(im,hx,hgy,t,HS,rot=hrot,openm=hopen,legs=hlegs,dy=hdy,eyes=heyes,sy=hsy,sit=hsit,sleep=hsleep,shadow=hrot==0 or li==20)
    if li in (12,) and lt>=0.5 and lt<0.8: pass
    if ksplat: splats(im,KX+90,KB-6)
    if showm: mum(im,mx,t,mP,msc,mgy,mrot)
    kid(im,t,KX,KB,KS,ke,shake=kshake)
    if kbasket: basket(im,KX+80,KB-140,0.8)
    if kegg: egg(im,kegg[0],kegg[1],0.55,t)
    if li in (9,12,13,14,19): z0=z1=punch(lt0,hs,0.12)
    frm=cam(im,lt,ld,z0,z1,fx,fy,shake=shk,sd=li)
    hp={9:(HX-80,GY-40),12:(MX+130,GY-360),13:(MX+150,GY-440),14:(MX+180,GY-420),19:(MX+300,GY-380)}
    for h in hs: frm=hit(frm,lt0,h,*hp[li],seed=li+int(h*10),big=1.6 if li==19 else 0.9)
    if li==6: frm=sticker(frm,"WHAM!",330,900,lt-0.5,seed=6,col=(255,214,60),size=0.75)
    if li==9: frm=sticker(frm,"KA-BOOM!",560,820,lt0-0.9,seed=9,col=(255,140,60),size=0.85)
    if li==12: frm=sticker(frm,"BONK!",520,800,lt0-0.5,seed=12,col=(120,190,255),size=0.85)
    if li==13: frm=sticker(frm,"CHOMP!",600,780,lt0-0.4,seed=13,col=(255,90,90),size=0.85)
    if li==16: frm=sticker(frm,"STOMP STOMP!",560,800,lt-0.4,seed=16,col=(255,140,60),size=0.75)
    if li==19: frm=sticker(frm,"THWACK!",520,780,lt0-1.0,seed=19,col=(255,120,190),size=1.05)
    if li==20: frm=sticker(frm,"FLAIL!",640,760,lt-0.4,seed=20,col=(255,214,60),size=0.75)
    if li==24: frm=sticker(frm,"SCRUB SCRUB!",560,780,lt-1.0,seed=24,col=(160,230,140),size=0.75)
    if li==25: frm=sticker(frm,"PLOP!",420,800,lt-1.6,seed=25,col=(255,214,60),size=0.9)
    return frm
def overlay(li,lt,ld,t,frm,full):
    if 9<=li<=20 and not full:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"THE HUT","MUM",dl,dr)
    pills={9:("STOMP QUAKE",(170,40,40)),10:("SIDE STEP",(60,110,200)),11:("CHICKEN KICK",(170,40,40)),12:("LAUNDRY SHIELD",(60,110,200)),13:("DOOR CHOMP",(170,40,40)),
           14:("ONE-FINGER CLICK",(60,110,200)),16:("HOUSE RAM",(170,40,40)),18:("SLIPPER CHARGE",(60,110,200)),19:("FINAL SLIPPER",(60,110,200))}
    if li in pills and not full: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
SFX=[(0,0.0,'boom',1.0),(0,0.3,'rumble',.8),(0,0.6,'boomS',.6),(0,1.2,'boomS',.6),(0,1.8,'boomS',.6),(0,2.4,'boomS',.5),(1,0.0,'boom',1.1),(1,0.1,'growl',.8),
 (2,0.2,'pop',.7),(2,0.5,'shimmer',.6),(2,1.2,'boomS',.4),(3,0.2,'shimmer',.6),(3,1.0,'growl',1.0),(3,1.05,'crack',.5),(4,0.1,'heart',.8),(4,0.6,'crack',.8),(4,0.75,'crack',.6),(4,0.9,'heart',.8),
 (5,0.3,'rumble',.8),(5,1.2,'riser',.8),(5,1.4,'growl',.7),(6,0.5,'boom',1.0),(6,0.55,'clap',.8),(6,1.4,'pop',.6),(7,0.0,'boom',1.0),(7,0.2,'ring',.6),(7,1.0,'pop',.6),
 (8,0.3,'pop',.5),(8,0.9,'pop',.5),(8,1.6,'womp',.6),(9,0.2,'whoosh2',.8),(9,0.9,'boom',1.4),(9,0.95,'crack',1.0),(9,1.1,'rumble',.8),(10,0.3,'whoosh',.6),(10,1.0,'pop',.6),(10,1.6,'womp',.5),
 (11,0.3,'whoosh2',1.0),(11,0.8,'riser',.6),(12,0.5,'boom',1.2),(12,0.55,'clap',.8),(12,0.8,'pop',.6),(12,1.0,'pop',.6),(13,0.3,'growl',.8),(13,0.5,'clink',.7),(13,0.65,'clink',.7),(13,0.8,'boomS',1.0),
 (14,0.6,'pop',.6),(14,1.0,'clink',1.0),(14,1.05,'boomS',.8),(14,1.4,'womp',.6),(15,0.0,'growl',1.2),(15,0.4,'sizzle',.8),(15,1.2,'boomS',.6),
 (16,0.2,'riser',.9),(16,0.4,'boomS',.8),(16,0.8,'boomS',.8),(16,1.2,'boomS',.8),(16,1.6,'boomS',.8),(16,2.0,'boomS',.8),(17,0.85,'beep',.9),(17,1.2,'womp',.4),
 (18,0.2,'riser',1.0),(18,0.6,'shimmer',.8),(18,1.4,'heart',.8),(19,0.3,'whoosh2',1.0),(19,0.62,'whoosh',.9),(19,1.0,'boom',1.5),(19,1.02,'crack',1.1),(19,1.1,'clap',.9),(19,1.6,'whoosh2',.7),
 (20,0.0,'boomS',1.0),(20,0.3,'rumble',.6),(20,1.0,'pop',.5),(20,1.5,'pop',.5),(21,0.3,'heart',.6),(21,1.2,'heart',.6),(22,0.4,'pop',.7),(23,0.1,'boomS',.9),(23,0.6,'clap',.5),(23,1.2,'clap',.5),(23,1.8,'clap',.5),
 (24,0.4,'whoosh',.5),(24,1.0,'sizzle',.4),(24,1.6,'sizzle',.4),(24,2.2,'sizzle',.4),(25,0.6,'womp',.6),(25,1.6,'pop',1.0),(25,1.7,'shimmer',1.0),(25,2.2,'bell',.6),
 (26,0.1,'shimmer',.8),(26,0.8,'heart',.5),(27,0.5,'whoosh',.4),(27,1.6,'shimmer',.7),(28,0.5,'bell',.4),(28,1.6,'shimmer',.3),(29,0.6,'bell',.4),(29,2.0,'bell',.3)]
ST=S7(LINES,SHOTS,scene,overlay,SFX,intro,IL,seed=611,
      Y={'KID','KID.','KID!','MUM.','MUM','MUM?','SAVIOUR...','SLIPPER','SLIPPER...','GOLDEN','EGG!','EGG','SAFE.','CLICK.','BASKET.','FEET.','WIPE.','YOUR.'},
      R={'BABA',"YAGA'S",'HUT.','HUT','NIGHTMARE...','RED.','MOUTH.','POUNCE!','KICK!','STOMPS.','CRACKS!','ANGRY.','SPEED!'},
      B={'PHONE.','CHATTING.','DOORMAT.','ASLEEP.','SORTED.','EGGS.','ROAD.','THAT?'},minD=MIN,intro_caps=INTRO_CAPS,fade=0.01)
if __name__=='__main__':
    print(round(ST.END,1),[round(x,1) for x in ST.L])
