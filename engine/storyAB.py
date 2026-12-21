from gen6 import *
from fx6 import *
from eng7 import S7, sheet
from shots import shade, closeup, reaction, sticker
from dualwheel import card, frame as dwframe, A, spin_pos_n, BCY, RCY, BLAB, RLAB
from bg6 import allotment
import rig as R, rigdemo as RD, rar as RR, intro6 as I6, sprites7 as M7, sprites6 as SP, chars2 as C2
from chars2 import SS, INK
from PIL import ImageFont
import os, numpy as np
I6.ART.update({'wolf':M7.werewolf,'horse':M7.horseman,'ban':M7.banshee,'gasha':M7.gashadokuro,'moth':M7.mothman,'wen':M7.wendigo})
# Chupacabra (EPIC) vs Grim Reaper (GODLY) on the snowy allotment at night. STRONG WIN: the Reaper wins easily.
# Surprise: the one name in the Reaper's book tonight is TOOTH. He taps out the Chupacabra's rotten tooth - it was never
# evil, it had toothache for a hundred years. They all brush their teeth. Standalone: calm ending, no twist.
# Experiment: MYSTERY GUESS - at ~30 s "Whose name is it? Comment your guess now.", paid off at ~85 s.
REDS=[('wolf','WEREWOLF'),('silbon','EL SILBON'),('horse','HEADLESS HORSEMAN'),('krampus','KRAMPUS'),('moth','MOTHMAN'),('wen','WENDIGO'),('chupa','CHUPACABRA'),('hut',"BABA YAGA'S HUT"),('kappa','KAPPA'),('gasha','GASHADOKURO')]
BLUES=[('mum','MUM'),('roomba','ROOMBA'),('kappa','KAPPA'),('keys','THE KEYS'),('static','STATIC MAN'),('reaper','GRIM REAPER'),('ban','BANSHEE'),('krampus','KRAMPUS'),('shuck','BLACK SHUCK'),('dad','DAD')]
RT,BT=6,5
RC=[card(shade(I6.ART[k]()),n,i+1,(255,80,80),(255,80,80)) for i,(k,n) in enumerate(REDS)]
BC=[card(shade(I6.ART[k]()),n,i+11,(90,150,255),(90,150,255)) for i,(k,n) in enumerate(BLUES)]
TZ=1.3; RLAND=(1.35,2.9); BLAND=(1.45,3.3); IL=5.0
GK=19  # the one big swing (teaser source)
CX,CB,CS=240,1470,0.72; RX,RB,RS=610,1440,0.8; KX,KB,KS=860,1478,0.5
SHX,SHB=865,1052   # the shed wall
def teaser(t):
    lt0=0.88+t*0.45; li=GK
    frm=scene(li,lt0,ST.D[li],ST.L[li]+lt0); frm=safe_shift(frm)
    d=ImageDraw.Draw(frm,'RGBA'); pop=0.85+0.15*sm(clamp(t/0.12))
    for k,(txt,col) in enumerate((("CAN A CHUPACABRA",(255,255,255)),("BEAT DEATH HIMSELF?",(255,214,60)))):
        sz=int(108*pop)
        while d.textlength(txt,font=A(sz))>860: sz-=2
        d.text((W/2,1300+k*118),txt,font=A(sz),fill=col,anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
    if t<0.08: frm=flash(frm,0.45*(1-t/0.08))
    return frm
def intro(t):
    if t<TZ: return teaser(t)
    frm=dwframe(t,BC,RC,BT,RT,BLAND,RLAND,"16 - GRIM REAPER","7 - CHUPACABRA")
    if t<TZ+0.12: frm=flash(frm,1-(t-TZ)/0.12)
    if t>=RLAND[1] and t-RLAND[1]<2.6: frm=RR.rarity_fx(frm,'EPIC',t-RLAND[1],cy=RCY,seed=2,lab_y=RLAB)
    if t>=BLAND[1] and t-BLAND[1]<2.4: frm=RR.rarity_fx(frm,'GODLY',t-BLAND[1],cy=BCY,seed=3,lab_y=BLAB)
    return frm
def intro_events():
    ev=[('whoosh2',0.0,.9),('boom',0.27,1.3),('crack',0.29,.8),('pop',0.05,.6),('whoosh',TZ-0.05,.8)]
    for (a,b),n,T in ((RLAND,len(RC),RT),(BLAND,len(BC),BT)):
        last=0
        for k in range(int((b-a)*30)):
            tt=a+k/30; p=spin_pos_n(tt,a,b,T,n)
            if int(p)>last: last=int(p); ev.append(('tick',tt,.45))
    for nm,off,g in RR.RSFX['EPIC']: ev.append((nm,RLAND[1]+off,g))
    for nm,off,g in RR.RSFX['GODLY']: ev.append((nm,BLAND[1]+off,g))
    ev+=[('riser',IL-0.9,.6),('boom',IL-0.05,1.0)]
    return ev
INTRO_CAPS=[(TZ+0.1,2.6,"Red wheel: the nightmare..."),(2.6,3.4,"Blue wheel: the saviour..."),(3.4,IL,"Can he save the kid?")]
INTRO_MOODS=[(0.0,'fight'),(TZ,'tense'),(3.3,'ominous')]
LINES=[('ominous',"Something smashes through the allotment fence."),  #0 threat first
('ominous',"The Chupacabra. And tonight it's furious."),           #1 close
('tense',"The kid is all alone."),                                  #2 react
('fight',"It snarls. It drools. It charges!"),                      #3
('tense',"Then the lights go out. Even the snow stops."),           #4
('ominous',"Someone tall steps out of the dark."),                  #5
('fight',"The Grim Reaper. He's here to save the kid."),            #6 close
('tense',"But there is one name in his book tonight."),             #7 insert book
('tense',"Whose name is it? Comment your guess now."),              #8 EXPERIMENT: mystery guess
('tense',"Keep watching. This won't end how anyone thinks."),       #9 open loop (no hint)
('fight',"The Chupacabra leaps first!"),                            #10
('chaos',"It flies straight through him... and into the shed!"),    #11
('fight',"So it fires its spikes instead!"),                        #12
('fight',"The Reaper spins his scythe like a fan."),                #13
('ominous',"One spike gets through. He is not amused."),            #14 close
('fight',"He slams the ground. Skeleton hands burst out!"),         #15
('chaos',"They play catch with the Chupacabra!"),                   #16
('ominous',"It gets up again. Its eyes burn red."),                 #17 close
('chaos',"One last charge. Full speed!"),                           #18
('chaos',"The Reaper swings only once."),                           #19 GK
('tense',"It's over. The Chupacabra can't get up."),                #20
('tense',"But the Reaper opens his book again..."),                 #21
('tense',"And slowly lifts the scythe."),                           #22
('tense',"The kid can't look."),                                    #23 react
('whimsical',"One tiny tap..."),                                    #24
('whimsical',"A tooth. One rotten old tooth!"),                     #25 insert
('whimsical',"That was the name in the book."),                     #26 insert
('warm',"The Chupacabra was never evil."),                          #27
('warm',"It just had toothache. For a hundred years."),             #28
('warm',"The Reaper pays it one shiny coin."), #29
('warm',"The Chupacabra says sorry with a hug."),               #30
('calm',"The kid is safe. And everyone brushes their teeth tonight.")] #31 end
SHOTS=['wide','close','react','wide','wide','wide','close','insert','insert2','wide','wide','wide','wide','wide','close','wide','wide','close','wide','wide','wide','wide','wide','react','wide','insert','insert2','wide','wide','wide','wide','end']
MIN={0:3.0,3:3.0,4:3.4,5:2.8,7:3.0,8:3.4,10:2.6,11:3.5,12:2.8,13:3.2,15:3.4,16:3.7,18:2.5,19:3.8,22:2.8,24:2.8,25:3.0,26:3.2,28:3.4,29:3.4,30:3.2,31:4.8}
HP=[(100,100)]*11+[(88,100),(88,100),(76,100),(76,93),(62,93),(30,93),(30,93),(30,93),(0,93)]+[(0,93)]*12
# ---------- characters
def _ch(kind):
    limp=kind in('limp','happy'); im=SP.chupacabra(limp=limp,mouth=(kind!='happy')).copy()
    s=SS(460,660); cx=230; sk=(104,128,96)
    if kind!='happy': (s.ell([cx+62,168,cx+120,236],sk,None),s.arc([cx+62,168,cx+120,236],290,80,INK,7))   # a slightly puffy cheek (tiny detail for re-watchers)
    if kind=='happy':
        for sg in(-1,1):
            s.ell([cx+sg*48-36,72,cx+sg*48+36,166],sk,None); s.arc([cx+sg*48-28,108,cx+sg*48+28,160],195,345,INK,9)
            s.ell([cx+sg*84-18,170,cx+sg*84+18,192],(255,150,150),None)
        s.ell([cx-70,158,cx+70,262],(128,150,112),None); s.ell([cx-10,166,cx+10,180],(40,30,30),None)
        s.chord([cx-58,166,cx+58,252],8,172,(60,14,24)) if hasattr(s,'chord') else s.rr([cx-54,204,cx+54,246],18,(60,14,24),INK)
        for k in range(5):
            if k==3: continue   # the gap
            s.poly_o([(cx-46+k*20,206),(cx-37+k*20,228),(cx-28+k*20,206)],(250,246,230),None)
    if kind=='limp':
        for sg in(-1,1):
            x=cx+sg*48; s.ell([x-32,96,x+32,164],sk,None)
            s.line([(x-20,112),(x+20,150)],INK,9); s.line([(x-20,150),(x+20,112)],INK,9)
    im.alpha_composite(s.out()); return shade(im)
CH=lambda k='angry': S_('chAB'+k,lambda:_ch(k))
def chupa(im,x,base,s=CS,t=0,kind='angry',rot=0,sq=0.0,glow=0.0,a=1.0,flip=False,dy=0):
    sp=CH(kind); br=1+0.02*math.sin(t*4)
    if glow: halo(im,x,base-sp.height*s*0.6,int(200*s*(1+0.2*glow)),(255,50,40),int(150*glow))
    put(im,sp,x,base,s,rot=rot,sx=1+sq,sy=(1-sq)*br,a=a,flip=flip,dy=dy,shadow=abs(rot)<5)
def cface(k='angry'): return S_('cfAB'+k,lambda:CH(k).crop((50,20,410,340)))
def rface(): return S_('rfAB',lambda:shade(C2.reaper()).crop((0,0,420,470)))
def reap(im,x,base,t,P=None,item='scythe',face=-1,a=1.0,s=RS,rot=0):
    P=dict(P or R.idle(t))
    if item: P['item']=item
    sp=shade(R.render('reaper',P,t))
    if a<1: sp=sp.copy(); sp.putalpha(sp.getchannel('A').point(lambda v:int(v*a)))
    if a>0.5: halo(im,x,base-560*s,int(300*s),(140,255,170),int(40*a))
    RD.place(im,sp,x,base+8*math.sin(t*2.2),s,face=face,rot=rot)
def _kidhide():
    im=kidA('scared').copy(); s=SS(380,560); cx=190; sk=(244,222,200)
    for sg in(-1,1):
        s.poly_o([(cx+sg*92,390),(cx+sg*140,380),(cx+sg*104,196),(cx+sg*60,206)],(70,100,190))
        s.ell([cx+sg*52-48,134,cx+sg*52+48,222],sk)
        for k in range(4): s.rr([cx+sg*52-44+k*23,112,cx+sg*52-24+k*23,180],10,sk,INK)
    im.alpha_composite(s.out()); return im
def KIDS(e): return S_('kidAB'+e,lambda:shade(_kidhide() if e=='hide' else kidA(e)))
def kid(im,t,x=KX,base=KB,s=KS,e='calm',shake=0,dy=0): put(im,KIDS(e),x+math.sin(t*50)*shake,base,s,dy=dy)
# ---------- place: the allotment in snow, fairy lights on the shed
LX=[(690+k*38,668-abs(5-k)*-2+14*math.sin(k*1.3)) for k in range(10)]
def _bg(broken):
    im=TNT(allotment().copy(),(16,26,84),0.62); d=ImageDraw.Draw(im,'RGBA'); r=random.Random(21)
    for _ in range(90): x=r.uniform(0,W); y=r.uniform(260,730); q=r.uniform(1,2.6); d.ellipse([x-q,y-q,x+q,y+q],fill=(255,255,255,int(r.uniform(80,220))))
    halo(im,420,810,170,(210,225,255),120); d.ellipse([352,742,488,878],fill=(240,244,255,255)); d.ellipse([380,770,410,796],fill=(214,222,240,255)); d.ellipse([436,820,458,838],fill=(214,222,240,255))
    d.polygon([(0,900),(260,760),(520,860),(800,740),(1080,860),(1080,884),(800,768),(520,886),(260,786),(0,926)],fill=(196,210,240,255))
    # snowy ground with soft furrows
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(lay)
    g.rectangle([0,1090,W,H],fill=(188,204,238,215))
    for q in range(6):
        y=1096+q*95; g.rectangle([0,y+30,W,y+52+q*4],fill=(120,138,190,150))
        for k in range(6+q):
            x=(k+0.5)*W/(6+q)+(q%2)*20; rr=18+q*5; g.ellipse([x-rr,y-rr*0.5+10,x+rr,y+rr*0.8+10],fill=(226,236,255,255),outline=(120,138,190,255),width=3)
    im.alpha_composite(lay)
    # snow on fence, shed roof
    for x in range(0,W,90): d.ellipse([x-6,978,x+28,1000],fill=(236,242,255,255))
    d.polygon([(672,654),(870,528),(1068,654),(1046,668),(1000,648),(950,664),(880,628),(820,662),(760,640),(700,672)],fill=(236,242,255,255),outline=(110,128,180,255))
    d.rectangle([700,1040,1040,1062],fill=(226,236,255,255))
    if broken:
        d.rectangle([150,984,336,1094],fill=(24,26,62,255)); d.rectangle([150,1074,336,1100],fill=(188,204,238,255))
        for pts in ([(150,1000),(178,984),(170,1090),(150,1090)],[(310,1040),(336,990),(336,1092),(316,1092)],[(180,1076),(270,1046),(276,1060),(186,1094)]): d.polygon(pts,fill=(118,104,130,255),outline=(30,24,50,255))
    return im
_BG={}
def lights(im,t,on=1.0,out=0):
    d=ImageDraw.Draw(im,'RGBA'); cols=[(255,90,90),(255,220,90),(110,230,130),(110,180,255)]
    pts=[(690+k*40,676+18*math.sin(k*0.9)) for k in range(10)]; d.line(pts,fill=(20,30,40,255),width=4)
    for k,(x,y) in enumerate(pts):
        lit=k>=out and (0.6+0.4*math.sin(t*3+k*1.7))*on
        c=cols[k%4]
        if lit: halo(im,x,y+12,34,c,int(170*lit))
        d.ellipse([x-9,y+2,x+9,y+26],fill=(c if lit else (60,60,80))+(255,),outline=(20,20,40,255),width=2)
def snow(im,t,k=1.0,seed=5,n=70):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for q in range(n):
        sp=r.uniform(90,220); x=(r.uniform(0,W)+30*math.sin(t*0.9+q))%W; y=(r.uniform(0,H)+t*sp)%H; z=r.uniform(3,8); d.ellipse([x-z,y-z,x+z,y+z],fill=(255,255,255,int(210*k)))
def BG(t,broken=True,out=0,ts=None,dark=0.0):
    if broken not in _BG: _BG[broken]=_bg(broken)
    if True not in _BG: _BG[True]=_bg(True)
    im=_BG[broken].copy(); lights(im,t,out=out); 
    if dark>0: im.alpha_composite(Image.new('RGBA',(W,H),(4,6,24,int(150*dark))))
    snow(im,t if ts is None else ts); return im
def CLEAN(): return S_('cleanAB',lambda:_BG[True].crop((0,1600,W,H)))
def _cm():
    a=np.clip((np.arange(320)-20)/100,0,1)*255; return Image.fromarray(np.repeat(a[:,None],W,1).astype(np.uint8))
def CLEANM(): return S_('cleanmAB',_cm)
def blurbg(t,shade_=(0,0,0,130)):
    f=BG(t).convert('RGB').resize((W//6,H//6)).filter(ImageFilter.GaussianBlur(3)).resize((W,H)).convert('RGBA'); f.alpha_composite(Image.new('RGBA',(W,H),shade_)); return f
# ---------- props / fx
def shock_ring(im,x,y,e,col=(255,240,200),rmax=520):
    if 0<e<1:
        d=ImageDraw.Draw(im,'RGBA'); r=rmax*e; d.ellipse([x-r,y-r*0.4,x+r,y+r*0.4],outline=col+(int(230*(1-e)),),width=int(18*(1-e))+2)
def bang(im,x,y,lt,ch="!"):
    d=ImageDraw.Draw(im,'RGBA'); s=1+0.08*math.sin(lt*6)
    d.ellipse([x-55*s,y-55*s,x+55*s,y+55*s],fill=(255,230,90,255),outline=(0,0,0,255),width=6); d.text((x,y),ch,font=A(int(84*s)),fill=(30,20,10),anchor='mm')
def hearts(im,x,y,lt,n=4):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*0.6+q/n)%1); hx=x+(q-n/2)*50+20*math.sin(lt*3+q); hy=y-e*220; s=18+10*e; a=int(255*math.sin(math.pi*e))
        d.ellipse([hx-s,hy-s,hx,hy],fill=(255,90,120,a)); d.ellipse([hx,hy-s,hx+s,hy],fill=(255,90,120,a)); d.polygon([(hx-s,hy-s/2),(hx+s,hy-s/2),(hx,hy+s)],fill=(255,90,120,a))
def drool(im,x,y,lt,n=4):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n): e=((lt*1.5+q/n)%1); px=x-24+q*16; d.ellipse([px-6,y+e*130-10,px+6,y+e*130+10],fill=(170,220,255,int(230*(1-e))))
def dizzy(im,x,y,lt):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(4):
        a=lt*4+q*math.pi/2; d.regular_polygon((x+math.cos(a)*80,y+math.sin(a)*24,17),5,rotation=lt*200,fill=(255,230,90,255),outline=(0,0,0,255))
