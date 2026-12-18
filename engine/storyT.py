from gen6 import *
from fx6 import *
from eng7 import S7, sheet
from shots import shade, closeup, reaction, sticker
from dualwheel import card, frame as dwframe, A, spin_pos_n, BCY, RCY, BLAB, RLAB
from bg6 import coast, fog
import rig as R, rigdemo as RD, rar as RR, intro6 as I6, sprites7 as M7
I6.ART.update({'wolf':M7.werewolf,'horse':M7.horseman,'ban':M7.banshee,'gasha':M7.gashadokuro,'moth':M7.mothman,'wen':M7.wendigo})
# Headless Horseman (EPIC) vs El Silbon (MYTHIC) on the coast road. Strong win. Standalone: calm ending, no twist.
REDS=[('wolf','WEREWOLF'),('silbon','EL SILBON'),('ban','BANSHEE'),('krampus','KRAMPUS'),('moth','MOTHMAN'),('wen','WENDIGO'),('chupa','CHUPACABRA'),('reaper','GRIM REAPER'),('kappa','KAPPA'),('horse','HEADLESS HORSEMAN')]
BLUES=[('mum','MUM'),('roomba','ROOMBA'),('reaper','GRIM REAPER'),('hut',"BABA YAGA'S HUT"),('silbon','EL SILBON'),('dad','DAD'),('gasha','GASHADOKURO'),('krampus','KRAMPUS'),('shuck','BLACK SHUCK'),('static','STATIC MAN')]
RT,BT=9,4
RC=[card(shade(I6.ART[k]()),n,i+1,(255,80,80),(255,80,80)) for i,(k,n) in enumerate(REDS)]
BC=[card(shade(I6.ART[k]()),n,i+11,(90,150,255),(90,150,255)) for i,(k,n) in enumerate(BLUES)]
# retention test: 1.6 s teaser of the biggest hit + question, then a fast (~5 s) dual-wheel spin with both wheels moving at once
TZ=1.6; RLAND=(1.65,3.7); BLAND=(1.85,5.0); IL=6.5
def teaser(t):
    lt0=0.45+t*0.55; li=17
    frm=scene(li,lt0,ST.D[li],ST.L[li]+lt0); frm=safe_shift(frm); overlay(li,lt0,ST.D[li],ST.L[li]+lt0,frm,False)
    d=ImageDraw.Draw(frm,'RGBA'); pop=0.85+0.15*sm(clamp(t/0.12))
    for k,(txt,col) in enumerate((("CAN EL SILBON STOP",(255,255,255)),("THE HEADLESS HORSEMAN?",(255,214,60)))):
        sz=int(96*pop)
        while d.textlength(txt,font=A(sz))>880: sz-=2
        d.text((W/2,1170+k*118),txt,font=A(sz),fill=col,anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
    if t<0.08: frm=flash(frm,1-t/0.08)
    return frm
def intro(t):
    if t<TZ: return teaser(t)
    frm=dwframe(t,BC,RC,BT,RT,BLAND,RLAND,"15 - EL SILBON","10 - HEADLESS HORSEMAN")
    if t<TZ+0.12: frm=flash(frm,1-(t-TZ)/0.12)
    if t>=RLAND[1] and t-RLAND[1]<2.6: frm=RR.rarity_fx(frm,'EPIC',t-RLAND[1],cy=RCY,seed=2,lab_y=RLAB)
    if t>=BLAND[1] and t-BLAND[1]<2.6: frm=RR.rarity_fx(frm,'MYTHIC',t-BLAND[1],cy=BCY,seed=3,lab_y=BLAB)
    return frm
def intro_events():
    ev=[('whoosh2',0.25,.9),('crack',0.48,1.1),('boom',0.48,1.2),('pop',0.05,.6),('whoosh',TZ-0.05,.8)]
    for (a,b),n,T in ((RLAND,len(RC),RT),(BLAND,len(BC),BT)):
        last=0
        for k in range(int((b-a)*30)):
            tt=a+k/30; p=spin_pos_n(tt,a,b,T,n)
            if int(p)>last: last=int(p); ev.append(('tick',tt,.45))
    for nm,off,g in RR.RSFX['EPIC']: ev.append((nm,RLAND[1]+off,g))
    for nm,off,g in RR.RSFX['MYTHIC']: ev.append((nm,BLAND[1]+off,g))
    ev+=[('riser',5.6,.6),('boom',IL-0.05,1.0)]
    return ev
INTRO_CAPS=[(TZ+0.1,3.7,"The red wheel picks the nightmare..."),(3.8,5.2,"The blue wheel picks the saviour..."),(5.3,IL,"Will the kid survive?")]
INTRO_MOODS=[(0.0,'fight'),(TZ,'tense'),(3.7,'ominous'),(5.0,'fight')]
LINES=[('calm',"It's 11:58 at night."),('calm',"A kid walks home alone along the coast road."),('ominous',"Heavy footsteps come out of the fog. Something is glowing."),
('tense',"The kid turns around..."),('ominous',"The Headless Horseman."),('tense',"He lifts his flaming pumpkin head and takes aim."),
('ominous',"Then a whistle drifts in from the sea. Do, re, mi."),('tense',"Legend says if it sounds far away, he's right behind you."),('fight',"El Silbon. Here to save the kid."),
('whimsical',"The kid doesn't know who to be more scared of."),
('fight',"Round one. The horseman hurls his flaming head."),('fight',"Silbon swats it straight back with his sack."),
('chaos',"Round two. The horseman charges like a runaway train."),('chaos',"Silbon leaps over him. The horseman smashes into the barn."),
('chaos',"Silbon whistles. Bones shoot out of his sack like arrows."),('fight',"They pin the horseman's cape to the barn door."),
('fight',"Final round. The horseman rips free and throws his head one last time."),('chaos',"Silbon throws a bone like a spear. It hits dead centre."),
('ominous',"The pumpkin splits in two. The horseman drops to his knees."),('tense',"Silbon has won. He picks up his sack and turns to the kid..."),
('tense',"But the kid is watching the horseman. He's feeling around for a head that isn't there."),
('whimsical',"The kid takes a football out of his bag..."),('whimsical',"...and pops it on the horseman's neck. A perfect fit."),
('warm',"The horseman bows. Then he walks off into the fog, very happy."),('warm',"Silbon walks the kid home, whistling all the way."),
('calm',"The kid gets in at midnight. Safe and sound.")]
SHOTS=['insert','wide','wide','react','close','wide','wide','wide','close','react']+['wide']*15+['end']
MIN={10:3.0,11:3.2,12:3.0,13:3.4,14:3.2,15:3.0,16:3.6,17:3.4,18:3.2,21:3.0,22:3.6,23:3.8,24:3.4,25:4.6}
HP=[(100,100)]*10+[(100,100),(76,94),(76,94),(54,94),(54,94),(40,94),(40,82),(6,82),(0,82)]+[(0,82)]*7
gy=1700; HX=270; SXR=700; SXL=270; BARN=800; KF=(500,1335)
HS=0.82
def H_sp(): return S_('hmNH',lambda:shade(M7.horseman(head=False)))
def P_sp(lit=True): return S_('pump'+str(lit),lambda:shade(M7.pumpkin(lit=lit)))
def hand_xy(x,base,s=HS): return x+165*s,base-369*s
def neck_xy(x,base,s=HS): return x,base-(840-100)*s
def hm(im,x,base,t,s=HS,rot=0,sy=1.0,sx=1.0,a=1.0,shake=0):
    return put(im,H_sp(),x+shake*math.sin(t*55),base,s,rot=rot,sx=sx,sy=sy,a=a)
def flames(im,x,y,t,s=1.0,a=1.0):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(5):
        h=(70+30*math.sin(t*14+q*1.7))*s; w=26*s; px=x+(q-2)*20*s
        d.polygon([(px-w,y),(px+w,y),(px+6*math.sin(t*9+q)*s,y-h)],fill=(255,140+20*(q%2),40,int(220*a)))
        d.polygon([(px-w*0.5,y),(px+w*0.5,y),(px,y-h*0.6)],fill=(255,230,120,int(230*a)))
def pump(im,x,y,t,s=1.0,fire=True,rot=0,lit=True):
    """pumpkin head centred at x,y (s=1 -> 150 px wide)"""
    if fire: halo(im,int(x),int(y),int(120*s),(255,150,60),150)
    p=P_sp(lit).resize((int(150*s),int(142*s)),Image.LANCZOS)
    if rot: p=p.rotate(rot,expand=True,resample=Image.BICUBIC)
    im.alpha_composite(p,(int(x-p.width/2),int(y-p.height/2)))
    if fire: flames(im,x,y-60*s,t,s)
def halves(im,x,y,e,t):
    sp=P_sp(False).resize((150,142),Image.LANCZOS); L=sp.crop((0,0,75,142)); Rr=sp.crop((75,0,150,142))
    for k,(h,sg) in enumerate(((L,-1),(Rr,1))):
        px=x+sg*(30+260*e); py=y-260*math.sin(math.pi*min(1,e*1.2))+500*e*e; p=h.rotate(sg*-360*e,expand=True,resample=Image.BICUBIC)
        im.alpha_composite(p,(int(px-p.width/2),int(min(py,gy-60)-p.height/2)))
def ball(im,x,y,s=1.0,rot=0):
    r=46*s; d=ImageDraw.Draw(im,'RGBA'); d.ellipse([x-r,y-r,x+r,y+r],fill=(248,248,250,255),outline=(20,20,30,255),width=max(2,int(6*s)))
    for k in range(5):
        a=rot+k*2*math.pi/5; px=x+math.cos(a)*r*0.62; py=y+math.sin(a)*r*0.62; q=r*0.22
        d.regular_polygon((px,py,q),5,rotation=math.degrees(a),fill=(30,30,40,255))
    d.regular_polygon((x,y,r*0.28),5,rotation=math.degrees(rot),fill=(30,30,40,255))
def sil(im,P,t,x,base,s=0.95,face=-1,rot=0,item=None):
    P=dict(P)
    if item: P['item']=item
    RD.place(im,shade(R.render('silbon',P,t)),x,base,s,face=face,rot=rot)
def kidwalk(im,t,x,base=gy,s=0.62,face=1,P=None):
    RD.place(im,shade(R.render('kid',P or R.walk(t),t)),x,base,s,face=face)
def bone(d,x,y,ang,L=40,w=12):
    d.line([(x-L*math.cos(ang),y-L*math.sin(ang)),(x+L*math.cos(ang),y+L*math.sin(ang))],fill=(236,232,216,255),width=w)
    for e in (-1,1): d.ellipse([x+e*L*math.cos(ang)-w,y+e*L*math.sin(ang)-w,x+e*L*math.cos(ang)+w,y+e*L*math.sin(ang)+w],fill=(236,232,216,255))
def sackS(im,x,y,s=1.0,full=True):
    d=ImageDraw.Draw(im,'RGBA'); d.ellipse([x-110*s,y-200*s,x+110*s,y],fill=(150,120,80,255),outline=(16,14,30,255),width=5)
    d.polygon([(x-30*s,y-196*s),(x+30*s,y-196*s),(x,y-240*s)],fill=(150,120,80,255),outline=(16,14,30,255))
    if full:
        for k in range(3): bone(d,x-40*s+k*40*s,y-210*s,-1.2+k*0.5,30*s,9)
def notes(im,x0,y0,x1,y1,lt,n=5,a=230):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*0.45+q/n)%1); x=lerp(x0,x1,e)+30*math.sin(lt*3+q); y=lerp(y0,y1,e)+40*math.sin(lt*2+q*1.3); al=int(a*math.sin(math.pi*e))
        d.ellipse([x-18,y-12,x+18,y+12],fill=(255,255,255,al)); d.line([(x+16,y),(x+16,y-60)],fill=(255,255,255,al),width=6); d.line([(x+16,y-60),(x+40,y-44)],fill=(255,255,255,al),width=6)
