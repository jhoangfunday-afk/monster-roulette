from gen6 import *
from PIL import ImageChops, ImageEnhance
from fx6 import *
from eng7 import S7, sheet
from shots import shade, closeup, reaction, sticker
from dualwheel import card, frame as dwframe, A, spin_pos_n, BCY, RCY, BLAB, RLAB
from bg6 import bedroom
import rar as RR, intro6 as I6, sprites7 as M7, chars2 as C2, storyJ as Jj
I6.ART.update({'wolf':M7.werewolf,'horse':M7.horseman,'ban':M7.banshee,'gasha':M7.gashadokuro,'moth':M7.mothman,'wen':M7.wendigo})
REDS=[('wolf','WEREWOLF'),('silbon','EL SILBON'),('ban','BANSHEE'),('krampus','KRAMPUS'),('moth','MOTHMAN'),('wen','WENDIGO'),('chupa','CHUPACABRA'),('reaper','GRIM REAPER'),('kappa','KAPPA'),('horse','HEADLESS HORSEMAN')]
BLUES=[('mum','MUM'),('roomba','ROOMBA'),('reaper','GRIM REAPER'),('hut',"BABA YAGA'S HUT"),('sock','SOCK GREMLIN'),('dad','DAD'),('gasha','GASHADOKURO'),('krampus','KRAMPUS'),('shuck','BLACK SHUCK'),('static','STATIC MAN')]
RT,BT=4,4
RC=[card(shade(I6.ART[k]()),n,i+1,(255,80,80),(255,80,80)) for i,(k,n) in enumerate(REDS)]
BC=[card(shade(I6.ART[k]()),n,i+11,(90,150,255),(90,150,255)) for i,(k,n) in enumerate(BLUES)]
RLAND=(0.5,3.6); BLAND=(4.4,7.5); IL=9.6
def intro(t):
    frm=dwframe(t,BC,RC,BT,RT,BLAND,RLAND,"15 - SOCK GREMLIN","05 - MOTHMAN")
    if t>=RLAND[1] and t-RLAND[1]<2.6: frm=RR.rarity_fx(frm,'EPIC',t-RLAND[1],cy=RCY,seed=2,lab_y=RLAB)
    if t>=BLAND[1] and t-BLAND[1]<2.6: frm=RR.rarity_fx(frm,'COMMON',t-BLAND[1],cy=BCY,seed=3,lab_y=BLAB)
    return frm
def intro_events():
    ev=[('whoosh',0.4,.7),('whoosh',4.3,.7)]
    for (a,b),n,T in ((RLAND,len(RC),RT),(BLAND,len(BC),BT)):
        last=0
        for k in range(int((b-a)*30)):
            tt=a+k/30; p=spin_pos_n(tt,a,b,T,n)
            if int(p)>last: last=int(p); ev.append(('tick',tt,.5))
    for nm,off,g in RR.RSFX['EPIC']: ev.append((nm,RLAND[1]+off,g))
    for nm,off,g in RR.RSFX['COMMON']: ev.append((nm,BLAND[1]+off,g))
    ev+=[('womp',BLAND[1]+0.5,.6),('riser',8.2,.6),('boom',IL-0.05,1.0)]
    return ev