def spike(d,px,py,ang,s=1.0):
    P=lambda a,r:(px+math.cos(ang+a)*r*s,py+math.sin(ang+a)*r*s)
    d.line([(px,py),(px-math.cos(ang)*90*s,py-math.sin(ang)*90*s)],fill=(255,130,100,130),width=9)
    d.polygon([P(0,48),P(2.6,28),P(-2.6,28)],fill=(236,66,60,255),outline=(30,10,10,255))
def spin_scythe(im,x,y,ang,L=230,blur=True):
    d=ImageDraw.Draw(im,'RGBA')
    if blur:
        halo(im,x,y,int(L*0.8),(140,255,170),120)
        for q in range(5): d.arc([x-L-10+q*16,y-L-10+q*16,x+L+10-q*16,y+L+10-q*16],math.degrees(ang)+q*20,math.degrees(ang)+120+q*20,fill=(190,255,210,200-q*30),width=10); d.arc([x-L+q*16,y-L+q*16,x+L-q*16,y+L-q*16],math.degrees(ang)+180+q*20,math.degrees(ang)+300+q*20,fill=(190,255,210,200-q*30),width=10)
    c,s=math.cos(ang),math.sin(ang); a0=(x-c*L*0.8,y-s*L*0.8); a1=(x+c*L*0.8,y+s*L*0.8)
    d.line([a0,a1],fill=(24,18,30,255),width=22); d.line([a0,a1],fill=(120,84,50,255),width=12)
    n=(-s,c); d.polygon([a1,(a1[0]+n[0]*60+c*40,a1[1]+n[1]*60+s*40),(a1[0]+n[0]*170-c*30,a1[1]+n[1]*170-s*30),(a1[0]+n[0]*60-c*10,a1[1]+n[1]*60-s*10)],fill=(214,220,232,255),outline=(24,18,30,255))