def fence_front(im):
    d=ImageDraw.Draw(im,'RGBA')
    for x in range(380,640,70): d.rectangle([x,1220,x+16,1330],fill=(120,100,80,255))
    d.rectangle([380,1250,640,1262],fill=(140,120,96,255))
def qmarks(im,x,y,lt):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(3):
        e=((lt*0.8+q/3)%1); d.text((x-80+q*80,y-e*120),"?",font=A(int(70+20*q)),fill=(255,230,120,int(255*(1-e))),anchor='mm',stroke_width=4,stroke_fill=(40,30,10))
def BG():
    im=coast().copy(); return im
def clock(lt):
    frm=Image.new('RGBA',(W,H),(6,8,14,255)); halo(frm,540,900,520,(255,170,80),80); d=ImageDraw.Draw(frm)
    d.rounded_rectangle([250,420,830,1500],70,fill=(18,18,26,255),outline=(70,70,84,255),width=12); d.rounded_rectangle([280,470,800,1450],50,fill=(52,36,30,255))
    d.text((540,560),"Friday, December 18",font=A(46),fill=(220,226,240),anchor='mm'); d.text((540,760),"11:58",font=A(int(230*(1+0.03*lt))),fill=(240,244,255),anchor='mm')
    d.rounded_rectangle([320,960,760,1080],24,fill=(110,60,40,255)); d.text((540,1020),"LAST BUS: MISSED",font=A(40),fill=(255,236,220),anchor='mm')
    return frm.convert('RGB')