INTRO_CAPS=[(0.4,3.8,"The red wheel chooses your nightmare..."),(4.2,7.8,"The blue wheel chooses your saviour..."),(7.9,IL,"Will the kid survive?")]
INTRO_MOODS=[(0.0,'tense'),(3.6,'ominous'),(4.4,'whimsical'),(7.5,'tense')]
LINES=[('calm',"It's 2:47 in the morning."),('calm',"A kid has fallen asleep with the lamp still on."),('ominous',"Outside, something huge is drawn to the light."),
('ominous',"Mothman."),('tense',"Tap. Tap. Tap. Something knocks on the glass."),('tense',"The window swings open. It squeezes inside."),
('tense',"It creeps towards the kid's bed..."),('whimsical',"Then the laundry basket starts to shake."),('whimsical',"The Sock Gremlin! Here to save the kid."),
('whimsical',"The kid stares. It's literally a sock."),
('fight',"Round one. The gremlin fires dirty socks like rockets."),('fight',"Mothman doesn't even blink."),('fight',"One flap of its wings blasts the gremlin into the wall."),
('chaos',"Round two. The gremlin pulls out its secret weapon. A gym sock."),('chaos',"The stink hits Mothman right in the face."),('chaos',"Mothman sneezes. The gremlin hits the ceiling."),
('fight',"Final round. The gremlin charges with everything it's got."),('chaos',"Mothman flicks it away with one wing."),
('ominous',"The gremlin is beaten. Mothman turns to the kid..."),('tense',"Then it stops. And sniffs the air."),
('whimsical',"Moths don't just love lamps. They love eating socks."),('whimsical',"Mothman gobbles every sock in the basket."),
('warm',"Too full to fight, it flutters back out the window."),('warm',"The kid switches off the lamp and shuts the window."),
('calm',"And the gremlin gets tucked into the sock drawer. Safe and sound. Goodnight.")]
SHOTS=['insert','wide','wide','close','react','wide','wide','wide','close','react']+['wide']*15
MIN={10:3.2,12:3.0,13:3.2,14:2.8,15:3.0,16:3.2,17:2.8,20:3.4,21:3.6,22:3.2,24:4.6}
HP=[(100,100)]*10+[(97,100),(97,100),(97,68),(97,68),(84,68),(84,34),(84,34),(84,4)]+[(84,4)]*7
gy=1680; MX=320; GX=640; BASK=930
LAMP=(378,1060)
def moth_sp(f=1.0,fat=0.0,mouth=0.0,eyes='red'):
    key=('mth',round(f,1),round(fat,1),round(mouth,1),eyes)
    def mk():
        w,h=760,840; s=SS(w,h); cx=w/2; body=(40,36,46); wing=(62,52,66); vein=(92,80,98); dot=(120,40,50)
        for sg in(-1,1):
            P=[(60,260),(360,120),(370,420),(260,600),(80,520)]
            P=[(cx+sg*(60+(x-60)*f),y+(1-f)*(-90 if x>200 else 0)) for x,y in P]
            s.poly_o(P,wing)
            for k in range(3): s.line([(cx+sg*70,300+k*60),(cx+sg*(70+(260-k*40)*f),160+k*140+(1-f)*-60)],vein,6)
            s.ell([cx+sg*(60+200*f)-30,300-30-(1-f)*60,cx+sg*(60+200*f)+30,300+30-(1-f)*60],dot,None)
        for sg in(-1,1): s.rr([cx+sg*40-22,560,cx+sg*40+22,780],10,body); s.poly_o([(cx+sg*40-40,770),(cx+sg*40+40,770),(cx+sg*40,810)],(20,16,24))
        bw=90+fat*90; s.ell([cx-bw,220-fat*20,cx+bw,600+fat*20],body)
        if fat>0.2: s.ell([cx-bw*0.6,330,cx+bw*0.6,560],(64,58,72),None)
        s.ell([cx-90,90,cx+90,270],body)
        for sg in(-1,1): s.line([(cx+sg*40,100),(cx+sg*110,10)],body,8); s.ell([cx+sg*110-14,0,cx+sg*110+14,24],body,None)
        for sg in(-1,1):
            ex=cx+sg*44
            if eyes=='red': s.ell([ex-38,140,ex+38,210],(255,40,40)); s.ell([ex-14,158,ex+10,180],(255,200,200),None)
            elif eyes=='squint': s.line([(ex-34,170+sg*0),(ex+34,160 if sg<0 else 180)],(255,60,60),12); s.line([(ex-34,170),(ex+34,180 if sg<0 else 160)],(255,60,60),12)
            elif eyes=='heart':
                s.ell([ex-36,140,ex-2,176],(255,90,150),None); s.ell([ex+2,140,ex+36,176],(255,90,150),None); s.poly_o([(ex-36,162),(ex+36,162),(ex,214)],(255,90,150),None)
            elif eyes=='sleepy': s.line([(ex-30,178),(ex+30,178)],(255,90,90),10)
        if mouth>0: s.ell([cx-30-20*mouth,226,cx+30+20*mouth,236+50*mouth],(14,8,16)); s.ell([cx-18,236+40*mouth,cx+18,246+40*mouth],(200,60,80),None)
        return s.out()
    return S_(str(key),mk)