def bonehand(im,x,base,h,grab=0.0,t=0,lean=0):
    if h<=4: return
    d=ImageDraw.Draw(im,'RGBA'); col=(236,232,216,255); ol=(40,34,50,255); tx=x+lean; ty=base-h
    d.ellipse([x-70,base-18,x+70,base+18],fill=(70,64,100,255))
    for off in(-12,12): d.line([(x+off,base),(tx+off,ty)],fill=ol,width=22); d.line([(x+off,base),(tx+off,ty)],fill=col,width=13)
    d.ellipse([tx-36,ty-30,tx+36,ty+24],fill=col,outline=ol,width=5)
    for k in range(5):
        a=math.radians(-90+(k-2)*lerp(24,40,1-grab)+4*math.sin(t*9+k)); L=62 if k not in(0,4) else 48
        p1=(tx+math.cos(a)*L,ty-6+math.sin(a)*L); a2=a+(2-k)*0.5*grab; p2=(p1[0]+math.cos(a2)*46,p1[1]+math.sin(a2)*46)
        d.line([(tx,ty-6),p1,p2],fill=ol,width=22,joint='curve'); d.line([(tx,ty-6),p1,p2],fill=col,width=13,joint='curve')
        for p in(p1,p2): d.ellipse([p[0]-10,p[1]-10,p[0]+10,p[1]+10],fill=col,outline=ol,width=3)
def tooth(im,x,y,s=1.0,ang=0.0,glow=True):
    k=int(260*s); c=Image.new('RGBA',(k,k),(0,0,0,0)); d=ImageDraw.Draw(c); q=lambda *p:[(a*s,b*s) for a,b in p]
    if glow: halo(im,x,y,int(130*s),(255,240,170),120)
    d.polygon(q((60,60),(95,40),(130,56),(165,40),(200,60),(206,120),(184,160),(172,232),(150,232),(130,170),(110,232),(88,232),(76,160),(54,120)),fill=(250,240,196,255),outline=(50,36,30,255))
    d.line(q((60,60),(95,40),(130,56),(165,40),(200,60),(206,120),(184,160),(172,232),(150,232),(130,170),(110,232),(88,232),(76,160),(54,120),(60,60)),fill=(50,36,30,255),width=max(2,int(8*s)),joint='curve')
    d.ellipse([140*s,70*s,192*s,116*s],fill=(112,84,40,255)); d.ellipse([154*s,80*s,178*s,104*s],fill=(48,32,20,255)); d.ellipse([78*s,120*s,100*s,140*s],fill=(170,140,70,255))
    if ang: c=c.rotate(ang,expand=True,resample=Image.BICUBIC)
    im.alpha_composite(c,(int(x-c.width/2),int(y-c.height/2)))
