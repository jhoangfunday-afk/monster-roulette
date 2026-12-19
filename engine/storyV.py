from gen6 import *
from fx6 import *
from eng7 import S7, sheet
from shots import shade, closeup, reaction, sticker
from dualwheel import card, frame as dwframe, A, spin_pos_n, BCY, RCY, BLAB, RLAB
import rig as R, rigdemo as RD, rar as RR, intro6 as I6, sprites7 as M7, sprites6 as SP
from bg6 import allotment
I6.ART.update({'wolf':M7.werewolf,'horse':M7.horseman,'ban':M7.banshee,'gasha':M7.gashadokuro,'moth':M7.mothman,'wen':M7.wendigo})
# Chupacabra (EPIC) vs The Keys (RARE) on the allotment at dusk. FAIR 1V1: it ends in a draw.
# Surprise: the Chupacabra's baby is locked in Grandad's shed; the keys open it. Standalone: calm ending, no twist.
# Experiment: mid-video cliffhanger (a knock from INSIDE the locked shed, ~50 s), paid off at the end.
REDS=[('wolf','WEREWOLF'),('silbon','EL SILBON'),('horse','HEADLESS HORSEMAN'),('krampus','KRAMPUS'),('moth','MOTHMAN'),('wen','WENDIGO'),('chupa','CHUPACABRA'),('reaper','GRIM REAPER'),('kappa','KAPPA'),('gasha','GASHADOKURO')]
BLUES=[('mum','MUM'),('roomba','ROOMBA'),('reaper','GRIM REAPER'),('keys','THE KEYS'),('ban','BANSHEE'),('dad','DAD'),('silbon','EL SILBON'),('krampus','KRAMPUS'),('shuck','BLACK SHUCK'),('static','STATIC MAN')]
RT,BT=6,3
RC=[card(shade(I6.ART[k]()),n,i+1,(255,80,80),(255,80,80)) for i,(k,n) in enumerate(REDS)]
BC=[card(shade(I6.ART[k]()),n,i+11,(90,150,255),(90,150,255)) for i,(k,n) in enumerate(BLUES)]
TZ=1.6; RLAND=(1.65,3.7); BLAND=(1.85,5.0); IL=6.5
GK=18  # giant-key line (teaser source)
def teaser(t):
    lt0=1.25+t*0.45; li=GK
    frm=scene(li,lt0,ST.D[li],ST.L[li]+lt0); frm=safe_shift(frm); overlay(li,lt0,ST.D[li],ST.L[li]+lt0,frm,False)
    d=ImageDraw.Draw(frm,'RGBA'); pop=0.85+0.15*sm(clamp(t/0.12))
    for k,(txt,col) in enumerate((("CAN A BUNCH OF KEYS",(255,255,255)),("STOP A CHUPACABRA?",(255,214,60)))):
        sz=int(100*pop)
        while d.textlength(txt,font=A(sz))>860: sz-=2
        d.text((W/2,1170+k*118),txt,font=A(sz),fill=col,anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
    if t<0.08: frm=flash(frm,1-t/0.08)
    return frm
def intro(t):
    if t<TZ: return teaser(t)
    frm=dwframe(t,BC,RC,BT,RT,BLAND,RLAND,"14 - THE KEYS","7 - CHUPACABRA")
    if t<TZ+0.12: frm=flash(frm,1-(t-TZ)/0.12)
    if t>=RLAND[1] and t-RLAND[1]<2.6: frm=RR.rarity_fx(frm,'EPIC',t-RLAND[1],cy=RCY,seed=2,lab_y=RLAB)
    if t>=BLAND[1] and t-BLAND[1]<2.6: frm=RR.rarity_fx(frm,'RARE',t-BLAND[1],cy=BCY,seed=3,lab_y=BLAB)
    return frm
def intro_events():
    ev=[('whoosh2',0.2,.9),('boom',0.45,1.3),('clink',0.47,1.0),('crack',0.5,.8),('pop',0.05,.6),('whoosh',TZ-0.05,.8)]
    for (a,b),n,T in ((RLAND,len(RC),RT),(BLAND,len(BC),BT)):
        last=0
        for k in range(int((b-a)*30)):
            tt=a+k/30; p=spin_pos_n(tt,a,b,T,n)
            if int(p)>last: last=int(p); ev.append(('tick',tt,.45))
    for nm,off,g in RR.RSFX['EPIC']: ev.append((nm,RLAND[1]+off,g))
    for nm,off,g in RR.RSFX['RARE']: ev.append((nm,BLAND[1]+off,g))
    ev+=[('riser',5.6,.6),('boom',IL-0.05,1.0)]
    return ev
INTRO_CAPS=[(TZ+0.1,3.7,"The red wheel picks the nightmare..."),(3.8,5.2,"The blue wheel picks the saviour..."),(5.3,IL,"Will the kid survive?")]
INTRO_MOODS=[(0.0,'fight'),(TZ,'tense'),(3.7,'ominous'),(5.0,'fight')]
LINES=[('calm',"It's 7:58 pm. The allotment gates lock at 8."),          #0 clock
('calm',"The kid dashes in for Grandad's watering can."),                    #1
('calm',"Grandad's keys jingle in the kid's pocket."),                       #2 insert
('ominous',"Then two red eyes glow in the cabbages."),                       #3 react
('ominous',"Something leaps out of the cabbage patch!"),                     #4
('ominous',"The Chupacabra."),                                               #5 close
('tense',"It hunts anything left out after dark."),                          #6
('tense',"It creeps toward the kid, drooling..."),                           #7
('whimsical',"Then the kid's pocket starts to wiggle."),                     #8
('fight',"Grandad's keys burst out. They're alive!"),                        #9
('fight',"The Keys. Here to save the kid."),                                 #10 close
('fight',"Round one. The Keys fly at it like angry bees."),                  #11
('chaos',"It swats them away with one claw."),                               #12
('fight',"Round two. Its spikes glow red..."),                               #13
('chaos',"It fires them all at once!"),                                      #14
('chaos',"The Keys crash into the onions."),                                 #15
('tense',"Then... a knock. From INSIDE the locked shed."),                   #16 CLIFFHANGER
('fight',"The Keys snap back together..."),                                  #17
('chaos',"...into one GIANT key. Straight into the compost!"),               #18 GK
('fight',"Final round. They charge at each other."),                         #19
('chaos',"Claw meets key. Both fly backwards!"),                             #20
('tense',"They both hit the dirt. A perfect draw."),                         #21
('tense',"Knock. Knock. Knock. Louder now."),                                #22 insert
('whimsical',"The Chupacabra limps to the shed and whimpers."),              #23
('whimsical',"It never wanted the kid. It wants that door open."),           #24
('warm',"The smallest key slides into the lock. Click."),                    #25
('warm',"Out tumbles a tiny baby Chupacabra!"),                              #26
('warm',"It crawled in to keep warm and got locked in."),                    #27
('warm',"A big lick. Its spikes go all floppy."),                            #28
('calm',"They hop the fence and trot off into the dusk."),                   #29
('calm',"The kid locks the gate at 8:00 on the dot. Safe and sound.")]       #30
SHOTS=['insert','wide','insert','react','wide','close','wide','wide','wide','wide','close']+['wide']*5+['insert']+['wide']*5+['insert']+['wide']*7+['end']
MIN={11:3.2,12:3.0,14:3.0,16:3.4,18:3.8,20:3.0,21:3.0,22:3.0,25:3.4,26:3.0,30:4.2}
HP=[(100,100)]*11+[(84,100),(84,78),(84,78),(84,52),(84,52),(84,52),(84,52),(46,52),(46,52),(14,14),(14,14)]+[(14,14)]*9
CX=300; CB=1470; CS=0.8          # chupacabra
KYX=620; KYY=1010; KYS=0.62      # the keys (hovering)
KX=820; KB=1470; KS=0.5          # kid, by the shed
DOOR=(800,820,930,1050)
CH_=lambda limp=False,mouth=True: S_('chu'+str(limp)+str(mouth),lambda:shade(SP.chupacabra(limp=limp,mouth=mouth)))
BABY=lambda: S_('baby',lambda:shade(SP.chupacabra(limp=True,mouth=False)))
def key1(eyes=True,angry=False,sz=200):
    def mk():
        k=SS(200,200); g=(250,206,70); k.ell([20,20,100,100],g); k.ell([44,44,76,76],(0,0,0,0),None); k.rr([86,50,190,72],8,g); k.rr([150,70,166,110],4,g); k.rr([120,70,136,98],4,g)
        if eyes:
            k.ell([26,32,60,72],(255,255,255)); k.ell([36,44,50,62],(20,10,20),None)
            if angry: k.line([(22,26),(62,40)],OL,5)
        return shade(k.out())
    return S_('k1'+str(eyes)+str(angry),mk)
KP=[(140,150,-30,1.0),(280,130,25,1.0),(200,260,-8,1.1),(90,300,40,0.8),(320,290,-35,0.85),(205,100,10,0.7)]
def keys_at(im,x,y,s,t,eyes=True,angry=False,spread=0.0,scatter=None,rot=0,a=1.0,jig=1.0):
    """bunch of living keys. spread: 0 bunch, 1 swarm ring. scatter: list of (x,y,rot) world positions to override"""
    for i,(px,py,r,sz) in enumerate(KP):
        ox=(px-210)*s; oy=(py-200)*s
        if spread: ang=t*3+i*1.047; ox=lerp(ox,math.cos(ang)*230*s*spread*1.4,spread); oy=lerp(oy,math.sin(ang)*150*s*spread*1.4,spread)
        jx=math.sin(t*9+i*1.7)*6*jig; jy=math.cos(t*8+i*2.1)*6*jig
        rr=r+rot+math.sin(t*7+i)*6*jig
        if scatter: X,Y,rr=scatter[i]
        else: X,Y=x+ox+jx,y+oy+jy
        sp=key1(eyes,angry); kk=sz*s*2.0*0.55; p=sp.resize((max(2,int(sp.width*kk)),max(2,int(sp.height*kk))),Image.BILINEAR).rotate(rr,expand=True,resample=Image.BICUBIC)
        if a<1: p.putalpha(p.getchannel('A').point(lambda v:int(v*a)))
        im.alpha_composite(p,(int(X-p.width/2),int(Y-p.height/2)))
def giant_key(im,x,y,s,rot,t):
    def mk():
        k=SS(900,360); g=(250,206,70); dk=(200,150,40)
        k.ell([20,20,340,340],g,OL,8); k.ell([120,120,240,240],(0,0,0,0),OL,8); k.rr([320,140,880,220],20,g,OL,8)
        for x0,h in ((560,120),(660,90),(760,140)): k.rr([x0,200,x0+60,200+h],10,g,OL,8)
        for x0 in range(380,860,60): k.line([(x0,150),(x0+20,210)],dk,6)
        for ex in (110,250): k.ell([ex-40,60,ex+40,130],(255,255,255),OL,6); k.ell([ex-14,80,ex+14,118],(20,10,20),None)
        k.line([(60,50),(150,80)],OL,10); k.line([(300,50),(210,80)],OL,10)
        return shade(k.out())
    sp=S_('gkey',mk); p=sp.resize((int(sp.width*s),int(sp.height*s)),Image.BILINEAR).rotate(rot,expand=True,resample=Image.BICUBIC)
    halo(im,x,y,int(300*s),(255,214,60),90); im.alpha_composite(p,(int(x-p.width/2),int(y-p.height/2)))
def chupa(im,x,base,s,t,rot=0,limp=False,mouth=True,sq=0.0,glow=0.0,a=1.0,flip=False):
    sp=CH_(limp,mouth); br=1+0.02*math.sin(t*4)
    if glow: halo(im,x,base-sp.height*s*0.62,int(200*s*(1+0.2*glow)),(255,50,40),int(160*glow))
    put(im,sp,x,base,s,rot=rot,sx=1+sq,sy=(1-sq)*br,a=a,flip=flip)
    if glow>0:
        d=ImageDraw.Draw(im,'RGBA')
        for k in range(7):
            px=x+(-150+k*50)*s; py=base-(660-230+abs(k-3)*8)*s+35*s
            d.ellipse([px-20*s,py-50*s,px+20*s,py+10*s],fill=(255,90,60,int(160*glow)))
def kid_sp(e): return S_('kid'+e,lambda:shade(kidA(e)))
def kid(im,t,x=KX,base=KB,s=KS,e='scared',shake=0,dy=0):
    put(im,kid_sp(e),x+math.sin(t*50)*shake,base,s,dy=dy)
def kidwalk(im,t,x,base=KB,s=0.5,face=1,P=None):
    RD.place(im,shade(R.render('kid',P or R.run(t,1.2),t)),x,base,s,face=face)
def door(im,t,rattle=0.0,openp=0.0):
    d=ImageDraw.Draw(im,'RGBA'); x0,y0,x1,y1=DOOR
    if openp>0:
        d.rectangle([x0,y0,x1,y1],fill=(18,12,10,255))
        w=(x1-x0)*(1-openp*0.85); d.polygon([(x0,y0),(x0+w,y0+18*openp),(x0+w,y1-18*openp),(x0,y1)],fill=(88,60,40,255),outline=(40,30,20,255))
        return
    j=rattle*6*math.sin(t*55); d.rectangle([x0+j,y0,x1+j,y1],fill=(88,60,40,255),outline=(40,30,20,255),width=5)
    for k in range(1,3): d.line([(x0+j+k*43,y0+8),(x0+j+k*43,y1-8)],fill=(70,46,30,255),width=3)
    d.rectangle([x1-46+j,920,x1-6+j,950],fill=(150,150,160,255),outline=(40,40,50,255),width=3)  # padlock hasp
    d.ellipse([x1-36+j,948,x1-16+j,978],fill=(170,170,180,255),outline=(40,40,50,255),width=3)
    if rattle>0:
        for q in range(3):
            e=((t*2.4+q/3)%1); r=30+90*e
            d.arc([x0-r+60,y0+80-r,x0+60+r,y0+80+r],200,340,fill=(255,255,255,int(220*(1-e))),width=6)
_BG={}
def BG(t):
    if 'b' not in _BG:
        im=allotment().copy(); im=TNT(im,(40,26,90),0.50); halo(im,420,810,200,(255,190,150),90); _BG['b']=im
    im=_BG['b'].copy(); fireflies(im,t); return im
def fireflies(im,t,n=12,seed=4):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for k in range(n):
        x=(r.uniform(0,W)+t*r.uniform(-20,20))%W; y=r.uniform(700,1300)+30*math.sin(t*r.uniform(0.5,1.5)+k); a=int(160*(0.5+0.5*math.sin(t*3+k)))
        d.ellipse([x-5,y-5,x+5,y+5],fill=(255,240,150,a))
def cabbages(im,t,k):
    d=ImageDraw.Draw(im,'RGBA')
    for i in range(5):
        x=120+i*70+math.sin(t*40+i)*10*k; y=1420+(i%2)*30
        d.ellipse([x-44,y-34,x+44,y+34],fill=(96,160,120,255),outline=(40,70,50,255),width=4); d.arc([x-30,y-20,x+30,y+30],200,340,fill=(40,70,50,255),width=4)
def eyes_dark(im,x,y,lt):
    d=ImageDraw.Draw(im,'RGBA'); a=int(255*clamp(lt/0.6)); bl=1 if (lt%2.0)>0.12 else 0.15
    for sg in (-1,1):
        halo(im,x+sg*48,y,50,(255,40,30),int(a*0.6)); d.ellipse([x+sg*48-18,y-14*bl,x+sg*48+18,y+14*bl],fill=(255,40,30,a))
def spikes(im,x0,y0,x1,y1,e,n=7,seed=1):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for k in range(n):
        ee=clamp(e*1.3-k*0.05)
        if ee<=0 or ee>=1: continue
        sx=x0+(k-3)*40; sy=y0+r.uniform(-30,30); tx=x1+r.uniform(-120,120); ty=y1+r.uniform(-100,100)
        px=lerp(sx,tx,ee); py=lerp(sy,ty,ee)-120*math.sin(math.pi*ee); ang=math.atan2(ty-sy,tx-sx)
        pts=[(px+math.cos(ang)*40,py+math.sin(ang)*40),(px+math.cos(ang+2.6)*22,py+math.sin(ang+2.6)*22),(px+math.cos(ang-2.6)*22,py+math.sin(ang-2.6)*22)]
        d.polygon(pts,fill=(230,60,60,255),outline=(30,10,10,255)); d.line([(px,py),(px-math.cos(ang)*90,py-math.sin(ang)*90)],fill=(255,120,90,120),width=8)
def compost(im,x=180,y=1470):
    d=ImageDraw.Draw(im,'RGBA'); d.polygon([(x-170,y),(x-110,y-150),(x+110,y-160),(x+170,y)],fill=(90,62,40,255),outline=(40,26,18,255))
    for k in range(9): r=random.Random(k); d.ellipse([x-120+k*28,y-140+r.uniform(0,90),x-100+k*28,y-122+r.uniform(0,90)],fill=(120,150,70,255))
def hearts(im,x,y,lt,n=5):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*0.6+q/n)%1); px=x+(q-n/2)*50+20*math.sin(lt*3+q); py=y-e*260; s=18+10*e; al=int(255*math.sin(math.pi*e))
        d.ellipse([px-s,py-s,px,py],fill=(255,90,120,al)); d.ellipse([px,py-s,px+s,py],fill=(255,90,120,al)); d.polygon([(px-s,py-s/2),(px+s,py-s/2),(px,py+s)],fill=(255,90,120,al))
