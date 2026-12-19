from gen6 import *
from fx6 import *
from eng7 import S7, sheet
from shots import shade, closeup, reaction, sticker
from dualwheel import card, frame as dwframe, A, spin_pos_n, BCY, RCY, BLAB, RLAB
import rig as R, rigdemo as RD, rar as RR, intro6 as I6, sprites7 as M7, sprites6 as SP, chars2 as C2, storyJ as Jj
from bg6 import bedroom
import numpy as np
I6.ART.update({'wolf':M7.werewolf,'horse':M7.horseman,'ban':M7.banshee,'gasha':M7.gashadokuro,'moth':M7.mothman,'wen':M7.wendigo})
# Krampus (LEGENDARY) vs Static Man (RARE) in the kid's bedroom, six days before Christmas. STRONG LOSS: Static Man is beaten.
# Surprise: beaten Static Man plays a replay of the kid clearing snow for the old man next door; Krampus moves the kid to the nice list.
# Standalone: calm ending, no twist. Experiment: seamless LOOP ending (push into the TV static, which is also the first frame).
REDS=[('wolf','WEREWOLF'),('silbon','EL SILBON'),('horse','HEADLESS HORSEMAN'),('krampus','KRAMPUS'),('moth','MOTHMAN'),('wen','WENDIGO'),('chupa','CHUPACABRA'),('reaper','GRIM REAPER'),('kappa','KAPPA'),('gasha','GASHADOKURO')]
BLUES=[('mum','MUM'),('roomba','ROOMBA'),('reaper','GRIM REAPER'),('keys','THE KEYS'),('ban','BANSHEE'),('dad','DAD'),('silbon','EL SILBON'),('krampus','KRAMPUS'),('shuck','BLACK SHUCK'),('static','STATIC MAN')]
RT,BT=3,9
RC=[card(shade(I6.ART[k]()),n,i+1,(255,80,80),(255,80,80)) for i,(k,n) in enumerate(REDS)]
BC=[card(shade(I6.ART[k]()),n,i+11,(90,150,255),(90,150,255)) for i,(k,n) in enumerate(BLUES)]
TZ=1.6; RLAND=(1.65,3.7); BLAND=(1.85,5.0); IL=6.5
GK=17  # the big birch hit (teaser source)
def fullstatic(seed,a=255):
    r=np.random.default_rng(seed); g=r.integers(30,255,(H//10,W//10),dtype=np.uint8)
    im=Image.fromarray(np.stack([g,g,np.minimum(255,g.astype(int)+12).astype(np.uint8)],-1),'RGB').resize((W,H),Image.NEAREST).convert('RGBA')
    d=ImageDraw.Draw(im,'RGBA')
    for y in range(0,H,8): d.line([(0,y),(W,y)],fill=(0,0,0,60),width=3)
    if a<255: im.putalpha(a)
    return im
def teaser(t):
    lt0=1.0+t*0.45; li=GK
    frm=scene(li,lt0,ST.D[li],ST.L[li]+lt0)
    if t<0.3:  # loop seam: the video ends on full static, so it starts on it
        frm=frm.convert('RGBA'); s_=fullstatic(int(t*30)+900); s_.putalpha(int(255*(1-sm(clamp(t/0.3))))); frm.alpha_composite(s_)
    frm=safe_shift(frm); overlay(li,lt0,ST.D[li],ST.L[li]+lt0,frm,False)
    d=ImageDraw.Draw(frm,'RGBA'); pop=0.85+0.15*sm(clamp(t/0.12))
    for k,(txt,col) in enumerate((("CAN A HAUNTED TV",(255,255,255)),("STOP KRAMPUS?",(255,214,60)))):
        sz=int(104*pop)
        while d.textlength(txt,font=A(sz))>860: sz-=2
        d.text((W/2,1170+k*120),txt,font=A(sz),fill=col,anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
    return frm
def intro(t):
    if t<TZ: return teaser(t)
    frm=dwframe(t,BC,RC,BT,RT,BLAND,RLAND,"20 - STATIC MAN","4 - KRAMPUS")
    if t<TZ+0.12: frm=flash(frm,1-(t-TZ)/0.12)
    if t>=RLAND[1] and t-RLAND[1]<2.6: frm=RR.rarity_fx(frm,'LEGENDARY',t-RLAND[1],cy=RCY,seed=2,lab_y=RLAB)
    if t>=BLAND[1] and t-BLAND[1]<2.6: frm=RR.rarity_fx(frm,'RARE',t-BLAND[1],cy=BCY,seed=3,lab_y=BLAB)
    return frm
def intro_events():
    ev=[('glitchs',0.0,.8),('whoosh2',0.2,.9),('boom',0.45,1.3),('crack',0.47,.9),('pop',0.05,.5),('whoosh',TZ-0.05,.8)]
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
LINES=[('calm',"Nearly midnight. Six days before Christmas."),     #0 clock
('calm',"The kid should be asleep. He's still gaming."),                 #1
('ominous',"Bells jingle on the roof..."),                   #2
('ominous',"The kid freezes."),              #3 react
('ominous',"The window creaks open. Something huge climbs in."),         #4
('ominous',"Krampus."),                                                  #5 close
('tense',"He hunts naughty kids at Christmas."),                         #6
('tense',"He pulls out his list. The kid's name is on it."),             #7
('tense',"He opens his sack and stomps closer..."),              #8
('whimsical',"Then the TV crackles back to life."),                      #9
('fight',"Something crawls out of the screen!"),                         #10
('fight',"Static Man. Here to save the kid."),                           #11 close
('fight',"Round one. Static Man fires a lightning bolt!"),               #12
('chaos',"Krampus bats it away like a fly."),                            #13
('fight',"Round two. Static Man splits into five TVs!"),                 #14
('chaos',"Krampus rings his bells. Every screen goes blank."),           #15
('fight',"Final round. Static Man charges up everything..."),   #16
('chaos',"Krampus swings his birch. One mighty hit!"),                   #17 GK
('chaos',"Static Man smashes into the wall. Knocked out."),              #18
('tense',"Krampus turns back to the kid..."),                            #19
('tense',"The kid pulls the covers up to his nose."),                    #20 react
('tense',"Then the TV flickers. One last trick."),        #21
('whimsical',"He plays a video from this morning."),                     #22 insert
('warm',"The kid cleared snow for the old man next door."),          #23 insert
('warm',"Krampus watches. His bottom lip wobbles."),                     #24
('warm',"He crosses the kid off the naughty list."),                     #25 insert
('warm',"Onto the nice list. Gold star!"),                    #26
('warm',"Krampus picks up Static Man and plugs him back in."),           #27
('calm',"Then he climbs back out of the window into the snow."),         #28
('calm',"The kid switches off the game and snuggles down."),             #29
('calm',"Static Man turns the screen down low. Goodnight.")]             #30 end -> loops into the static teaser
SHOTS=['insert','wide','wide','react','wide','close','wide','wide','wide','wide','wide','close']+['wide']*8+['react','wide','insert','insert','wide','insert','wide','wide','wide','wide','end']
MIN={12:3.2,13:3.0,14:3.2,15:3.4,16:3.4,17:3.8,18:3.0,22:3.0,23:3.8,25:3.2,30:4.0,3:2.6}
HP=[(100,100)]*12+[(100,94),(70,94),(70,94),(42,94),(42,94),(6,94),(2,94)]+[(2,94)]*12
gy=1680; SX=270; SS_=0.74; KX=590; KS=1.02
TVR=(130,1030,350,1200)
def kr(P,t,item=None):
    P=dict(P)
    if item: P['item']=item
    return shade(R.render('krampus',P,t))
def krp(im,x,base,s,t,P,item=None,face=-1,rot=0,a=1.0):
    sp=kr(P,t,item)
    if a<1: sp.putalpha(sp.getchannel('A').point(lambda v:int(v*a)))
    RD.place(im,sp,x,base,s,face=face,rot=rot)
STV=lambda: S_('stv',lambda:shade(C2.statictv()))
def stat(im,x,base,s,t,rot=0,a=1.0,glow=0.0,sx=1.0,sy=1.0,blank=False):
    if glow>0:
        halo(im,x,base-560*s,int(300*s*(1+0.3*glow)),(140,200,255),int(170*glow))
    put(im,STV(),x,base,s,rot=rot,a=a,sx=sx,sy=sy)
    if blank and not rot:
        d=ImageDraw.Draw(im,'RGBA'); w=104*s*sx; d.rounded_rectangle([x-w,base-(760-104)*s*sy,x+w,base-(760-286)*s*sy],int(18*s),fill=(16,16,22,int(255*a)))
    if glow>0.2:
        d=ImageDraw.Draw(im,'RGBA'); r=random.Random(int(t*20))
        for k in range(int(3+5*glow)):
            px,py=x+r.uniform(-160,160)*s,base-r.uniform(100,700)*s; pts=[(px,py)]
            for q in range(4): pts.append((pts[-1][0]+r.uniform(-40,40)*s,pts[-1][1]+r.uniform(-50,50)*s))
            d.line(pts,fill=(200,235,255,int(230*glow)),width=5)
def bolt(im,x0,y0,x1,y1,t,w=1.0,seed=0):
    r=random.Random(int(t*30)+seed); pts=[(x0,y0)]
    for k in range(1,9):
        e=k/9; pts.append((lerp(x0,x1,e)+r.uniform(-30,30),lerp(y0,y1,e)+r.uniform(-50,50)))
    pts.append((x1,y1)); d=ImageDraw.Draw(im,'RGBA')
    halo(im,(x0+x1)/2,(y0+y1)/2,int(260*w),(150,210,255),int(140*w))
    d.line(pts,fill=(120,190,255,int(200*w)),width=int(26*w)+1); d.line(pts,fill=(255,255,255,int(255*w)),width=int(10*w)+1)
def tvset(im,t,mode='off',flick=0.0):
    d=ImageDraw.Draw(im,'RGBA'); x0,y0,x1,y1=TVR
    d.rectangle([90,1240,390,1420],fill=(120,84,60,255),outline=(50,32,22,255),width=6); d.line([(90,1330),(390,1330)],fill=(60,40,28,255),width=5)
    d.ellipse([230,1270,250,1290],fill=(230,200,90,255)); d.ellipse([230,1360,250,1380],fill=(230,200,90,255))
    d.rounded_rectangle([x0-26,y0-26,x1+26,y1+26],22,fill=(36,36,48,255),outline=(14,14,20,255),width=6); d.rectangle([215,y1+26,265,1240],fill=(30,30,40,255))
    if mode=='game':
        d.rectangle(TVR,fill=(60,150,230,255)); d.rectangle([x0,y1-40,x1,y1],fill=(70,190,90,255)); px=x0+30+((t*60)%150); d.rectangle([px,y1-80,px+24,y1-40],fill=(255,90,90,255)); halo(im,240,1115,140,(120,190,255),90)
    elif mode=='static':
        d.rectangle(TVR,fill=(40,40,50,255)); r=random.Random(int(t*30))
        for i in range(160): x=r.uniform(x0,x1-12); y=r.uniform(y0,y1-7); c=r.randint(40,255); d.rectangle([x,y,x+12,y+7],fill=(c,c,c,255))
        halo(im,240,1115,int(170+30*flick),(200,220,255),int(120+80*flick))
    elif mode=='dim':
        d.rectangle(TVR,fill=(40,50,90,255)); halo(im,240,1115,120,(140,170,255),60)
        for sg in(-1,1): d.arc([240+sg*45-22,1085,240+sg*45+22,1115],200,340,fill=(220,230,255,255),width=6)
        d.arc([210,1110,270,1160],20,160,fill=(220,230,255,255),width=6)
    else: d.rectangle(TVR,fill=(16,18,30,255))
def window_open(im):
    d=ImageDraw.Draw(im,'RGBA'); d.rectangle([86,576,394,944],fill=(8,10,30,255)); d.ellipse([280,610,370,700],fill=(244,246,255,255))
    for sg,x0 in((-1,86),(1,394)): d.polygon([(x0,576),(x0+(-60 if sg<0 else 60),540),(x0+(-60 if sg<0 else 60),980),(x0,944)],fill=(30,40,80,200),outline=(220,210,230,255))
def snow(im,t,rect=(86,576,394,944),n=26,seed=5):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed); x0,y0,x1,y1=rect
    for k in range(n):
        x=x0+(r.uniform(0,1)*(x1-x0)+20*math.sin(t*1.3+k))%(x1-x0); y=y0+(r.uniform(0,1)*(y1-y0)+t*r.uniform(40,90))%(y1-y0); s=r.uniform(3,7)
        d.ellipse([x-s,y-s,x+s,y+s],fill=(255,255,255,220))
def sack(im,x,base,openp=0.0):
    d=ImageDraw.Draw(im,'RGBA'); d.ellipse([x-120,base-230,x+120,base],fill=(120,90,60,255),outline=(50,34,22,255),width=6)
    d.polygon([(x-50,base-220),(x+50,base-220),(x+70+40*openp,base-300-30*openp),(x-70-40*openp,base-300-30*openp)],fill=(130,98,66,255),outline=(50,34,22,255))
    if openp>0: d.ellipse([x-70-40*openp,base-320-30*openp,x+70+40*openp,base-280-30*openp],fill=(14,8,10,255))
    else: d.line([(x-50,base-224),(x+50,base-224)],fill=(200,170,90,255),width=8)
def tears(im,x,y,lt):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(3):
        e=((lt*1.1+q/3)%1); d.ellipse([x-10,y+e*160-14,x+10,y+e*160+14],fill=(140,200,255,int(230*(1-e))))
def hearts(im,x,y,lt,n=5):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*0.6+q/n)%1); px=x+(q-n/2)*50+20*math.sin(lt*3+q); py=y-e*260; s=18+10*e; al=int(255*math.sin(math.pi*e))
        d.ellipse([px-s,py-s,px,py],fill=(255,90,120,al)); d.ellipse([px,py-s,px+s,py],fill=(255,90,120,al)); d.polygon([(px-s,py-s/2),(px+s,py-s/2),(px,py+s)],fill=(255,90,120,al))
