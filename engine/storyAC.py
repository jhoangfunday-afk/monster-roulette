from gen6 import *
from fx6 import *
from eng7 import S7, sheet
from shots import shade, closeup, reaction, sticker
from dualwheel import card, frame as dwframe, A, spin_pos_n, BCY, RCY, BLAB, RLAB
from bg6 import bedroom
import rig as R, rigdemo as RD, rar as RR, intro6 as I6, sprites7 as M7, sprites6 as SP, chars2 as C2, storyJ as Jj, gen6 as G6
from chars2 import SS, INK
import numpy as np
I6.ART.update({'wolf':M7.werewolf,'horse':M7.horseman,'ban':M7.banshee,'gasha':M7.gashadokuro,'moth':M7.mothman,'wen':M7.wendigo})
# Static Man (RARE) vs El Silbon (MYTHIC) in the kid's bedroom, snowy night. STRONG WIN: El Silbon wins easily.
# Surprise: El Silbon builds Static Man a new aerial out of bones. Forty years of fuzz clears into a bedtime show.
# Folklore rule: loud whistle = far away, quiet whistle = right behind you. The calm ending pays it off (it gets louder: he has left).
# Experiment: WHISTLE METER - an on-screen tension meter that drains to zero (~20-33 s) and fills up again at the end.
REDS=[('wolf','WEREWOLF'),('horse','HEADLESS HORSEMAN'),('krampus','KRAMPUS'),('moth','MOTHMAN'),('static','STATIC MAN'),('wen','WENDIGO'),('chupa','CHUPACABRA'),('hut',"BABA YAGA'S HUT"),('kappa','KAPPA'),('gasha','GASHADOKURO')]
BLUES=[('mum','MUM'),('roomba','ROOMBA'),('silbon','EL SILBON'),('keys','THE KEYS'),('reaper','GRIM REAPER'),('ban','BANSHEE'),('krampus','KRAMPUS'),('shuck','BLACK SHUCK'),('dad','DAD'),('sock','SOCK GREMLIN')]
RT,BT=4,2
RC=[card(shade(I6.ART[k]()),n,i+1,(255,80,80),(255,80,80)) for i,(k,n) in enumerate(REDS)]
BC=[card(shade(I6.ART[k]()),n,i+11,(90,150,255),(90,150,255)) for i,(k,n) in enumerate(BLUES)]
TZ=1.3; RLAND=(1.35,2.9); BLAND=(1.45,3.3); IL=5.0
GK=24
GY=1610; TX=270; LX=640; TS=0.76; LS=0.80
def teaser(t):
    li=GK; lt0=1.22+t*0.5; frm=safe_shift(scene(li,lt0,ST.D[li],ST.L[li]+lt0))
    d=ImageDraw.Draw(frm,'RGBA'); pop=0.85+0.15*sm(clamp(t/0.12))
    for k,(txt,col) in enumerate((("CAN A WHISTLE",(255,255,255)),("STOP A HAUNTED TV?",(255,214,60)))):
        sz=int(108*pop)
        while d.textlength(txt,font=A(sz))>860: sz-=2
        d.text((W/2,1300+k*118),txt,font=A(sz),fill=col,anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
    if t<0.08: frm=flash(frm,0.45*(1-t/0.08))
    return frm
def intro(t):
    if t<TZ: return teaser(t)
    frm=dwframe(t,BC,RC,BT,RT,BLAND,RLAND,"13 - EL SILBON","5 - STATIC MAN")
    if t<TZ+0.12: frm=flash(frm,1-(t-TZ)/0.12)
    if t>=RLAND[1] and t-RLAND[1]<2.6: frm=RR.rarity_fx(frm,'RARE',t-RLAND[1],cy=RCY,seed=2,lab_y=RLAB)
    if t>=BLAND[1] and t-BLAND[1]<2.4: frm=RR.rarity_fx(frm,'MYTHIC',t-BLAND[1],cy=BCY,seed=3,lab_y=BLAB)
    return frm
def intro_events():
    ev=[('whoosh2',0.0,.9),('boom',0.15,1.3),('crack',0.17,.8),('pop',0.05,.6),('whoosh',TZ-0.05,.8)]
    for (a,b),n,T in ((RLAND,len(RC),RT),(BLAND,len(BC),BT)):
        last=0
        for k in range(int((b-a)*30)):
            tt=a+k/30; p=spin_pos_n(tt,a,b,T,n)
            if int(p)>last: last=int(p); ev.append(('tick',tt,.45))
    for nm,off,g in RR.RSFX['RARE']: ev.append((nm,RLAND[1]+off,g))
    for nm,off,g in RR.RSFX['MYTHIC']: ev.append((nm,BLAND[1]+off,g))
    ev+=[('riser',IL-0.9,.6),('boom',IL-0.05,1.0)]
    return ev
INTRO_CAPS=[(TZ+0.1,2.6,"Red wheel: the nightmare..."),(2.6,3.4,"Blue wheel: the saviour..."),(3.4,IL,"Can he save the kid?")]
INTRO_MOODS=[(0.0,'fight'),(TZ,'tense'),(3.3,'ominous')]
LINES=[('ominous',"Two buzzing arms reach out of the TV."),          #0 threat first
('chaos',"They grab the kid by the ankles!"),                         #1
('ominous',"Static Man. He takes kids into the screen."),            #2 close
('tense',"The kid yells for help!"),                        #3 react
('tense',"Then, from outside... a whistle."),                        #4
('tense',"The old rule: a loud whistle means he's far away."),       #5 insert
('ominous',"A quiet whistle means he's right behind you."),          #6 insert
('tense',"Listen. It's getting quieter..."),                         #7 meter
('ominous',"And quieter..."),                                        #8 meter
('ominous',"And then it stops."),                                    #9 meter 0
('fight',"El Silbon. He's here to save the kid!"),                   #10 close
('tense',"Keep watching. This won't end how anyone thinks."),        #11 open loop (no hint)
('fight',"Static Man fires ten thousand volts!"),                    #12
('whimsical',"El Silbon opens his sack. In it goes."),               #13
('chaos',"And straight back out!"),                                  #14
('tense',"So Static Man presses pause."),                            #15
('chaos',"Free hits! One! Two! Three!"),                             #16
('ominous',"But nobody can pause that whistle."),                    #17 close
('chaos',"It blows Static Man across the room!"),                    #18
('fight',"He grabs El Silbon and dives into the TV!"),               #19
('whimsical',"Cooking show. Football. Weather."),                    #20 insert
('whimsical',"El Silbon climbs back out. He kept the cake."),        #21
('fight',"Now Static Man is furious. He grows!"),                    #22
('chaos',"He stomps. The whole room shakes!"),                       #23
('chaos',"El Silbon swings his sack. Just once."),                   #24 GK
('tense',"Static Man is down. His screen goes black."),              #25
('tense',"El Silbon reaches into his sack..."),                      #26
('tense',"He takes out a bone. Then another."),                      #27
('tense',"He clicks them together. What is he making?"),             #28
('whimsical',"A new aerial. Made of bones!"),                        #29 insert
('warm',"Forty years of fuzz. He only needed a signal."),            #30
('warm',"The picture clears. It's a bedtime show!"),                 #31 insert
('warm',"They all watch it together. With cake."),                   #32
('calm',"Soon the kid is fast asleep. Safe and sound."),             #33
('calm',"Outside, the whistle gets louder and louder."),             #34 insert + meter
('calm',"So he's already far, far away. Goodnight.")]                #35 end
SHOTS=['wide','wide','close','react','wide','insert','insert','wide','wide','wide','close']+['wide']*6+['close','wide','wide','insert']+['wide']*8+['insert','wide','insert','wide','wide','insert','end']
MIN={0:2.8,1:3.0,4:2.8,5:3.6,6:3.5,7:2.8,8:2.4,9:3.0,11:3.4,12:2.8,13:3.0,14:2.6,15:2.6,16:3.2,17:2.9,18:3.2,19:3.2,20:3.9,21:3.3,22:3.0,23:3.2,24:3.7,27:2.9,28:3.0,29:2.9,31:3.2,32:3.2,34:3.4,35:4.0}
HP=[(100,100)]*14+[(72,100),(72,100),(72,86),(72,86),(46,86),(46,86),(46,86),(46,86),(46,86),(46,74),(0,74)]+[(0,74)]*11
# ---------- Static Man as a jointed rig, with a live screen
def tvhead(mode='s0'):
    s=SS(360,400); cx=180
    if mode in('bone','boneoff'):
        for (a,b) in (((158,170),(96,84)),((202,170),(264,84)),((96,84),(60,30)),((264,84),(300,30)),((96,84),(134,36)),((264,84),(226,36)),((118,116),(242,116))):
            s.line([a,b],INK,22)
            for p in(a,b): s.ell([p[0]-15,p[1]-13,p[0]+15,p[1]+13],(244,240,226))
            s.line([a,b],(244,240,226),12)
    else:
        s.line([(160,166),(100,96)],(180,180,190),6); s.line([(200,166),(260,96)],(180,180,190),6)
        for x in(100,260): s.ell([x-9,87,x+9,105],(255,80,80))
    s.rr([50,164,310,394],30,(54,54,70)); s.rr([76,188,284,370],18,(20,20,28))
    if mode[0]=='s':
        r=random.Random(int(mode[1:])+3)
        for i in range(170): x=r.uniform(78,270); y=r.uniform(192,360); c=r.randint(50,235); s.rr([x,y,x+12,y+7],1,(c,c,min(255,c+14)),None)
        for sg in(-1,1): s.poly_o([(cx+sg*20,262),(cx+sg*66,236),(cx+sg*64,284),(cx+sg*28,288)],(255,60,60))
        s.line([(cx-44+k*11,330+(8 if k%2 else -8)) for k in range(9)],(255,60,60),7)
    if mode=='boneoff' or mode=='off':
        for sg in(-1,1):
            x=cx+sg*48; s.line([(x-18,250),(x+18,286)],(90,96,120),7); s.line([(x-18,286),(x+18,250)],(90,96,120),7)
        s.line([(cx-30,330),(cx+30,330)],(90,96,120),7)
    if mode=='bone':
        s.rr([80,192,280,366],14,(60,100,190),None)
        for sg in(-1,1): s.arc([cx+sg*48-24,244,cx+sg*48+24,288],190,350,(240,246,255),9); s.ell([cx+sg*70-14,296,cx+sg*70+14,312],(255,170,180),None)
        s.arc([cx-34,280,cx+34,336],20,160,(240,246,255),9)
    return s.out()
def _reg(m):
    R.CH['tv_'+m]=dict(W=400,H=705,sh_y=332,sh_dx=106,hip_y=540,hip_dx=40,ua=108,la=100,aw=30,th=85,sn=85,lw=36,arm=(44,44,66),hand=(190,214,255),hr=21,leg=(30,30,44),foot=(16,16,24),
        head=('tv_'+m,lambda:tvhead(m),(0,0,360,400)),neck=(180,386),neck_y=300,torso='suit',col=(44,44,66))
for m in('s0','s1','s2','off','bone','boneoff'): _reg(m)
_pt=R.torso
def _torso(s,c,cx,P,t):
    if c['torso']=='suit':
        top=c['neck_y']-8; hy=c['hip_y']; L=P.get('lean',0)*2
        s.poly_o([(cx-108+L,top),(cx+108+L,top),(cx+92,hy+18),(cx-92,hy+18)],(44,44,66)); s.poly_o([(cx-30+L,top),(cx+30+L,top),(cx+L*0.6,top+90)],(240,240,250),None)
        s.poly_o([(cx-13+L,top+6),(cx+13+L,top+6),(cx+18+L*0.5,top+120),(cx+L*0.5,top+146),(cx-18+L*0.5,top+120)],(214,44,60))
        for k in range(2): s.ell([cx-6,top+176+k*36,cx+6,top+188+k*36],(20,20,30),None)
        return
    return _pt(s,c,cx,P,t)
R.torso=_torso
def hand(key,x,base,s,face,P):
    c=R.CH[key]; L=P.get('lean',0)*2; a=math.radians(P.get('rsh',8)); b=a+math.radians(P.get('rel',0))
    return x+face*s*(c['sh_dx']+L+c['ua']*math.sin(a)+c['la']*math.sin(b)), base+s*(c['sh_y']+P.get('bob',0)-c['H']-30+c['ua']*math.cos(a)+c['la']*math.cos(b))
TL=GY-85+int(370*TS)   # base that puts a lying Static Man on the floor
def plc(im,sp,x,base,s,face=1,rot=0,hc=370):
    """like RD.place, but spins around the middle of the body"""
    if not rot: RD.place(im,sp,x,base,s,face=face); return
    fx_,fy_=sp.info['foot']; w=max(2,int(sp.width*s)); h=max(2,int(sp.height*s)); q=sp.resize((w,h),Image.BILINEAR)
    if face<0: q=q.transpose(Image.FLIP_LEFT_RIGHT)
    k=2*int(max(h,w)); c=Image.new('RGBA',(k,k),(0,0,0,0)); ax=fx_*s if face>0 else w-fx_*s; c.paste(q,(int(k/2-ax),int(k/2-(fy_-hc)*s)))
    c=c.rotate(rot,resample=Image.BICUBIC); bx=c.getbbox()
    if not bx: return
    c=c.crop(bx); X=int(x-k/2+bx[0]); Y=int(base-hc*s-k/2+bx[1])
    if abs(rot-80)<1 and base>GY+100: g=Image.new('RGBA',(int(640*s),60),(0,0,0,0)); ImageDraw.Draw(g).ellipse([0,8,g.width,52],fill=(0,0,0,90)); im.alpha_composite(g,(max(0,int(x-g.width/2)),GY-26))
    cx0=max(0,-X); cy0=max(0,-Y)
    if cx0<c.width and cy0<c.height: im.alpha_composite(c.crop((cx0,cy0,c.width,c.height)),(X+cx0,Y+cy0))
def arcs(im,x,y,rx,ry,t,k,n=6):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(int(t*20))
    for q in range(int(n*k)+1):
        px,py=x+r.uniform(-rx,rx),y+r.uniform(-ry,ry); pts=[(px,py)]
        for z in range(4): pts.append((pts[-1][0]+r.uniform(-45,45),pts[-1][1]+r.uniform(-50,50)))
        d.line(pts,fill=(200,235,255,int(230*k)),width=5)
def tvman(im,x,base,t,s=TS,P=None,m=None,face=1,rot=0,glow=0.0,show=False,a=1.0):
    P=dict(P or R.idle(t)); m=m or 's%d'%(int(t*10)%3)
    sp=shade(R.render('tv_'+m,P,t))
    if glow: halo(im,x,base-540*s,int(280*s*(1+0.3*glow)),(140,200,255),int(170*glow))
    if a<1: i=sp.info; sp=sp.copy(); sp.putalpha(sp.getchannel('A').point(lambda v:int(v*a))); sp.info.update(i)
    plc(im,sp,x,base,s,face,rot)
    if show:
        w=int(200*s); h=int(174*s); q=showimg(t,400,348).resize((w,h),Image.LANCZOS); im.paste(q,(int(x-w/2),int(base-(630-P.get('bob',0))*s)))
        halo(im,x,base-540*s,int(200*s),(140,190,255),80)
    if glow>0.2: arcs(im,x,base-380*s,170*s,320*s,t,min(1,glow))
def silb(im,x,base,t,s=LS,P=None,face=-1,rot=0,bag=True,sil=0.0,a=1.0):
    P=dict(P or R.idle(t)); P['bag']=bag; sp=shade(R.render('silbon',P,t)); inf=dict(sp.info)
    if sil>0: sp=Image.blend(sp,silhouette(sp,(8,8,20)),sil); sp.info.update(inf)
    if a<1: sp=sp.copy(); sp.putalpha(sp.getchannel('A').point(lambda v:int(v*a))); sp.info.update(inf)
    plc(im,sp,x,base,s,face,rot,475)
def sface(t): sp=shade(R.render('silbon',dict(R.idle(t),bag=False),t)); return sp.crop((sp.width//2-230,190,sp.width//2+230,760))
def tface(t,m=None): return shade(tvhead(m or 's%d'%(int(t*10)%3)))
# ---------- kid
def _kup():
    k=kidA('shock').copy(); d=ImageDraw.Draw(k); cx=190
    for a,b in((cx-140,cx-95),(cx+95,cx+140)): d.rectangle([a,255,b,414],fill=(0,0,0,0))
    o=Image.new('RGBA',(380,660),(0,0,0,0)); s=SS(380,660)
    for sg in(-1,1): s.line([(cx+sg*84,376),(cx+sg*132,60)],INK,44); s.line([(cx+sg*84,376),(cx+sg*132,60)],(70,100,190),34); s.ell([cx+sg*132-22,30,cx+sg*132+22,74],(244,222,200))
    o.alpha_composite(s.out()); o.alpha_composite(k,(0,100)); return shade(o)
def KUP(): return S_('kupAC',_kup)
def _ksleep():
    k=kidA('calm').copy(); s=SS(380,560); cx=190
    for sg in(-1,1): s.ell([cx+sg*50-41,122,cx+sg*50+41,224],(244,222,200),None); s.arc([cx+sg*50-28,150,cx+sg*50+28,192],15,165,INK,7)
    k.alpha_composite(s.out()); return k
G6._sc[('kidsleep','sleep')]=_ksleep()
def KIDS(e): return S_('kidAC'+e,lambda:shade(kidA(e)))
# ---------- whistle
def _note(f,d,v=1.0):
    n=int(d*44100); t=np.arange(n)/44100; ph=2*np.pi*np.cumsum(f*(1+0.012*np.sin(2*np.pi*6*t)))/44100; br=np.random.RandomState(4).randn(n)*0.03
    return (np.sin(ph)+0.12*np.sin(2*ph)+br)*np.minimum(1,t/0.04)*np.minimum(1,(d-t)/0.08)*0.42*v
_sc=[523,587,659,698,784,880,988]
SFXMAP['whis']=np.concatenate([_note(f*1.5,0.26) for f in _sc]+[_note(1047*1.5,0.6)])
SFXMAP['whisb']=np.concatenate([_note(1047*1.5,0.12),_note(1568*1.4,1.1,1.3)])
SFXMAP['lull']=np.concatenate([_note(f*0.75,0.42,0.8) for f in (784,659,784,659,880,784,659)])
def notes(im,x0,y0,x1,y1,lt,n=5,a=230,s=1.0):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*0.45+q/n)%1); x=lerp(x0,x1,e)+30*math.sin(lt*3+q); y=lerp(y0,y1,e)+36*math.sin(lt*2+q*1.3); al=int(a*math.sin(math.pi*e)); c=(190,240,255,al)
        d.ellipse([x-18*s,y-12*s,x+18*s,y+12*s],fill=c); d.line([(x+16*s,y),(x+16*s,y-60*s)],fill=c,width=int(6*s)+1); d.line([(x+16*s,y-60*s),(x+40*s,y-44*s)],fill=c,width=int(6*s)+1)
def meter(im,cx,cy,v,t,s=1.0):
    """the whistle meter: note icon + 10 bars, green (loud, far) to red (quiet, close)"""
    d=ImageDraw.Draw(im,'RGBA'); w=330*s; h=62*s; pul=(1+0.5*math.sin(t*12)) if v<0.35 else 0
    d.rounded_rectangle([cx-w,cy-h,cx+w,cy+h],int(26*s),fill=(10,12,28,225),outline=(255,int(120+90*(1-pul/1.5)),110,255) if v<0.35 else (255,255,255,255),width=int(6*s))
    x,y=cx-w+58*s,cy+20*s; d.ellipse([x-20*s,y-13*s,x+20*s,y+13*s],fill=(255,255,255,255)); d.line([(x+17*s,y),(x+17*s,y-58*s),(x+40*s,y-40*s)],fill=(255,255,255,255),width=int(8*s),joint='curve')
    for k in range(10):
        on=k<v*10-0.01; bh=(20+k*3.4)*s*(1+0.18*math.sin(t*14+k)*(1 if on else 0)); bx=cx-w+130*s+k*51*s
        c=(255,70,60) if k<3 else (255,200,60) if k<6 else (90,230,130)
        d.rounded_rectangle([bx,cy-bh,bx+36*s,cy+bh],int(8*s),fill=c+(255,) if on else (50,54,80,255))
# ---------- room
TVR=(130,1030,350,1200)
def tvset(im,t,mode='static'):
    d=ImageDraw.Draw(im,'RGBA'); x0,y0,x1,y1=TVR
    d.rectangle([90,1240,390,1420],fill=(120,84,60,255),outline=(50,32,22,255),width=6); d.line([(90,1330),(390,1330)],fill=(60,40,28,255),width=5)
    for y in(1280,1370): d.ellipse([230,y-10,250,y+10],fill=(230,200,90,255))
    d.rounded_rectangle([x0-26,y0-26,x1+26,y1+26],22,fill=(36,36,48,255),outline=(14,14,20,255),width=6); d.rectangle([215,y1+26,265,1240],fill=(30,30,40,255))
    if mode=='static':
        d.rectangle(TVR,fill=(40,40,50,255)); r=random.Random(int(t*30))
        for i in range(160): x=r.uniform(x0,x1-12); y=r.uniform(y0,y1-7); c=r.randint(40,255); d.rectangle([x,y,x+12,y+7],fill=(c,c,c,255))
        halo(im,240,1115,180,(200,220,255),130)
    elif mode=='show': im.paste(showimg(t,440,340).resize((220,170),Image.LANCZOS),(x0,y0)); halo(im,240,1115,150,(140,180,255),70)
    else: d.rectangle(TVR,fill=(16,18,30,255))
def snowwin(im,t):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(5)
    for k in range(26):
        x=88+(r.uniform(0,300)+20*math.sin(t*1.3+k))%300; y=578+(r.uniform(0,360)+t*r.uniform(40,90))%360; s=r.uniform(3,6)
        if 226<x<256 or 742<y<778: continue
        d.ellipse([x-s,y-s,x+s,y+s],fill=(255,255,255,220))
def lights(im,t,on=1.0):
    d=ImageDraw.Draw(im,'RGBA'); cols=[(255,90,90),(255,220,90),(110,230,130),(110,180,255)]
    pts=[(450+k*54,560+34*abs(math.sin(k*0.6))) for k in range(12)]; d.line(pts,fill=(20,30,40,255),width=4)
    for k,(x,y) in enumerate(pts):
        c=cols[k%4]; lit=(0.6+0.4*math.sin(t*3+k*1.7))*on
        if lit>0.05: halo(im,x,y+12,30,c,int(160*lit))
        d.ellipse([x-9,y+2,x+9,y+26],fill=(c if lit>0.05 else (60,60,80))+(255,),outline=(20,20,40,255),width=2)
def room(t,tv='static',on=1.0): im=bedroom(); snowwin(im,t); lights(im,t,on); tvset(im,t,tv); return im
def blurbg(t,shade_=(0,0,0,130)):
    f=room(t).convert('RGB').resize((W//6,H//6)).filter(ImageFilter.GaussianBlur(3)).resize((W,H)).convert('RGBA'); f.alpha_composite(Image.new('RGBA',(W,H),shade_)); return f
def BOT(): return S_('bedbot',lambda:bedroom().crop((0,H-70,W,H)))
# ---------- props
def longarm(im,x0,y0,x1,y1,t,ph=0.0,grab=0.0):
    pts=[(lerp(x0,x1,k/14)+math.sin(k*0.9+t*9+ph)*10*math.sin(math.pi*k/14),lerp(y0,y1,k/14)+math.sin(k*0.7+t*11+ph)*30*math.sin(math.pi*k/14)) for k in range(15)]
    d=ImageDraw.Draw(im,'RGBA'); d.line(pts,fill=(16,14,30,255),width=48,joint='curve'); d.line(pts,fill=(44,44,66,255),width=36,joint='curve')
    r=random.Random(int(t*20)+int(ph*9))
    for q in range(40): p=pts[r.randint(0,13)]; c=r.randint(90,255); x,y=p[0]+r.uniform(-24,24),p[1]+r.uniform(-16,16); d.rectangle([x,y,x+13,y+6],fill=(c,c,min(255,c+20),255))
    a=math.atan2(y1-y0,x1-x0); hx,hy=x1,y1; halo(im,hx,hy,70,(150,210,255),150); d=ImageDraw.Draw(im,'RGBA')
    for k in range(4):
        b=a+(k-1.5)*lerp(0.5,0.22,grab); L=62; p1=(hx+math.cos(b)*L*0.6,hy+math.sin(b)*L*0.6); b2=b+(1.6*grab if k<2 else -1.6*grab)*0.5; p2=(p1[0]+math.cos(b2)*L*0.6,p1[1]+math.sin(b2)*L*0.6)
        d.line([(hx,hy),p1,p2],fill=(16,14,30,255),width=24,joint='curve'); d.line([(hx,hy),p1,p2],fill=(190,214,255,255),width=14,joint='curve')
    d.ellipse([hx-30,hy-28,hx+30,hy+28],fill=(190,214,255,255),outline=(16,14,30,255),width=5)
def bolt(im,x0,y0,x1,y1,t,w=1.0,seed=0):
    r=random.Random(int(t*30)+seed); pts=[(x0,y0)]
    for k in range(1,9): e=k/9; pts.append((lerp(x0,x1,e)+r.uniform(-30,30),lerp(y0,y1,e)+r.uniform(-50,50)))
    pts.append((x1,y1)); halo(im,(x0+x1)/2,(y0+y1)/2,int(260*w),(150,210,255),int(140*w)); d=ImageDraw.Draw(im,'RGBA')
    d.line(pts,fill=(120,190,255,int(200*w)),width=int(26*w)+1); d.line(pts,fill=(255,255,255,int(255*w)),width=int(10*w)+1)
def bone(d,x,y,ang,L=40,w=12):
    c,s=math.cos(ang),math.sin(ang)
    for col,q in(((16,14,30,255),5),((244,240,226,255),0)):
        d.line([(x-L*c,y-L*s),(x+L*c,y+L*s)],fill=col,width=w+q*2)
        for e in(-1,1):
            for g in(-1,1): px,py=x+e*L*c-g*s*w*0.6,y+e*L*s+g*c*w*0.6; r=w*0.75+q; d.ellipse([px-r,py-r,px+r,py+r],fill=col)
def sackS(im,x,y,s=1.0,op=0.0,glow=0.0,ang=0):
    """burlap sack, x,y = the neck of the sack"""
    if glow: halo(im,x,y+120*s,int(170*s),(150,210,255),int(200*glow))
    c=S_('sackAC%d'%(op>0),lambda:_sack(op>0)); k=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
    if ang: # rotate about the neck
        th=math.radians(ang); h=k.height/2-40*s; k=k.rotate(ang,expand=True,resample=Image.BICUBIC); im.alpha_composite(k,(int(x+math.sin(th)*h-k.width/2),int(y+math.cos(th)*h-k.height/2)))
    else: im.alpha_composite(k,(int(x-k.width/2),int(y-40*s)))
def _sack(op):
    s=SS(300,320); cx=150; s.ell([30,70,270,305],(150,120,80)); s.poly_o([(cx-50,92),(cx+50,92),(cx+(84 if op else 36),26),(cx-(84 if op else 36),26)],(166,134,90)); s.rr([86,150,150,206],6,(120,150,120)); s.line([(94,158),(142,198)],(60,70,60),4)
    if op: s.ell([cx-84,10,cx+84,44],(24,16,20))
    else:
        for k in(-1,0,1): s.line([(cx+k*22,34),(cx+k*34,2)],INK,16); s.line([(cx+k*22,34),(cx+k*34,2)],(244,240,226),9)
        s.line([(cx-44,70),(cx+44,70)],(90,60,40),9)
    return s.out()
def cake(im,x,y,s=1.0,slice_=False):
    d=ImageDraw.Draw(im,'RGBA'); o=(40,24,40,255); q=max(2,int(5*s))
    d.ellipse([x-110*s,y-16*s,x+110*s,y+20*s],fill=(236,240,250,255),outline=o,width=q); d.rounded_rectangle([x-84*s,y-74*s,x+84*s,y+4*s],int(14*s),fill=(240,190,120,255),outline=o,width=q)
    d.rounded_rectangle([x-88*s,y-96*s,x+88*s,y-52*s],int(18*s),fill=(255,150,190,255),outline=o,width=q)
    for k in range(5): d.ellipse([x-84*s+k*34*s,y-66*s,x-54*s+k*34*s,y-34*s],fill=(255,150,190,255))
    for k in range(3): d.ellipse([x-60*s+k*46*s,y-122*s,x-32*s+k*46*s,y-94*s],fill=(220,40,60,255),outline=o,width=max(2,int(3*s)))
def shock_ring(im,x,y,e,col=(255,240,200),rmax=520):
    if 0<e<1: d=ImageDraw.Draw(im,'RGBA'); r=rmax*e; d.ellipse([x-r,y-r*0.6,x+r,y+r*0.6],outline=col+(int(230*(1-e)),),width=int(18*(1-e))+2)
def dizzy(im,x,y,lt):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(4): a=lt*4+q*math.pi/2; d.regular_polygon((x+math.cos(a)*90,y+math.sin(a)*26,18),5,rotation=lt*200,fill=(255,230,90,255),outline=(0,0,0,255))
def pauseicon(im,x,y,s,a=235,crack=0.0):
    d=ImageDraw.Draw(im,'RGBA')
    for sg in(-1,1):
        ox=sg*crack*160; oy=crack*crack*400; d.rounded_rectangle([x+sg*44*s-28*s+ox,y-86*s+oy,x+sg*44*s+28*s+ox,y+86*s+oy],int(10*s),fill=(255,255,255,int(a*(1-crack))),outline=(10,10,24,int(a*(1-crack))),width=int(7*s))
def showimg(t,w,h):
    """the bedtime show: sheep hop a gate under a smiling moon"""
    im=vgrad(w,h,(30,44,110),(96,120,200)).convert('RGBA'); d=ImageDraw.Draw(im,'RGBA'); k=w/800; r=random.Random(4)
    for q in range(30): x,y=r.uniform(0,w),r.uniform(0,h*0.55); z=2.5*k+1; d.ellipse([x-z,y-z,x+z,y+z],fill=(255,255,255,int(150+100*math.sin(t*3+q))))
    mx,my,R0=620*k,150*k,80*k; d.ellipse([mx-R0,my-R0,mx+R0,my+R0],fill=(255,240,190,255))
    for sg in(-1,1): d.arc([mx+sg*30*k-16*k,my-24*k,mx+sg*30*k+16*k,my+4*k],10,170,fill=(120,90,60,255),width=max(2,int(6*k)))
    d.arc([mx-24*k,my,mx+24*k,my+40*k],20,160,fill=(120,90,60,255),width=max(2,int(6*k)))
    d.ellipse([-200*k,h*0.66,w+200*k,h*1.7],fill=(96,176,110,255)); gx=w*0.47; gy=h*0.86
    for q in(-1,1): d.rectangle([gx+q*70*k-9*k,gy-110*k,gx+q*70*k+9*k,gy],fill=(250,246,236,255))
    for q in range(2): d.rectangle([gx-80*k,gy-92*k+q*42*k,gx+80*k,gy-74*k+q*42*k],fill=(250,246,236,255))
    for q in range(3):
        e=((t*0.28+q/3)%1); x=lerp(-140*k,w+140*k,e); hop=max(0,1-((x-gx)/(210*k))**2); y=gy-hop*170*k-abs(math.sin(t*8+q))*8*k
        for lx in(-34,-14,16,36): d.line([(x+lx*k,y-22*k),(x+lx*k,y+8*k)],fill=(50,44,60,255),width=max(2,int(9*k)))
        for (ox,oy,rr) in((-34,-52,32),(0,-66,38),(34,-54,32),(-14,-40,32),(18,-40,32)): d.ellipse([x+ox*k-rr*k,y+oy*k-rr*k,x+ox*k+rr*k,y+oy*k+rr*k],fill=(255,255,255,255))
        d.ellipse([x+42*k,y-92*k,x+92*k,y-34*k],fill=(60,54,72,255)); d.ellipse([x+66*k,y-74*k,x+76*k,y-62*k],fill=(255,255,255,255))
    return im.convert('RGB')
def bigtv(t,scr,ant=True):
    f=blurbg(t,(6,8,24,150)); d=ImageDraw.Draw(f,'RGBA'); halo(f,540,860,420,(140,190,255),120)
    if ant: d.line([(480,520),(380,400)],fill=(180,180,190,255),width=12); d.line([(600,520),(700,400)],fill=(180,180,190,255),width=12)
    d.rounded_rectangle([90,500,990,1230],56,fill=(54,54,70,255),outline=(14,14,20,255),width=12); f.paste(scr.convert('RGB').resize((800,630)),(140,550)); d.rectangle([136,546,944,1184],outline=(14,14,20,255),width=10)
    for y in range(552,1180,8): d.line([(140,y),(940,y)],fill=(0,0,0,26),width=2)
    return f
def channel(k,lt,t):
    im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im,'RGBA'); g=1500
    def hat(x,base): pass
    if k==0:
        d.rectangle([0,0,W,H],fill=(255,214,170,255))
        for x in range(0,W,90):
            for y in range(700,1100,90): d.rectangle([x+4,y+4,x+86,y+86],fill=(255,236,214,255))
        d.rectangle([80,860,330,1130],fill=(150,200,220,255),outline=(60,40,40,255),width=8)
        silb(im,560,g+110,t,0.86,dict(R.idle(t),rsh=80+8*math.sin(t*9),rel=-10),face=-1,bag=False); d=ImageDraw.Draw(im,'RGBA')
        x=560; y=g+110-0.86*905+6; d.rounded_rectangle([x-74,y-60,x+74,y+30],10,fill=(255,255,255,255),outline=(20,16,30,255),width=6)
        for q in(-1,0,1): d.ellipse([x+q*50-50,y-140,x+q*50+50,y-40],fill=(255,255,255,255),outline=(20,16,30,255),width=6)
        d.rectangle([x-66,y-80,x+66,y-10],fill=(255,255,255,255))
        d.rectangle([0,1290,W,H],fill=(180,110,70,255)); d.rectangle([0,1290,W,1320],fill=(220,150,100,255)); cake(im,300,1290,1.5)
        tvman(im,900,1420,t,0.6,R.run(t),face=-1); d=ImageDraw.Draw(im,'RGBA'); d.rectangle([720,1330,W,H],fill=(180,110,70,255))
    elif k==1:
        d.rectangle([0,0,W,H],fill=(110,190,255,255)); d.rectangle([0,1180,W,H],fill=(90,180,90,255))
        for q in range(6): d.rectangle([q*200,1180,q*200+100,H],fill=(104,196,100,255))
        for q in range(26): d.ellipse([q*44,1100+(q%3)*14,q*44+50,1160+(q%3)*14],fill=[(240,90,90,255),(250,220,90,255),(90,130,240,255)][q%3])
        d.rectangle([40,900,330,1240],outline=(255,255,255,255),width=14)
        for q in range(6): d.line([(40+q*56,906),(40+q*56,1236)],fill=(255,255,255,150),width=3); d.line([(46,906+q*62),(326,906+q*62)],fill=(255,255,255,150),width=3)
        tvman(im,190,1330,t,0.62,dict(R.idle(t),rsh=130,lsh=-130),rot=-10 if lt>0.55 else 0); silb(im,760,g,t,0.84,dict(R.idle(t),lhip=40*math.sin(min(1.6,lt*4)),rsh=40),face=-1,bag=False)
        e=clamp((lt-0.3)/0.3); x,y=lerp(640,200,e),lerp(1440,1010,e); d=ImageDraw.Draw(im,'RGBA'); d.ellipse([x-48,y-48,x+48,y+48],fill=(250,250,252,255),outline=(20,20,30,255),width=7); d.regular_polygon((x,y,20),5,rotation=lt*300,fill=(30,30,40,255))
        if lt>0.6: stars_burst(im,200,1010,clamp((lt-0.6)/0.6),n=10)
    else:
        d.rectangle([0,0,W,H],fill=(70,130,220,255)); d.polygon([(90,1300),(140,1000),(60,860),(240,700),(330,820),(470,860),(440,1060),(530,1200),(380,1420),(200,1400)],fill=(110,200,120,255),outline=(255,255,255,255))
        d.ellipse([170,860,290,980],fill=(255,220,70,255)); 
        for (x,y) in((360,1120),(230,1240)):
            for q in range(3): d.ellipse([x-60+q*36,y-34-(q%2)*18,x+q*36+8,y+30],fill=(255,255,255,255))
            for q in range(3): e=((lt*2+q/3)%1); d.line([(x-30+q*34,y+36+e*50),(x-36+q*34,y+60+e*50)],fill=(190,230,255,255),width=6)
        silb(im,790,g-20,t,0.86,dict(R.idle(t),rsh=100+10*math.sin(t*8),rel=0),face=-1,bag=False); 
        e=clamp(lt/1.1); tvman(im,lerp(200,560,e),1340-240*math.sin(math.pi*e),t,0.5,dict(R.idle(t),rsh=120,lsh=-120),rot=-360*e)
    return im.crop((0,640,W,1490))
# ---------- scenes
def scene(li,lt0,ld,t):
    HITS={14:[0.7],16:[0.7,1.3,1.9],18:[1.1],23:[0.9],24:[1.3]}
    hs=HITS.get(li,[]); lt=remap(lt0,hs,stop=0.08,slow=0.2) if li==16 else remap(lt0,hs); z0,z1,fx,fy,shk=1.0,1.08,0.5,0.62,0
    if li==2:
        f=closeup(room(t),tface(t),None,lt,col=(140,200,255)).convert('RGBA'); arcs(f,540,860,480,400,t,0.8); return f.convert('RGB'),True
    if li==3: return reaction(room(t),KIDS('shock'),lt,shake=6),True
    if li==10: return closeup(room(t),sface(t),None,lt,col=(150,200,255)),True
    if li==17:
        f=closeup(room(t),sface(t),None,lt,col=(150,200,255)).convert('RGBA'); k=clamp((lt-1.2)/0.8)
        if k<1: pauseicon(f,850,560,1.3,crack=k)
        if lt>1.2:
            for q in range(3): shock_ring(f,540,1040,clamp((lt-1.2-q*0.25)/0.8),col=(190,240,255),rmax=900)
            notes(f,540,1040,960,620,lt,n=3,s=1.6); notes(f,540,1040,120,620,lt+0.5,n=3,s=1.6)
        return (chroma(f.convert('RGB'),10) if 1.2<lt<1.5 else f.convert('RGB')),True
    if li in(5,6,34): return hillinsert(li,lt,ld,t),True
    if li==20:
        k=min(2,int(lt/(ld/3))); u=lt-k*ld/3; f=bigtv(t,channel(k,u,t))
        if u<0.16:
            r=np.random.default_rng(int(t*30)); g=r.integers(40,255,(63,80),dtype=np.uint8); f.paste(Image.fromarray(g).convert('RGB').resize((800,630),Image.NEAREST),(140,550))
        return cam(f,u,ld/3,1.0,1.05,0.5,0.45),True
    if li==29:
        f=blurbg(t,(30,20,60,150)); stars_burst(f,540,820,(lt*0.6)%1,n=12,col=(255,230,130)); p=0.7+0.3*sm(clamp(lt/0.25)); sp=shade(tvhead('boneoff' if lt<1.5 else 'bone')); k=2.35*p*(1+0.02*math.sin(lt*5)); q=sp.resize((int(360*k),int(400*k)),Image.LANCZOS)
        halo(f,540,700,330,(255,230,150),120); f.alpha_composite(q,(int(540-q.width/2),int(1400-q.height)))
        return f.convert('RGB'),True
    if li==31:
        s=showimg(t,800,630).convert('RGBA')
        if lt<0.9:
            r=np.random.default_rng(int(t*30)); g=r.integers(40,255,(63,80),dtype=np.uint8); n=Image.fromarray(g).convert('RGB').resize((800,630),Image.NEAREST).convert('RGBA'); n.putalpha(int(255*(1-sm(clamp(lt/0.9))))); s.alpha_composite(n)
        f=bigtv(t,s,False); d=ImageDraw.Draw(f,'RGBA'); bone(d,440,440,-2.2,90,20); bone(d,640,440,-0.94,90,20); bone(d,540,470,0,90,16)
        return cam(f,lt,ld,1.0,1.1,0.5,0.45),True
    # ---- wide bedroom
    tv='static' if li<=24 else 'off'; dark=0.0; on=1.0
    if li>=30: tv='off'
    if li==8: on=0.0 if (int(lt*9)%3==0 or lt>0.9) else 1.0; dark=0.42 if on==0 else 0.1
    if li==9: on=0.0; dark=0.42
    if li in(33,35): dark=0.28
    im=room(t,tv,on); d=ImageDraw.Draw(im,'RGBA')
    T=dict(x=TX,base=GY,P=None,s=TS,m=None,face=1,rot=0,glow=0.0,show=False,a=1.0); showT=2<=li
    S=dict(x=LX,base=GY,P=None,s=LS,face=-1,rot=0,bag=True,sil=0.0,a=1.0); showS=li>=11
    kid=('bed','scared'); post=[]; pre=[]; Tfront=False
    if li==0:
        e=sm(clamp((lt-0.1)/1.9)); kid=('bed','calm' if lt<0.9 else 'shock')
        for ph,oy in((0,-10),(2,60)): post.append(('arm',240,1115,lerp(250,690,e),lerp(1120,1390+oy,e),ph,0.0))
        halo(im,240,1115,240,(170,215,255),150); shk=0; z0,z1,fx,fy=1.0,1.16,0.42,0.62
    elif li==1:
        kid=None; e=clamp(lt/ld); jerk=0.06*math.sin(lt*9); x=lerp(620,430,clamp(sm(e)+jerk)); hx=x+0.52*620
        d.polygon([(690,1330),(690,1470),(hx+30,1585),(hx-10,1500)],fill=(90,130,210,255),outline=(30,40,80,255))
        put(im,KUP(),x,1590,0.52,rot=-84+3*math.sin(lt*16)); 
        for ph,oy in((0,-22),(2,26)): post.append(('arm',240,1115,x+16,1585+oy,ph,1.0))
        speedlines(im,t,x+100,1500,n=8,a=90); shk=5; z0,z1,fx,fy=1.04,1.2,0.5,0.66
    elif li in(4,7,8,9):
        T.update(x=430); T['P']=dict(R.idle(t),rsh=112,rel=8,head=0); kid='dangle'
        if li==4: T['P']['head']=-10*sm(clamp((lt-1.0)/0.5)); post.append(('notes',240,720,520,980,lt,4)); z0,z1,fx,fy=1.0,1.1,0.4,0.6
        if li==7: T['P']['head']=12*math.sin(lt*3); post.append(('notes',240,760,420,900,lt,2)); z0,z1,fx,fy=1.0,1.14,0.45,0.62
        if li in(8,9):
            T['P']['head']=5*math.sin(lt*2)
            p=sm(clamp(lt/(ld*0.9))) if li==8 else 1.0; pre.append(('sil',215,lerp(1900,GY-20,p),0.85,0.9))
            for sg in(-1,1): pre.append(('eye',215+sg*25,lerp(1900,GY-20,p)-906*0.85+0.85*122,0.22+0.1*math.sin(t*6)))
            z0,z1,fx,fy=(1.0,1.12,0.4,0.6) if li==8 else (1.12,1.3,0.34,0.58)
            if li==9 and lt>1.0: post.append(('tap',430-78,GY-430,lt))
            if li==9 and lt>1.9: T['P']['head']=16*sm(clamp((lt-1.9)/0.4))
    elif li==11:
        e=sm(clamp(lt/1.6)); T.update(x=lerp(430,TX,e),P=R.walk(t) if e<1 else R.idle(t),glow=0.3+0.3*e); S.update(x=lerp(215,LX,e),P=R.walk(t) if e<1 else R.idle(t),face=1 if e<0.75 else -1)
        if lt<1.0: kid=('run',lerp(500,800,lt/1.0))
        if e>=1: aura(im,TX,GY-300,230,t,(140,200,255),k=0.9); aura(im,LX,GY-360,250,t,(255,210,120),k=0.9)
        z0,z1,fx,fy=1.0,1.14,0.45,0.62
    elif li==12:
        T['P']=dict(R.idle(t),rsh=lerp(8,92,sm(clamp(lt/0.8))),lsh=-20,lean=-4 if lt<0.9 else 6); T['glow']=clamp(lt/0.9); h=hand('tv_s0',TX,GY,TS,1,T['P'])
        S.update(bag=False,P=dict(R.idle(t),rsh=48,rel=-62)); sh=hand('silbon',LX,GY,LS,-1,S['P']); post.append(('sack',sh[0],sh[1],0.8,0,0.0,0))
        halo(im,h[0],h[1],int(40+90*clamp(lt/0.9)),(170,220,255),220)
        if lt>1.0: e=clamp((lt-1.0)/0.35); post.append(('bolt',h[0],h[1],lerp(h[0],sh[0]-20,e),lerp(h[1],sh[1]+10,e),1.0)); shk=6
        z0,z1,fx,fy=1.0,1.14,0.45,0.62; kid=('bed','shock')
    elif li==13:
        T['P']=dict(R.idle(t),rsh=92,lean=6); T['glow']=0.8*(1-clamp((lt-1.2)/0.4)); h=hand('tv_s0',TX,GY,TS,1,T['P'])
        S.update(bag=False,P=dict(R.idle(t),rsh=48,rel=-62)); sh=hand('silbon',LX,GY,LS,-1,S['P']); k=clamp((lt-0.3)/1.0); post.append(('sack',sh[0],sh[1]-10,0.8+0.35*k+0.03*math.sin(t*30)*k,1 if lt<1.4 else 0,k,6*math.sin(t*26)*k))
        if lt<1.35: post.append(('bolt',h[0],h[1],sh[0],sh[1]+10,1.0))
        if lt>1.6: T['P']['head']=14*sm(clamp((lt-1.6)/0.3)); post.append(('q',TX,GY-600*TS-130,lt))
        z0,z1,fx,fy=1.0,1.16,0.5,0.62
    elif li==14:
        S.update(bag=False,P=dict(R.idle(t),rsh=62,rel=-10,lean=8)); sh=hand('silbon',LX,GY,LS,-1,S['P']); post.append(('sack',sh[0],sh[1],0.8,1,0.6,80))
        if lt<0.7: post.append(('bolt',sh[0]-20,sh[1],lerp(sh[0]-60,TX+40,lt/0.7),GY-420,1.2))
        else:
            u=lt-0.7; e=sm(clamp(u/0.5)); T.update(x=lerp(TX,120,e),rot=22*math.sin(math.pi*clamp(u/0.9)),glow=1.0*(1-clamp(u/1.5))+0.2,P=dict(R.idle(t),lsh=-120+20*math.sin(t*40),rsh=120+20*math.sin(t*37)))
            if u<0.5: post.append(('bolt',sh[0]-20,sh[1],T['x']+40,GY-420,1.0))
            post.append(('ring',TX,GY-380,clamp(u/0.6),560)); post.append(('debris',TX,GY-400,clamp(u/1.1),14,20,(180,200,230)))
        kid=('bed','shock'); fx,fy=0.45,0.62
    elif li==15:
        T.update(x=lerp(150,TX,sm(clamp(lt/0.6)))); T['P']=dict(R.idle(t),rsh=60,rel=70) if lt<1.0 else dict(R.idle(t),rsh=50,rel=60,head=8*math.sin(lt*7))
        fz=min(t,ST.L[15]+1.0); S['P']=R.walk(fz,0.8); S['x']=LX-40*clamp(lt/1.0); z0,z1,fx,fy=1.0,1.12,0.5,0.62
        h=hand('tv_s0',T['x'],GY,TS,1,T['P']); post.append(('remote',h[0],h[1]))
    elif li==16:
        fz=ST.L[15]+1.0; S.update(P=R.walk(fz,0.8),x=LX-40)
        n=sum(lt>=h for h in(0.7,1.3,1.9)); near=min((abs(lt-h) for h in(0.7,1.3,1.9))); k=clamp(1-near/0.28)
        T.update(x=lerp(TX+30,LX-250,sm(k)),P=dict(R.idle(t),rsh=lerp(-30,95,sm(k)),rel=lerp(-60,0,k),lean=10*k,lsh=-40)); T['glow']=0.4+0.5*k; Tfront=True; S['x']+=14*n+ (10*math.sin(t*60) if near<0.15 else 0); S['rot']=-3*n
        if k>0.1: speedlines(im,t,T['x'],GY-350,n=10,a=110)
        kid=('bed','shock'); fx,fy=0.5,0.62
    elif li==18:
        S['P']=dict(R.idle(t),lean=8,head=6); mx,my=LX-40,GY-560
        for q in range(4): post.append(('ringw',lerp(mx,mx-300,clamp((lt-0.1-q*0.2)/0.7)),my+60,clamp((lt-0.1-q*0.2)/0.8),420))
        e=clamp((lt-0.35)/0.75)
        if lt<0.35: T['P']=dict(R.idle(t),lsh=-80,rsh=80,lean=-6)
        elif lt<1.1: T.update(x=lerp(TX,110,e*e),base=GY-330*math.sin(math.pi*e*0.62),rot=80*e,P=dict(R.idle(t),lsh=-120,rsh=120)); speedlines(im,t,T['x'],GY-400,n=18,a=150)
        else: u=lt-1.1; T.update(x=300,base=lerp(TL-300,TL,sm(clamp((u-0.4)/0.6))),rot=80,P=dict(R.idle(t),lsh=-100,rsh=100)); pre.append(('crack',70,1200,clamp(u/0.3))); post.append(('debris',90,1200,clamp(u/1.2),18,26,(210,200,220))); 
        if lt>2.0: post.append(('dizzy',150,GY-250,lt))
        kid=('bed','shock'); fx,fy=0.42,0.62
    elif li==19:
        e=clamp((lt-1.0)/1.2)
        if lt<1.0: T.update(x=lerp(150,300,sm(clamp(lt/0.6))),P=dict(R.idle(t),rsh=92),glow=0.6); a0=hand('tv_s0',T['x'],GY,TS,1,T['P']); g=sm(clamp((lt-0.3)/0.5)); post.append(('arm',a0[0],a0[1],lerp(a0[0],LX-60,g),GY-360,0,1.0)); S['P']=dict(R.idle(t),lsh=-60,rsh=60)
        else:
            q=e*e; T.update(x=lerp(300,240,q)+120*math.sin(q*7)*(1-q),base=lerp(GY,1200,q)-200*math.sin(math.pi*q),s=lerp(TS,0.08,q),rot=300*q); S.update(x=lerp(LX,240,q),base=lerp(GY,1200,q)-320*math.sin(math.pi*q),s=lerp(LS,0.08,q),rot=420*q,P=dict(R.idle(t),lsh=-120,rsh=120))
            speedlines(im,t,240,1115,n=20,a=140); halo(im,240,1115,240,(190,225,255),200)
            if e>=1: showT=showS=False; stars_burst(im,240,1115,clamp((lt-2.2)/0.7),n=12,col=(190,225,255))
        kid=('bed','shock'); z0,z1,fx,fy=1.0,1.16,0.36,0.62
    elif li==21:
        p=sm(clamp((lt-0.2)/1.0)); S.update(x=lerp(240,600,p),base=lerp(1200,GY,p)-240*math.sin(math.pi*p),s=lerp(0.1,LS,p),face=1 if lt<1.5 else -1,P=dict(R.idle(t),rsh=92,rel=30))
        h=hand('silbon',S['x'],S['base'],S['s'],S['face'],S['P']); post.append(('cake',h[0],h[1]-14,S['s']*0.9))
        if lt>1.3: e=clamp((lt-1.3)/0.7); T.update(x=lerp(240,190,e),base=lerp(1200,GY,e)-160*math.sin(math.pi*e),s=lerp(0.1,TS,e),rot=360*(1-e),P=dict(R.idle(t),head=10*math.sin(t*5))); post.append(('dizzy',190,GY-630*TS-30,lt)) if e>=1 else None
        else: showT=False
        kid=('bed','calm' if lt>1.2 else 'shock'); z0,z1,fx,fy=1.0,1.14,0.55,0.62; halo(im,240,1115,220,(190,225,255),160)
    elif li==22:
        p=sm(clamp((lt-0.5)/1.7)); T.update(s=lerp(TS,1.24,p)*(1+0.03*math.sin(t*30)*(p<1)),x=lerp(200,280,p),glow=0.5+0.5*p,P=dict(R.idle(t),lsh=-60*p-6,lel=-50*p,rsh=60*p+6,rel=50*p)); aura(im,T['x'],GY-430,int(200+200*p),t,(140,200,255),k=0.5+0.5*p)
        S.update(x=720,P=dict(R.idle(t),head=-8*p)); shk=int(9*p); z0,z1,fx,fy=1.0,1.04,0.4,0.6; kid=('bed','shock'); dark=0.18 if int(t*10)%4==0 else 0
        pre.append(('gcrack',280,GY,clamp((lt-0.8)/1.5)*0.7,22))
    elif li==23:
        T.update(s=1.24,x=280,glow=0.8); u=lt-0.9
        T['P']=dict(R.idle(t),rhip=70*sm(clamp(lt/0.7)),rkn=-70*sm(clamp(lt/0.7)),lean=-5) if lt<0.9 else dict(R.idle(t),lean=6)
        S.update(x=720,P=R.idle(t))
        if u>0:
            pre.append(('gcrack',400,GY+10,clamp(u/0.4)*1.4,23)); post.append(('ring',400,GY,clamp(u/0.7),900)); post.append(('debris',400,GY,clamp(u/1.3),23,34,(150,100,70))); shk=16 if u<0.9 else 4
            j=math.sin(math.pi*clamp(u/0.9)); S.update(base=GY-230*j,rot=-10*j,P=dict(R.idle(t),lsh=-110*j,rsh=110*j)); 
        kid=('jump',-120*abs(math.sin(math.pi*clamp(u/0.8)*1.0)) if u>0 else 0); fx,fy=0.45,0.62
    elif li==24:
        S.update(x=700,bag=False)
        if lt<1.3:
            w=lt/1.3; ang=lt*lt*700; S['P']=dict(R.idle(t),rsh=170,rel=0,lean=-6*w); h=hand('silbon',700,GY,LS,-1,S['P']); th=math.radians(ang); sx,sy=h[0]+math.cos(th)*70,h[1]+math.sin(th)*50; dd=ImageDraw.Draw(im,'RGBA')
            for q in range(4): dd.arc([h[0]-170+q*14,h[1]-150+q*14,h[0]+170-q*14,h[1]+150-q*14],ang-200,ang-20,fill=(255,235,190,int(200*w)),width=10)
            post.append(('sack',sx,sy,0.85,0,0.0,math.degrees(-th)+90)); T.update(s=1.24,x=290,glow=1.0,P=dict(R.idle(t),rsh=100+30*math.sin(t*20),lsh=-100)); aura(im,290,GY-430,390,t,(140,200,255),k=1.0)
        else:
            u=lt-1.3; S['P']=dict(R.idle(t),rsh=lerp(110,60,sm(clamp(u/0.6))),lean=14*(1-clamp((u-0.8)/0.6))); h=hand('silbon',700,GY,LS,-1,S['P']); post.append(('sack',h[0],h[1],0.95,0,0.0,lerp(-95,0,sm(clamp((u-0.3)/0.7)))))
            e=clamp(u/0.9); T.update(s=lerp(1.24,TS,e),x=lerp(290,330,e),base=lerp(GY,TL,e)-420*math.sin(math.pi*e),rot=-280*e if e<1 else 80,P=dict(R.idle(t),lsh=-120,rsh=120),glow=1-e,m=None if e<1 else 'off')
            if e<1: speedlines(im,t,T['x'],T['base']-300,n=20,a=150)
            else: post.append(('debris',150,GY,clamp((u-0.9)/1.0),25,26,(150,170,210))); pre.append(('gcrack',180,GY,clamp((u-0.9)/0.3),26)); shk=16 if u<1.2 else 0
            post.append(('ring',360,GY-560,clamp(u/0.7),1000)); post.append(('stars',360,GY-560,clamp(u/0.9),16)); post.append(('debris',360,GY-560,clamp(u/1.3),24,36,(200,215,240)))
        kid=('bed','shock'); fx,fy=0.45,0.6
    elif li in(25,26,27,28):
        T.update(x=330,base=TL,rot=80,m='off'); kid=('bed','scared' if li<28 else 'calm')
        if li==25: S['P']=R.idle(t); post.append(('smoke',110,GY-150,lt)); z0,z1,fx,fy=1.18,1.0,0.3,0.64
        if li==26: p=sm(clamp(lt/0.9)); S.update(x=lerp(LX,680,p),bag=False,P=R.walk(t,0.8) if p<1 else dict(R.idle(t),rsh=30,rel=30,lean=8)); post.append(('sack',S['x']-130,GY-200,0.8,1,0.0,0)); z0,z1,fx,fy=1.0,1.18,0.45,0.62
        if li in(27,28):
            S.update(x=680,bag=False); post.append(('sack',550,GY-200,0.8,1,0.0,0))
            if li==27:
                S['P']=dict(R.idle(t),rsh=60+40*abs(math.sin(lt*2.2)),rel=30)
                for k,(tx,ty,an) in enumerate(((330,GY-600,-0.9),(250,GY-480,0.7),(420,GY-690,0.1))):
                    e=clamp((lt-0.3-k*0.8)/0.6)
                    if e>0: ee=sm(e); post.append(('bone',lerp(550,tx,ee),lerp(GY-190,ty,ee)-100*math.sin(math.pi*ee)+8*math.sin(t*3+k),an+ (1-ee)*5,58,16))
                z0,z1,fx,fy=1.0,1.16,0.42,0.6
            else:
                S['P']=dict(R.idle(t),rsh=100+14*math.sin(lt*12),rel=20,lsh=-60)
                n=min(5,int(lt/0.42)); parts=((-60,20,-0.9),(60,20,0.9+math.pi),(-110,-70,-2.2),(110,-70,-0.94),(0,40,0))
                for k in range(5):
                    e=sm(clamp((lt-k*0.42)/0.35)); px,py,an=parts[k]; post.append(('bone',lerp(180+k*110,300+px,e),lerp(GY-760+40*(k%2),GY-610+py,e),lerp(an+3,an,e),56,15))
                    if 0<lt-k*0.42-0.35<0.35: post.append(('stars',300+px,GY-610+py,(lt-k*0.42-0.35)/0.35,6))
                z0,z1,fx,fy=1.05,1.25,0.32,0.58
    elif li==30:
        p=sm(clamp(lt/0.8)); T.update(rot=lerp(80,0,p),x=lerp(330,TX,p),m='bone',base=lerp(TL,GY,p),P=dict(R.idle(t),lsh=-60*p*abs(math.sin(lt*5)),rsh=60*p*abs(math.sin(lt*5)))); T['base']-=40*abs(math.sin(lt*6)) if p>=1 else 0
        S.update(x=620,P=dict(R.idle(t),head=8*math.sin(lt*4))); kid=('bed','calm'); post.append(('hearts',TX,GY-560,lt,4)); z0,z1,fx,fy=1.0,1.14,0.4,0.62
    elif li==32:
        T.update(x=300,m='bone',show=True); S.update(x=650,P=dict(R.idle(t),rsh=60,rel=100+20*math.sin(t*7),head=5*math.sin(t*3))); kid=('sit',470); post.append(('cake',470,GY-40,0.72)); post.append(('hearts',470,GY-330,lt,4)); z0,z1,fx,fy=1.0,1.16,0.45,0.64
    elif li==33:
        T.update(x=300,m='bone',show=True); p=sm(clamp((lt-1.2)/1.4)); S.update(x=lerp(610,560,p),face=1 if lt<1.6 else -1,P=dict(R.idle(t),rsh=60*(1-p),rel=30*(1-p),head=-6)); kid=('bed','sleep'); post.append(('notes',S['x'],GY-560,S['x']+190,GY-820,lt,3)); z0,z1,fx,fy=1.0,1.14,0.62,0.62
    elif li==35:
        showS=False; T.update(x=300,m='bone',show=True); kid=('bed','sleep'); post.append(('notes',150,760,300,600,lt,2)); z0,z1,fx,fy=1.16,1.0,0.6,0.62
    # ---- draw
    for p in pre:
        if p[0]=='sil': silb(im,p[1],p[2],t,p[3],dict(R.idle(t)),face=1,sil=p[4])
        elif p[0]=='eye': halo(im,p[1],p[2],26,(255,50,40),255); dd=ImageDraw.Draw(im,'RGBA'); dd.ellipse([p[1]-8,p[2]-8,p[1]+8,p[2]+8],fill=(255,120,90,255))
        elif p[0]=='crack': wallcrack(im,p[1],p[2],p[3])
        elif p[0]=='gcrack': ground_crack(im,p[1],p[2],p[3],seed=p[4],col=(50,28,20))
    if kid:
        if kid[0]=='bed': Jj.bedkid(im,t,e=kid[1],sleep=kid[1]=='sleep')
        elif kid[0]=='run': RD.place(im,shade(R.render('kid',R.run(t),t)),kid[1],GY-10,0.52,face=1)
        elif kid[0]=='jump': you(im,830,1490,0.5,t,e='shock',dy=kid[1]); dd=ImageDraw.Draw(im,'RGBA'); dd.rounded_rectangle([690,1360+kid[1]*0.4,1045,1560],24,fill=(90,130,210,255),outline=(30,40,80,255),width=6)
        elif kid[0]=='sit': put(im,KIDS('calm'),kid[1],GY-76,0.46,dy=-6*abs(math.sin(t*4)))
    if showT and not Tfront: tvman(im,t=t,**T)
    if kid=='dangle': h=hand('tv_s0',T['x'],GY,TS,1,T['P']); put(im,KIDS('shock'),h[0],h[1]-18,0.5,rot=180+7*math.sin(t*4),shadow=False); ImageDraw.Draw(im,'RGBA').ellipse([h[0]-24,h[1]-14,h[0]+24,h[1]+18],fill=(190,214,255,255),outline=(16,14,30,255),width=5)
    if showS and S['a']>0: silb(im,t=t,**S)
    if showT and Tfront: tvman(im,t=t,**T)
    for p in post:
        n=p[0]
        if n=='arm': longarm(im,p[1],p[2],p[3],p[4],t,p[5],p[6])
        elif n=='notes': notes(im,p[1],p[2],p[3],p[4],p[5],n=p[6])
        elif n=='tap':
            k=abs(math.sin((p[3]-1.0)*8)) if p[3]<1.9 else 1; dd=ImageDraw.Draw(im,'RGBA'); x,y=p[1]-10,p[2]-26*k
            for c,w in(((16,14,30,255),24),((240,236,222,255),14)): dd.line([(x-110,y+70),(x-50,y-20),(x,y)],fill=c,width=w,joint='curve')
        elif n=='sack': sackS(im,p[1],p[2],p[3],p[4],p[5],p[6])
        elif n=='bolt': bolt(im,p[1],p[2],p[3],p[4],t,p[5]); 
        elif n=='q': dd=ImageDraw.Draw(im,'RGBA'); dd.text((p[1],p[2]+8*math.sin(t*6)),"?",font=A(110),fill=(255,214,60),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
        elif n=='ring': shock_ring(im,p[1],p[2],p[3],rmax=p[4])
        elif n=='ringw': shock_ring(im,p[1],p[2],p[3],col=(170,235,255),rmax=p[4])
        elif n=='debris': debris(im,p[1],p[2],p[3],seed=p[4],n=p[5],col=p[6]) if p[3]<1 else None
        elif n=='stars': stars_burst(im,p[1],p[2],p[3],n=p[4])
        elif n=='dizzy': dizzy(im,p[1],p[2],p[3])
        elif n=='bone': bone(ImageDraw.Draw(im,'RGBA'),p[1],p[2],p[3],p[4],p[5])
        elif n=='cake': cake(im,p[1],p[2],p[3])
        elif n=='hearts': hearts(im,p[1],p[2],p[3],p[4])
        elif n=='smoke':
            dd=ImageDraw.Draw(im,'RGBA')
            for q in range(6): e=((p[3]*0.5+q/6)%1); r=14+40*e; x=p[1]+20*math.sin(e*7+q); y=p[2]-e*330; dd.ellipse([x-r,y-r,x+r,y+r],fill=(150,155,175,int(130*(1-e))))
        elif n=='remote': dd=ImageDraw.Draw(im,'RGBA'); x,y=p[1],p[2]; dd.rounded_rectangle([x-20,y-74,x+20,y+18],8,fill=(30,30,40,255),outline=(230,230,240,255),width=4); dd.ellipse([x-9,y-62,x+9,y-44],fill=(255,70,70,255))
    im.paste(BOT(),(0,H-70))
    if dark>0: im=TNT(im,(8,10,34),dark)
    if li==9:   # keep the eyes burning through the dark
        for p in pre:
            if p[0]=='eye': halo(im,p[1],p[2],30,(255,50,40),255); ImageDraw.Draw(im,'RGBA').ellipse([p[1]-8,p[2]-8,p[1]+8,p[2]+8],fill=(255,150,110,255))
    if li in(15,16) and (li==16 or lt>1.0):
        g=im.convert('L').convert('RGBA'); g=Image.blend(im,g,0.7); m=Image.new('L',(W,H),255); ImageDraw.Draw(m).ellipse([T['x']-190,GY-640,T['x']+190,GY+60],fill=0); m=m.filter(ImageFilter.GaussianBlur(26)); im.paste(g,(0,0),m); pauseicon(im,860,760,1.0)
    if hs: z0=z1=punch(lt0,hs,0.12)
    frm=cam(im,lt,ld,z0,z1,fx,fy,shake=shk,sd=li)
    hp={14:(TX,GY-400),16:(LX-110,GY-420),18:(110,1200),23:(400,GY),24:(370,GY-600)}
    for h in hs: frm=hit(frm,lt0,h,*hp[li],seed=li+int(h*10),big=1.9 if li==24 else 0.9)
    if li==0: frm=sticker(frm,"KZZT!",300,900,lt0-0.2,seed=30,col=(170,220,255),size=0.7)
    if li==9: frm=sticker(frm,"TAP TAP",620,800,lt0-1.0,seed=9,col=(255,236,200),size=0.7)
    if li==13: frm=sticker(frm,"GULP!",820,760,lt0-1.35,seed=13,col=(255,214,60),size=0.75)
    if li==14: frm=sticker(frm,"BZZAAP!",480,790,lt0-0.75,seed=14,col=(170,220,255),size=0.9)
    if li==16: combo(frm,3,lt0-2.2,y=800)
    if li==18: frm=sticker(frm,"FWEEEE!",850,790,lt0-0.1,seed=18,col=(170,235,255),size=0.7); frm=sticker(frm,"CRASH!",460,800,lt0-1.45,seed=19,col=(255,214,60),size=0.75)
    if li==19: frm=sticker(frm,"SHLOOP!",700,810,lt0-1.6,seed=20,col=(190,225,255),size=0.8)
    if li==23: frm=sticker(frm,"BOOM!",850,790,lt0-0.95,seed=15,col=(255,214,60),size=0.7)
    if li==24: frm=sticker(frm,"KLONK!",850,790,lt0-1.35,seed=17,col=(255,236,170),size=0.72)
    return frm
def wallcrack(im,x,y,k,seed=3):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for q in range(8):
        ang=r.uniform(0,6.28); L=k*r.uniform(90,200); pts=[(x,y)]
        for s in range(4): pts.append((pts[-1][0]+math.cos(ang+r.uniform(-.5,.5))*L/4,pts[-1][1]+math.sin(ang+r.uniform(-.5,.5))*L/4))
        d.line(pts,fill=(20,16,34,255),width=7)
def hearts(im,x,y,lt,n=4):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*0.6+q/n)%1); hx=x+(q-n/2)*50+20*math.sin(lt*3+q); hy=y-e*220; s=18+10*e; a=int(255*math.sin(math.pi*e))
        d.ellipse([hx-s,hy-s,hx,hy],fill=(255,90,120,a)); d.ellipse([hx,hy-s,hx+s,hy],fill=(255,90,120,a)); d.polygon([(hx-s,hy-s/2),(hx+s,hy-s/2),(hx,hy+s)],fill=(255,90,120,a))
def _hill():
    im=vgrad(W,H,(8,12,40),(60,84,150)).convert('RGBA'); d=ImageDraw.Draw(im,'RGBA'); r=random.Random(12)
    for _ in range(110): x,y,q=r.uniform(0,W),r.uniform(0,900),r.uniform(1,3); d.ellipse([x-q,y-q,x+q,y+q],fill=(255,255,255,int(r.uniform(80,230))))
    halo(im,760,640,170,(220,230,255),150); d.ellipse([670,550,850,730],fill=(246,248,255,255)); d.ellipse([710,590,750,626],fill=(220,228,244,255)); d.ellipse([780,650,806,674],fill=(220,228,244,255))
    d.ellipse([-300,900,900,1700],fill=(120,140,196,255)); d.ellipse([300,960,1500,1800],fill=(150,170,220,255))
    d.polygon([(0,1180),(400,1120),(W,1200),(W,H),(0,H)],fill=(214,226,250,255))
    d.polygon([(560,1165),(600,1165),(820,H),(300,H)],fill=(180,196,234,255))
    for x,h,b in((60,300,1240),(170,240,1220),(930,320,1260),(1030,260,1230)):
        d.rectangle([x-9,b-40,x+9,b+20],fill=(50,40,50,255))
        for k in range(3): w=90-k*22; y=b-30-k*h*0.26; d.polygon([(x-w,y),(x+w,y),(x,y-h*0.42)],fill=(40,70,90,255)); d.polygon([(x-w*0.42,y-h*0.24),(x+w*0.42,y-h*0.24),(x,y-h*0.42)],fill=(236,242,255,255))
    return im
def hillinsert(li,lt,ld,t):
    im=S_('hillAC',_hill).copy(); e=clamp(lt/ld)
    if li==5: s=0.22; b=1215; v=1.0; silb(im,580,b,t,s,R.walk(t),face=1); notes(im,600,1040,940,780,lt,n=6,s=1.4); notes(im,560,1040,160,780,lt+0.4,n=6,s=1.4)
    elif li==6:
        k=min(3,int(lt/(ld/4))); s,b,v=((0.30,1260,0.7),(0.5,1390,0.45),(0.85,1640,0.2),(1.9,2560,0.0))[k]; u=(lt-k*ld/4)
        silb(im,560,b+(20*math.exp(-u*14)),t,s*(1+0.05*u),R.idle(t),face=1,sil=0.25); 
        if k<3: notes(im,600,b-s*640,860,b-s*640-200,lt,n=3-k,s=1.2-0.3*k)
    else: s=lerp(0.4,0.12,sm(e)); b=lerp(1330,1180,sm(e)); v=0.35+0.65*sm(e); silb(im,lerp(560,582,e),b,t,s,R.walk(t,0.9),face=1); notes(im,590,b-s*650,940,760,lt,n=int(2+4*e),s=0.8+0.6*e); notes(im,560,b-s*650,160,780,lt+0.4,n=int(1+4*e),s=0.8+0.6*e)
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(5)
    for q in range(60): z=r.uniform(3,8); x=(r.uniform(0,W)+30*math.sin(t*0.9+q))%W; y=(r.uniform(0,H)+t*r.uniform(90,200))%H; d.ellipse([x-z,y-z,x+z,y+z],fill=(255,255,255,200))
    meter(im,540,400,v,t,1.15)
    f=cam(im,lt,ld,1.0,1.06,0.5,0.55) if li!=6 else im.convert('RGB')
    if li==6 and u<0.1 and k>0: f=flash(f,0.35*(1-u/0.1))
    return f
def overlay(li,lt,ld,t,frm,full):
    if 12<=li<=24 and not full:
        hl,hr,dl,dr=hp_from(HP,li,max(0,lt-{14:0.7,16:0.7,18:1.1,23:0.9,24:1.3}.get(li,0)),ld); hpbar(frm,hl,hr,"STATIC MAN","EL SILBON",dl,dr)
    pills={12:("VOLT BLAST",(170,40,40)),13:("BOTTOMLESS BAG",(60,110,200)),14:("RETURN TO SENDER",(60,110,200)),15:("REMOTE CONTROL",(170,40,40)),18:("HURRICANE TUNE",(60,110,200)),19:("CHANNEL HOP",(170,40,40)),22:("BIG SCREEN MODE",(170,40,40)),23:("SURROUND SOUND",(170,40,40)),24:("BONE BASHER",(60,110,200))}
    if li in pills and not full: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
    v={4:lambda:0.85,7:lambda:lerp(0.75,0.4,clamp(lt/ld)),8:lambda:lerp(0.4,0.1,clamp(lt/ld)),9:lambda:0.1*(1-clamp(lt/0.4)),35:lambda:1.0}.get(li)
    if v: meter(frm,540,370,v(),t)
SFX=[(0,0.0,'glitchs',1.0),(0,0.3,'sizzle',.9),(0,0.4,'riser',.6),(0,1.6,'heart',.8),(1,0.0,'whoosh2',1.0),(1,0.1,'boomS',1.0),(1,0.8,'boomS',.6),(1,1.5,'boomS',.6),(1,2.2,'boomS',.7),(1,0.3,'sizzle',.5),
 (2,0.0,'boom',1.1),(2,0.1,'glitchs',1.0),(2,1.3,'growl',.8),(3,0.1,'heart',.8),(3,0.9,'heart',.8),(3,1.6,'heart',.8),(4,0.2,'sizzle',.3),(4,0.7,'whis',.7),(5,0.0,'whis',1.1),(5,2.4,'pop',.4),
 (6,0.0,'whisb',.5),(6,0.87,'whisb',.25),(6,1.75,'whisb',.1),(6,2.62,'boom',1.2),(7,0.1,'whis',.3),(7,0.3,'heart',.7),(7,1.4,'heart',.8),(8,0.0,'whis',.1),(8,0.1,'glitchs',.5),(8,0.5,'heart',.9),(8,0.9,'womp',.5),(8,1.4,'heart',1.0),
 (9,0.2,'heart',1.0),(9,1.0,'pop',.8),(9,1.35,'pop',.8),(9,1.9,'riser',.8),(10,0.0,'boom',1.3),(10,0.1,'shimmer',.7),(10,0.4,'whisb',.5),(11,0.2,'boomS',.6),(11,0.9,'boomS',.6),(11,1.6,'riser',.7),(11,2.4,'heart',.8),
 (12,0.0,'riser',.6),(12,0.3,'sizzle',.8),(12,1.0,'boom',1.1),(12,1.0,'sizzle',1.1),(12,1.4,'crack',.7),(13,0.0,'sizzle',.8),(13,0.4,'whoosh2',.9),(13,1.35,'pop',1.2),(13,1.6,'womp',.6),
 (14,0.0,'whoosh2',1.0),(14,0.7,'boom',1.3),(14,0.72,'crack',1.0),(14,0.8,'sizzle',1.0),(15,0.5,'whoosh',.5),(15,1.0,'beep',1.1),(15,1.05,'womp',.6),(16,0.7,'boomS',1.1),(16,0.72,'clap',1.0),(16,1.42,'boomS',1.1),(16,1.44,'clap',1.0),(16,2.2,'boom',1.1),(16,2.22,'crack',.8),
 (17,0.2,'heart',.9),(17,0.8,'riser',.5),(17,1.2,'whisb',1.2),(17,1.2,'crack',1.0),(18,0.05,'whisb',1.3),(18,0.3,'whoosh2',1.0),(18,1.1,'boom',1.3),(18,1.12,'crack',1.1),(18,2.4,'womp',.6),
 (19,0.3,'whoosh',.8),(19,0.7,'boomS',.8),(19,1.0,'whoosh2',1.1),(19,1.2,'riser',.8),(19,2.2,'pop',1.1),(19,2.25,'glitchs',.7),(20,0.0,'glitchs',.7),(20,0.4,'bell',.5),(20,1.3,'glitchs',.7),(20,1.6,'boomS',.8),(20,1.9,'clap',.9),(20,2.6,'glitchs',.7),(20,3.0,'splash',.5),
 (21,0.2,'whoosh',.8),(21,1.2,'boomS',.7),(21,1.3,'whoosh',.5),(21,1.6,'shimmer',.7),(21,2.0,'boomS',.8),(21,2.3,'womp',.6),(22,0.2,'growl',1.0),(22,0.5,'riser',1.0),(22,0.8,'rumble',1.0),(22,1.6,'sizzle',.8),(23,0.2,'growl',.9),(23,0.9,'boom',1.5),(23,0.92,'rumble',1.1),(23,1.0,'crack',.9),(23,2.0,'boomS',.6),
 (24,0.1,'whoosh',.8),(24,0.6,'whoosh',.9),(24,0.95,'whoosh2',1.0),(24,1.3,'boom',1.6),(24,1.32,'crack',1.2),(24,1.35,'clink',1.0),(24,2.75,'boom',1.0),(25,0.2,'glitchs',.6),(25,0.8,'womp',.8),(26,0.3,'boomS',.5),(26,0.8,'boomS',.5),(26,1.4,'heart',.9),
 (27,0.3,'whoosh',.5),(27,0.8,'clink',.7),(27,1.1,'whoosh',.5),(27,1.6,'clink',.7),(27,2.2,'clink',.7),(28,0.35,'clink',.9),(28,0.77,'clink',.9),(28,1.19,'clink',.9),(28,1.61,'clink',.9),(28,2.03,'clink',1.0),
 (29,0.0,'shimmer',1.0),(29,0.3,'bell',.6),(29,1.5,'pop',.9),(29,1.55,'shimmer',.7),(30,0.2,'whoosh',.4),(30,0.9,'pop',.7),(30,1.5,'pop',.7),(30,2.1,'pop',.7),(31,0.0,'glitchs',.4),(31,0.8,'shimmer',.9),(31,1.2,'bell',.4),
 (32,0.4,'pop',.5),(32,1.4,'shimmer',.4),(33,0.2,'lull',.6),(34,0.0,'whis',.3),(34,1.7,'whis',.75),(35,0.4,'whis',.35),(35,0.6,'bell',.25)]
ST=S7(LINES,SHOTS,scene,overlay,SFX,intro,IL,seed=733,
      Y={'KID','KID.',"KID'S",'SAFE','SAVIOUR...','CAKE.','AERIAL.','SHOW!','GOODNIGHT.','BEHIND','STOPS.','ONCE.'},
      R={'STATIC','MAN','MAN.','NIGHTMARE...','BUZZING','ARMS','FURIOUS.','STOMPS.','GROWS!','PAUSE.','VOLTS!'},
      B={'EL','SILBON','SILBON.','WHISTLE','WHISTLE.','SACK','SACK.','SACK...'},minD=MIN,intro_caps=INTRO_CAPS,fade=0.01)
# snappier reading pace (retention): shorter holds than eng7's default
ST.D=[max(0.25*G6.words(x)+0.8,MIN.get(i,0)*0.93,2.0) for i,(m,x) in enumerate(LINES)]
ST.L=[]; _c=IL
for _d in ST.D: ST.L.append(_c); _c+=_d
ST.END=_c+1.4
if __name__=='__main__':
    print(round(ST.END,1),[round(x,1) for x in ST.L])