def jingle(im,x,y,lt,a=230):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(4):
        e=((lt*2+q/4)%1); ang=-1.2+q*0.8; r=40+60*e
        d.line([(x+math.cos(ang)*r,y+math.sin(ang)*r),(x+math.cos(ang)*(r+30),y+math.sin(ang)*(r+30))],fill=(255,230,120,int(a*(1-e))),width=7)
def clock(lt):
    frm=Image.new('RGBA',(W,H),(10,8,20,255)); halo(frm,540,900,520,(255,170,120),70); d=ImageDraw.Draw(frm)
    d.rounded_rectangle([250,420,830,1500],70,fill=(18,18,26,255),outline=(70,70,84,255),width=12); d.rounded_rectangle([280,470,800,1450],50,fill=(60,40,80,255))
    d.text((540,560),"Saturday, December 19",font=A(46),fill=(230,226,240),anchor='mm'); d.text((540,760),"7:58",font=A(int(230*(1+0.03*lt))),fill=(244,240,255),anchor='mm')
    d.rounded_rectangle([320,960,760,1080],24,fill=(110,40,50,255)); d.text((540,1020),"GATES LOCK: 8:00 PM",font=A(40),fill=(255,230,230),anchor='mm')
    if lt>0.6:
        s=1+0.06*math.sin(lt*8); d.ellipse([480-60*s,1180-60*s,600+60*s,1300+60*s],fill=(250,206,70,255),outline=(20,16,30,255),width=8); d.text((540,1240),"!",font=A(int(110*s)),fill=(30,20,10),anchor='mm')
    return frm.convert('RGB')