def moth(im,x,base,s,t,f=None,fat=0,mouth=0,eyes='red',rot=0,a=1.0,glow=True):
    if f is None: f=0.82+0.18*math.sin(t*5)
    sp=moth_sp(f,fat,mouth,eyes); p=put(im,sp,x,base,s,rot=rot,a=a,shadow=base>1500)
    if glow and eyes=='red':
        for sg in(-1,1): eyeglow(im,x+sg*44*s,base-(840-175)*s,0.55*s)
    return p
def mouth_xy(x,base,s): return x,base-(840-245)*s
def grem(im,x,base,s=0.65,t=0,rot=0,sy=1.0,sx=1.0,flip=True,shake=0):
    sp=S_('sockg',lambda:shade(C2.sockg())); return put(im,sp,x+shake*math.sin(t*60),base,s,rot=rot,flip=flip,sx=sx,sy=sy)
def sock(d,x,y,ang,s=1.0,col=(240,240,240),stripe=(90,170,90)):
    ca,sa=math.cos(ang),math.sin(ang)
    def T(px,py): return (x+(px*ca-py*sa)*s,y+(px*sa+py*ca)*s)
    d.polygon([T(-22,-50),T(22,-50),T(22,20),T(50,30),T(50,52),T(-22,52)],fill=col+(255,),outline=(30,30,40,255))
    d.line([T(-22,-34),T(22,-34)],fill=stripe+(255,),width=max(2,int(8*s))); d.line([T(-22,-18),T(22,-18)],fill=stripe+(255,),width=max(2,int(8*s)))
def basket(im,x,base,t,shake=0,n=6):
    d=ImageDraw.Draw(im,'RGBA'); sx=shake*math.sin(t*50); r=random.Random(4)
    for k in range(n): sock(d,x+sx-90+k*36,base-190+r.uniform(-10,10),r.uniform(-0.8,0.8),0.9,col=[(240,240,240),(230,90,90),(90,140,230),(240,200,80)][k%4])
    d.polygon([(x+sx-130,base-190),(x+sx+130,base-190),(x+sx+105,base),(x+sx-105,base)],fill=(196,160,104,255),outline=(90,66,40,255))
    for k in range(5): d.line([(x+sx-125+k*4,base-160+k*34),(x+sx+125-k*4,base-160+k*34)],fill=(150,116,70,255),width=6)
def window_open(im,a=1.0):
    d=ImageDraw.Draw(im,'RGBA'); d.rectangle([86,576,394,944],fill=(8,10,30,255))
    d.ellipse([280,610,370,700],fill=(244,246,255,255))
    for sg,x0 in((-1,86),(1,394)): d.polygon([(x0,576),(x0+sg*-0+(-60 if sg<0 else 60),540),(x0+(-60 if sg<0 else 60),980),(x0,944)],fill=(30,40,80,200),outline=(220,210,230,255))
def lamp_glow(im,t,on=1.0):
    if on>0: halo(im,LAMP[0],LAMP[1],int(120+10*math.sin(t*6)),(255,210,130),int(170*on))
def BOT(): return S_('bedbot',lambda: bedroom().crop((0,H-70,W,H)))
def dark(im,k): return TNT(im,(8,10,30),k) if k>0 else im
def clock(lt):
    frm=Image.new('RGBA',(W,H),(6,8,14,255)); halo(frm,540,900,520,(255,200,120),70); d=ImageDraw.Draw(frm)
    d.rounded_rectangle([250,420,830,1500],70,fill=(18,18,26,255),outline=(70,70,84,255),width=12); d.rounded_rectangle([280,470,800,1450],50,fill=(40,34,60,255))
    d.text((540,560),"Saturday, December 19",font=A(46),fill=(220,226,240),anchor='mm'); d.text((540,760),"2:47",font=A(int(250*(1+0.03*lt))),fill=(240,244,255),anchor='mm')
    d.rounded_rectangle([320,960,760,1080],24,fill=(70,60,96,255)); d.text((540,1020),"BATTERY 4%  -  LAMP STILL ON",font=A(34),fill=(230,230,240),anchor='mm')
    return frm.convert('RGB')
