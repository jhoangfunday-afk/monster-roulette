import math, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from engine import *
SPR={}
def spr(key,fn):
    if key not in SPR: SPR[key]=fn()
    return SPR[key]
_sc={}
def scaled(key,im,s,flip=False):
    k=(key,round(s,2),flip)
    if k not in _sc:
        i=im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
        _sc[k]=i.resize((max(1,int(i.width*round(s,2))),max(1,int(i.height*round(s,2)))),Image.LANCZOS)
    return _sc[k]
def kidS(e): return spr('kid'+e,lambda:kid(e))
GRAN=lambda:spr('gran',grandma)
HUT0=lambda:spr('hut0',lambda:hut(0)); HUT1=lambda:spr('hut1',lambda:hut(1)); HUTO=lambda:spr('huto',lambda:hut(0,True)); HUTO1=lambda:spr('huto1',lambda:hut(1,True))
SH0=lambda:spr('sh0',lambda:shuck(0)); SH1=lambda:spr('sh1',lambda:shuck(1))
def draw_kid(im,x,gy,s,e,t,tremble=0,tilt=0,walk=False):
    k=kidS(e); bob=math.sin(t*3)*4
    if walk: bob=-abs(math.sin(t*9))*22
    dx=math.sin(t*50)*tremble
    sp=scaled('k'+e,k,s); 
    if tilt: sp=sp.rotate(tilt,expand=True,resample=Image.BICUBIC)
    shadow_ell(im,x,gy,sp.width*0.7); im.alpha_composite(sp,(int(x-sp.width/2+dx),int(gy-sp.height+bob)))
def draw_gran(im,x,gy,s,t,walk=False):
    sp=scaled('g',GRAN(),s); bob=-abs(math.sin(t*6))*14 if walk else math.sin(t*2)*3
    shadow_ell(im,x,gy,sp.width*0.7); im.alpha_composite(sp,(int(x-sp.width/2),int(gy-sp.height+bob)))
def draw_hut(im,x,gy,s,t,rot=0,openm=False,legsfast=1.0,dy=0,sx=1):
    ph=int(t*3.2*legsfast)%2; base=(HUTO1() if ph else HUTO()) if openm else (HUT1() if ph else HUT0())
    sp=scaled(('h',openm,ph),base,s)
    bob=abs(math.sin(t*3.2*legsfast*math.pi/1.0*0.5))*-24*s
    if rot: sp=sp.rotate(rot,expand=True,resample=Image.BICUBIC,center=(sp.width/2,sp.height*0.9))
    shadow_ell(im,x,gy,sp.width*0.9,100)
    im.alpha_composite(sp,(int(x-sp.width/2),int(gy-sp.height*0.9+bob+dy)))
def ghostify(sp,a=0.8):
    arr=np.asarray(sp).copy(); al=arr[...,3].astype('float32')
    arr[...,0]=90; arr[...,1]=165; arr[...,2]=255; arr[...,3]=(al*a).astype('uint8'); return Image.fromarray(arr,'RGBA')
def draw_shuck(im,x,gy,s,t,rot=0,flip=True,dy=0,glow=True,ghost=0,alpha=1.0):
    ph=int(t*7)%2; base=SH1() if ph else SH0(); sp=scaled(('s',ph),base,s,flip)
    gcol=(255,40,30)
    if ghost:
        k=('gs',ph,round(s,2),flip); 
        if k not in _sc: _sc[k]=ghostify(sp,0.8 if ghost==1 else 0.55)
        sp=_sc[k]; gcol=(120,210,255)
    if alpha<1: sp=sp.copy(); sp.putalpha(sp.getchannel('A').point(lambda v:int(v*alpha)))
    if rot: sp=sp.rotate(rot,expand=True,resample=Image.BICUBIC)
    if not ghost: shadow_ell(im,x,gy,sp.width*0.8,120)
    X=int(x-sp.width/2); Y=int(gy-sp.height+dy); 
    if glow:
        ex=X+(0.1*sp.width if flip else 0.9*sp.width); ey=Y+sp.height*0.3
        g=scaled(('rg',gcol),glow_img(300,gcol,22,255),s*1.6)
        if alpha<1: g=g.copy(); g.putalpha(g.getchannel('A').point(lambda v:int(v*alpha)))
        im.alpha_composite(g,(int(ex-g.width/2),int(ey-g.height/2)))
    im.alpha_composite(sp,(X,Y))