def star(d,x,y,r,col=(255,214,60),a=255):
    pts=[(x+math.cos(-math.pi/2+k*math.pi/5)*(r if k%2==0 else r*0.45),y+math.sin(-math.pi/2+k*math.pi/5)*(r if k%2==0 else r*0.45)) for k in range(10)]
    d.polygon(pts,fill=col+(a,),outline=(40,30,10,a))
def wallcrack(im,x,y,k,seed=3):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for q in range(7):
        ang=r.uniform(0,6.28); L=k*r.uniform(80,170); pts=[(x,y)]
        for s in range(4): pts.append((pts[-1][0]+math.cos(ang+r.uniform(-.5,.5))*L/4,pts[-1][1]+math.sin(ang+r.uniform(-.5,.5))*L/4))
        d.line(pts,fill=(30,24,40,255),width=6)
def shock_ring(im,x,y,e,col=(255,240,200),rmax=520):
    if 0<e<1:
        d=ImageDraw.Draw(im,'RGBA'); r=rmax*e; d.ellipse([x-r,y-r*0.6,x+r,y+r*0.6],outline=col+(int(230*(1-e)),),width=int(18*(1-e))+2)
def BOT(): return S_('bedbot',lambda: bedroom().crop((0,H-70,W,H)))
def dark(im,k): return TNT(im,(8,10,30),k) if k>0 else im
def clock(lt):
    frm=Image.new('RGBA',(W,H),(6,8,14,255)); halo(frm,540,900,520,(255,120,120),60); d=ImageDraw.Draw(frm)
    d.rounded_rectangle([250,420,830,1500],70,fill=(18,18,26,255),outline=(70,70,84,255),width=12); d.rounded_rectangle([280,470,800,1450],50,fill=(40,34,60,255))
    d.text((540,560),"Saturday, December 19",font=A(46),fill=(220,226,240),anchor='mm'); d.text((540,760),"11:58",font=A(int(230*(1+0.03*lt))),fill=(240,244,255),anchor='mm')
    d.rounded_rectangle([320,960,760,1080],24,fill=(150,40,50,255)); d.text((540,1020),"BEDTIME WAS AT 8",font=A(42),fill=(255,230,230),anchor='mm')
    # tiny tree with presents
    d.polygon([(540,1130),(450,1300),(630,1300)],fill=(60,150,90,255)); d.rectangle([525,1300,555,1340],fill=(110,70,40,255))
    for k,(x,c) in enumerate(((440,(230,70,70)),(600,(90,140,230)))): d.rectangle([x,1300,x+70,1360],fill=c+(255,)); d.line([(x+35,1300),(x+35,1360)],fill=(255,214,60,255),width=8)
    for k in range(5):
        a=int(255*(0.5+0.5*math.sin(lt*5+k*1.3))); d.ellipse([480+k*24,1180+(k%2)*60,494+k*24,1194+(k%2)*60],fill=(255,214,60,a))
    star(d,540,1125,26)
    return frm.convert('RGB')