def hearts(im,x,y,lt):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(6):
        e=((lt*0.7+q/6)%1); hx=x+math.sin(q*2+lt*3)*90; hy=y-e*320; s=18+10*(q%2)
        d.ellipse([hx-s,hy-s,hx,hy],fill=(255,90,150,int(255*(1-e)))); d.ellipse([hx,hy-s,hx+s,hy],fill=(255,90,150,int(255*(1-e)))); d.polygon([(hx-s,hy-s/2),(hx+s,hy-s/2),(hx,hy+s)],fill=(255,90,150,int(255*(1-e))))
def stink(im,x0,y0,x1,y1,e,t,n=10,a=200):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        p=clamp(e-q*0.05)
        if p<=0: continue
        px=lerp(x0,x1,p)+25*math.sin(t*4+q); py=lerp(y0,y1,p)+30*math.sin(t*3+q*1.7); r=40+60*p
        d.ellipse([px-r,py-r,px+r,py+r],fill=(130,200,70,int(a*(1-0.4*p))))
def scene(li,lt0,ld,t):
    HITS={10:[1.0,1.3,1.6],12:[0.9],14:[0.9],15:[0.5],17:[0.45]}
    hs=HITS.get(li,[]); lt=remap(lt0,hs); fx,fy,z0,z1=0.5,0.62,1.0,1.06
    if li==0: return clock(lt),True
    if li==3:
        fh=moth_sp().crop((130,0,630,470)); bg=dark(bedroom(),0.3); return closeup(bg,shade(fh),"MOTHMAN",lt,col=(255,60,60)),True
    if li==4:
        bg=bedroom(); f=reaction(bg,shade(kidA('scared')),lt,shake=5); return f,True
    if li==8:
        fh=S_('sockg',lambda:shade(C2.sockg())).crop((40,20,300,330)); return closeup(bedroom(),fh,"SOCK GREMLIN",lt,col=(120,230,120)),True
    if li==9:
        bg=bedroom(); return reaction(bg,shade(kidA('shock')),lt,shake=1),True
    im=bedroom(); lampon=1.0; dk=0.0
    if li in (2,5,22): window_open(im) if li!=2 else None
    kid_e='scared'; kidsleep=False; showkid=True; showbask=li>=7 or li in (1,2,4,5,6); bshake=0; bn=6
    mshow=False; mx,mb,ms,mf,mfat,mmo,meye,mrot,ma=MX,gy,0.95,None,0,0,'red',0,1.0
    gshow=li>=10 and li not in (21,22,23,24); gx,gb,gs,grot,gsy,gsx,gsh=GX,gy,0.8,0,1.0,1.0,0
    if li==1:
        kid_e='calm'; kidsleep=True; z0,z1,fx,fy=1.0,1.18,0.35,0.55
    elif li==2:
        kid_e='calm'; kidsleep=True
        lay=Image.new('RGBA',(W,H),(0,0,0,0)); p=sm(clamp(lt/1.5)); moth(lay,lerp(120,240,p),1120,0.5,t,glow=False)
        m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rectangle([86,576,394,944],fill=255); lay.putalpha(ImageChops.multiply(lay.getchannel('A'),m))
        im.alpha_composite(lay); d=ImageDraw.Draw(im,'RGBA'); d.line([(240,560),(240,960)],fill=(220,210,230,255),width=12); d.line([(70,760),(410,760)],fill=(220,210,230,255),width=12)
        for sg in(-1,1): eyeglow(im,lerp(120,240,p)+sg*22,1120-(840-175)*0.5,0.4)
        z0,z1,fx,fy=1.0,1.25,0.2,0.62
    elif li==5:
        p=sm(clamp(lt/(ld*0.8))); mshow=True; mx=lerp(240,MX,p); mb=lerp(1120,gy,p); ms=lerp(0.5,0.95,p); mf=0.55+0.45*abs(math.sin(t*9))
        z0,z1,fx,fy=1.0,1.08,0.3,0.55
    elif li==6:
        mshow=True; mx=lerp(MX,420,sm(clamp(lt/ld))); mrot=3*math.sin(t*4); z0,z1,fx,fy=1.0,1.12,0.6,0.62
    elif li==7:
        mshow=True; mx=420; bshake=10*clamp(lt/0.6); z0,z1,fx,fy=1.0,1.1,0.52,0.66
        if lt>ld-0.7:
            e=clamp((lt-(ld-0.7))/0.6); gshow=True; gx=lerp(BASK,GX,e); gb=gy-60-260*math.sin(math.pi*e)+60*e; grot=-360*e
    elif li==10:
        mshow=True; d=ImageDraw.Draw(im,'RGBA'); gsy=1+0.06*math.sin(t*30)
        for q,h in enumerate([1.0,1.3,1.6]):
            e=clamp((lt-(h-0.45))/0.45)
            if 0<e<1: x=lerp(GX-60,MX+40,e); y=lerp(gy-200,gy-420-q*60,e); sock(d,x,y,-1.6+e*0.4,1.3,col=[(240,240,240),(230,90,90),(90,140,230)][q]); speedlines(im,t,x,y,n=8,a=90)
            elif e>=1: sock(d,MX+30-q*20,gy-430-q*60+ (lt-h)*40,0.6+q,1.1,col=[(240,240,240),(230,90,90),(90,140,230)][q])
        if lt>1.6: combo(im,3,lt-1.6)
    elif li==11:
        mshow=True; d=ImageDraw.Draw(im,'RGBA')
        for q in range(3): e=clamp(lt/1.4); sock(d,MX+30-q*20,lerp(gy-430-q*60,gy-20,e*e),0.6+q+e*3,1.1,col=[(240,240,240),(230,90,90),(90,140,230)][q])
        z0,z1,fx,fy=1.15,1.3,0.32,0.62
    elif li==12:
        mshow=True; mf=0.45+0.55*abs(math.sin(lt*7)) if lt<1.0 else 0.85; d=ImageDraw.Draw(im,'RGBA')
        for q in range(6):
            e=((lt*1.6+q/6)%1)
            if lt<1.2: d.arc([MX+200+e*500-80,gy-700+q*80-80,MX+200+e*500+80,gy-700+q*80+80],-60,60,fill=(220,230,255,int(200*(1-e))),width=8)
        e=clamp((lt-0.4)/0.5); gx=lerp(GX,1000,e); gb=lerp(gy,1250,e); grot=-60*e
        if lt>0.9: gx=1000-40*clamp((lt-0.9)*2); gb=lerp(1250,1330,clamp((lt-0.9)*1.5)); grot=-60; gsx=0.8
        if 0.4<lt<0.9: afterimage(im,S_('sockg',lambda:shade(C2.sockg())).resize((221,338)),[(lerp(GX,gx,q/4),lerp(gy,gb,q/4)) for q in range(1,4)],80)
    elif li==13:
        mshow=True; e=clamp(lt/0.5); gx=lerp(1000,GX,e); gb=lerp(1330,gy,e)-120*math.sin(math.pi*e)
        if lt>0.6:
            aura(im,GX,gy-180,200,t,(140,230,90),clamp((lt-0.6)/0.8)); d=ImageDraw.Draw(im,'RGBA'); sock(d,GX-120,gy-300+10*math.sin(t*8),0.3,1.6,col=(250,250,240),stripe=(200,60,60))
            stink(im,GX-120,gy-360,GX-120,gy-520,((lt*0.8)%1),t,n=5,a=150); gsh=4
        z0,z1,fx,fy=1.0,1.15,0.6,0.62
    elif li==14:
        mshow=True; e=clamp(lt/0.9); d=ImageDraw.Draw(im,'RGBA'); sock(d,GX-120,gy-300,0.3,1.6,col=(250,250,240),stripe=(200,60,60))
        if lt>0.9: meye='squint'; mrot=-6
    elif li==15:
        mshow=True; mrot=-10 if lt<0.35 else 8*math.exp(-(lt-0.35)*3); meye='squint' if lt<0.4 else 'red'; mmo=0.9 if 0.3<lt<0.8 else 0
        if lt<0.4: gx=GX
        e=clamp((lt-0.35)/0.18); f2=clamp((lt-0.6)/0.6)
        gb=lerp(gy,640,e) if f2<=0 else lerp(640,gy,f2*f2); grot=180*e*(1-f2)
        if lt>0.5: debris(im,GX,560,clamp((lt-0.5)/1.0),seed=7,n=18,col=(210,200,220))
        if lt>1.2: gsy=1-0.35*math.exp(-(lt-1.2)*6); gsx=1+0.3*math.exp(-(lt-1.2)*6)
    elif li==16:
        mshow=True
        if lt<1.3: aura(im,GX,gy-180,240,t,(255,220,90),clamp(lt/0.6)); gsh=6; grot=0
        else:
            e=clamp((lt-1.3)/(ld-1.4)); gx=lerp(GX,MX+150,e); grot=-12; speedlines(im,t,gx,gy-200,n=18,a=110)
            afterimage(im,S_('sockg',lambda:shade(C2.sockg())).resize((221,338)),[(lerp(GX,gx,q/4),gy) for q in range(1,4)],70)
    elif li==17:
        mshow=True; mf=0.4 if lt<0.4 else 1.0; mrot=12 if 0.35<lt<0.8 else 0
        e=clamp((lt-0.4)/0.45); gx=lerp(MX+170,1010,e); gb=lerp(gy,1200,e)-200*math.sin(math.pi*e); grot=-540*e
        if lt>0.85: f2=clamp((lt-0.85)/0.6); gx=lerp(1010,720,f2); gb=lerp(1200,gy,f2*f2); grot=-90*(1-f2)
        if lt>1.45: gsy=0.45; gsx=1.4; grot=0
    elif li==18:
        mshow=True; mx=lerp(MX,470,sm(clamp(lt/ld))); gx=720; gsy=0.45; gsx=1.4; z0,z1,fx,fy=1.0,1.3,0.48,0.62
    elif li==19:
        mshow=True; mx=470; mrot=-8*sm(clamp(lt/0.8)); gx=720; gsy=0.45; gsx=1.4; d=ImageDraw.Draw(im,'RGBA')
        for q in range(3):
            pts=[(BASK+(-40+q*40)+20*math.sin(k*0.8+t*4),gy-200-k*28) for k in range(int(10*clamp(lt/1.2))+1)]
            if len(pts)>1: d.line(pts,fill=(170,220,120,170),width=6)
        z0,z1,fx,fy=1.0,1.12,0.55,0.62
    elif li==20:
        mshow=True; mx=470; mrot=-8; meye='heart'; gx=720; gsy=0.45; gsx=1.4; hearts(im,470,gy-760,lt)
        z0,z1,fx,fy=1.1,1.25,0.5,0.62
    elif li==21:
        mshow=True; mx=560; meye='heart'; mfat=clamp(lt/(ld*0.8)); mmo=0.5+0.5*abs(math.sin(lt*9)); bn=max(0,6-int(lt/(ld*0.8)*6))
        d=ImageDraw.Draw(im,'RGBA'); ox,oy=mouth_xy(mx,gy,0.95)
        for q in range(8):
            e=((lt*1.3+q/8)%1)
            if lt<ld*0.8: sock(d,lerp(BASK,ox,e),lerp(gy-200,oy,e)-120*math.sin(math.pi*e),t*6+q,lerp(1.0,0.4,e),col=[(240,240,240),(230,90,90),(90,140,230),(240,200,80)][q%4])
        gshow=True; gx=150; gb=1700; gs=0.55; gsh=3; grot=-8
    elif li==22:
        mshow=True; p=sm(clamp(lt/(ld*0.85))); mx=lerp(560,240,p); mb=lerp(gy,1100,p); ms=lerp(0.95,0.45,p); mfat=1.0; meye='sleepy'; mf=0.55+0.45*abs(math.sin(t*7)); ma=1-clamp((lt-ld*0.8)/(ld*0.2)); bn=0
        kid_e='calm'
    elif li==23:
        bn=0; kid_e='calm'; showkid=False; lampon=1.0 if lt<1.4 else 0.0; dk=0 if lt<1.4 else 0.4
        you(im,500,gy,0.62,t,e='calm')
    elif li==24:
        bn=0; lampon=0; dk=0.42; kid_e='calm'; kidsleep=True; z0,z1,fx,fy=1.05,1.55,0.2,0.62
    if li in (1,2,3,4,5,6,7)+tuple(range(10,23)): lamp_glow(im,t,1.0)
    elif li==23: lamp_glow(im,t,lampon)
    if showbask: basket(im,BASK,gy-30,t,bshake,bn)
    if showkid: Jj.bedkid(im,t,e=kid_e,sleep=kidsleep)
    if gshow and li!=16 and li<18 or li in (18,19,20): grem(im,gx,gb,gs,t,rot=grot,sy=gsy,sx=gsx,shake=gsh)
    if gshow and li in (18,19,20):
        stars_burst(im,720,gy-110,(lt*0.8)%1,n=5)
    if mshow: moth(im,mx,mb,ms,t,f=mf,fat=mfat,mouth=mmo,eyes=meye,rot=mrot,a=ma)
    if li==16 or (gshow and li==21): grem(im,gx,gb,gs,t,rot=grot,sy=gsy,sx=gsx,shake=gsh)
    if li==21: bubble_sweat(im,150,1420,t)
    if li==14:
        stink(im,GX-120,gy-360,MX,gy-700,clamp(lt/0.9),t,n=12,a=210)
        if lt>0.9: stink(im,MX-60,gy-760,MX+60,gy-640,1.0,t,n=6,a=int(200*(1-clamp((lt-0.9)/1.5))))
    im.paste(BOT(),(0,H-70))
    if li in (23,24):
        im=dark(im,dk)
        if li==24:
            d=ImageDraw.Draw(im,'RGBA'); d.rectangle([70,1196,410,1296],fill=(120,84,60,255),outline=(50,32,22,255),width=6); d.rectangle([90,1170,390,1210],fill=(40,28,20,255))
            hd=S_('sockg',lambda:shade(C2.sockg())).crop((0,0,340,250)); hd=hd.resize((230,170)); al=hd.getchannel('A'); hd=ImageEnhance.Brightness(hd.convert('RGB')).enhance(0.62).convert('RGBA'); hd.putalpha(al); im.alpha_composite(hd,(125,1030))
            d=ImageDraw.Draw(im,'RGBA')
            for k in range(4): sock(d,110+k*85,1180,1.4+k*0.3,0.6,col=[(240,240,240),(230,90,90),(90,140,230),(240,200,80)][k])
            d.rectangle([80,1205,400,1290],fill=(150,104,72,255),outline=(60,40,26,255),width=6); d.ellipse([228,1238,252,1262],fill=(230,200,90,255))
            for n in range(3): p=((t*0.5+n*0.33)%1); d.text((260+n*24+p*30,1060-p*120),"z",font=font(int(30+n*10)),fill=(255,255,255,int(230*(1-p))),anchor='mm',stroke_width=3,stroke_fill=(40,40,90))
            Jj.bedkid(im,t,e='calm',sleep=True)
    if li in (10,12,14,15,17): z0=z1=punch(lt0,hs,0.13)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    hp={10:(MX+40,gy-430),12:(1000,1200),14:(MX,gy-680),15:(GX,620),17:(MX+150,gy-200)}
    for h in hs: frm=hit(frm,lt0,h,*hp[li],seed=li+int(h*10),big=1.3 if li in(12,17) else 0.9)
    if li==7: frm=sticker(frm,"RUSTLE!",BASK,1300,lt-0.2,seed=7,col=(255,220,60))
    if li==10: frm=sticker(frm,"FWOOSH!",620,1150,lt-0.5,seed=10,col=(255,160,60),size=0.9)
    if li==12: frm=sticker(frm,"SPLAT!",900,1050,lt-0.9,seed=12,col=(150,210,255))
    if li==15: frm=sticker(frm,"ACHOO!",MX,900,lt-0.3,seed=15,col=(150,230,120))
    if li==17: frm=sticker(frm,"BOINK!",960,1050,lt-0.45,seed=17)
    if li==21: frm=sticker(frm,"MUNCH! MUNCH!",620,900,lt-0.4,seed=21,col=(255,140,190),size=0.85)
    if li==22: frm=sticker(frm,"BURP!",420,900,lt-0.2,seed=22,col=(170,230,120),size=0.8)
    if li==23: frm=sticker(frm,"CLICK!",LAMP[0]+60,1020,lt-1.4,seed=23,col=(255,230,120),size=0.8)
    return frm