def skullS():
    def f():
        q=SS(110,130); q.rr([46,60,64,130],6,(120,90,60),None); q.ell([10,0,100,86],(236,232,214)); q.rr([30,70,80,100],8,(236,232,214))
        for sx in (34,66): q.ell([sx-13,30,sx+13,62],(10,30,10),None); q.ell([sx-7,38,sx+7,54],(120,255,120),None)
        for k in range(4): q.line([(34+k*14,84),(34+k*14,100)],(60,50,40),3)
        return q.out()
    return spr('skull',f)
def draw_skull(im,x,y,s=1.0,rot=0,glow=True,stake=True,alpha=1.0):
    sk=skullS() if stake else skullS().crop((0,0,110,100))
    sp=scaled(('sk',stake),sk,s)
    if rot: sp=sp.rotate(rot,expand=True,resample=Image.BICUBIC)
    if alpha<1: sp=sp.copy(); sp.putalpha(sp.getchannel('A').point(lambda v:int(v*alpha)))
    if glow:
        g=scaled('skg',glow_img(200,(110,255,110),16,160),s*1.2); im.alpha_composite(g,(int(x-g.width/2),int(y-g.height/2)))
    im.alpha_composite(sp,(int(x-sp.width/2),int(y-sp.height/2)))
def ring(frm,cx,cy,e,col=(255,255,255)):
    d=ImageDraw.Draw(frm,'RGBA'); r=40+e*700; a=int(220*(1-e)); d.ellipse([cx-r,cy-r*0.28,cx+r,cy+r*0.28],outline=col+(a,),width=14)
def hands(im,cx,cy,mins,hrs,red=0):
    d=ImageDraw.Draw(im)
    def h(a,l,w,c): r=math.radians(a-90); d.line([(cx,cy),(cx+math.cos(r)*l,cy+math.sin(r)*l)],fill=c,width=w)
    h(hrs,38,9,(40,30,30)); h(mins,56,6,(200,40,40) if red else (40,30,30)); d.ellipse([cx-8,cy-8,cx+8,cy+8],fill=(40,30,30))