def ending(lt,t):
    im=BG(t); d=ImageDraw.Draw(im,'RGBA'); door(im,t)
    # gate on the left, kid locks it then walks away to the right
    d.rectangle([140,1180,420,1470],outline=(70,60,50,255),width=12)
    for x in range(160,420,40): d.line([(x,1190),(x,1460)],fill=(90,80,70,255),width=8)
    if lt<1.6:
        kid(im,t,470,KB,0.5,'calm'); jingle(im,440,1340,lt)
        d.rectangle([405,1300,445,1340],fill=(170,170,180,255),outline=(40,40,50,255),width=3)
    else:
        p=clamp((lt-1.6)/2.6); kidwalk(im,t,lerp(470,760,sm(p)),KB,0.5,face=1,P=R.walk(t))
        d.rectangle([405,1300,445,1340],fill=(170,170,180,255),outline=(40,40,50,255),width=3)
        keys_at(im,lerp(470,760,sm(p))+30,1300,0.12,t,eyes=True,jig=0.6)
    return im
def scene(li,lt0,ld,t):
    HITS={11:[0.9,1.5,2.1],12:[1.0],14:[1.0],15:[0.3],18:[1.6],20:[1.1]}
    hs=HITS.get(li,[]); lt=remap(lt0,hs); fx,fy,z0,z1=0.5,0.62,1.0,1.06
    if li==0: return clock(lt),True
    if li==3:
        bg=BG(t); dd=ImageDraw.Draw(bg,'RGBA'); dd.rectangle([0,0,W,H],fill=(0,0,0,120)); cabbages(bg,t,1.0); eyes_dark(bg,300,1230,lt)
        f=reaction(bg,kid_sp('scared'),lt,shake=5); return f,True
    if li==5:
        fh=CH_().crop((60,20,400,300)); return closeup(BG(t),fh,None,lt,col=(255,80,60)),True
    if li==10:
        k=Image.new('RGBA',(460,420),(0,0,0,0)); keys_at(k,230,210,1.0,t,eyes=True,angry=True,jig=0.5)
        return closeup(BG(t),k,None,lt,col=(255,214,60)),True
    if li==30: return cam(ending(lt,t),lt,ld,1.0,1.12,0.5,0.66)
    im=BG(t); d=ImageDraw.Draw(im,'RGBA')
    insert=li in (16,22)
    if insert:
        door(im,t,rattle=1.0 if (lt%1.0)<0.55 else 0.25)
        kid(im,t,KX-150,KB,KS,'shock' if li==16 else 'scared',shake=2)
        fr=cam(im,lt,ld,1.6,1.75,0.80,0.62)
        fr=sticker(fr,"?!",380,700,lt-0.5,seed=li,col=(255,214,60),size=0.9)
        return fr
    # defaults
    showc=li>=4; cx,cb,cs,crot,climp,cmouth,csq,cglow,ca=CX,CB,CS,0,False,True,0.0,0.0,1.0; cflip=False
    showk=li>=9; kx,ky,ks,kspread,kang,kscat,keyes=KYX,KYY,KYS,0.0,0,None,True; gk=None
    ke,kxk,kshake,kdy=('scared',KX,0,0); dopen=0.0; drat=0.0; showkid=True; baby=None; walk=None
    if li==1:
        showkid=False; p=clamp(lt/(ld*0.85)); walk=lerp(-60,KX,sm(p)); z0,z1,fx,fy=1.1,1.0,0.6,0.62
    elif li==2:
        showkid=False; f=Image.new('RGBA',(W,H),(0,0,0,0))
        kid(im,t,KX,KB,KS,'calm'); fr=cam(im,lt,ld,1.0,1.0,0.5,0.5)
        bg=fr.convert('RGB').resize((W//6,H//6)).filter(ImageFilter.GaussianBlur(3)).resize((W,H)).convert('RGBA'); bg.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,110)))
        dd=ImageDraw.Draw(bg,'RGBA'); dd.rounded_rectangle([200,560,880,1240],80,fill=(70,100,190,255),outline=(20,16,30,255),width=10)
        dd.rounded_rectangle([260,640,820,1000],50,fill=(50,76,150,255),outline=(20,16,30,255),width=8)
        keys_at(bg,540,700,1.2,t,eyes=False,jig=2.0*(0.5+0.5*math.sin(t*3)))
        dd.rounded_rectangle([250,780,830,1010],40,fill=(60,90,175,255),outline=(20,16,30,255),width=8)
        jingle(bg,300,620,lt); jingle(bg,790,620,lt+0.3)
        return bg.convert('RGB'),True
    elif li==4:
        p=clamp(lt/0.9); cb=CB-420*math.sin(math.pi*p) if p<1 else CB; cx=lerp(200,CX,p); crot=-12*(1-p)
        if p<1: debris(im,200,1430,p,seed=5,n=22,col=(96,160,120))
        else: ground_crack(im,CX,CB,clamp((lt-0.9)/0.4),seed=5)
        ke='shock'; kshake=3; z0,z1,fx,fy=1.0,1.1,0.4,0.62
    elif li==6:
        cglow=0.3; ke='scared'; kshake=2; z0,z1,fx,fy=1.0,1.15,0.35,0.62
    elif li==7:
        p=sm(clamp(lt/ld)); cx=lerp(CX,CX+150,p); ke='scared'; kshake=4
        for q in range(3):
            e=((lt*1.2+q/3)%1); d.ellipse([cx+20-8,CB-CS*420+e*90-8,cx+20+8,CB-CS*420+e*90+14],fill=(170,220,255,int(220*(1-e))))
        z0,z1,fx,fy=1.0,1.18,0.55,0.62
    elif li==8:
        cx=CX+150; ke='shock'; jingle(im,KX+10,KB-KS*230,lt); kshake=2; z0,z1,fx,fy=1.1,1.3,0.7,0.66
    elif li==9:
        cx=CX+150; e=sm(clamp(lt/0.8)); kx=lerp(KX,KYX,e); ky=lerp(KB-KS*230,KYY,e)-160*math.sin(math.pi*e); ks=lerp(0.2,KYS,e)
        if 0.6<lt<1.8: stars_burst(im,kx,ky,clamp((lt-0.6)/1.0),n=12)
        ke='shock'; z0,z1,fx,fy=1.0,1.1,0.55,0.62
    elif li==11:
        cx=CX+60; kspread=1.0; kx,ky=cx+40,CB-CS*380
        for h in hs:
            if 0<lt-h<0.3: csq=0.06
        ke='determined'; z0,z1,fx,fy=1.0,1.1,0.4,0.62
    elif li==12:
        cx=CX+60
        if lt<1.0: kspread=1.0; kx,ky=cx+40,CB-CS*380; crot=-8*sm(clamp(lt/0.9))
        else:
            e=clamp((lt-1.0)/0.9); crot=lerp(14,0,e); kscat=[(lerp(cx+40,700+i*60,e),lerp(CB-CS*380,880+(i%3)*110,e)-150*math.sin(math.pi*e),i*90*e) for i in range(6)]
            if e<1: speedlines(im,t,cx+150,CB-CS*380,n=10,a=110)
        ke='scared'; z0,z1,fx,fy=1.0,1.08,0.5,0.62
    elif li==13:
        cx=CX+60; cglow=sm(clamp(lt/1.4)); aura(im,cx,CB-CS*420,int(220*CS),t,(255,60,40),k=cglow); kx,ky=700,1000; kspread=0.25
        ground_crack(im,cx,CB,clamp(lt/2.0)*0.6,seed=14); ke='scared'; kshake=3*cglow; z0,z1,fx,fy=1.0,1.2,0.4,0.62
    elif li==14:
        cx=CX+60; cglow=1.0 if lt<1.0 else 0.2; climp=lt>1.0; kx,ky=700,1000
        if lt<1.0: spikes(im,cx,CB-CS*480,700,1000,lt/1.0,seed=15)
        else:
            e=clamp((lt-1.0)/0.9); kscat=[(lerp(700,560+i*55,e),lerp(1000,1420+(i%2)*30,e)-180*math.sin(math.pi*e),i*130*e) for i in range(6)]
            if e<1: speedlines(im,t,700,1000,n=10,a=110)
        ke='scared'; z0,z1,fx,fy=1.0,1.1,0.55,0.62
    elif li==15:
        cx=CX+60; climp=True; kscat=[(560+i*55,1420+(i%2)*30,i*130) for i in range(6)]
        d.ellipse([520,1400,920,1470],fill=(110,80,58,255))
        for q in range(6): x=540+q*62; d.ellipse([x-26,1380,x+26,1430],fill=(240,230,210,255),outline=(60,40,30,255),width=3); d.line([(x,1380),(x,1340)],fill=(120,180,90,255),width=6)
        if lt<0.8: debris(im,700,1420,clamp(lt/0.8),seed=16,n=20,col=(240,230,210))
        ke='scared'; z0,z1,fx,fy=1.1,1.25,0.6,0.66
    elif li==17:
        cx=CX+60; climp=False; e=sm(clamp(lt/2.2))
        kscat=[(lerp(560+i*55,640,e)+math.cos(t*6+i)*60*(1-e),lerp(1420+(i%2)*30,1080,e)+math.sin(t*6+i)*60*(1-e),lerp(i*130,0,e)+360*e) for i in range(6)]
        if lt>2.2: kscat=None; showk=False; gk=(640,1080,0.55,90,1.0)
        if 1.4<lt<2.6: stars_burst(im,640,1080,clamp((lt-1.4)/1.0),n=14)
        ke='determined'; z0,z1,fx,fy=1.0,1.12,0.55,0.62
    elif li==18:
        showk=False; p=clamp(lt/1.6)
        if lt<1.6: ang=lerp(90,-50,sm(p)*p); cx=CX+60; gk=(lerp(640,520,p),lerp(1080,960,p),0.62,ang,1.0)
        else:
            e=clamp((lt-1.6)/1.0); gk=(500,1000,0.62,-60,1.0); cx=lerp(CX+60,180,sm(e)); cb=CB-200*math.sin(math.pi*e); crot=lerp(0,60,e); csq=0.1*(1-e)
            ground_crack(im,CX+60,CB,clamp(e*2),seed=19)
            if e<1: speedlines(im,t,cx,CB-200,n=14,a=130)
        if lt>2.4: compost(im); cx=180; cb=CB-20; crot=60*(1-clamp((lt-2.6)/0.4))
        ke='determined'; z0,z1,fx,fy=1.0,1.06,0.5,0.62
    elif li==19:
        p=sm(clamp(lt/ld)); cx=lerp(240,360,p); showk=False; gk=(lerp(720,600,p),1060,0.5,lerp(20,0,p),1.0); cglow=0.5
        speedlines(im,t,480,1100,n=16,a=90); ke='scared'; z0,z1,fx,fy=1.0,1.2,0.45,0.62
    elif li==20:
        showk=False; cglow=0.4
        if lt<1.1: e=sm(clamp(lt/1.1)); cx=lerp(360,430,e); gk=(lerp(600,560,e),1060,0.5,0,1.0)
        else:
            e=clamp((lt-1.1)/1.0); cx=lerp(430,160,sm(e)); crot=lerp(0,-50,e); gk=(lerp(560,780,sm(e)),1060-120*math.sin(math.pi*e),0.5,lerp(0,200,e),1.0)
            if e<1: speedlines(im,t,500,1100,n=14,a=130)
        ke='shock'; kshake=4; z0,z1,fx,fy=1.0,1.08,0.5,0.62
    elif li==21:
        showk=True; cx=200; crot=-70+3*math.sin(t*3); climp=True; cmouth=False
        kscat=[(700+i*40,1440,90+i*20) for i in range(6)]; ke='scared'
        if lt<0.6: debris(im,200,1450,clamp(lt/0.6),seed=22,n=16); debris(im,760,1450,clamp(lt/0.6),seed=23,n=16)
        z0,z1,fx,fy=1.0,1.1,0.5,0.62
    elif li==23:
        p=sm(clamp(lt/(ld*0.8))); cx=lerp(200,700,p); cs=CS*0.95; climp=True; cmouth=False; cb=CB+math.sin(t*9)*6*(p<1); drat=0.4
        kscat=[(560+i*40,1440,90+i*20) for i in range(6)]; kxk=420; ke='scared'
        for q in range(3):
            e=((lt*0.9+q/3)%1); d.ellipse([cx-60+q*40-10,CB-CS*700-e*80,cx-60+q*40+10,CB-CS*700-e*80+20],fill=(170,220,255,int(200*(1-e))))
        z0,z1,fx,fy=1.0,1.15,0.6,0.62
    elif li==24:
        cx=700; cs=CS*0.95; climp=True; cmouth=False; drat=0.3; kspread=0.0; kx,ky=500,1100; ks=0.45; kxk=380; ke='calm'
        hearts(im,cx,CB-CS*700,lt,n=3); z0,z1,fx,fy=1.15,1.3,0.55,0.62
    elif li==25:
        cx=640; cs=CS*0.9; climp=True; cmouth=False; kxk=420; ke='determined'
        e=sm(clamp(lt/1.6)); kx,ky,ks=lerp(500,900,e),lerp(1100,960,e),lerp(0.45,0.28,e)
        if lt>1.8:
            d.ellipse([880,920,940,980],fill=(255,240,150,int(200*(1-clamp((lt-1.8)/0.6)))))
        if lt>2.0: stars_burst(im,910,950,clamp((lt-2.0)/1.0),n=10)
        z0,z1,fx,fy=1.1,1.35,0.72,0.62
    elif li==26:
        dopen=sm(clamp(lt/0.6)); cx=560; cs=CS*0.9; climp=True; cmouth=False; kx,ky,ks=980,960,0.25; kxk=380; ke='shock'
        e=clamp((lt-0.4)/1.0); baby=(lerp(865,700,e),lerp(1050,KB,e)-120*math.sin(math.pi*e),0.28,lerp(0,-360,e))
        if lt>1.2: stars_burst(im,700,KB-120,clamp((lt-1.2)/1.0),n=12)
        z0,z1,fx,fy=1.1,1.3,0.66,0.62
    elif li==27:
        dopen=1.0; cx=520; cs=CS*0.9; climp=True; cmouth=False; kx,ky,ks=900,980,0.25; kxk=380; ke='calm'
        baby=(700,KB,0.28,8*math.sin(t*10)); d.ellipse([740,960,990,1060],fill=(150,150,170,80)) ; z0,z1,fx,fy=1.15,1.3,0.6,0.64
        for q in range(3): e=((lt*0.8+q/3)%1); d.text((780+q*30,1000-e*100),"*",font=A(50),fill=(230,240,255,int(220*(1-e))),anchor='mm')
    elif li==28:
        dopen=1.0; cx=560; cs=CS*0.9; climp=True; cmouth=False; kx,ky,ks=900,980,0.25; kxk=380; ke='calm'
        baby=(690,KB,0.28,10*math.sin(t*6)); hearts(im,630,CB-CS*620,lt,n=5)
        z0,z1,fx,fy=1.2,1.35,0.55,0.64
    elif li==29:
        dopen=1.0; p=sm(clamp(lt/(ld*0.85))); cx=lerp(560,-80,p); climp=True; cmouth=False; cs=CS*0.9; cflip=True; cb=CB-abs(math.sin(t*6))*30*(p<1)
        baby=(cx+170,KB-abs(math.sin(t*7+1))*30*(p<1),0.28,0); kx,ky,ks=820,980,0.25; kxk=820; ke='calm'
        d.rectangle([0,1180,60,1470],fill=(190,160,120,255)); z0,z1,fx,fy=1.0,1.05,0.5,0.62
    # ---- draw
    door(im,t,rattle=drat,openp=dopen)
    if showc: chupa(im,cx,cb,cs,t,rot=crot+1.5*math.sin(t*1.5),limp=climp,mouth=cmouth,sq=csq,glow=cglow,flip=cflip)
    if baby:
        bx_,by_,bs_,br_=baby; put(im,BABY(),bx_,by_,bs_,rot=br_)
    if walk is not None: kidwalk(im,t,walk,KB,0.5,face=1)
    if showkid: kid(im,t,kxk,KB,KS,ke,shake=kshake,dy=kdy)
    if gk: giant_key(im,gk[0],gk[1],gk[2],gk[3],t)
    if showk and kx is not None:
        keys_at(im,kx,ky,ks,t,eyes=True,angry=11<=li<=21,spread=kspread,scatter=kscat)
    if li in (11,12,14,15,18,20): z0=z1=punch(lt0,hs,0.13)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    hp={11:(CX+80,CB-CS*420),12:(760,1000),14:(700,1000),15:(700,1420),18:(CX+40,CB-CS*380),20:(480,1080)}
    for h in hs: frm=hit(frm,lt0,h,*hp[li],seed=li+int(h*10),big=1.5 if li in (18,20) else 0.9)
    if li==11: frm=sticker(frm,"TING! TING!",560,760,lt0-0.9,seed=12,col=(255,214,60),size=0.8)
    if li==12: frm=sticker(frm,"SWOOSH!",620,760,lt0-1.0,seed=13,col=(120,220,120),size=0.8)
    if li==14: frm=sticker(frm,"THWIP!",420,760,lt0-0.4,seed=15,col=(255,110,90),size=0.8)
    if li==15: frm=sticker(frm,"CLATTER!",640,1080,lt0-0.3,seed=16,col=(255,214,60),size=0.75)
    if li==18: frm=sticker(frm,"KA-CHUNK!",560,760,lt0-1.6,seed=19,col=(255,214,60),size=0.95)
    if li==20: frm=sticker(frm,"CLANG!",540,760,lt0-1.1,seed=21,col=(255,240,200),size=0.95)
    return frm
def overlay(li,lt,ld,t,frm,full):
    if 11<=li<=21 and li!=16 and not full:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"CHUPACABRA","THE KEYS",dl,dr)
    pills={11:("THE KEYS: SWARM JAB",(60,110,200)),12:("CHUPACABRA: CLAW SWIPE",(170,40,40)),14:("CHUPACABRA: SPIKE STORM",(170,40,40)),18:("THE KEYS: GIANT KEY",(60,110,200)),20:("DOUBLE HIT!",(120,60,160))}
    if li in pills and not full: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
SFX=[(0,0.2,'beep',.5),(0,0.7,'pop',.6),(1,0.3,'whoosh',.4),(1,1.4,'shimmer',.3),(2,0.2,'clink',.8),(2,0.6,'clink',.7),(2,1.0,'clink',.8),(2,1.5,'clink',.6),
 (3,0.1,'womp',.6),(3,0.4,'heart',.8),(3,1.2,'heart',.8),(4,0.1,'whoosh2',.9),(4,0.9,'boom',1.1),(4,0.95,'crack',.8),(5,0.0,'boom',1.2),(5,0.1,'growl',1.0),
 (6,0.3,'heart',.8),(6,1.2,'heart',.9),(7,0.2,'growl',.8),(7,0.6,'riser',.5),(8,0.2,'clink',.9),(8,0.5,'clink',.9),(8,0.8,'clink',.9),(9,0.1,'whoosh2',.8),(9,0.6,'shimmer',1.0),(9,0.7,'clink',1.0),(10,0.0,'boom',1.0),(10,0.1,'clink',1.0),
 (11,0.3,'whoosh',.7),(11,0.9,'clink',1.1),(11,1.5,'clink',1.1),(11,2.1,'clink',1.1),(11,0.9,'boomS',.7),(11,2.1,'boomS',.8),(12,0.5,'growl',.8),(12,0.9,'whoosh2',.9),(12,1.0,'boom',1.1),(12,1.1,'clink',.9),
 (13,0.1,'riser',.8),(13,0.4,'rumble',.8),(13,1.0,'sizzle',.6),(14,0.1,'whoosh',.8),(14,0.3,'whoosh',.7),(14,1.0,'boom',1.2),(14,1.05,'clink',1.0),(15,0.3,'boomS',.9),(15,0.35,'clink',.9),(15,0.6,'clink',.7),
 (16,0.4,'clap',1.0),(16,0.9,'clap',1.0),(16,1.4,'clap',1.0),(16,0.5,'womp',.7),(17,0.4,'clink',.8),(17,0.9,'clink',.8),(17,1.4,'clink',.8),(17,1.9,'clink',.9),(17,2.2,'shimmer',1.0),
 (18,0.3,'whoosh2',1.0),(18,1.6,'boom',1.4),(18,1.62,'crack',1.0),(18,1.7,'clink',1.0),(18,2.5,'splash',.7),(19,0.1,'riser',.8),(19,0.5,'growl',.8),(20,0.2,'whoosh2',1.0),(20,1.1,'boom',1.4),(20,1.12,'clink',1.2),
 (21,0.0,'boomS',1.0),(21,0.5,'clink',.6),(21,1.2,'womp',.6),(22,0.4,'clap',1.1),(22,0.9,'clap',1.1),(22,1.4,'clap',1.1),(23,0.6,'heart',.5),(24,0.4,'shimmer',.5),
 (25,0.4,'whoosh',.5),(25,1.8,'clink',1.0),(25,1.9,'pop',.9),(25,2.0,'shimmer',.8),(26,0.1,'whoosh',.6),(26,0.6,'pop',1.0),(26,1.2,'shimmer',.9),(27,0.6,'bell',.4),(28,0.4,'pop',.5),(28,1.0,'shimmer',.6),
 (29,0.6,'whoosh',.4),(30,0.4,'clink',.7),(30,0.8,'beep',.5),(30,1.8,'bell',.4)]
ST=S7(LINES,SHOTS,scene,overlay,SFX,intro,IL,seed=327,Y={'KID','KID.',"KID'S",'SAVE','SAFE','SOUND.','SAVIOUR...','SURVIVE?','KEYS','KEYS.','ALIVE!','KEY.','KEY','GIANT','DRAW.','BABY','INSIDE','SHED.','SHED','CLICK.'},
      R={'CHUPACABRA','CHUPACABRA.','CHUPACABRA!','NIGHTMARE...','RED','EYES','HUNTS','CLAW.','CLAW','SPIKES','DROOLING...'},B={'7:58','8.','8:00','DUSK.','DARK.','ALLOTMENT','CABBAGES','KNOCK.'},minD=MIN,intro_caps=INTRO_CAPS)
if __name__=='__main__':
    print(round(ST.END,1),[round(x,1) for x in ST.L])