def overlay(li,lt,ld,t,frm,full):
    if 10<=li<=17 and not full:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"MOTHMAN","SOCK GREMLIN",dl,dr)
    pills={10:("GREMLIN: SOCK ROCKETS",(60,140,70)),12:("MOTHMAN: WING GUST",(170,40,40)),13:("GREMLIN: GYM SOCK",(60,140,70)),14:("GREMLIN: STINK BOMB",(60,140,70)),
           15:("MOTHMAN: SNEEZE",(170,40,40)),16:("GREMLIN: FULL CHARGE",(60,140,70)),17:("MOTHMAN: WING FLICK",(170,40,40))}
    if li in pills and not full: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
SFX=[(0,0.2,'beep',.5),(1,0.4,'shimmer',.3),(2,0.2,'rumble',.6),(2,1.0,'heart',.7),(3,0.0,'boom',1.1),(3,0.1,'riser',.4),
 (4,0.1,'clink',.8),(4,0.5,'clink',.8),(4,0.9,'clink',.8),(4,1.6,'heart',.8),(5,0.2,'whoosh',.9),(5,0.9,'whoosh',.7),(5,1.6,'growl',.6),(6,0.3,'heart',.8),(6,1.2,'heart',.9),
 (7,0.3,'pop',.5),(7,0.7,'pop',.5),(7,1.1,'pop',.6),(8,0.0,'pop',1.0),(8,0.1,'shimmer',.8),(9,0.3,'womp',.7),
 (10,0.6,'whoosh2',.8),(10,1.0,'pop',1.0),(10,1.3,'pop',1.0),(10,1.6,'pop',1.1),(11,0.4,'womp',.6),(12,0.2,'whoosh',1.0),(12,0.5,'whoosh2',.9),(12,0.9,'boom',1.2),
 (13,0.6,'riser',.8),(13,1.0,'sizzle',.5),(14,0.2,'sizzle',.8),(14,0.9,'boom',.9),(15,0.3,'whoosh2',1.0),(15,0.5,'crack',1.1),(15,0.5,'boom',.9),(15,1.25,'boomS',.8),
 (16,0.2,'riser',1.0),(16,1.3,'whoosh2',1.0),(17,0.4,'whoosh',.9),(17,0.45,'boom',1.3),(17,1.3,'boomS',.7),(17,1.5,'womp',.6),
 (18,0.3,'heart',.9),(18,1.2,'heart',1.0),(19,0.3,'pop',.4),(19,0.9,'pop',.4),(20,0.2,'shimmer',.9),(20,0.6,'bell',.6),
 (21,0.4,'pop',.8),(21,0.8,'pop',.8),(21,1.2,'pop',.8),(21,1.6,'pop',.8),(21,2.0,'pop',.8),(22,0.2,'womp',.8),(22,0.8,'whoosh',.6),(23,1.4,'tick',1.0),(23,1.5,'womp',.3),(24,0.3,'shimmer',.6)]
ST=S7(LINES,SHOTS,scene,overlay,SFX,intro,IL,seed=211,Y={'KID','KID.',"KID'S",'GREMLIN!','GREMLIN','SAVE','SAFE','SOUND.','GOODNIGHT.','SAVIOUR...','SURVIVE?','SOCKS.','SOCK.'},
      R={'MOTHMAN.','MOTHMAN','NIGHTMARE...','STINK'},B={'2:47','LAMP','LAMPS.','LIGHT.','WINDOW.','GLASS.','WINDOW'},minD=MIN,intro_caps=INTRO_CAPS)
if __name__=='__main__':
    ts=[7.8]+[ST.L[i]+ST.D[i]*0.55 for i in range(len(LINES))]
    sheet(ST,ts,'qS.jpg',cols=9); print(round(ST.END,1))