def coin(im,x,y,s,t):
    d=ImageDraw.Draw(im,'RGBA'); w=abs(math.cos(t*5))*40*s+6; halo(im,x,y,int(70*s),(255,220,90),150)
    d.ellipse([x-w,y-40*s,x+w,y+40*s],fill=(255,210,70,255),outline=(120,80,20,255),width=5); d.ellipse([x-w*0.6,y-24*s,x+w*0.6,y+24*s],outline=(200,150,40,255),width=4)
def smallbook(im,x,y,s=1.0,t=0,face=-1):
    d=ImageDraw.Draw(im,'RGBA'); halo(im,x,y,int(130*s),(140,255,170),130)
    for sg in(-1,1):
        d.polygon([(x,y-50*s),(x+sg*100*s,y-74*s),(x+sg*100*s,y+44*s),(x,y+66*s)],fill=(50,34,70,255),outline=(20,14,30,255))
        d.polygon([(x,y-44*s),(x+sg*90*s,y-66*s),(x+sg*90*s,y+34*s),(x,y+54*s)],fill=(240,228,196,255),outline=(20,14,30,255))
        for k in range(3): d.line([(x+sg*14*s,y-20*s+k*20*s),(x+sg*76*s,y-34*s+k*20*s)],fill=(150,130,110,255),width=4)
_lora=ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fonts','Lora-Italic-Variable.ttf'),92)
_lorab=ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fonts','Lora-Italic-Variable.ttf'),150)
def bookinsert(lt,t,reveal):
    f=blurbg(t,(6,4,20,170)); halo(f,540,840,430,(140,255,170) if not reveal else (255,220,130),130)
    d=ImageDraw.Draw(f,'RGBA'); y0,y1=430,1270
    d.rounded_rectangle([70,y0-30,1010,y1+30],30,fill=(48,30,66,255),outline=(18,12,28,255),width=10)
    for x0,x1 in((100,532),(548,980)):
        d.rounded_rectangle([x0,y0,x1,y1],14,fill=(240,228,196,255),outline=(120,96,70,255),width=5)
        for k in range(9): d.line([(x0+36,y0+250+k*62),(x1-36,y0+250+k*62)],fill=(206,190,156,255),width=3)
    d.line([(540,y0-20),(540,y1+20)],fill=(18,12,28,255),width=12)
    # left page: a little skull
    cx,cy=316,800; d.ellipse([cx-120,cy-140,cx+120,cy+80],fill=(250,246,230,255),outline=(60,46,40,255),width=8); d.rounded_rectangle([cx-64,cy+50,cx+64,cy+130],18,fill=(250,246,230,255),outline=(60,46,40,255),width=8)
    for sg in(-1,1): d.ellipse([cx+sg*50-34,cy-50,cx+sg*50+34,cy+24],fill=(40,30,34,255))
    d.polygon([(cx,cy+20),(cx-16,cy+48),(cx+16,cy+48)],fill=(40,30,34,255))
    for k in range(4): d.line([(cx-36+k*24,cy+66),(cx-36+k*24,cy+124)],fill=(60,46,40,255),width=6)
    d.text((764,y0+130),"Tonight",font=_lora,fill=(70,40,40),anchor='mm'); d.line([(610,y0+190),(918,y0+190)],fill=(70,40,40,255),width=6)
    if not reveal:
        # the name, hidden by a bony thumb and shadow
        d.line([(620+k*4,800+16*math.sin(k*0.7)) for k in range(72)],fill=(70,40,40,255),width=9)
        for k in range(6): d.ellipse([590-10*k,720-10*k,940+10*k,890+10*k],fill=(20,14,34,46))
        x=760+14*math.sin(lt*2)
        d.line([(1010,1190),(x+40,840)],fill=(40,34,50,255),width=74); d.line([(1010,1190),(x+40,840)],fill=(236,232,216,255),width=56)
        d.ellipse([x-90,740,x+90,890],fill=(236,232,216,255),outline=(40,34,50,255),width=9); d.ellipse([x-60,758,x+30,820],fill=(250,248,236,255))
    else:
        if lt>0.3: stars_burst(f,764,790,0.35+0.65*((lt-0.3)*0.6%1),n=12,col=(240,170,40))
        p=sm(clamp((lt-0.3)/0.5)); sc=max(0.05,1.25-0.25*p) 
        if lt>0.3:
            tl=Image.new('RGBA',(440,260),(0,0,0,0)); ImageDraw.Draw(tl).text((220,130),"Tooth",font=_lorab,fill=(170,30,40,255),anchor='mm'); tl=tl.resize((int(440*sc),int(260*sc))).rotate(5,expand=True,resample=Image.BICUBIC)
            f.alpha_composite(tl,(int(764-tl.width/2),int(790-tl.height/2)))
        if lt>1.2:
            e=clamp((lt-1.2)/0.3); d=ImageDraw.Draw(f,'RGBA'); pts=[(690,1040),(750,1110),(860,950)]
            d.line(pts[:2] if e<0.5 else pts,fill=(50,160,80,255),width=26,joint='curve')
    return cam(f,lt,3.2,1.0,1.08,0.6,0.45)
def mystery(lt,t):
    f=Image.new('RGBA',(W,H),(38,16,70,255)); d=ImageDraw.Draw(f,'RGBA')
    for q in range(18):
        a=q*math.pi/9+lt*0.4; d.polygon([(540,850),(540+math.cos(a)*1500,850+math.sin(a)*1500),(540+math.cos(a+0.17)*1500,850+math.sin(a+0.17)*1500)],fill=(70,32,120,255))
    for k,(g,cx,cy,w) in enumerate(((cface(),255,640,360),(KIDS('shock').crop((40,10,340,300)),825,640,330),(rface().crop((60,0,360,300)),540,1080,360))):
        p=sm(clamp((lt-k*0.3)/0.3))
        if p<=0: continue
        w2=int(w*(p*(1.0+0.04*math.sin(lt*6+k*2)))); h2=int(g.height*w2/g.width); r=int(200*p)
        d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=((170,40,50),(230,170,40),(40,110,90))[k]+(255,),outline=(255,255,255,255),width=9)
        q=g.resize((max(2,w2),max(2,h2)),Image.LANCZOS); f.alpha_composite(q,(int(cx-q.width/2),int(cy-q.height/2)))
        if lt>0.9:
            s=1+0.15*math.sin(lt*8+k*2); d.text((cx+150,cy-140),"?",font=A(int(170*s)),fill=(255,214,60),anchor='mm',stroke_width=10,stroke_fill=(0,0,0))
    return f.convert('RGB')