def home(lt,t):
    im=BG(); d=ImageDraw.Draw(im,'RGBA')
    d.rectangle([110,1110,210,1220],fill=(255,214,130,255)); window_kid(im,t); halo(im,160,1165,120,(255,210,130),90)
    notes(im,700,1200,1000,700,lt,n=4,a=160)
    sil(im,R.walk(t,0.6),t,lerp(620,980,clamp(lt/4.0)),gy,0.7,face=1)
    return im
def scene(li,lt0,ld,t):
    HITS={11:[1.2],13:[1.4],15:[0.6,1.0],17:[0.9]}
    hs=HITS.get(li,[]); lt=remap(lt0,hs); fx,fy,z0,z1=0.5,0.62,1.0,1.06
    if li==0: return clock(lt),True
    if li==3: return reaction(fog_bg(t),shade(kidA('scared')),lt,shake=5),True
    if li==4:
        sp=H_sp().copy(); hx,hy=hand_xy(260,840,1.0); pump(sp,hx,hy,t,1.0)
        fh=sp.crop((0,0,520,800)); return closeup(BG(),fh,"HORSEMAN",lt,col=(255,140,40)),True
    if li==8:
        face=shade(R.render('silbon',R.idle(t),t)); fh=face.crop((face.width//2-330,180,face.width//2+330,1000))
        return closeup(BG(),fh,"EL SILBON",lt,col=(150,200,255)),True
    if li==9: return reaction(BG(),shade(kidA('shock')),lt,shake=2),True
    if li==25: return cam(home(lt,t),lt,ld,1.0,1.45,0.15,0.62)
    im=BG(); d=ImageDraw.Draw(im,'RGBA')
    hshow=li>=4; sshow=li>=7; kshow=True
    hx,hb,hrot,hsy,hsx,ha,hsh=HX,gy,0,1.0,1.0,1.0,0
    px=py=None; pfire=True; prot=0
    sx,sb,sface,Ps,srot,sitem,ss=SXR,gy,-1,R.idle(t),0,None,0.88
    kx,kb,ks,ke,kmode=620,gy,0.62,'scared','sprite'; sack=None
    if li==1:
        hshow=False; kmode='walk'; kx=lerp(140,620,clamp(lt/ld)); z0,z1,fx,fy=1.15,1.05,0.4,0.62
    elif li==2:
        kmode='idle'; p=sm(clamp(lt/ld)); hx=lerp(-120,120,p); fog(im,t,90)
        lay=Image.new('RGBA',(W,H),(0,0,0,0)); hm(lay,hx,gy,t); im.alpha_composite(silhouette(lay,(14,10,24)))
        px,py=hand_xy(hx,gy); pump(im,px,py,t,0.9); hshow=False; z0,z1,fx,fy=1.0,1.12,0.3,0.62
    elif li==5:
        hx=lerp(120,HX,sm(clamp(lt/1.0))); e=sm(clamp((lt-0.8)/1.0)); h0=hand_xy(hx,gy); px=h0[0]; py=lerp(h0[1],h0[1]-240,e); ke='scared'; kx=650
        z0,z1,fx,fy=1.0,1.14,0.4,0.6
    elif li==6:
        h0=hand_xy(HX,gy); px,py=h0[0],h0[1]-240+20*math.sin(t*3); hrot=4*math.sin(t*2); notes(im,1000,900,500,1150,lt); kx=650
        z0,z1,fx,fy=1.08,1.0,0.6,0.5
    elif li==7:
        h0=hand_xy(HX,gy); px,py=h0[0],h0[1]-240; kx=600; sx=790; z0,z1,fx,fy=1.0,1.2,0.62,0.6
        a=sm(clamp((lt-0.6)/1.2)); lay=Image.new('RGBA',(W,H),(0,0,0,0)); sil(lay,R.idle(t),t,sx,gy,0.88,-1)
        sl=silhouette(lay,(10,8,20)); sl.putalpha(sl.getchannel('A').point(lambda v:int(v*a))); im.alpha_composite(sl); sshow=False
        if lt>ld-0.6: sshow=True
    elif li>=10: kx,kb,ks,kmode=KF[0],KF[1],0.42,'hide'
    if li==10:
        h0=hand_xy(HX,gy); hrot=-6*sm(clamp(lt/0.7))+10*clamp((lt-0.7)/0.2)
        e=clamp((lt-0.9)/(ld-0.9)); px=lerp(h0[0],SXR-120,e); py=lerp(h0[1]-200,gy-560,e)-260*math.sin(math.pi*e); prot=-400*e
        if 0<e<1: speedlines(im,t,px,py,n=10,a=110); afterimage(im,P_sp().resize((112,106)),[(lerp(h0[0],px,q/4),lerp(h0[1]-200,py,q/4)+53) for q in range(1,4)],80)
        sack=(SXR+120,gy); Ps=dict(R.idle(t),lean=-6)
    elif li==11:
        e=clamp((lt-0.6)/0.6); Ps=R.overhead(min(2.5,lt/0.6)); sack=(SXR-160+60*clamp(lt/0.6),gy-380+300*e) if lt<1.3 else (SXR+120,gy)
        if lt<1.2: px,py=SXR-120,gy-560
        else: f=clamp((lt-1.2)/0.5); px=lerp(SXR-120,HX+20,f); py=lerp(gy-560,gy-700,f)
        if lt>1.7: px,py=HX+20,gy-780; hrot=-14*math.exp(-(lt-1.7)*3); hsh=3
        if lt>1.25: d=ImageDraw.Draw(im,'RGBA'); d.arc([SXR-380,gy-820,SXR+80,gy-360],200,330,fill=(255,240,200,int(255*(1-clamp((lt-1.25)/0.4)))),width=18)
    elif li==12:
        e=clamp((lt-0.5)/(ld-0.5)); hx=lerp(HX,SXR-200,e*e); hrot=-12*clamp(lt/0.5); hb=gy-abs(math.sin(t*14))*18
        h0=hand_xy(hx,hb); px,py=h0[0],h0[1]-200; speedlines(im,t,hx,gy-400,n=20,a=110) if e>0 else None
        if e>0: afterimage(im,S_('hmAI',lambda:H_sp().resize((int(520*HS),int(840*HS)))),[(lerp(HX,hx,q/4),hb) for q in range(1,4)],60)
        Ps=dict(R.idle(t),lkn=-30,rkn=-30,bob=20); z0,z1,fx,fy=1.0,1.1,0.5,0.62
    elif li==13:
        e=clamp(lt/1.2); sx=lerp(SXR,SXL,sm(e)); sb=gy-420*math.sin(math.pi*e); srot=-25*math.sin(math.pi*e); Ps=dict(R.idle(t),lkn=-80,rkn=-80,lsh=-90,rsh=90)
        sface=-1 if e<0.5 else 1
        f=clamp((lt-0.3)/1.1); hx=lerp(SXR-200,BARN,f*f); hrot=-12; hb=gy-abs(math.sin(t*14))*18*(1-clamp((lt-1.4)*4))
        if lt>1.4: hx=BARN; hrot=-12*math.exp(-(lt-1.4)*4)+0; ground_crack(im,BARN,1150,clamp((lt-1.4)/0.4),seed=13,col=(40,20,18)); debris(im,BARN,1150,clamp((lt-1.4)/1.0),seed=5,n=22,col=(110,44,40))
        h0=hand_xy(hx,hb); px,py=h0[0],h0[1]-200
    elif li in (14,15,16,17,18,19):
        sx=SXL; sface=1; hx=BARN
    if li==14:
        Ps=dict(R.idle(t),head=14,rsh=50,rel=-100); sack=(SXL+150,gy); notes(im,SXL,gy-900,SXL+200,gy-1200,lt,n=3,a=200)
        h0=hand_xy(hx,gy); px,py=h0[0],h0[1]-200; hsh=2
        for q in range(10):
            e=clamp((lt-0.5-q*0.12)/0.7)
            if 0<e<1: bx=lerp(SXL+150,BARN-120+(q%3)*120,e); by=lerp(gy-220,gy-760+(q%4)*90,e)-200*math.sin(math.pi*e); bone(d,bx,by,0.05*(q%3)-0.1,40,12); speedlines(im,t,bx,by,n=4,a=70,seed=q)
        z0,z1,fx,fy=1.0,1.12,0.45,0.62
    elif li==15:
        Ps=R.idle(t); sack=(SXL+150,gy); hsh=6 if lt>0.4 else 0; h0=hand_xy(hx,gy); px,py=h0[0],h0[1]-200
        z0,z1,fx,fy=1.15,1.3,0.75,0.6
    elif li==16:
        Ps=dict(R.idle(t),lean=6); sack=(SXL+150,gy); hsh=8 if lt<0.9 else 0; h0=hand_xy(hx,gy)
        if lt>0.9: d2=ImageDraw.Draw(im,'RGBA'); [bone(d2,BARN-120+q*60+e*40,lerp(gy-600,gy-30,clamp((lt-0.9)/0.6)),q+lt*6,40,12) for q,e in enumerate([0.3,0.7,0.1,0.5])]
        if lt<1.6: px,py=h0[0],lerp(h0[1]-200,h0[1]-320,sm(clamp((lt-0.9)/0.7))); hrot=8*sm(clamp((lt-0.9)/0.7))
        else:
            e=clamp((lt-1.6)/(ld-1.6)); hrot=8-16*clamp((lt-1.6)/0.2); px=lerp(h0[0],560,e); py=lerp(h0[1]-320,980,e)-120*math.sin(math.pi*e); prot=500*e
            speedlines(im,t,px,py,n=12,a=120); afterimage(im,P_sp().resize((112,106)),[(lerp(h0[0],px,q/4),lerp(h0[1]-320,py,q/4)+53) for q in range(1,4)],80)
        z0,z1,fx,fy=1.0,1.06,0.5,0.6
    elif li==17:
        Ps=R.throw(min(2.0,lt/0.5)); sack=(SXL+150,gy)
        if lt<0.9:
            px=lerp(560,540,lt/0.9); py=980+10*math.sin(t*5); e=clamp((lt-0.5)/0.4); bx=lerp(SXL+120,px-60,e); by=lerp(gy-560,py+10,e)
            if lt>0.5: bone(d,bx,by,-0.15,62,16); speedlines(im,t,bx,by,n=14,a=120)
        else:
            e=clamp((lt-0.9)/1.6); halves(im,540,980,e,t); d=ImageDraw.Draw(im,'RGBA'); f=clamp((lt-0.9)/0.5)
            d.ellipse([540-500*f,980-500*f,540+500*f,980+500*f],outline=(255,200,120,int(255*(1-f))),width=int(30*(1-f))+2); debris(im,540,980,clamp((lt-0.9)/1.2),seed=17,n=24,col=(240,140,40))
        hrot=-8*clamp(lt/0.6); z0,z1,fx,fy=1.05,1.15,0.5,0.6
    elif li==18:
        Ps=R.idle(t); sack=(SXL+150,gy); e=sm(clamp(lt/0.8)); hsy=lerp(1.0,0.78,e); hrot=lerp(0,6,e); halves(im,540,980,1.0,t)
        z0,z1,fx,fy=1.15,1.3,0.72,0.62
    elif li==19:
        p=clamp(lt/1.2); sack=None if p>0.5 else (SXL+150,gy); Ps=dict(R.idle(t),rsh=30*p); sitem=None
        sx=lerp(SXL,420,sm(clamp((lt-1.0)/1.6))); Ps=R.walk(t,0.7) if 1.0<lt<2.6 else Ps; hsy=0.78; hrot=6; halves(im,540,980,1.0,t)
        if p>0.5: sackS(im,sx-90,gy-260,0.55)
        z0,z1,fx,fy=1.0,1.25,0.42,0.62
    elif li==20:
        sx=420; hx=BARN; hsy=0.78; hrot=6*math.sin(t*2.5); sface=-1 if lt<0.4 else 1; sackS(im,sx-90 if sface>0 else sx+90,gy-260,0.55)
        z0,z1,fx,fy=1.2,1.35,0.78,0.6
    elif li==21:
        sx=360; hx=BARN; hsy=0.78; hrot=6*math.sin(t*2.5); sackS(im,270,gy-260,0.55)
        kmode='walk'; p=clamp(lt/ld); kx=lerp(KF[0],BARN-200,sm(p)); kb=lerp(KF[1],gy,sm(p)); ks=lerp(0.42,0.62,sm(p))
        if lt<0.8: kmode='idle'; kx,kb,ks=KF[0],KF[1],0.42
        z0,z1,fx,fy=1.0,1.1,0.6,0.62
    elif li==22:
        sx=360; hx=BARN; hsy=0.78 if lt<1.4 else lerp(0.78,1.0,sm(clamp((lt-1.4)/0.6))); sackS(im,270,gy-260,0.55); kmode='idle'; kx,kb,ks=BARN-210,gy,0.62
        z0,z1,fx,fy=1.15,1.3,0.72,0.55
    elif li==23:
        sx=360; sackS(im,270,gy-260,0.55); kmode='idle'; kx,kb,ks=BARN-210,gy,0.62
        hrot=-18*math.sin(math.pi*clamp(lt/1.2)) if lt<1.2 else 0; hx=BARN if lt<1.4 else lerp(BARN,-300,sm(clamp((lt-1.4)/(ld-1.4)))); ha=1-0.6*clamp((lt-2.4)/1.2)
        fog(im,t,70); z0,z1,fx,fy=1.0,1.08,0.5,0.6
    elif li==24:
        hshow=False; p=clamp(lt/ld); sx=lerp(360,760,p); Ps=R.walk(t,0.7); sface=1; kmode='walk'; kx=lerp(560,900,p); kb=gy; ks=0.62
        notes(im,sx,gy-900,sx+220,gy-1250,lt,n=4,a=200); sackS(im,sx-110,gy-300,0.5)
        z0,z1,fx,fy=1.05,1.0,0.6,0.62
    # ---- draw
    if hshow: hm(im,hx,hb,t,rot=hrot,sy=hsy,sx=hsx,a=ha,shake=hsh)
    if li in (14,15):
        for q in range(6):
            e=clamp((lt-0.5-q*0.12)/0.7)+ (1 if li==15 else 0)
            if e>=1: bone(d,BARN-170+(q%3)*170,gy-760+(q%2)*220+(q//3)*130,0.0,48,13)
        if li==15 and lt>0.4: qmarks(im,BARN,gy-880,lt) if False else None
    if li>=20 and li<=23 and hshow and not (li==23 and lt>1.4) and li!=22:
        nx,ny=neck_xy(hx,hb); ny=hb-(hb-ny)*hsy
        if li in (20,21): qmarks(im,nx,ny-80,lt)
    if li==22 or (li==23):
        nx,ny=neck_xy(hx,hb); ny=hb-(hb-ny)*hsy
        if li==22:
            e=clamp((lt-0.5)/0.8); bx=lerp(kx+60,nx,e); by=lerp(kb-260,ny-40,e)-160*math.sin(math.pi*e)
            ball(im,bx,by,1.0,rot=t*2)
            if e>=1 and lt<2.6: stars_burst(im,nx,ny-40,clamp((lt-1.3)/0.9),n=10)
        else:
            hx2=hx; ball(im,hx2+ (math.sin(math.radians(hrot))*-0), ny-40-abs(math.sin(t*6))*30*(lt>1.4),1.0,rot=t*4)
    if li==21 and lt>=0.8: pass
    if sshow: sil(im,Ps,t,sx,sb,ss,sface,srot,sitem)
    if sack: sackS(im,sack[0],sack[1],0.75)
    if px is not None: pump(im,px,py,t,1.0,fire=pfire,rot=prot)
    if li==11 and lt>1.7: halo(im,HX+20,gy-780,90,(255,120,40),90)
    if kshow:
        if kmode=='hide': you(im,kx,kb,ks,t,e='scared',dy=-abs(math.sin(t*12))*4); fence_front(im)
        elif kmode=='walk': kidwalk(im,t,kx,kb,ks,face=1)
        elif kmode=='idle': kidwalk(im,t,kx,kb,ks,face=1,P=R.idle(t))
        else: you(im,kx,kb,ks,t,e=ke,dy=-abs(math.sin(t*14))*5 if ke=='scared' else 0)
    if li==21 and lt>=0.8: ball(im,kx+40,kb-200*ks/0.62,0.8)
    if li in (11,13,15,17): z0=z1=punch(lt0,hs,0.13)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    hp={11:(HX+20,gy-760),13:(BARN,1150),15:(BARN,gy-700),17:(540,980)}
    for h in hs: frm=hit(frm,lt0,h,*hp[li],seed=li+int(h*10),big=1.4 if li in(13,17) else 0.9)
    if li==11: frm=sticker(frm,"BONK!",HX+80,1000,lt0-1.7,seed=11)
    if li==13: frm=sticker(frm,"KRAKOOM!",720,860,lt0-1.4,seed=13,col=(255,150,60),size=0.85)
    if li==15: frm=sticker(frm,"THUNK! THUNK!",640,820,lt0-0.6,seed=15,col=(230,230,210),size=0.8)
    if li==17: frm=sticker(frm,"SPLAT!",560,820,lt0-0.95,seed=17,col=(255,150,40))
    if li==22: frm=sticker(frm,"TA-DA!",560,780,lt-1.4,seed=22,col=(120,230,140),size=0.85)
    return frm
def fog_bg(t):
    im=BG(); fog(im,t,90); return im
def overlay(li,lt,ld,t,frm,full):
    if 10<=li<=18 and not full:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"HORSEMAN","EL SILBON",dl,dr)
    pills={10:("HORSEMAN: FIREBALL HEAD",(200,90,20)),11:("SILBON: SACK SWAT",(60,110,200)),12:("HORSEMAN: STAMPEDE",(200,90,20)),13:("SILBON: LEAPFROG",(60,110,200)),
           14:("SILBON: BONE ARROWS",(60,110,200)),16:("HORSEMAN: LAST THROW",(200,90,20)),17:("SILBON: BONE SPEAR",(60,110,200))}
    if li in pills and not full: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
SFX=[(0,0.2,'beep',.5),(1,0.3,'shimmer',.3),(2,0.2,'rumble',.6),(2,0.4,'heart',.6),(2,1.1,'heart',.7),(2,1.8,'heart',.8),(3,0.1,'womp',.6),(4,0.0,'boom',1.1),(4,0.1,'sizzle',.6),
 (5,1.0,'sizzle',.8),(5,1.0,'riser',.6),(6,0.2,'bell',.7),(6,0.7,'bell',.6),(6,1.2,'bell',.5),(7,0.6,'ring',.8),(7,1.6,'heart',.9),(8,0.0,'boom',1.2),(8,0.1,'shimmer',.8),(9,0.3,'womp',.7),
 (10,0.6,'riser',.6),(10,0.9,'whoosh2',1.0),(10,1.0,'sizzle',.7),(11,0.6,'whoosh',.9),(11,1.2,'crack',1.0),(11,1.2,'boom',1.0),(11,1.7,'boomS',.8),(12,0.2,'rumble',.9),(12,0.6,'whoosh',.8),
 (13,0.3,'whoosh2',1.0),(13,1.4,'boom',1.4),(13,1.4,'crack',1.1),(13,1.8,'boomS',.8),(14,0.2,'bell',.7),(14,0.5,'whoosh',.8),(14,0.8,'whoosh',.7),(14,1.1,'whoosh',.7),
 (15,0.6,'clink',1.0),(15,0.6,'boomS',.8),(15,1.0,'clink',1.0),(15,1.0,'boomS',.8),(15,1.6,'heart',.6),(16,0.6,'crack',.8),(16,1.0,'riser',.8),(16,1.6,'whoosh2',1.0),(16,1.7,'sizzle',.8),
 (17,0.5,'whoosh2',1.0),(17,0.9,'crack',1.2),(17,0.9,'boom',1.4),(17,1.3,'splash',.5),(18,0.3,'womp',.8),(18,0.9,'boomS',.6),(19,0.4,'heart',.8),(19,1.3,'heart',.9),(20,0.3,'womp',.5),
 (21,0.4,'pop',.7),(21,1.2,'shimmer',.5),(22,0.6,'whoosh',.6),(22,1.3,'pop',1.0),(22,1.4,'shimmer',.9),(22,1.5,'clap',.6),(23,0.4,'bell',.5),(23,1.6,'pop',.4),(23,2.1,'pop',.4),(23,2.6,'pop',.4),
 (24,0.3,'bell',.5),(24,1.0,'bell',.4),(24,1.7,'bell',.4),(25,0.3,'shimmer',.6)]
ST=S7(LINES,SHOTS,scene,overlay,SFX,intro,IL,seed=223,Y={'KID','KID.',"KID'S",'SAVE','SAFE','SOUND.','SAVIOUR...','SURVIVE?','FOOTBALL','FIT.','HAPPY.','SILBON.','SILBON'},
      R={'HORSEMAN','HORSEMAN.',"HORSEMAN'S",'NIGHTMARE...','FLAMING','PUMPKIN','HEAD.','HEAD'},B={'11:58','FOG.','SEA.','WHISTLE','WHISTLES.','WHISTLING','BARN.','BONE','BONES'},minD=MIN,intro_caps=INTRO_CAPS)
if __name__=='__main__':
    ts=[0.5,2.5,5.6]+[ST.L[i]+ST.D[i]*0.55 for i in range(len(LINES))]
    sheet(ST,ts,'q_storyT.jpg',cols=9); print(round(ST.END,1))