# ------------ captions timeline (absolute seconds) --------
CAPS=[
 (12.3,14.3,"STAYING AT *GRANDMA'S* HOUSE"),(14.3,16.3,"SHE HAS ONE ^RULE"),(16.3,18.0,"NEVER OPEN THE *DOOR*"),
 (18.3,20.3,"AFTER *MIDNIGHT*"),(20.3,22.4,"THE CLOCK HITS ^12"),
 (25.0,26.9,"^KNOCK KNOCK KNOCK"),(27.0,29.2,"'LET ME IN, *DEAR'*"),(29.2,31.3,"THAT'S NOT ^GRANDMA"),(31.3,33.0,"SHE'S *ASLEEP*"),
 (33.3,35.3,"A HOUSE ON ^CHICKEN LEGS"),(35.3,37.5,"BABA YAGA'S ^HUT"),(37.5,40.8,"IT CAN *SMELL* YOU"),
 (41.2,43.4,"DON'T ^LOOK AT IT"),(43.4,45.2,"ITS DOOR ^OPENS"),(45.4,47.0,"THEN SOMETHING *HOWLS*"),
 (47.2,48.2,"~BLACK SHUCK"),(48.2,50.4,"BABA YAGA RAISES A ^BONE FENCE"),(50.6,52.8,"THEN THROWS HER ^SKULLS"),(53.0,54.1,"HE GOES ~GHOST"),(54.2,55.4,"THEN HE ~HOWLS"),(55.4,57.6,"A ~GHOST PACK RISES"),(57.8,59.6,"THE HUT IS ^SURROUNDED"),(59.6,61.0,"IT FIGHTS FOR *YOU*"),
 (61.4,63.2,"MORNING *COMES*"),(63.2,65.3,"'YOU DIDN'T OPEN IT? *GOOD'*"),(66.1,68.1,"BUT HER ^SHADOW..."),(68.1,69.9,"HAS ^CHICKEN LEGS"),
]
SC_Y=1010
def story_frame(t):
    fl=0; hit=None; shake=0
    if t<12.0:
        from intro import intro_frame
        return intro_frame(t)
    # ---------------- A ext 12-18
    if t<18.0:
        u=t-12; im=bg_night_ext(True,True)
        if u<0.6: pass
        draw_gran(im,830,1780,0.95,t); draw_kid(im,590,1780,0.95,'calm' if t<16.3 else 'scared',t)
        particles(im,t,18,3,(255,235,170),(2,4),(10,30))
        frm=cam(im,u,6,1.0,1.18,0.5,0.75)
        if t>=16.3 and t<16.45: frm=flash(frm,0.5)
    # ---------------- B room 18-25
    elif t<25.0:
        u=t-18; lights=True
        if 22.0<u+18<22.7: lights=(int((u+18)*14)%2==0)
        if u+18>=22.7: lights=False
        im=bg_room(lights)
        mins=(58+2*sm(clamp(u/4.2)))*6 if u<4.4 else 360; hrs=(11.96)*30 if u<4.4 else 0
        hands(im,370,530,mins,hrs if u<4.4 else 360,red=u>4.2)
        gx=lerp(700,1350,sm(clamp((u-0.9)/2)))
        if gx<1300: draw_gran(im,gx,1740,0.95,t,walk=u>0.9)
        draw_kid(im,360,1740,0.95,'calm' if u<4.2 else 'scared',t,tremble=2 if u>4.2 else 0)
        frm=cam(im,u,7,1.0,1.1,0.45,0.7)
        if u>=4.2:
            frm=tint(frm,(10,10,60),0.15)
        pt=int((t)*10)
    # ---------------- C dark room knock 25-33
    elif t<33.0:
        u=t-25; im=bg_room(False)
        draw_kid(im,420,1740,1.05,'scared' if u<4 else 'shock',t,tremble=5)
        for k,kt in enumerate((0.0,0.8,1.6)):
            if 0<=u-kt<0.25: shake=26*(1-(u-kt)/0.25); fl=0.25*(1-(u-kt)/0.25)
        frm=cam(im,u,8,1.0,1.12,0.5,0.7,shake=0)
        if shake: frm=cam(im,u,8,1.0,1.12,0.5,0.7,shake=shake*4,sd=int(u*7))
        frm=flash(frm,fl)
        d=ImageDraw.Draw(frm)
        for k,kt in enumerate((0.0,0.8,1.6)):
            if 0.0<=u-kt<0.9:
                a=u-kt; s_=int(120*(1.25-0.25*sm(clamp(a/0.15)))); 
                if a<0.7: d.text((W/2+(k-1)*90,420+k*110),"KNOCK",font=font(s_),fill=(255,90,90),anchor='mm',stroke_width=10,stroke_fill=(0,0,0))
        if u>2.2: 
            # voice bubble
            pill(frm,W/2,300,"VOICE: 'Let me in, dear...'" if u<4.2 else "VOICE: 'LET ME IN'",(150,40,60),34)
    # ---------------- D ext hut approaching 33-41
    elif t<41.0:
        u=t-33; im=bg_night_ext(True,False)
        k=sm(clamp(u/7.5)); s=lerp(0.32,0.95,k); gy=lerp(1560,1930,k); 
        draw_hut(im,lerp(560,540,k),gy,s,t,legsfast=1.0+0.3*k)
        fog(im,1450,200,50,(150,170,220),8)
        step=(u*3.2)%1.0*1.0
        sh=18*k*math.exp(-((u*3.2)%1)*5) if u>1 else 0
        frm=cam(im,u,8,1.0,1.06,0.5,0.7,shake=sh*3,sd=int(u*3.2))
        frm=rays_fx(frm,540,1200,16,8,5)
    # ---------------- E window 41-47
    elif t<47.0:
        u=t-41; im=bg_room(False)
        # hut in window
        win=Image.new('RGBA',(W,H),(0,0,0,0)); 
        op=u>=2.4
        hs=scaled(('hw',op),HUTO() if op else HUT0(),0.8)
        loom=lerp(40,-10,sm(clamp(u/2.4)))
        win.alpha_composite(hs,(int(790-hs.width/2+math.sin(t*9)*4),int(180+loom)))
        mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).rectangle([620,300,960,760],fill=255)
        im2=im.copy(); from PIL import ImageChops; im2.paste(win,(0,0),ImageChops.multiply(win.getchannel('A'),mask)); 
        # re-draw frame bars
        d=ImageDraw.Draw(im2); d.line([(790,300),(790,760)],fill=(60,40,30),width=12); d.line([(620,530),(960,530)],fill=(60,40,30),width=12)
        im=im2
        draw_kid(im,330,1740,1.05,'shock',t,tremble=6)
        if u>=4.0:
            # red eyes in the dark, howl
            g=scaled('rg2',glow_img(300,(255,40,30),22,255),1.0)
            for ex in (140,260): im.alpha_composite(g,(ex-150,1100-150))
        frm=cam(im,u,6,1.0,1.1,0.55,0.6,shake=(10 if 2.3<u<2.6 else 0),sd=3)
        frm=tint(frm,(0,0,30),0.08)
    # ---------------- F fight 47-61
    elif t<61.0:
        u=t-47; im=bg_night_ext(False,False); gy=1700
        hx=300;hr=0;hdy=0;hopen=False; sx=1500; sr=0; sdy=0; run=1.0; sg=0; sa=1.0
        if u<1.0: sx=lerp(1500,820,sm(u))
        else: sx=820
        if 1.2<=u<1.7: hdy=-110*math.sin((u-1.2)/0.5*math.pi)
        if 2.4<=u<2.8: sx=lerp(820,640,sm((u-2.4)/0.4))
        elif 2.8<=u<3.6: sx=lerp(640,820,sm((u-2.8)/0.8)); sr=-10*math.sin((u-2.8)/0.8*math.pi)
        if 3.6<=u<4.0: hdy=-40*math.sin((u-3.6)/0.4*math.pi)
        if 3.9<=u<5.7: sg=1; sa=0.6
        if 5.7<=u<6.0: sg=0
        if 6.0<=u<7.2: sr=-14*sm(min(1,(u-6.0)/0.5)); 
        if 7.2<=u<10.2: sx=lerp(820,900,sm((u-7.2)/1.0))
        if 8.6<=u<9.0: hx=300-30*math.sin((u-8.6)/0.4*math.pi); hdy=-60*math.sin((u-8.6)/0.4*math.pi)
        if 10.2<=u<11.0: p=(u-10.2)/0.8; sx=lerp(900,400,sm(p)); sdy=-260*math.sin(p*math.pi)
        elif u>=11.0: sx=lerp(400,700,sm(min(1,(u-11.0)/1.5)))
        if 10.8<=u<11.5: p=sm((u-10.8)/0.7); hx=lerp(300,220,p); hr=-60*p; hopen=True; hdy=60*p
        elif 11.5<=u<14: p=sm((u-11.5)/2.5); hx=lerp(220,-480,p**1.5); hr=-60*(1-sm(min(1,(u-11.5)/0.6))); hopen=True; run=2.0
        if hx>-400: draw_hut(im,hx,gy,0.6,t,rot=hr,openm=hopen,legsfast=run,dy=hdy)
        draw_shuck(im,sx,gy-10,0.9,t,rot=sr,flip=True,dy=sdy,ghost=sg,alpha=sa)
        # fence
        if 1.4<=u<2.8:
            for i in range(4):
                p=clamp((u-1.4-i*0.12)/0.3); 
                if p>0: draw_skull(im,590+i*80,gy-230+(1-p)*300,2.0)
        if 2.8<=u<4.4:
            for i in range(4):
                e=u-2.8; draw_skull(im,590+i*80+(i-1.5)*260*e,gy-230-300*e+900*e*e*0.8,2.0,rot=(i-1.5)*400*e,stake=False,alpha=max(0,1-e/1.4))
        # skull volley
        for i in range(6):
            st=3.7+i*0.22; p=(u-st)/0.75
            if 0<=p<=1.3:
                px=lerp(380,1450,p); py=1350-340*math.sin(min(p,1.0)*math.pi*0.5*1.0)*(1-p)+ (p*260)
                draw_skull(im,px,py,1.7,rot=p*900,stake=False)
                if p>0.95 and p<1.3: pass
        # spectral pack
        PX=[1150,900,1300,760]; PG=[1700,1640,1640,1760]; PS=[0.7,0.55,0.55,0.8]
        for i in range(4):
            if u<7.0 or u>11.4: continue
            al=clamp((u-7.0)/0.4)*(clamp((11.4-u)/0.4))
            if i==1 and u>8.6: al=clamp(1-(u-8.6)/0.3)
            if al<=0: continue
            c=sm(clamp((u-8.0)/1.2)); tx=640+i*70
            x=lerp(PX[i],tx,c); dy=0
            if 10.5<=u<11.2: dy=-200*math.sin((u-10.5)/0.7*math.pi)
            draw_shuck(im,x,PG[i]-8,PS[i],t+i*0.13,flip=True,dy=dy,ghost=2,alpha=al)
        frm=cam(im,u,14,1.0,1.08,0.5,0.78)
        # stomp ring
        if 1.4<=u<2.0: frm=ring(frm,300,1700,(u-1.4)/0.6) or frm
        if 1.4<=u<1.8: frm=cam(Image.fromarray(np.asarray(frm)).convert('RGBA'),0,1,1.0,1.0,0.5,0.5,shake=22*(1-(u-1.4)/0.4),sd=int(u*40))
        # green skull bursts
        for i in range(6):
            dt=u-(3.7+i*0.22+0.75)
            if 0<=dt<0.4 and (u<6): frm=sparks(frm,1400,1500+i*30,dt/0.4,seed=i,n=14,col=(120,255,120))
        # hits
        HITS=[(2.8,650,1500),(8.6,430,1500),(10.8,420,1400)]
        ph_=None
        for ht,cxh,cyh in HITS:
            dt=u-ht
            if 0<=dt<0.9: ph_=(dt,ht,cxh,cyh)
        if ph_:
            dt,ht,cxh,cyh=ph_
            if dt<0.04: frm=impact_frame(frm,cxh,cyh,seed=int(ht*10))
            else:
                frm=sparks(frm,cxh,cyh,dt/0.9,seed=int(ht*10),col=(255,210,90) if ht<10 else (140,210,255)); frm=flash(frm,(0.6 if ht>10 else 0.4)*max(0,1-dt/0.25))
                frm=chroma(frm,12*max(0,1-dt/0.35))
                if dt<0.5: frm=cam(Image.fromarray(np.asarray(frm)).convert('RGBA'),0,1,1.0,1.0,0.5,0.5,shake=(80 if ht>10 else 55)*(1-dt/0.5),sd=int(dt*60))
        if 6.0<=u<6.6: frm=tint(frm,(60,100,255),0.22*math.sin((u-6.0)/0.6*math.pi))
        if 7.0<=u<7.3: frm=flash(frm,0.45*(1-(u-7.0)/0.3),(150,210,255))
        # ability tags
        for a_,b_,lab,col_,yy in [(1.3,3.4,"BABA YAGA: BONE FENCE",(170,30,40),270),(3.6,5.8,"BABA YAGA: SKULL VOLLEY",(170,30,40),270),(3.9,5.7,"SHUCK: PHANTOM FORM",(30,100,200),345),(7.0,11.0,"SHUCK: SPECTRAL PACK x4",(30,100,200),345),(10.8,12.5,"FINAL BLOW: HOWL OF THE DEAD",(30,100,200),345)]:
            if a_<=u<b_: pill(frm,W/2,yy+20,lab,col_,36)
    # ---------------- G dawn room 57.5-66.5
    elif t<70.0:
        u=t-61.0; im=bg_room(True,True)
        draw_kid(im,360,1740,1.0,'calm' if u<5 else 'shock',t)
        gx=lerp(1250,700,sm(clamp(u/1.5)))
        if u>=5.0:
            s_=sm(clamp((u-5.0)/1.5)); 
            # shadow on wall
            sh=spr('hshadow',lambda:shade(hut(0),0.0))
            ss=scaled('hs',sh,0.8); a=ss.copy(); a.putalpha(a.getchannel('A').point(lambda v:int(v*0.6*s_)))
            im.alpha_composite(a,(int(gx-ss.width/2-290),int(420)))
        draw_gran(im,gx,1740,1.0,t)
        frm=cam(im,u,9,1.0,1.1,0.55,0.7)
        if u>=5.0: frm=tint(frm,(40,0,10),0.12*clamp((u-5)/1.5))
        particles(frm,t,10,4,(255,230,160),(2,4),(8,20))
    # ---------------- H end card
    else:
        u=t-70.0; im=Image.new('RGB',(W,H),(8,10,28)); d=ImageDraw.Draw(im)
        v=vgrad(W,H,(8,10,28),(40,20,60)).convert('RGB'); im=v
        particles(im,t,30,6,(255,200,120),(2,5),(10,40))
        d=ImageDraw.Draw(im); 
        sc_=0.85+0.15*sm(clamp(u/0.4))
        d.text((W/2,700),"WHO'S NEXT?",font=font(int(130*sc_)),fill=(255,214,60),anchor='mm',stroke_width=10,stroke_fill=(0,0,0))
        d.text((W/2,900),"PART 2",font=font(int(110*sc_)),fill=(255,255,255),anchor='mm',stroke_width=10,stroke_fill=(0,0,0))
        d.text((W/2,1040),"COMING SOON",font=font(64),fill=(255,84,84),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
        d.text((W/2,1250),"FOLLOW SO YOU DON'T MISS IT",font=font(46),fill=(190,200,240),anchor='mm',stroke_width=6,stroke_fill=(0,0,0))
        frm=im
    # ---- overlays
    if 18.0<=t<70.0:
        p=clamp((t-18)/(58-18))*0.0; # progress to morning
        pr=0.0 if t<22 else clamp((t-22)/(61-22))*0.92
        if t>=61: pr=lerp(0.92,1.0,clamp((t-61)/2))
        survive_bar(frm,pr)
    if 18.0<=t<25.0:
        mm=int(58+min(2,(t-18)/4.2*2)) if t<22.2 else 60
        pill(frm,W/2,200,"11:%d PM"%min(59,mm) if mm<60 else "12:00 AM",(60,40,90) if mm<60 else (170,30,40),30)
    for a,b,txt in CAPS:
        if a<=t<b: caption(frm,txt,t-a,y=SC_Y)
    return frm
def finish(frm,fid):
    f=vignette(frm,0.5); f=grain(f,5,fid)
    return f