def brush(im,x,y,t,col,s=1.0,ph=0.0,face=1):
    d=ImageDraw.Draw(im,'RGBA'); x=x+22*s*math.sin(t*12+ph)
    d.line([(x,y),(x+face*150*s,y+40*s)],fill=(20,16,30,255),width=int(24*s)); d.line([(x,y),(x+face*150*s,y+40*s)],fill=col+(255,),width=int(15*s))
    d.rounded_rectangle([min(x-face*10*s,x+face*50*s),y-18*s,max(x-face*10*s,x+face*50*s),y+4*s],4,fill=(250,250,255,255),outline=(20,16,30,255),width=3)
    for q in range(7):
        a=q*0.9+t*3; d.ellipse([x+math.cos(a)*34*s-13*s,y+math.sin(a)*14*s-13*s,x+math.cos(a)*34*s+13*s,y+math.sin(a)*14*s+13*s],fill=(255,255,255,240),outline=(190,215,240,255),width=2)
    for q in range(3):
        e=((t*0.6+q/3+ph)%1); r=(10+14*e)*s; bx=x+(q-1)*40*s+14*math.sin(t*2+q); by=y-40*s-e*170*s; d.ellipse([bx-r,by-r,bx+r,by+r],outline=(230,245,255,int(230*(1-e))),width=4)