def tv_insert(lt,t,part):
    bg=bedroom(); bg=dark(bg,0.5).convert('RGB').resize((W//6,H//6)).filter(ImageFilter.GaussianBlur(3)).resize((W,H)).convert('RGBA')
    d=ImageDraw.Draw(bg,'RGBA'); d.rounded_rectangle([100,560,980,1260],50,fill=(36,36,48,255),outline=(14,14,20,255),width=10)
    sx0,sy0,sx1,sy1=140,600,940,1220; scr=Image.new('RGBA',(sx1-sx0,sy1-sy0),(0,0,0,255)); sw,sh=scr.size; s=ImageDraw.Draw(scr,'RGBA')
    for y in range(sh): c=int(lerp(150,225,y/sh)); s.line([(0,y),(sw,y)],fill=(c-40,c,255,255))
    # houses + snow
    for hx,col in ((-20,(200,120,100)),(420,(170,150,200))):
        s.rectangle([hx,170,hx+380,460],fill=col+(255,),outline=(40,30,40,255),width=5); s.polygon([(hx-20,170),(hx+190,40),(hx+400,170)],fill=(245,248,255,255),outline=(40,30,40,255))
        s.rectangle([hx+150,330,hx+230,460],fill=(110,70,50,255)); s.rectangle([hx+40,230,hx+120,300],fill=(255,230,150,255))
    s.rectangle([0,450,sw,sh],fill=(245,248,255,255)); s.polygon([(330,sh),(420,450),(500,450),(520,sh)],fill=(150,150,160,255))
    r=random.Random(2)
    for k in range(30): x=(r.uniform(0,sw)+20*math.sin(t+k))%sw; y=(r.uniform(0,sh)+t*60)%sh; s.ellipse([x-4,y-4,x+4,y+4],fill=(255,255,255,230))
    kid_=shade(kidA('determined')); kk=0.34; kp=kid_.resize((int(kid_.width*kk),int(kid_.height*kk)),Image.BILINEAR)
    kx=lerp(300,380,sm(clamp(lt/3.0))) if part==23 else 300
    sw_=math.sin(lt*6)  # shovel swing
    scr.alpha_composite(kp,(int(kx-kp.width/2),int(560-kp.height)))
    hx_,hy_=kx+20,560-kp.height*0.42; ang=0.6+0.4*sw_
    s.line([(hx_,hy_),(hx_+math.cos(ang)*120,hy_+math.sin(ang)*120)],fill=(110,76,46,255),width=10)
    bx,by=hx_+math.cos(ang)*120,hy_+math.sin(ang)*120; s.polygon([(bx-24,by-10),(bx+30,by-10),(bx+24,by+26),(bx-20,by+26)],fill=(200,40,40,255),outline=(40,20,20,255))
    for q in range(5):
        e=((lt*1.6+q/5)%1); s.ellipse([bx+e*160-12,by-150*math.sin(math.pi*e)-12,bx+e*160+12,by-150*math.sin(math.pi*e)+12],fill=(255,255,255,int(255*(1-e))))
    if part==23:
        g=shade(SP.grandad()); gk=0.3; gp=g.resize((int(g.width*gk),int(g.height*gk)),Image.BILINEAR); scr.alpha_composite(gp,(int(640-gp.width/2),int(560-gp.height)))
        if lt>1.6: hearts(scr,640,330,lt-1.6,n=3)
    # REC label + scanlines
    s.ellipse([30,30,62,62],fill=(255,40,40,int(255*(0.5+0.5*math.sin(lt*6))))); s.text((76,46),"9:12 AM",font=A(40),fill=(255,255,255),anchor='lm',stroke_width=3,stroke_fill=(0,0,0))
    for y in range(0,sh,6): s.line([(0,y),(sw,y)],fill=(0,0,0,40),width=2)
    if lt<0.25: scr.alpha_composite(fullstatic(int(lt*30)+50).crop((0,0,sw,sh)).copy())
    bg.alpha_composite(scr,(sx0,sy0)); halo(bg,540,910,520,(170,210,255),50)
    fr=cam(bg,lt,3.0,1.0,1.05,0.5,0.55)
    return fr.convert('RGB') if hasattr(fr,'convert') else fr
def list_insert(lt,t):
    bg=bedroom(); bg=dark(bg,0.45).convert('RGB').resize((W//6,H//6)).filter(ImageFilter.GaussianBlur(3)).resize((W,H)).convert('RGBA')
    d=ImageDraw.Draw(bg,'RGBA'); halo(bg,540,960,480,(255,220,160),70)
    d.polygon([(220,560),(860,580),(840,1420),(200,1400)],fill=(244,236,214,255),outline=(90,70,50,255))
    d.ellipse([170,520,300,610],fill=(220,206,176,255),outline=(90,70,50,255),width=4); d.ellipse([780,1370,910,1460],fill=(220,206,176,255),outline=(90,70,50,255),width=4)
    r=random.Random(7)
    for k in range(9):
        y=660+k*82; pts=[(330+q*24,y+6*math.sin(q*1.3+k)) for q in range(int(r.uniform(14,20)))]
        d.line(pts,fill=(90,70,60,255),width=5); d.ellipse([256,y-16,288,y+16],outline=(150,40,40,255),width=4)
    ky=660+4*82  # the kid's row
    kf=shade(kidA('calm')).crop((0,0,380,280)); kf=kf.resize((90,66),Image.LANCZOS); bg.alpha_composite(kf,(236,ky-40))
    e=sm(clamp((lt-0.6)/0.8))
    if e>0: d.line([(320,ky),(lerp(320,800,e),ky-8*e)],fill=(220,30,30,255),width=14)
    if lt>1.5:
        p=clamp((lt-1.5)/0.3); d.line([(250,ky-30),(250+70*p,ky+30*p)],fill=(220,30,30,255),width=12); d.line([(320,ky-30),(320-70*p,ky+30*p)],fill=(220,30,30,255),width=12)
    # birch pen
    px,py=lerp(320,800,e)+20,ky-20; d.line([(px,py),(px+150,py-230)],fill=(110,76,46,255),width=12)
    return cam(bg,lt,3.0,1.0,1.1,0.5,0.58).convert('RGB')
def scene(li,lt0,ld,t):
    HITS={12:[1.0,1.5],13:[1.0],15:[0.6],17:[1.2],18:[0.3]}
    hs=HITS.get(li,[]); lt=remap(lt0,hs); fx,fy,z0,z1=0.5,0.62,1.0,1.06
    if li==0: return clock(lt),True
    if li==3: return reaction(bedroom(),shade(kidA('scared')),lt,shake=5),True
    if li==20: return reaction(dark(bedroom(),0.2),shade(kidA('shock')),lt,shake=3),True
    if li==5:
        face=kr(R.idle(t),t); fh=face.crop((face.width//2-330,360,face.width//2+330,1100)); return closeup(bedroom(),fh,None,lt,col=(255,90,60)),True
    if li==11:
        fh=STV().crop((0,40,400,360)); return closeup(bedroom(),fh,None,lt,col=(140,200,255)),True
    if li in (22,23): return tv_insert(lt,t,li),True
    if li==25: return list_insert(lt,t),True
    im=bedroom(); d=ImageDraw.Draw(im,'RGBA')
    winopen=4<=li<=28
    if winopen: window_open(im); snow(im,t)
    elif li==2: snow(im,t)
    tvm='off'; flick=0.0
    if li in (1,2,3,4,5,6,7,8): tvm='game'
    if li in (9,10,12,13,14,15,16,17,21): tvm='static'; flick=0.5+0.5*math.sin(t*20)
    if li in (27,28): tvm='static' if lt<1.0 and li==27 else 'dim'
    if li in (29,30): tvm='dim'
    tvset(im,t,tvm,flick)
    kide='scared'; ksleep=False; showkid=True
    kshow=li>=4; kx,kb,ks,kface,kP,kitem,krot,ka=KX,gy,KS,-1,R.idle(t),'birch',0,1.0
    sshow=li>=10; sx,sb,ss,srot,sa,sglow,ssx,ssy,sblank=SX,gy,SS_,0,1.0,0.0,1.0,1.0,False
    sackp=None; clones=None; dk=0.0
    if li==1:
        kide='calm'; kshow=False; Jj.controller  # noqa
        z0,z1,fx,fy=1.0,1.12,0.55,0.62
    elif li==2:
        kide='shock'; kshow=False; z0,z1,fx,fy=1.0,1.2,0.25,0.62
        # shadow passing the window + bells
        p=(lt/ld); d.ellipse([lerp(60,420,p)-60,600,lerp(60,420,p)+60,660],fill=(10,10,20,200))
        for q in range(3):
            e=((lt*1.5+q/3)%1); d.text((240+q*60-60,560-e*120+300),"*",font=A(60),fill=(255,214,60,int(255*(1-e))),anchor='mm')
    elif li==4:
        p=sm(clamp(lt/(ld*0.8))); kx=lerp(240,450,p); kb=lerp(1180,gy,p); ks=lerp(0.45,KS,p); kface=1; kP=R.walk(t) if p<1 else R.idle(t); kitem=None
        kide='scared'; z0,z1,fx,fy=1.0,1.08,0.35,0.62
    elif li==6:
        kx=450; kface=1; kP=R.creep(t); kitem='birch'; z0,z1,fx,fy=1.0,1.15,0.5,0.62
        halo(im,450,gy-640,90,(255,40,30),int(120+60*math.sin(t*6)))
    elif li==7:
        kx=450; kface=1; kitem='list'; z0,z1,fx,fy=1.05,1.3,0.55,0.6
    elif li==8:
        p=sm(clamp(lt/(ld*0.85))); kx=lerp(450,KX,p); kface=1; kP=R.walk(t) if p<1 else R.idle(t); kitem='birch'; sackp=(330,gy-20,clamp(lt/0.8))
        z0,z1,fx,fy=1.0,1.12,0.6,0.62
    elif li==9:
        kx=KX; kface=1 if lt<1.0 else -1; sackp=(330,gy-20,1.0); kide='shock'; z0,z1,fx,fy=1.0,1.15,0.3,0.62
    elif li==10:
        p=sm(clamp(lt/1.6)); sx=lerp(240,SX,p); sb=lerp(1180,gy,p); ss=lerp(0.2,SS_,p); srot=(1-p)*40; sglow=0.6
        if lt>1.2: stars_burst(im,SX,gy-400,clamp((lt-1.2)/1.0),n=12,col=(170,220,255))
        kide='shock'; z0,z1,fx,fy=1.0,1.1,0.4,0.62
    elif li==12:
        sglow=0.6
        for h in hs:
            if h-0.35<lt<h+0.25: bolt(im,SX+60,gy-560,KX-60,gy-470,t,w=1.0,seed=int(h*10))
        if lt>1.0: kP=dict(R.idle(t)); kP['lean']=-4
        z0,z1,fx,fy=1.0,1.1,0.45,0.62
    elif li==13:
        u=clamp(lt/0.8) if lt<0.8 else 1+(lt-0.8)/0.8*0.25 if lt<1.6 else 1.25+min(0.5,(lt-1.6)); kP=R.overhead(u)
        if lt>1.0:
            e=clamp((lt-1.0)/0.5); sx=lerp(SX,SX-110,sm(e)); srot=-20*e*(1-clamp((lt-1.8)/0.6))
            if e<1: speedlines(im,t,SX,gy-400,n=10,a=110); afterimage(im,STV().resize((int(400*SS_),int(760*SS_))),[(lerp(SX,sx,q/4),gy) for q in range(1,4)],70)
        else: bolt(im,SX+60,gy-560,lerp(SX+60,KX-60,clamp(lt/0.9)),gy-470,t,w=0.8)
        z0,z1,fx,fy=1.0,1.08,0.45,0.62
    elif li==14:
        sglow=0.5; clones=[(140,1560,0.5,0.0),(450,1470,0.45,0.25),(860,1520,0.45,0.5),(700,1260,0.38,0.75)]
        z0,z1,fx,fy=1.08,1.0,0.5,0.62; kP=dict(R.idle(t)); kP['head']=10*math.sin(lt*3)
    elif li==15:
        kitem='bells'; kP=dict(R.idle(t)); kP['rsh']=120+20*math.sin(lt*14); kP['rel']=-20
        clones=[(140,1560,0.5,-1),(450,1470,0.45,-1),(860,1520,0.45,-1),(700,1260,0.38,-1)]
        for q in range(3): shock_ring(im,KX,gy-560,clamp((lt-0.5-q*0.25)/0.9),col=(255,230,140))
        sblank=lt>0.7; sx=SX-60
        if 0.6<lt<1.6:
            for (cx_,cb_,cs_,_) in clones: debris(im,cx_,cb_-300*cs_,clamp((lt-0.6)/1.0),seed=int(cx_),n=12,col=(180,190,220))
        z0,z1,fx,fy=1.0,1.06,0.5,0.62
    elif li==16:
        sx=SX-60; sglow=sm(clamp(lt/2.6)); kP=R.overhead(clamp(lt/ld)*0.95)
        aura(im,sx,gy-330,int(260*(0.6+0.6*sglow)),t,(140,200,255),k=sglow); ground_crack(im,sx,gy-10,clamp(lt/2.6)*0.7,seed=16)
        dk=0.35 if int(t*10)%4==0 else 0.0
        z0,z1,fx,fy=1.0,1.2,0.35,0.62
    elif li==17:
        sx=SX-60; kP=R.overhead(0.95+0.05*clamp(lt/1.0)) if lt<1.0 else R.overhead(1+(lt-1.0)/0.25*0.25 if lt<1.25 else 1.25+min(0.5,(lt-1.25)))
        if lt<1.2: sglow=1.0; aura(im,sx,gy-330,int(330),t,(140,200,255),k=1.0)
        else:
            e=clamp((lt-1.2)/0.7); sx=lerp(SX-60,90,sm(e)); sb=gy-260*math.sin(math.pi*min(1,e*1.2)); srot=-70*e
            if e<1: speedlines(im,t,sx,gy-300,n=16,a=140); afterimage(im,STV().resize((int(400*SS_),int(760*SS_))),[(lerp(SX-60,sx,q/5),gy-120) for q in range(1,5)],80)
            shock_ring(im,SX-20,gy-400,clamp((lt-1.2)/0.6),rmax=700); debris(im,SX-20,gy-400,clamp((lt-1.2)/1.2),seed=17,n=24,col=(170,190,220)); ground_crack(im,SX,gy-10,clamp((lt-1.2)/0.4),seed=18)
        z0,z1,fx,fy=1.0,1.06,0.45,0.62
    elif li==18:
        sx=120; sb=gy-30; srot=-80; sblank=False; sa=1.0
        wallcrack(im,60,1300,clamp(lt/0.4)); debris(im,90,1340,clamp(lt/1.0),seed=19,n=20,col=(210,200,220))
        stars_burst(im,140,1250,(lt*0.8)%1,n=6); z0,z1,fx,fy=1.1,1.25,0.25,0.62
    elif li==19:
        p=sm(clamp(lt/(ld*0.8))); kx=lerp(KX,680,p); kface=1; kP=R.walk(t) if p<1 else R.idle(t); kitem='list'; sx=120; sb=gy-30; srot=-80
        dk=0.15; z0,z1,fx,fy=1.0,1.18,0.62,0.62
    elif li==21:
        kx=680; kface=1 if lt<1.2 else -1; kitem='list'; p=sm(clamp(lt/ld)); sx=lerp(120,200,p); sb=gy-30; srot=lerp(-80,-30,p); ss=SS_*0.9; sglow=0.4*abs(math.sin(t*9))
        z0,z1,fx,fy=1.0,1.15,0.3,0.62
    elif li==24:
        kx=680; kface=-1; kitem='list'; sx=210; sb=gy; srot=-15; ss=SS_*0.85; kide='calm'
        z0,z1,fx,fy=1.15,1.4,0.63,0.62
    elif li==26:
        kx=680; kface=-1; kitem='list'; sx=210; srot=-10; ss=SS_*0.85; kide='calm'; kP=dict(R.idle(t)); kP['rsh']=60
        z0,z1,fx,fy=1.0,1.12,0.55,0.62
    elif li==27:
        p=sm(clamp(lt/(ld*0.7))); kx=lerp(680,420,p); kface=-1; kP=R.walk(t) if p<1 else R.idle(t); kitem=None; kide='calm'
        sx=lerp(210,280,p); sb=lerp(gy,gy-40,p); srot=lerp(-10,0,p); ss=SS_*0.85
        z0,z1,fx,fy=1.0,1.08,0.4,0.62
    elif li==28:
        p=sm(clamp(lt/(ld*0.85))); kx=lerp(420,240,p); kb=lerp(gy,1180,p); ks=lerp(KS,0.45,p); kface=-1; kP=R.walk(t); kitem='bells'; ka=1-clamp((lt-ld*0.75)/(ld*0.2))
        sx=280; ss=SS_*0.85; kide='calm'; z0,z1,fx,fy=1.0,1.05,0.4,0.62
    elif li==29:
        kshow=False; sx=280; ss=SS_*0.85; kide='calm'; ksleep=lt>1.5; dk=0.2+0.2*clamp((lt-1.0)/1.0)
        z0,z1,fx,fy=1.0,1.08,0.6,0.62
    elif li==30:
        kshow=False; sshow=lt<1.2; sx=280; ss=SS_*0.85; sa=1-clamp((lt-0.6)/0.6); kide='calm'; ksleep=True; dk=0.42
        z0,z1,fx,fy=1.0,1.9,240/W,0.62
    # ---- draw
    if sackp: sack(im,sackp[0],sackp[1],sackp[2])
    if showkid: Jj.bedkid(im,t,e=kide,sleep=ksleep)
    if li==1: Jj.controller(im,790,1380,-10)
    if clones:
        for (cx_,cb_,cs_,dl) in clones:
            if dl>=0:
                a=clamp((lt-dl)/0.3)
                if a>0: stat(im,cx_,cb_,cs_,t,a=a,glow=0.4*a)
            else:
                a=1-clamp((lt-0.7)/0.5)
                if a>0: stat(im,cx_,cb_,cs_,t,a=a,blank=lt>0.65)
    if sshow: stat(im,sx,sb,ss,t,rot=srot,a=sa,glow=sglow,blank=sblank)
    if kshow: krp(im,kx,kb,ks,t,kP,kitem,face=kface,rot=krot,a=ka)
    if li==24: tears(im,kx-40,gy-KS*690,lt); tears(im,kx+30,gy-KS*690,lt+0.4)
    if li==26:
        hearts(im,kx,gy-KS*760,lt,n=5); dd=ImageDraw.Draw(im,'RGBA'); pp=sm(clamp((lt-0.4)/0.5)); star(dd,kx-160,gy-KS*560-40*pp,int(70*pp+1)) if pp>0 else None
        if lt>0.9: stars_burst(im,kx-160,gy-KS*560-40,clamp((lt-0.9)/1.0),n=10)
    if li==27 and lt>ld*0.7:
        e=clamp((lt-ld*0.7)/0.5); halo(im,60,1380,int(60+40*e),(255,240,150),int(200*(1-e))); stars_burst(im,60,1380,e,n=6)
    if li==28 and lt>ld*0.5:
        hearts(im,280,gy-560,lt-ld*0.5,n=3)
    im.paste(BOT(),(0,H-70))
    if dk>0: im=dark(im,dk)
    if li in (12,13,15,17,18): z0=z1=punch(lt0,hs,0.13)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    hp={12:(KX-60,gy-470),13:(SX,gy-420),15:(KX,gy-560),17:(SX-20,gy-420),18:(90,1300)}
    for h in hs: frm=hit(frm,lt0,h,*hp[li],seed=li+int(h*10),big=1.6 if li==17 else 0.9)
    if li==9: frm=sticker(frm,"KZZT!",300,880,lt-0.3,seed=9,col=(170,220,255),size=0.8)
    if li==12: frm=sticker(frm,"ZZAP!",520,800,lt0-1.0,seed=12,col=(170,220,255),size=0.85)
    if li==13: frm=sticker(frm,"THWACK!",420,820,lt0-1.0,seed=13,col=(255,214,60),size=0.85)
    if li==14: frm=sticker(frm,"BZZZT!",520,820,lt-0.6,seed=14,col=(170,220,255),size=0.8)
    if li==15: frm=sticker(frm,"DING-DONG!",560,800,lt0-0.6,seed=15,col=(255,214,60),size=0.85)
    if li==16: frm=sticker(frm,"VRRRMM!",440,800,lt-0.8,seed=16,col=(170,220,255),size=0.8)
    if li==17: frm=sticker(frm,"WHACK!",460,780,lt0-1.2,seed=17,col=(255,110,90),size=1.0)
    if li==18: frm=sticker(frm,"CRASH!",420,860,lt0-0.3,seed=18,col=(255,214,60),size=0.9)
    if li==24: frm=sticker(frm,"SNIFF!",560,760,lt-0.8,seed=24,col=(150,210,255),size=0.8)
    if li==30:
        e=sm(clamp((lt-(ld-0.3))/1.1))
        if e>0:
            frm=frm.convert('RGBA'); s=fullstatic(int(t*30)+900); s.putalpha(int(255*e)); frm.alpha_composite(s)
    return frm
def overlay(li,lt,ld,t,frm,full):
    if 12<=li<=18 and not full:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"STATIC MAN","KRAMPUS",dl,dr)
    pills={12:("VOLT SHOT",(60,110,200)),13:("BIRCH SWAT",(170,40,40)),14:("CHANNEL SURF",(60,110,200)),15:("BELL BLAST",(170,40,40)),16:("FULL POWER",(60,110,200)),17:("MIGHTY BIRCH",(170,40,40))}
    if li in pills and not full: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
SFX=[(0,0.2,'beep',.5),(0,0.7,'bell',.4),(1,0.3,'beep',.4),(1,1.0,'beep',.4),(1,1.6,'pop',.4),(2,0.2,'bell',.9),(2,0.8,'bell',.8),(2,1.6,'womp',.6),
 (3,0.1,'heart',.8),(3,0.9,'heart',.8),(3,1.6,'crack',.5),(4,0.2,'crack',.6),(4,0.4,'whoosh2',.8),(4,1.6,'boomS',.9),(5,0.0,'boom',1.2),(5,0.1,'growl',1.0),
 (6,0.3,'growl',.8),(6,1.2,'heart',.9),(7,0.3,'whoosh',.5),(7,1.2,'heart',.8),(8,0.4,'boomS',.6),(8,1.2,'boomS',.6),(8,2.0,'boomS',.6),(8,0.5,'riser',.5),
 (9,0.2,'glitchs',1.0),(9,0.9,'glitchs',.8),(10,0.1,'glitchs',1.0),(10,0.4,'whoosh2',.8),(10,1.2,'shimmer',.9),(11,0.0,'boom',1.0),(11,0.1,'glitchs',.8),
 (12,0.6,'riser',.5),(12,1.0,'sizzle',.9),(12,1.0,'boomS',.8),(12,1.5,'sizzle',.9),(12,1.5,'boomS',.8),(13,0.2,'whoosh',.7),(13,1.0,'boom',1.1),(13,1.05,'crack',.8),
 (14,0.0,'glitchs',.9),(14,0.25,'pop',.7),(14,0.5,'pop',.7),(14,0.75,'pop',.7),(14,0.8,'sizzle',.6),(15,0.3,'bell',1.0),(15,0.6,'bell',1.0),(15,0.6,'boom',1.0),(15,0.75,'glitchs',.9),(15,0.9,'crack',.6),
 (16,0.1,'riser',.9),(16,0.4,'rumble',.8),(16,1.0,'sizzle',.8),(16,2.0,'sizzle',.8),(17,0.3,'whoosh2',1.0),(17,1.2,'boom',1.4),(17,1.22,'crack',1.1),(17,1.4,'whoosh',.8),
 (18,0.3,'boom',1.1),(18,0.35,'crack',.9),(18,0.5,'glitchs',.6),(18,1.2,'womp',.6),(19,0.3,'boomS',.6),(19,1.0,'boomS',.6),(19,0.2,'heart',.8),(20,0.2,'heart',.9),(20,1.0,'heart',.9),
 (21,0.3,'glitchs',.8),(21,1.4,'glitchs',.7),(22,0.0,'glitchs',.8),(22,0.4,'beep',.5),(23,0.5,'whoosh',.4),(23,1.6,'shimmer',.6),(24,0.8,'womp',.5),(25,0.6,'whoosh',.5),(25,1.5,'pop',.7),
 (26,0.4,'shimmer',.9),(26,0.9,'bell',.6),(27,0.3,'boomS',.4),(27,2.2,'pop',.8),(27,2.3,'shimmer',.6),(28,0.3,'bell',.6),(28,1.2,'bell',.5),(28,2.2,'bell',.4),
 (29,0.4,'beep',.4),(29,1.4,'pop',.4),(30,0.6,'shimmer',.4),(30,4.3,'glitchs',.6)]
ST=S7(LINES,SHOTS,scene,overlay,SFX,intro,IL,seed=419,
      Y={'KID','KID.',"KID'S",'SAVE','SAVIOUR...','SURVIVE?','STATIC','MAN','MAN.','NICE','STAR!','GOODNIGHT.','SNOW','SNOW.','LIGHTNING','BOLT!','TVS!'},
      R={'KRAMPUS','KRAMPUS.','NIGHTMARE...','NAUGHTY','BIRCH.','BELLS.','HUGE','HIT!','LIST.','SACK'},
      B={'MIDNIGHT,','CHRISTMAS.','WINDOW.','WINDOW','MIDNIGHT.','TV','SCREEN!','MORNING.','GAMING.'},minD=MIN,intro_caps=INTRO_CAPS,fade=0.01)
if __name__=='__main__':
    print(round(ST.END,1),[round(x,1) for x in ST.L])