def slash(im,x,y,e,R_=420,col=(170,255,200)):
    if not 0<e<1: return
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(6): d.arc([x-R_+q*12,y-R_+q*12,x+R_-q*12,y+R_-q*12],100+q*6,100+190*min(1,e*2.5)-q*4,fill=col+(int((230-q*32)*(1-e)),),width=int(34-q*4))
# ---------- scenes
def scene(li,lt0,ld,t):
    HITS={11:[1.0],13:[1.4],15:[0.9],16:[0.6,1.2,1.8],19:[1.0],24:[1.1]}
    hs=HITS.get(li,[]); lt=remap(lt0,hs,stop=0.08,slow=0.25) if li==16 else remap(lt0,hs); z0,z1,fx,fy,shk=1.0,1.07,0.5,0.62,0
    if li==1:
        f=closeup(BG(t),cface(),None,lt,col=(255,60,40),tilt=-6).convert('RGBA'); drool(f,540,1180,lt); return f.convert('RGB'),True
    if li==2: return reaction(BG(t),KIDS('shock'),lt,shake=6),True
    if li==6: return closeup(BG(t,out=10,ts=0),rface(),None,lt,col=(140,255,170)),True
    if li==7: return bookinsert(lt,t,False).convert('RGB'),True
    if li==8: return mystery(lt,t),True
    if li==14:
        f=closeup(BG(t),rface(),None,lt,col=(140,255,170)).convert('RGBA'); d=ImageDraw.Draw(f,'RGBA')
        if lt<0.35: e=lt/0.35; spike(d,lerp(-60,330,e),lerp(300,620,e),0.6,2.2)
        else: spike(d,330+4*math.sin(lt*40)*max(0,1-lt),620,0.6,2.2); bang(f,800,600,lt,"!")
        return f.convert('RGB'),True
    if li==17:
        f=closeup(BG(t),cface(),None,lt,col=(255,30,20),tilt=-6).convert('RGBA'); s=min(1000/360,1150/320)*(1+0.06*lt)
        fy0=1380-320*s
        for sg in(-1,1): eyeglow(f,540+sg*48*s,fy0+110*s,0.9+0.5*sm(clamp(lt/0.8))+0.1*math.sin(lt*20))
        return f.convert('RGB'),True
    if li==23:
        return reaction(BG(t),KIDS('hide'),lt,shake=5),True
    if li==25:
        f=blurbg(t,(30,20,60,150)); stars_burst(f,540,820,(lt*0.6)%1,n=12,col=(255,230,130)); p=0.7+0.3*sm(clamp(lt/0.25)); tooth(f,540,830+10*math.sin(lt*3),2.4*p,ang=10*math.sin(lt*2.4))
        d=ImageDraw.Draw(f,'RGBA')
        for q in range(3):   # pong!
            pts=[(300+q*230+18*math.sin(k*0.9+lt*5),560-k*26) for k in range(8)]; d.line(pts,fill=(150,220,90,180),width=12,joint='curve')
        return f.convert('RGB'),True
    if li==26: return bookinsert(lt,t,True).convert('RGB'),True
    # ---- wide allotment shots
    broken=not(li==0 and lt<0.5); out=0; ts=None; dark=0.0
    if li==4: out=int(clamp(lt/1.6)*10); ts=t if lt<1.6 else ST.L[4]+1.6; dark=sm(clamp(lt/1.6))
    if li==5: out=10; ts=ST.L[4]+1.6; dark=1-0.4*sm(clamp(lt/ld))
    if li==9: dark=0.35
    im=BG(t,broken,out,ts,dark); d=ImageDraw.Draw(im,'RGBA')
    c=dict(x=CX,base=CB,s=CS,kind='angry',rot=0,sq=0.0,glow=0.0,a=1.0,flip=False,dy=-8*abs(math.sin(t*5))); showc=True
    r_=dict(x=RX,base=RB,P=None,item='scythe',face=-1,a=1.0,rot=0); showr=li>=6
    kx,ke,ksh,kdy=KX,'scared',(3 if li<=22 else 0),0; back=False; post=[]
    if li==0:
        ke='calm' if lt<0.6 else 'shock'; ksh=0
        e=sm(clamp((lt-0.5)/0.9)); showc=lt>0.5; c.update(x=lerp(243,CX+40,e),base=lerp(1100,CB,e)-260*math.sin(math.pi*e),s=lerp(0.4,CS,e),dy=0)
        if lt>0.5: post.append(('debris',243,1040,clamp((lt-0.5)/1.3),3,26,(130,112,120))); post.append(('ring',243,1050,clamp((lt-0.5)/0.6),420))
        shk=12 if 0.5<lt<0.8 or 1.4<lt<1.7 else 0; z0,z1,fx,fy=1.18,1.0,0.5,0.62
        if lt<0.5: z0=z1=1.18
    elif li==3:
        p=sm(clamp((lt-1.2)/(ld-1.3))); c.update(x=lerp(CX+40,600,p),dy=-60*abs(math.sin(lt*9))*p,rot=-14*p,glow=0.6); ksh=6; ke='shock' if lt>1.2 else 'scared'
        post.append(('drool',c['x'],CB-330,lt)) if lt<1.3 else speedlines(im,t,c['x'],CB-220,n=14,a=120)
        z0,z1,fx,fy=1.0,1.18,0.6,0.64
        if p>0: afterimage(im,CH().resize((210,300)),[(c['x']-(4-q)*46,CB) for q in range(1,4)],70)
    elif li==4:
        c.update(x=lerp(600,520,sm(clamp(lt/1.0))),dy=0); ke='shock' if lt>1.6 else 'scared'; ksh=2; z0,z1,fx,fy=1.0,1.1,0.6,0.55
        if lt>1.7: bang(im,c['x'],CB-540,lt,"?")
    elif li==5:
        c.update(x=lerp(520,CX,sm(clamp((lt-0.4)/1.6))),dy=0); showr=True; p=sm(clamp(lt/(ld*0.8))); r_.update(x=lerp(RX+30,RX,p),base=lerp(1140,RB,p),a=clamp(lt/1.0)); 
        r_['s']=lerp(0.42,RS,p); haze(im,t,1100,1460,(180,255,210),int(90*p),n=5,seed=2); z0,z1,fx,fy=1.0,1.1,0.55,0.6
    elif li==9:
        z0,z1,fx,fy=1.0,1.16,0.42,0.62; aura(im,CX,CB-230,220,t,(255,80,60),k=1.0); aura(im,RX,RB-330,240,t,(140,255,170),k=1.0)
    elif li==10:
        c.update(sq=0.18*sm(clamp(lt/0.7)) if lt<0.8 else -0.12,dy=0,glow=0.5)
        if lt>0.8: e=clamp((lt-0.8)/(ld-0.8)); e=e**0.7; c.update(x=lerp(CX,470,e),base=CB-430*math.sin(math.pi*0.55*e),rot=-20*e); speedlines(im,t,c['x'],c['base']-200,n=16,a=130); afterimage(im,CH().resize((210,300)),[(lerp(CX,c['x'],q/4),lerp(CB,c['base'],q/4)) for q in range(1,4)],80)
        z0,z1,fx,fy=1.0,1.14,0.45,0.58
    elif li==11:
        r_['a']=0.4 if lt<1.1 else lerp(0.4,1.0,clamp((lt-1.1)/0.5)); 
        if lt<1.0:
            e=lt; back=e>0.35; c.update(x=lerp(470,SHX,e),base=lerp(CB-420,SHB-20,e),s=lerp(CS,0.46,e),rot=-20-60*e,dy=0); speedlines(im,t,c['x'],c['base']-150,n=12,a=120)
        else:
            back=True; e=lt-1.0; sl=sm(clamp((e-0.4)/0.8)); c.update(x=SHX,base=lerp(SHB-60,SHB+20,sl),s=0.46,rot=0,sq=0.45*(1-clamp(e/0.6)),kind='limp',dy=0)
            post.append(('debris',SHX,900,clamp(e/1.2),11,26,(150,110,80))); shk=12 if e<0.3 else 0
            if e>0.7: post.append(('snowfall',SHX,clamp((e-0.7)/0.5)))
        ke='shock'; z0,z1,fx,fy=1.0,1.1,0.62,0.56
    elif li==12:
        e=sm(clamp(lt/0.4)); c.update(x=lerp(SHX,CX,e),base=lerp(SHB,CB,e)-260*math.sin(math.pi*e),s=lerp(0.46,CS,e),dy=0,glow=0.9*clamp((lt-0.4)/0.3),sq=0.1*math.sin(lt*30) if lt>0.5 else 0)
        for k in range(9):
            e2=(lt-0.8-k*0.12)/0.9
            if 0<e2<1: post.append(('spike',lerp(CX+20,RX-140,e2)+(k%3)*14,lerp(CB-380,RB-420,e2)-130*math.sin(math.pi*e2)+(k%4)*50-80,0.1+(e2-0.5)*0.8))
        z0,z1,fx,fy=1.08,1.22,0.45,0.62
    elif li==13:
        r_.update(item=None,P=dict(R.idle(t),rsh=96,rel=0)); post.append(('spin',RX-190,RB-420,lt*22)); c['glow']=0.5
        r=random.Random(13)
        for k in range(9):
            u=(lt-0.05-k*0.09)/0.35
            tx=CX-150+k*38; ty=CB-40+(k%3)*34
            if 0<u<1: post.append(('spike',lerp(CX+40,RX-330,u),CB-380+(k%4)*50,0.0))
            elif u>=1:
                v=clamp((u-1)/1.6); post.append(('spike',lerp(RX-330,tx,v),lerp(CB-380+(k%4)*50,ty,v)-260*math.sin(math.pi*v),lerp(3.6,1.6,v)))
        if lt>1.4: c.update(kind='angry',x=CX+8*math.sin(lt*50),dy=-40*abs(math.sin(lt*12))); 
        z0,z1,fx,fy=1.0,1.1,0.45,0.6
    elif li==15:
        r_['P']=R.overhead(clamp(lt/0.8)) if lt<0.8 else R.overhead(1+min(0.8,lt-0.8)); 
        if lt>0.9:
            e=lt-0.9; ground_crack(im,CX+60,CB+10,clamp(e/0.4),seed=15,col=(70,64,110)); post.append(('ring',RX-120,RB,clamp(e/0.6),620)); shk=10 if e<0.4 else 0
            for k,(hx,del_) in enumerate(((110,0.15),(250,0.3),(400,0.45))): post.insert(0,('hand',hx,CB+10+k%2*16,lerp(0,(250,210,260)[k],sm(clamp((e-del_)/0.3))),0.2,0))
            c['dy']=-60*abs(math.sin(e*9))
        z0,z1,fx,fy=1.0,1.1,0.42,0.62; ke='shock'
    elif li==16:
        P=[(CX,CB-60),(190,CB-250),(440,CB-240),(190,CB-260),(330,CB+0)]; T=[0,0.6,1.2,1.8,2.7]; k=max(i for i in range(5) if lt>=T[i]) if lt<2.7 else 4
        if k<4: u=clamp((lt-T[k])/(T[k+1]-T[k])); (ax,ay),(bx,by)=P[k],P[k+1]; c.update(x=lerp(ax,bx,u),base=lerp(ay,by,u)-280*math.sin(math.pi*u),rot=(-360 if k%2 else 360)*u,s=0.58,dy=0)
        else: c.update(x=330,base=CB,rot=0,s=0.62,sq=0.25*max(0,1-(lt-2.7)/0.4),dy=0)
        c['kind']='limp'
        for hx,b,h,ph in((190,CB+10,190,1),(440,CB+18,180,2)):
            near=any(abs(lt-T[j])<0.2 and abs(P[j][0]-hx)<60 for j in(1,2,3)); post.insert(0,('hand',hx,b,h*(1 if lt<2.6 else 1-clamp((lt-2.6)/0.5))+(40 if near else 0),0.6 if near else 0.1,0))
        r_['P']=dict(R.idle(t),head=6*math.sin(lt*6)); z0,z1,fx,fy=1.0,1.06,0.4,0.62; ke='shock'; ksh=0
    elif li==18:
        p=clamp(lt/ld); c.update(x=lerp(-120,330,p**1.4),dy=-50*abs(math.sin(lt*14)),rot=-16,glow=1.0); speedlines(im,t,c['x'],CB-240,n=26,a=160); afterimage(im,CH().resize((230,330)),[(c['x']-(4-q)*60,CB) for q in range(1,4)],110)
        r_['P']=R.overhead(0.9*sm(p)); aura(im,RX,RB-560,int(200*p)+20,t,(140,255,170),k=p); z0,z1,fx,fy=1.0,1.22,0.42,0.62; shk=5
        for q in range(6): e=((lt*2+q/6)%1); d.ellipse([c['x']-90-e*180-20*e,CB-30-e*50-20*e,c['x']-90-e*180+30*e+10,CB-30-e*50+30*e],fill=(240,246,255,int(210*(1-e))))
    elif li==19:
        if lt<1.0:
            c.update(x=lerp(330,430,lt),rot=-16,glow=1.0,dy=-30); r_['P']=R.overhead(0.9+0.1*lt); aura(im,RX,RB-560,220,t,(140,255,170),k=1.0); speedlines(im,t,480,CB-320,n=30,a=150)
        else:
            u=lt-1.0; r_['P']=R.overhead(1+min(0.8,u*1.2)); e=clamp(u/0.9); c.update(kind='limp',x=lerp(430,210,e),base=lerp(CB-30,CB,e)-620*math.sin(math.pi*e),rot=540*e if e<1 else 0,s=0.62,dy=0)
            if e>=1: c.update(x=60,base=1390,rot=-90)
            slash(im,RX-120,RB-420,clamp(u/0.7)); post.append(('ring',430,CB-240,clamp(u/0.6),900)); post.append(('stars',430,CB-260,clamp(u/0.9),14)); post.append(('debris',430,CB-60,clamp(u/1.3),19,34,(226,236,255)))
            if e<1: afterimage(im,CH('limp').resize((200,290)),[(lerp(430,c['x'],q/4),lerp(CB,c['base'],q/4)) for q in range(1,4)],80)
            else: ground_crack(im,250,CB+10,clamp((u-0.9)/0.3),seed=19,col=(70,64,110)); post.append(('debris',250,CB,clamp((u-0.9)/1.0),20,24,(226,236,255))); shk=14 if u<1.2 else 0
        ke='shock'; ksh=0; z0,z1,fx,fy=1.0,1.06,0.45,0.6
    elif li in(20,21,22,24):
        c.update(kind='limp',x=60,base=1390,rot=-90,s=0.62,dy=0); ke='scared' if li>20 else 'calm'; ksh=0 if li==20 else 3
        if li==20: post.append(('dizzy',390,1230,lt)); z0,z1,fx,fy=1.15,1.0,0.3,0.68
        if li==21: r_.update(item=None,P=dict(R.idle(t),rsh=70,rel=30,head=-6)); post.append(('book',RX-210,RB-430,lt)); z0,z1,fx,fy=1.0,1.18,0.5,0.6
        if li==22: p=sm(clamp(lt/(ld*0.9))); r_.update(x=lerp(RX,RX+20,p),P=R.overhead(0.95*p)); aura(im,r_['x'],RB-600,int(60+120*p),t,(140,255,170),k=p); z0,z1,fx,fy=1.0,1.16,0.5,0.6; dk=Image.new('RGBA',(W,H),(4,6,24,int(110*p))); im.alpha_composite(dk)
        if li==24:
            ke='hide' if lt<1.6 else 'shock'; ksh=0; e=clamp(lt/1.1); r_['P']=dict(R.idle(t),rsh=lerp(150,96,sm(e)),rel=0,lean=6*sm(e)) if lt<1.1 else dict(R.idle(t),rsh=100-10*math.exp(-(lt-1.1)*6),rel=0,lean=6)
            if lt>1.1: u=clamp((lt-1.1)/1.2); post.append(('tooth',lerp(410,470,u),1370-560*math.sin(math.pi*0.62*u),0.5+0.35*u,lt*400)); post.append(('stars',410,1350,clamp((lt-1.1)/0.7),9))
            z0,z1,fx,fy=1.1,1.2,0.42,0.64
    elif li in(27,28,29,30):
        ke='calm'; c.update(kind='happy')
        if li==27:
            p=sm(clamp(lt/0.7)); c.update(x=lerp(110,CX,p),base=lerp(1420,CB,p),rot=lerp(-90,0,p),s=lerp(0.62,CS,p),dy=0); ke='shock' if lt<1.2 else 'calm'
            if lt>0.8: post.append(('stars',CX+20,CB-330,((lt-0.8)*0.7)%1,8))
            z0,z1,fx,fy=1.0,1.18,0.3,0.6
        if li==28: c.update(dy=-70*abs(math.sin(lt*6)),rot=8*math.sin(lt*6)); post.append(('hearts',CX,CB-500,lt,4)); r_['P']=dict(R.idle(t),head=8*math.sin(lt*6)); z0,z1,fx,fy=1.0,1.08,0.45,0.6
        if li==29:
            r_.update(item=None,P=dict(R.idle(t),rsh=lerp(20,84,sm(clamp(lt/0.8))),rel=0,lean=5)); u=sm(clamp((lt-1.0)/0.9)); post.append(('coin',lerp(RX-240,CX+60,u),lerp(RB-400,CB-230,u)-200*math.sin(math.pi*u),0.9,lt))
            if lt>1.9: post.append(('stars',CX+60,CB-230,((lt-1.9)*0.7)%1,8)); c['dy']=-30*abs(math.sin(lt*8))
            z0,z1,fx,fy=1.0,1.12,0.38,0.62
        if li==30:
            p=sm(clamp(lt/1.0)); r_.update(x=lerp(RX,290,p),face=1 if p>0.5 else -1,P=R.wave(t) if p>=1 else None,item=None); c.update(x=lerp(CX,600,p),dy=-50*abs(math.sin(lt*7))*(1-p),rot=-6*p); kx=lerp(KX,810,p); post.append(('hearts',740,CB-480,lt,5)); z0,z1,fx,fy=1.0,1.16,0.62,0.62
    elif li==31:
        ke='calm'; r_.update(x=545,base=RB,item=None,face=1,P=dict(R.idle(t),rsh=60,rel=125+6*math.sin(t*12))); c.update(kind='happy',x=235,dy=0); kx=840; post+= [('brush',235-0,CB-0.655*660*CS,(255,120,150),1.0,0.0,1),('brush',545+6,RB-545+30,(120,230,150),1.0,1.1,1),('brush',840,KB-172,(110,170,255),0.72,2.2,1)]
        z0,z1,fx,fy=1.14,1.0,0.5,0.62
    # ---- draw
    hands=[p for p in post if p[0]=='hand']; post=[p for p in post if p[0]!='hand']
    if showc and back: chupa(im,t=t,**c)
    if showr and r_['a']>0: rs=r_.pop('s',RS); reap(im,r_['x'],r_['base'],t,r_['P'],r_['item'],r_['face'],r_['a'],rs,r_['rot'])
    for h in hands: bonehand(im,h[1],h[2],h[3],h[4],t,h[5])
    if li==30: kid(im,t,kx,KB,KS,ke)
    if showc and not back: chupa(im,t=t,**c)
    if li!=30: kid(im,t,kx,KB,KS,ke,shake=ksh,dy=kdy)
    d=ImageDraw.Draw(im,'RGBA')
    for p in post:
        n=p[0]
        if n=='debris': debris(im,p[1],p[2],p[3],seed=p[4],n=p[5],col=p[6]) if p[3]<1 else None
        elif n=='ring': shock_ring(im,p[1],p[2],p[3],rmax=p[4])
        elif n=='stars': stars_burst(im,p[1],p[2],p[3],n=p[4])
        elif n=='drool': drool(im,p[1],p[2],p[3])
        elif n=='spike': spike(d,p[1],p[2],p[3])
        elif n=='spin': spin_scythe(im,p[1],p[2],p[3])
        elif n=='dizzy': dizzy(im,p[1],p[2],p[3])
        elif n=='book': smallbook(im,p[1],p[2],1.1,p[3])
        elif n=='tooth': tooth(im,p[1],p[2],p[3],ang=p[4])
        elif n=='coin': coin(im,p[1],p[2],p[3],p[4])
        elif n=='hearts': hearts(im,p[1],p[2],p[3],p[4])
        elif n=='brush': brush(im,p[1],p[2],t,p[3],p[4],p[5],p[6])
        elif n=='snowfall':
            e=p[2]; y=lerp(640,1040,e*e); q=0.4+0.6*e
            for (ox,oy,w,h) in((-70,0,90,60),(10,-24,110,80),(80,4,80,54)): d.ellipse([p[1]+ox-w,y+oy-h,p[1]+ox+w,y+oy+h*0.8],fill=(238,244,255,255),outline=(130,148,200,255),width=4)
    im.paste(CLEAN(),(0,1600),CLEANM())
    if hs and li!=24: z0=z1=punch(lt0,hs,0.12)*(1.12 if li in(13,16) else 1.0)
    frm=cam(im,lt,ld,z0,z1,fx,fy,shake=shk,sd=li)
    hp={11:(SHX,880),13:(RX-190,RB-420),15:(RX-160,RB),16:(110,CB-300),19:(430,CB-260)}
    for k,h in enumerate(hs):
        if li==24: continue
        x,y=hp[li]
        if li==16: x=(190,440,190)[k]
        frm=hit(frm,lt0,h,x,y,seed=li+int(h*10),big=1.9 if li==19 else 0.9)
    if li==0: frm=sticker(frm,"KRAKK!",420,820,lt0-0.5,seed=30,col=(255,120,90),size=0.85)
    if li==4: frm=sticker(frm,"CLICK.",520,700,lt0-1.6,seed=4,col=(170,200,255),size=0.7)
    if li==11: frm=sticker(frm,"SPLAT!",270,740,lt0-1.05,seed=11,col=(150,230,120),size=0.95)
    if li==12: frm=sticker(frm,"FWIP FWIP!",850,710,lt-0.9,seed=12,col=(255,110,90),size=0.66)
    if li==13: frm=sticker(frm,"TING! TING!",850,710,lt0-1.4,seed=13,col=(190,255,210),size=0.66)
    if li==15: frm=sticker(frm,"BOOM!",850,710,lt0-0.95,seed=15,col=(255,214,60),size=0.7)
    if li==16: combo(frm,3,lt0-1.9,y=800)
    if li==19: frm=sticker(frm,"SHWINNNG!",850,700,lt0-1.0,seed=17,col=(170,255,200),size=0.72)
    if li==24: frm=sticker(frm,"POP!",250,720,lt0-1.1,seed=24,col=(255,214,60),size=0.95)
    return frm
def overlay(li,lt,ld,t,frm,full):
    if 10<=li<=19 and not full:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"CHUPACABRA","GRIM REAPER",dl,dr)
    pills={10:("NIGHT POUNCE",(170,40,40)),11:("GHOST FORM",(60,110,200)),12:("SPIKE STORM",(170,40,40)),13:("SCYTHE SPIN",(60,110,200)),15:("BONE GARDEN",(60,110,200)),18:("BLOOD RUSH",(170,40,40)),19:("FINAL HARVEST",(60,110,200))}
    if li in pills and not full: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
SFX=[(0,0.5,'boom',1.1),(0,0.52,'crack',1.1),(0,0.7,'whoosh2',.8),(0,1.4,'boomS',.9),(0,2.0,'growl',.7),(1,0.0,'boom',1.0),(1,0.2,'growl',1.0),(1,1.4,'splash',.3),(2,0.1,'heart',.8),(2,0.9,'heart',.8),(2,1.6,'heart',.8),
 (3,0.1,'growl',.9),(3,1.2,'whoosh2',.8),(3,1.5,'boomS',.6),(3,1.9,'boomS',.6),(3,2.3,'boomS',.7),(4,0.1,'clink',.5),(4,0.5,'clink',.5),(4,0.9,'clink',.5),(4,1.3,'clink',.5),(4,1.6,'boomS',.9),(4,2.4,'heart',.8),
 (5,0.2,'rumble',.7),(5,1.0,'boomS',.6),(5,1.8,'boomS',.7),(6,0.0,'boom',1.2),(6,0.1,'shimmer',.8),(6,1.4,'bell',.4),(7,0.0,'whoosh',.6),(7,0.5,'bell',.5),(7,1.6,'heart',.7),(7,2.3,'heart',.7),
 (8,0.0,'pop',.8),(8,0.3,'pop',.8),(8,0.6,'pop',.8),(8,0.9,'shimmer',.6),(8,1.8,'pop',.5),(9,0.2,'riser',.7),(9,1.4,'heart',.7),(9,2.2,'heart',.8),(10,0.2,'growl',.8),(10,0.8,'whoosh2',1.0),(10,1.6,'whoosh',.7),
 (11,0.1,'shimmer',.8),(11,0.4,'whoosh2',.8),(11,1.0,'boom',1.2),(11,1.03,'crack',1.0),(11,1.8,'womp',.6),(11,2.6,'boomS',.7),(12,0.1,'whoosh',.7),(12,0.8,'whoosh',.7),(12,1.0,'whoosh',.7),(12,1.25,'whoosh',.7),(12,1.5,'whoosh',.6),
 (13,0.1,'whoosh2',.9),(13,0.4,'clink',.9),(13,0.6,'clink',.9),(13,0.8,'clink',.9),(13,1.0,'clink',.8),(13,1.4,'boomS',.9),(13,1.45,'clink',1.0),(13,2.2,'womp',.5),(14,0.35,'crack',.9),(14,0.4,'boomS',.8),(14,1.2,'womp',.7),
 (15,0.3,'riser',.5),(15,0.9,'boom',1.3),(15,1.0,'rumble',.9),(15,1.6,'crack',.8),(15,1.8,'crack',.7),(15,2.0,'crack',.7),(16,0.6,'boomS',1.1),(16,0.62,'pop',.9),(16,1.45,'boomS',1.1),(16,1.47,'pop',.9),(16,2.3,'boom',1.1),(16,3.2,'boomS',.8),
 (17,0.0,'growl',1.1),(17,0.5,'riser',.7),(17,1.2,'boomS',.6),(18,0.1,'growl',.8),(18,0.4,'boomS',.6),(18,0.8,'boomS',.6),(18,1.2,'boomS',.7),(18,1.6,'boomS',.7),(18,1.0,'riser',1.0),
 (19,0.5,'whoosh2',.9),(19,1.0,'boom',1.5),(19,1.02,'crack',1.1),(19,1.05,'clink',1.0),(19,2.6,'boom',1.0),(20,0.2,'bell',.4),(20,1.0,'womp',.6),(21,0.2,'whoosh',.4),(21,0.9,'heart',.8),(21,1.7,'heart',.8),
 (22,0.2,'riser',.9),(22,0.6,'heart',.9),(22,1.3,'heart',.9),(22,2.0,'heart',.9),(23,0.2,'heart',1.0),(23,0.8,'heart',1.0),(23,1.4,'heart',1.0),(24,1.1,'pop',1.2),(24,1.15,'clink',.7),(24,1.4,'shimmer',.7),
 (25,0.0,'shimmer',1.0),(25,0.3,'bell',.5),(25,1.4,'womp',.5),(26,0.0,'whoosh',.4),(26,0.3,'boomS',.8),(26,1.2,'pop',.8),(26,1.4,'bell',.6),(27,0.3,'whoosh',.4),(27,0.8,'shimmer',.7),(28,0.3,'pop',.6),(28,0.8,'pop',.6),(28,1.3,'pop',.6),(28,1.8,'pop',.6),
 (29,1.0,'clink',.8),(29,1.9,'clink',1.0),(29,2.0,'shimmer',.8),(30,0.4,'whoosh',.4),(30,1.0,'pop',.7),(30,1.3,'shimmer',.6),(31,0.3,'sizzle',.25),(31,1.2,'bell',.4),(31,2.0,'sizzle',.25),(31,2.8,'bell',.3)]
ST=S7(LINES,SHOTS,scene,overlay,SFX,intro,IL,seed=911,
      Y={'KID','KID.','SAFE.','NAME','TOOTH.','TOOTH!','BOOK.','BOOK','GUESS','COIN.','HUG.','TOOTHACHE.','TEETH','SAVIOUR...'},
      R={'CHUPACABRA','CHUPACABRA.','CHUPACABRA!','FURIOUS.','CHARGES!','SPIKES','SPIKE','RED.','CHARGE.','NIGHTMARE...'},
      B={'GRIM','REAPER','REAPER.','SCYTHE','SCYTHE.','DARK.','SKELETON','HANDS','SNOW'},minD=MIN,intro_caps=INTRO_CAPS,fade=0.01)
if __name__=='__main__':
    print(round(ST.END,1),[round(x,1) for x in ST.L])
