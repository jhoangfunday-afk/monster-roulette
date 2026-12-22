from gen6 import *
from fx6 import *
from eng7 import S7, sheet
from shots import shade, closeup, reaction, sticker
from dualwheel import card, frame as dwframe, A, spin_pos_n, BCY, RCY, BLAB, RLAB
from bg6 import bedroom, street
import rar as RR, intro6 as I6, sprites7 as M7, storyJ as Jj, gen6 as G6
from chars2 import SS, INK
import numpy as np
I6.ART.update({'wolf':M7.werewolf,'horse':M7.horseman,'ban':M7.banshee,'gasha':M7.gashadokuro,'moth':M7.mothman,'wen':M7.wendigo})
# Headless Horseman (EPIC) vs Sock Gremlin (COMMON) in the kid's bedroom, three nights before Christmas. STRONG LOSS: the gremlin loses.
# Surprise: the horseman was never hunting the kid. Under his cape is a Christmas cracker - every Christmas he knocks on doors,
# everyone runs, and you can't pull a cracker on your own. The kid pulls it with him; the paper crown fits the pumpkin.
# Standalone: calm ending, no twist.
# Experiment: RECURRING FAN-FAVOURITE - the Sock Gremlin (best YouTube watch time) returns with "He's back" at ~19 s.
REDS=[('wolf','WEREWOLF'),('silbon','EL SILBON'),('horse','HEADLESS HORSEMAN'),('krampus','KRAMPUS'),('moth','MOTHMAN'),('wen','WENDIGO'),('chupa','CHUPACABRA'),('reaper','GRIM REAPER'),('kappa','KAPPA'),('gasha','GASHADOKURO')]
BLUES=[('mum','MUM'),('roomba','ROOMBA'),('reaper','GRIM REAPER'),('keys','THE KEYS'),('static','STATIC MAN'),('sock','SOCK GREMLIN'),('ban','BANSHEE'),('krampus','KRAMPUS'),('shuck','BLACK SHUCK'),('hut',"BABA YAGA'S HUT")]
RT,BT=2,5
RC=[card(shade(I6.ART[k]()),n,i+1,(255,80,80),(255,80,80)) for i,(k,n) in enumerate(REDS)]
BC=[card(shade(I6.ART[k]()),n,i+11,(90,150,255),(90,150,255)) for i,(k,n) in enumerate(BLUES)]
TZ=1.3; RLAND=(1.35,2.9); BLAND=(1.45,3.3); IL=5.0
GK=19  # pumpkin vs sock collision (teaser source)
GY=1600; HX,HS=580,0.72; GX,GB,GS=270,1580,0.8; KX=830
DRAW=(78,1222,402,1318)  # open sock drawer front
def teaser(t):
    lt0=0.5+t*0.45; li=GK
    frm=scene(li,lt0,ST.D[li],ST.L[li]+lt0)
    frm=safe_shift(frm); overlay(li,lt0,ST.D[li],ST.L[li]+lt0,frm,True)
    d=ImageDraw.Draw(frm,'RGBA'); pop=0.85+0.15*sm(clamp(t/0.12))
    for k,(txt,col) in enumerate((("CAN A SOCK BEAT",(255,255,255)),("THE HEADLESS HORSEMAN?",(255,214,60)))):
        sz=int(108*pop)
        while d.textlength(txt,font=A(sz))>880: sz-=2
        d.text((W/2,1170+k*122),txt,font=A(sz),fill=col,anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
    if t<0.08: frm=flash(frm,0.45*(1-t/0.08))
    return frm
def intro(t):
    if t<TZ: return teaser(t)
    frm=dwframe(t,BC,RC,BT,RT,BLAND,RLAND,"16 - SOCK GREMLIN","3 - HEADLESS HORSEMAN")
    if t<TZ+0.12: frm=flash(frm,1-(t-TZ)/0.12)
    if t>=RLAND[1] and t-RLAND[1]<2.6: frm=RR.rarity_fx(frm,'EPIC',t-RLAND[1],cy=RCY,seed=2,lab_y=RLAB)
    if t>=BLAND[1] and t-BLAND[1]<2.4: frm=RR.rarity_fx(frm,'COMMON',t-BLAND[1],cy=BCY,seed=3,lab_y=BLAB)
    return frm
def intro_events():
    ev=[('whoosh2',0.05,.9),('boom',0.3,1.3),('crack',0.32,.9),('pop',0.05,.6),('whoosh',TZ-0.05,.8)]
    for (a,b),n,T in ((RLAND,len(RC),RT),(BLAND,len(BC),BT)):
        last=0
        for k in range(int((b-a)*30)):
            tt=a+k/30; p=spin_pos_n(tt,a,b,T,n)
            if int(p)>last: last=int(p); ev.append(('tick',tt,.45))
    for nm,off,g in RR.RSFX['EPIC']: ev.append((nm,RLAND[1]+off,g))
    for nm,off,g in RR.RSFX['COMMON']: ev.append((nm,BLAND[1]+off,g))
    ev+=[('womp',BLAND[1]+0.3,.6),('riser',IL-0.9,.6),('boom',IL-0.05,1.0)]
    return ev
INTRO_CAPS=[(TZ+0.1,2.6,"Red wheel: the nightmare..."),(2.6,3.4,"Blue wheel: the saviour..."),(3.4,IL,"Wait... the sock is back?")]
INTRO_MOODS=[(0.0,'fight'),(TZ,'tense'),(2.9,'ominous'),(3.3,'whimsical')]
LINES=[('chaos',"The bedroom window bursts open! Something jumps in!"),   #0 threat first
('ominous',"The Headless Horseman. He carries his own head."),            #1 close
('tense',"And he turns towards the kid."),                                #2 react
('ominous',"Then the sock drawer starts to rattle..."),                   #3
('fight',"Out bursts the Sock Gremlin!"),                                 #4
('fight',"He's back. And tonight, he's on the kid's side."),              #5 close (EXPERIMENT: recurring hero)
('tense',"Keep watching. This won't end how anyone thinks."),             #6 open loop (no hint)
('fight',"Round one. The gremlin bites his boot!"),                       #7
('chaos',"The horseman flicks him off like a crumb."),                    #8
('fight',"Round two. A sock barrage!"),                                   #9
('whimsical',"The horseman doesn't even flinch."),                        #10
('fight',"He hurls his flaming pumpkin head!"),                           #11
('chaos',"It comes back like a boomerang. Every stripe is singed."),      #12
('whimsical',"The gremlin cools his bottom in the kid's water glass."),   #13 insert
('ominous',"Now the gremlin is really angry."),                           #14 close
('fight',"He stretches into a giant sock lasso!"),                        #15
('chaos',"He ropes the horseman's arm. Pull! Pull!"),                     #16
('chaos',"The horseman doesn't move. The gremlin pings back!"),           #17
('tense',"Final round. The horseman winds up his biggest throw..."),      #18
('chaos',"Pumpkin meets sock!"),                                          #19 GK
('chaos',"The gremlin flies straight back into the sock drawer."),        #20
('tense',"The gremlin is out. The horseman turns to the kid..."),         #21
('tense',"The kid can't even move."),                                     #22 react
('tense',"He reaches under his cape..."),                                 #23
('whimsical',"And pulls out... a Christmas cracker."),                    #24 insert
('whimsical',"The kid blinks. A cracker?"),                               #25 react
('warm',"Every Christmas, he knocks on doors. Everyone runs away."),      #26 flashback
('warm',"And you can't pull a cracker on your own."),                     #27
('warm',"So the kid grabs the other end."),                               #28
('chaos',"Pull! It snaps! Out pops a paper crown."),                      #29
('warm',"The kid puts it on the pumpkin. A perfect fit."),                #30
('whimsical',"The gremlin wakes up. He gets the plastic toy."),           #31
('calm',"The kid is safe. And the horseman finally has a cracker buddy.")]#32 end
SHOTS=['wide','close','react','wide','wide','close','wide']+['wide']*6+['insert','close']+['wide']*7+['react','wide','insert','react','insert']+['wide']*5+['end']
MIN={0:3.4,1:3.0,3:3.0,4:2.8,5:3.4,6:3.5,7:3.0,8:3.2,9:3.4,10:2.8,11:3.2,12:3.6,13:3.4,15:3.0,16:3.4,17:3.6,18:3.4,19:3.4,20:3.4,21:3.2,22:2.4,23:3.0,24:3.2,25:2.6,26:3.8,27:3.4,28:3.0,29:3.6,30:3.6,31:3.4,32:4.8}
HP=[(100,100)]*7+[(100,94),(88,94),(88,86),(88,86),(60,86),(52,86),(52,86),(52,86),(52,86),(52,82),(36,82),(36,82),(0,80),(0,80)]+[(0,80)]*12
# ---------- characters
GREEN=(120,200,120)
def STINT(sp,col,a):
    if a<=0: return sp
    al=sp.getchannel('A'); o=Image.blend(sp.convert('RGB'),Image.new('RGB',sp.size,col),a).convert('RGBA'); o.putalpha(al); return o
def sockg2(mood='angry',w=340,h=520):
    s=SS(w,h); cx=w/2
    s.poly_o([(cx-70,40),(cx+70,40),(cx+60,330),(cx+160,420),(cx+120,500),(cx-120,500),(cx-90,380),(cx-60,330)],GREEN)
    for k in range(5): s.rr([cx-70,60+k*40,cx+70,76+k*40],4,(240,240,240),None)
    for sg in(-1,1): s.ell([cx+sg*34-26,160,cx+sg*34+26,230],(255,255,255)); s.ell([cx+sg*34-8,180,cx+sg*34+10,208],(10,10,10),None)
    if mood=='angry':
        s.arc([cx-40,240,cx+40,300],200,340,INK,8)
        for sg in(-1,1): s.line([(cx+sg*34-30,130+(10 if sg<0 else 0)),(cx+sg*34+30,130+(0 if sg<0 else 10))],INK,9)
    elif mood=='happy':
        s.arc([cx-46,220,cx+46,290],20,160,INK,9)
        for sg in(-1,1): s.ell([cx+sg*62-16,236,cx+sg*62+16,256],(255,150,150),None); s.arc([cx+sg*34-26,126,cx+sg*34+26,160],200,340,INK,6)
    else:  # dizzy
        s.ell([cx-14,250,cx+14,280],(70,24,40))
    return s.out()
GSP=lambda mood='angry': S_('sg2'+mood,lambda:shade(sockg2(mood)))
def grem(im,x,base,s=GS,mood='angry',rot=0,sx=1.0,sy=1.0,a=1.0,tint=None,shadow=True):
    sp=GSP(mood)
    if tint: sp=STINT(sp,tint[0],tint[1])
    return put(im,sp,x,base,s,rot=rot,sx=sx,sy=sy,a=a,shadow=shadow)
def gface(mood='angry'): return S_('gface'+mood,lambda:GSP(mood).crop((20,20,320,330)))
def H_sp(): return S_('hmAE',lambda:shade(M7.horseman(head=False)))
def P_sp(lit=True): return S_('pumpAE'+str(lit),lambda:shade(M7.pumpkin(lit=lit)))
def hface(): return S_('hfaceAE',lambda:shade(M7.horseman(head=True)).transpose(Image.FLIP_LEFT_RIGHT).crop((0,60,520,700)))
def hand_l(x,base,s=HS): return x-165*s,base-369*s-46
def hand_r(x,base,s=HS): return x+165*s,base-369*s
def hm(im,x,base,t,s=HS,rot=0,sx=1.0,sy=1.0,a=1.0,shake=0):
    return put(im,H_sp(),x+shake*math.sin(t*55),base,s,rot=rot,sx=sx,sy=sy,a=a)
def flames(im,x,y,t,s=1.0,a=1.0,col=(255,140,40)):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(5):
        h=(70+30*math.sin(t*14+q*1.7))*s; w=26*s; px=x+(q-2)*20*s
        d.polygon([(px-w,y),(px+w,y),(px+6*math.sin(t*9+q)*s,y-h)],fill=col+(int(220*a),))
        d.polygon([(px-w*0.5,y),(px+w*0.5,y),(px,y-h*0.6)],fill=(255,230,120,int(230*a)))
def crown(im,x,y,s=1.0,rot=0):
    c=Image.new('RGBA',(int(200*s)+4,int(110*s)+4),(0,0,0,0)); d=ImageDraw.Draw(c); k=s
    pts=[(4,104*k),(4,30*k),(36*k,70*k),(68*k,10*k),(100*k,62*k),(132*k,10*k),(164*k,70*k),(196*k,30*k),(196*k,104*k)]
    d.polygon(pts,fill=(255,214,60,255),outline=(120,70,10,255)); d.line(pts+[pts[0]],fill=(120,70,10,255),width=max(2,int(5*k)))
    d.rectangle([6,80*k,194*k,100*k],fill=(240,90,90,255))
    if rot: c=c.rotate(rot,expand=True,resample=Image.BICUBIC)
    im.alpha_composite(c,(int(x-c.width/2),int(y-c.height/2)))
def pump(im,x,y,t,s=0.8,fire=True,rot=0,lit=True,crowned=False,gold=False):
    """pumpkin head centred at x,y (s=1 -> 150 px wide)"""
    if fire: halo(im,int(x),int(y),int(120*s),(255,210,90) if gold else (255,150,60),150)
    p=P_sp(lit).resize((int(150*s),int(142*s)),Image.LANCZOS)
    if rot: p=p.rotate(rot,expand=True,resample=Image.BICUBIC)
    im.alpha_composite(p,(int(x-p.width/2),int(y-p.height/2)))
    if fire and not crowned: flames(im,x,y-60*s,t,s,col=(255,200,60) if gold else (255,140,40))
    if crowned: crown(im,x,y-62*s,0.62*s*1.5,rot=-6)
def horse(im,t,x=HX,base=GY,s=HS,ph='hold',rot=0,shake=0,lit=True,fire=True,crowned=False,gold=False,cracker=None,a=1.0,sy=1.0):
    """ph: 'hold' pumpkin in the left hand, 'none' pumpkin elsewhere"""
    hm(im,x,base,t,s,rot,1.0,sy,a,shake)
    if ph=='hold':
        hx,hy=hand_l(x,base,s); pump(im,hx+shake*math.sin(t*55),hy+4*math.sin(t*3),t,s*1.1,fire,0,lit,crowned,gold)
    if cracker is not None:
        hx,hy=hand_r(x,base,s); cr(im,hx+70,hy-30,0.55,cracker)
def cr(im,x,y,s=1.0,ang=-20,split=0.0,glow=0.0):
    """christmas cracker centred at x,y"""
    if glow>0: halo(im,x,y,int(220*s),(255,230,140),int(200*glow))
    c=Image.new('RGBA',(int(520*s)+4,int(200*s)+4),(0,0,0,0)); d=ImageDraw.Draw(c); k=s; cy=100*k
    def half(x0,x1,sgn):
        d.rounded_rectangle([x0,cy-34*k,x1,cy+34*k],int(10*k),fill=(220,40,50,255),outline=(60,10,16,255),width=max(2,int(5*k)))
        for q in range(2): bx=lerp(x0,x1,0.3+q*0.4); d.rectangle([bx-8*k,cy-34*k,bx+8*k,cy+34*k],fill=(255,214,60,255))
    gap=40*split*k
    half(110*k-gap,250*k-gap,-1); half(270*k+gap,410*k+gap,1)
    if split<=0: d.rectangle([248*k,cy-34*k,272*k,cy+34*k],fill=(220,40,50,255))
    for sg,xe in((-1,110*k-gap),(1,410*k+gap)):
        d.polygon([(xe,cy-12*k),(xe+sg*40*k,cy-6*k),(xe+sg*100*k,cy-44*k),(xe+sg*100*k,cy+44*k),(xe+sg*40*k,cy+6*k),(xe,cy+12*k)],fill=(240,60,70,255),outline=(60,10,16,255))
        d.line([(xe+sg*44*k,cy-40*k),(xe+sg*44*k,cy+40*k)],fill=(255,214,60,255),width=max(2,int(8*k)))
    d.text((260*k,cy),"*",font=A(int(60*k)),fill=(255,240,180),anchor='mm')
    if ang: c=c.rotate(ang,expand=True,resample=Image.BICUBIC)
    im.alpha_composite(c,(int(x-c.width/2),int(y-c.height/2)))
def toy(im,x,y,s=1.0,rot=0):
    d=ImageDraw.Draw(im,'RGBA'); r=30*s
    d.ellipse([x-r,y-r*.7,x+r,y+r*.7],fill=(90,200,250,255),outline=(20,40,70,255),width=max(2,int(4*s))); d.polygon([(x+r*.8,y),(x+r*1.6,y-r*.6),(x+r*1.6,y+r*.6)],fill=(90,200,250,255),outline=(20,40,70,255))
    d.ellipse([x-r*.5,y-r*.25,x-r*.25,y],fill=(10,10,20,255))
def kid(im,t,e='calm',sleep=False,dy=0):
    if dy: e=e
    Jj.bedkid(im,t,e=e,sleep=sleep)
KIDS=lambda e: S_('kidAE'+e,lambda:shade(kidA(e)))
# ---------- room
def lights(im,t,on=1.0):
    d=ImageDraw.Draw(im,'RGBA'); cols=[(255,90,90),(255,220,90),(110,230,130),(110,180,255)]
    pts=[(450+k*54,560+34*abs(math.sin(k*0.6))) for k in range(12)]; d.line(pts,fill=(20,30,40,255),width=4)
    for k,(x,y) in enumerate(pts):
        c=cols[k%4]; lit=(0.6+0.4*math.sin(t*3+k*1.7))*on
        if lit>0.05: halo(im,x,y+12,30,c,int(160*lit))
        d.ellipse([x-9,y+2,x+9,y+26],fill=(c if lit>0.05 else (60,60,80))+(255,),outline=(20,20,40,255),width=2)
def window(im,t,k=1.0,rattle=0.0):
    """k 0 = closed (as drawn in the room), 1 = flung open with snow blowing in"""
    d=ImageDraw.Draw(im,'RGBA'); x0,y0,x1,y1=70,560,410,960
    if rattle>0:
        dx=6*math.sin(t*70)*rattle; d.rectangle([x0+8+dx,y0+8,x1-8+dx,y1-8],outline=(220,210,230,255),width=10); d.line([(240+dx,y0),(240+dx,y1)],fill=(220,210,230,255),width=12)
    if k<=0: return
    d.rectangle([x0+8,y0+8,x1-8,y1-8],fill=(10,16,40,255)); d.ellipse([280,610,370,700],fill=(244,246,255,255))
    r=random.Random(7)
    for q in range(30):
        e=((t*0.7+q/30)%1); sx=x0+20+r.uniform(0,300); sy=y0+20+r.uniform(0,380); px=sx+e*(500+r.uniform(0,300)); py=sy+e*(260+r.uniform(0,400)); z=r.uniform(3,7)
        if px<W: d.ellipse([px-z,py-z,px+z,py+z],fill=(255,255,255,int(230*(1-e))))
    sw=12*math.sin(t*5)
    for sg,hx in((-1,x0),(1,x1)):
        w=lerp(170,46,k)+sw*sg*0.3; pts=[(hx,y0),(hx+sg*-w,y0+30),(hx+sg*-w,y1-30),(hx,y1)] if False else [(hx,y0-10),(hx-sg*w,y0+40),(hx-sg*w,y1-40),(hx,y1+10)]
        d.polygon(pts,fill=(60,80,140,200),outline=(220,210,230,255)); d.line(pts+[pts[0]],fill=(220,210,230,255),width=10)
def drawer(im,t,k=0.0,shake=0.0,socks=True,toe=None):
    """k = how far the top drawer is pulled out (0 shut)"""
    if k<=0 and shake<=0: return
    d=ImageDraw.Draw(im,'RGBA'); dx=8*math.sin(t*60)*shake; x0,y0,x1,y1=DRAW
    if k>0:
        d.polygon([(x0+dx,y0-34*k),(x1+dx,y0-34*k),(x1+10+dx,y0),(x0-10+dx,y0)],fill=(90,60,40,255))
        if socks:
            r=random.Random(4)
            for q in range(7): sockshape(d,x0+40+q*44+dx,y0-30*k-10,r.uniform(-1.2,1.2),0.8,col=SCOL[q%5])
        if toe is not None: toe(im,d)
    d.rectangle([x0-10+dx,y0,x1+10+dx,y1+10*k],fill=(170,118,82,255),outline=(70,46,30,255),width=6); d.ellipse([(x0+x1)/2-12+dx,(y0+y1)/2-12,(x0+x1)/2+12+dx,(y0+y1)/2+12],fill=(230,200,90,255))
def BG(t,win=1.0,rat=0.0,drw=0.0,dsh=0.0,socks=True,toe=None,on=1.0):
    im=bedroom(); lights(im,t,on); window(im,t,win,rat); drawer(im,t,drw,dsh,socks,toe); return im
def blurbg(t,sh=(0,0,0,130)):
    f=BG(t,drw=1.0).convert('RGB').resize((W//6,H//6)).filter(ImageFilter.GaussianBlur(3)).resize((W,H)).convert('RGBA'); f.alpha_composite(Image.new('RGBA',(W,H),sh)); return f
# ---------- props / fx
def sockshape(d,x,y,ang,s=1.0,col=(240,240,240),stripe=(90,170,90),a=255):
    ca,sa=math.cos(ang),math.sin(ang)
    def T(px,py): return (x+(px*ca-py*sa)*s,y+(px*sa+py*ca)*s)
    d.polygon([T(-22,-50),T(22,-50),T(22,20),T(50,30),T(50,52),T(-22,52)],fill=col+(a,),outline=(30,30,40,a))
    d.line([T(-22,-34),T(22,-34)],fill=stripe+(a,),width=max(2,int(8*s))); d.line([T(-22,-18),T(22,-18)],fill=stripe+(a,),width=max(2,int(8*s)))
SCOL=[(240,240,240),(230,90,90),(90,140,230),(240,200,80),(200,120,220)]
def shock_ring(im,x,y,e,col=(255,240,200),rmax=520):
    if 0<e<1:
        d=ImageDraw.Draw(im,'RGBA'); r=rmax*e; d.ellipse([x-r,y-r*0.35,x+r,y+r*0.35],outline=col+(int(230*(1-e)),),width=int(18*(1-e))+2)
def bang(im,x,y,lt,ch="!"):
    d=ImageDraw.Draw(im,'RGBA'); s=1+0.08*math.sin(lt*6)
    d.ellipse([x-55*s,y-55*s,x+55*s,y+55*s],fill=(255,230,90,255),outline=(0,0,0,255),width=6); d.text((x,y),ch,font=A(int(84*s)),fill=(30,20,10),anchor='mm')
def hearts(im,x,y,lt,n=4):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*0.6+q/n)%1); hx=x+(q-n/2)*44+20*math.sin(lt*3+q); hy=y-e*220; s=16+10*e; a=int(255*math.sin(math.pi*e))
        d.ellipse([hx-s,hy-s,hx,hy],fill=(255,90,120,a)); d.ellipse([hx,hy-s,hx+s,hy],fill=(255,90,120,a)); d.polygon([(hx-s,hy-s/2),(hx+s,hy-s/2),(hx,hy+s)],fill=(255,90,120,a))
def dizzy(im,x,y,lt):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(4):
        a=lt*4+q*math.pi/2; px=x+math.cos(a)*70; py=y+math.sin(a)*22
        d.regular_polygon((px,py,16),5,rotation=lt*200,fill=(255,230,90,255),outline=(0,0,0,255))
def smoke(im,x,y,lt,n=6,a=170):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*0.8+q/n)%1); px=x-80+q*32+18*math.sin(lt*3+q); py=y-e*240; r=16+30*e
        d.ellipse([px-r,py-r,px+r,py+r],fill=(70,70,80,int(a*(1-e))))
def confetti(im,x,y,e,seed=1,n=40):
    if not 0<e<1.6: return
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for q in range(n):
        a=r.uniform(-3.0,-0.1); v=r.uniform(300,800); px=x+math.cos(a)*v*e; py=y+math.sin(a)*v*e+700*e*e; c=SCOL[q%5] if q%3 else (255,214,60)
        d.rectangle([px-7,py-4,px+7,py+4],fill=c+(int(255*clamp(1.6-e)),))
def whip_rope(im,x0,y0,x1,y1,t,amp=60,w=34):
    d=ImageDraw.Draw(im,'RGBA'); pts=[]
    for k in range(21):
        f=k/20; pts.append((lerp(x0,x1,f)+amp*math.sin(f*7+t*14)*f*0.4,lerp(y0,y1,f)-amp*math.sin(f*3.14)))
    d.line(pts,fill=(30,60,30,255),width=w+8); d.line(pts,fill=GREEN+(255,),width=w)
    for k in range(1,20,2): d.line([pts[k],pts[k+1]],fill=(240,240,240,255),width=w-10)
    return pts[-1]
def loop_(im,x,y,r,t):
    d=ImageDraw.Draw(im,'RGBA'); bb=[x-r,y-r*0.45,x+r,y+r*0.45]
    d.ellipse(bb,outline=(30,60,30,255),width=40); d.ellipse(bb,outline=GREEN+(255,),width=30)
def sepia(im,k=0.8):
    a=np.asarray(im.convert('L')).astype('float32')[...,None]/255; s=np.clip(a*np.array([[[272,226,168]]])+np.array([[[14,6,0]]]),0,255).astype('uint8'); return Image.blend(im.convert('RGB'),Image.fromarray(s),k)
def framed(f):
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rounded_rectangle([50,190,W-50,1560],70,fill=255); m=m.filter(ImageFilter.GaussianBlur(30))
    return Image.composite(f,Image.new('RGB',(W,H),(246,232,206)),m)
# ---------- scenes
def scene(li,lt0,ld,t):
    HITS={0:[1.3],7:[1.0],8:[0.8],9:[0.9,1.3,1.7],11:[1.4],17:[1.6],19:[0.8],29:[1.0]}
    hs=HITS.get(li,[]); lt=remap(lt0,hs); z0,z1,fx,fy,shk=1.0,1.06,0.5,0.62,0
    if li==1: return closeup(BG(t),hface(),None,lt,col=(255,140,40)),True
    if li==2: return reaction(BG(t),KIDS('shock'),lt,shake=6),True
    if li==5:
        f=closeup(BG(t,drw=1.0),gface('angry'),None,lt,col=(120,230,120)).convert('RGBA'); stars_burst(f,540,760,(lt*0.6)%1,n=12,col=(200,255,170)); return f.convert('RGB'),True
    if li==14:
        f=closeup(BG(t,drw=1.0),gface('angry'),None,lt,col=(255,60,40),tilt=-6).convert('RGBA'); bang(f,860,640,lt,"!"); smoke(f,540,900,lt,8,150)
        return cam(f,lt,ld,1.0,1.08,0.5,0.5,shake=int(8*clamp(lt))),True
    if li==22: return reaction(BG(t,drw=1.0),KIDS('scared'),lt,shake=9),True
    if li==25:
        f=reaction(BG(t,drw=1.0),KIDS('calm'),lt,shake=0).convert('RGBA'); bang(f,860,640,lt,"?"); return f.convert('RGB'),True
    if li==13:  # insert: the water glass
        f=blurbg(t,(10,30,60,120)); d=ImageDraw.Draw(f,'RGBA'); x,y=540,1050; p=sm(clamp(lt/0.6))
        d.rounded_rectangle([x-200,y-260,x+200,y+300],40,fill=(170,210,255,90),outline=(230,245,255,255),width=10)
        wy=y-60+20*math.sin(lt*9)*clamp(lt-0.5)
        put(f,GSP('happy' if lt>1.2 else 'angry'),x,lerp(y-300,y+250,p),1.1,shadow=False)
        d=ImageDraw.Draw(f,'RGBA'); d.rectangle([x-188,wy,x+188,y+288],fill=(80,150,230,120)); d.rectangle([x-188,wy,x+188,wy+16],fill=(200,230,255,220))
        if lt>0.6:
            for q in range(7): e=((lt*1.2+q/7)%1); d.ellipse([x-150+q*50-20*e,wy-40-e*300,x-110+q*50+20*e,wy-e*300],fill=(255,255,255,int(200*(1-e))))
        return cam(f,lt,ld,1.0,1.06,0.5,0.55).convert('RGB'),True
    if li==24:  # insert: the cracker
        f=blurbg(t,(40,10,20,120)); halo(f,540,960,420,(255,200,120),150); stars_burst(f,540,960,(lt*0.5)%1,n=12,col=(255,230,140))
        p=sm(clamp(lt/0.6)); cr(f,540,lerp(1250,960,p)+10*math.sin(lt*3),2.0*(0.85+0.15*p),ang=-10+6*math.sin(lt*1.5),glow=0.6)
        return f.convert('RGB'),True
    if li==26:  # flashback: knocking on doors
        im=street(); d=ImageDraw.Draw(im,'RGBA'); x=lerp(300,420,sm(clamp(lt/1.2)))
        if lt>1.3: d.rectangle([660,1060,820,1200],fill=(30,20,40,255))
        horse(im,t,x,1600,0.7,cracker=-10);
        if lt>1.3:
            for q in range(3): e=clamp((lt-1.3-q*0.15)/0.8); put(im,KIDS('shock'),lerp(800,1150,e)+q*50,1600,0.32,a=1-e)
        f=sepia(cam(im,lt,ld,1.0,1.08,0.45,0.62)); f=framed(f)
        if lt<0.2: f=flash(f,1-lt/0.2)
        return f,True
    # ---- wide bedroom
    win=1.0; rat=0.0; drw=1.0 if li>=4 else 0.0; dsh=0.0; toe=None
    HH=dict(x=HX,base=GY,ph='hold'); showH=True; G=dict(x=GX,base=GB,mood='angry'); showG=li>=4; ke='shock' if li<23 else 'calm'; ksleep=False; post=[]; pre=[]
    hx,hy=hand_l(HX,GY)
    bnc=lambda f=4: 10*abs(math.sin(t*f))
    if li==0:
        win=sm(clamp((lt-0.4)/0.25)); rat=1.0 if lt<0.4 else 0.0; ksleep=lt<0.5; ke='calm' if lt<0.5 else 'shock'
        e=clamp((lt-0.45)/0.85); HH.update(x=lerp(240,HX,sm(e)),base=lerp(1000,GY,e)-300*math.sin(math.pi*e),s=lerp(0.4,HS,e))
        showH=lt>0.45;
        if lt>0.4: post.append(('debris',240,760,clamp((lt-0.4)/1.2),3))
        if lt>1.3: post+=[('ring',HX,GY,clamp((lt-1.3)/0.6),700)]; shk=14 if lt<1.7 else 0
        z0,z1,fx,fy=1.15,1.0,0.35,0.62
    elif li==3:
        dsh=1.0; HH.update(x=lerp(HX,HX+70,sm(clamp(lt/ld))),shake=0); z0,z1,fx,fy=1.0,1.1,0.35,0.62
    elif li==4:
        e=sm(clamp((lt-0.2)/0.8)); drw=sm(clamp(lt/0.25)); G.update(x=lerp(240,GX,e),base=lerp(1240,GB,e)-260*math.sin(math.pi*e),rot=360*e)
        post.append(('socks_fly',lt)); shk=8 if 0.9<lt<1.3 else 0; z0,z1,fx,fy=1.0,1.08,0.4,0.62
        HH.update(x=HX+70-70*sm(clamp((lt-0.6)/0.8)))
    elif li==6:
        z0,z1,fx,fy=1.0,1.16,0.45,0.62; G['base']=GB-bnc(6)
        post.append(('aura',GX,GB-220,190,(140,230,120))); post.append(('aura',HX,GY-330,240,(255,140,40)))
    elif li==7:  # bite boot
        e=sm(clamp((lt-0.3)/0.7)); G.update(x=lerp(GX,HX-110,e),base=GB-120*math.sin(math.pi*e),rot=-20*e)
        if lt>1.0: G.update(x=HX-110+6*math.sin(t*40),base=GB+10,rot=-25); HH['shake']=3; post.append(('stars',HX-60,GY-60,clamp((lt-1.0)/0.6),10))
        z0,z1,fx,fy=1.0,1.1,0.45,0.64
    elif li==8:  # flick
        e=clamp((lt-0.8)/1.0)
        if lt<0.8: G.update(x=HX-110,base=GB+10,rot=-25); HH['rot']=4*math.sin(lt*10)
        else: G.update(x=lerp(HX-110,GX,e),base=lerp(GB,GB,e)-420*math.sin(math.pi*e),rot=-25-540*e,mood='dizzy' if e<1 else 'angry'); post.append(('ring',HX-110,GY-10,clamp((lt-0.8)/0.5),400))
        if 0.8<lt<1.5: post.append(('speed',GX+120,GB-300))
        z0,z1,fx,fy=1.0,1.08,0.45,0.64
    elif li==9:  # sock barrage
        G['base']=GB-bnc(8); post.append(('barrage',lt,0.4))
        HH['shake']=4 if lt>0.9 else 0; z0,z1,fx,fy=1.0,1.1,0.5,0.62
    elif li==10:  # doesn't flinch
        post.append(('fallsocks',lt)); HH['shake']=0; G.update(mood='angry',sy=1-0.08*abs(math.sin(lt*6)))
        z0,z1,fx,fy=1.08,1.18,0.55,0.6
    elif li==11:  # pumpkin throw
        HH['ph']='none'; u=lt-1.4; post.append(('aura',HX,GY-330,200,(255,140,40)))
        if lt<0.9: px,py=hx-60*sm(clamp(lt/0.9)),hy-180*sm(clamp(lt/0.9)); sc=0.79+0.4*sm(clamp(lt/0.9))
        else: e=clamp((lt-0.9)/0.5); px,py=lerp(hx-60,GX+20,e),lerp(hy-180,GB-200,e)-120*math.sin(math.pi*e); sc=1.19
        if u<0: post.append(('pump',px,py,sc,lt*720 if lt>0.9 else 0))
        else: post+=[('pump',GX+20-160*clamp(u),GB-200-300*math.sin(math.pi*clamp(u/1.2)),1.0,u*900),('ring',GX,GB-200,clamp(u/0.6),600),('fire',GX,GB-120,clamp(u/1.0))]; G.update(mood='dizzy',rot=-15*math.exp(-u*3),tint=((40,30,30),0.4*clamp(u*3)))
        if 0.9<lt<1.4: post.append(('speed',GX+250,GB-220))
        z0,z1,fx,fy=1.0,1.05,0.45,0.62
    elif li==12:  # boomerang back + singed
        HH['ph']='none'; e=sm(clamp(lt/1.0)); px,py=lerp(GX-140,hx,e),lerp(GB-500,hy,e)-200*math.sin(math.pi*e)
        if e<1: post.append(('pump',px,py,1.0,e*900))
        else: HH['ph']='hold'
        G.update(mood='dizzy',tint=((40,30,30),0.4)); post.append(('smoke',GX,GB-380,lt))
        z0,z1,fx,fy=1.0,1.1,0.4,0.62
    elif li==15:  # lasso
        G.update(tint=((40,30,30),0.25),sy=1+0.08*math.sin(lt*16)); e=sm(clamp(lt/0.8)); post.append(('lassoup',GX,GB-330,lt,e))
        z0,z1,fx,fy=1.0,1.12,0.4,0.6
    elif li==16:  # pull pull
        G.update(tint=((40,30,30),0.25),rot=8+6*math.sin(lt*9),sx=1+0.12*abs(math.sin(lt*4.5))); hr=hand_r(HX,GY)
        post.append(('rope',GX+60,GB-300,HX+40,GY-420,lt)); post.append(('loop',HX+40,GY-420))
        HH['rot']=0; z0,z1,fx,fy=1.0,1.1,0.45,0.62
    elif li==17:  # pings back
        if lt<1.2: G.update(tint=((40,30,30),0.25),rot=12,sx=1.2); post.append(('rope',GX+60,GB-300,HX+40,GY-420,lt)); post.append(('loop',HX+40,GY-420))
        else:
            e=clamp((lt-1.2)/0.4); G.update(tint=((40,30,30),0.25),x=lerp(GX,HX-110,e),base=GB-200*math.sin(math.pi*e)-200*e,rot=-40*e)
            if lt>1.6: k=clamp((lt-1.6)/0.9); G.update(x=lerp(HX-110,GX,k),base=GB-200*(1-k)-260*math.sin(math.pi*k),rot=-40-320*k,mood='dizzy'); post.append(('stars',HX-90,GY-420,clamp((lt-1.6)/0.6),12))
            if lt<1.6: post.append(('speed',GX+140,GB-300))
        z0,z1,fx,fy=1.0,1.06,0.45,0.62
    elif li==18:  # wind up (slow-mo)
        w=sm(clamp(lt/2.4)); HH['ph']='none'; post.append(('pump',hx-40*w,hy-200*w,0.79+0.5*w,0,True)); post.append(('aura',HX,GY-330,int(220+110*w),(255,120,40)))
        G.update(tint=((40,30,30),0.25),sy=1-0.15*w,sx=1+0.1*w); post.append(('aura',GX,GB-200,int(150+60*w),(140,230,120)))
        pre.append(('dim',70)); shk=int(6*w); z0,z1,fx,fy=1.0,1.2,0.42,0.62
    elif li==19:  # collision
        HH['ph']='none'; c=(420,1200)
        if lt<0.8:
            e=sm(clamp(lt/0.8)); post.append(('pump',lerp(hx-40,c[0]+40,e),lerp(hy-200,c[1],e),1.3,lt*720)); G.update(x=lerp(GX,c[0]-90,e),base=lerp(GB,c[1]+200,e)-150*math.sin(math.pi*e),rot=30*e,tint=((40,30,30),0.25))
            post.append(('speed',c[0],c[1]))
        else:
            u=lt-0.8; e=clamp(u/0.7); G.update(x=lerp(c[0]-90,250,e),base=lerp(c[1]+200,1260,e)-300*math.sin(math.pi*e),rot=30+600*e,mood='dizzy',tint=((40,30,30),0.25),a=1.0 if e<0.98 else 0.0)
            post+=[('ring',c[0],c[1],clamp(u/0.7),900),('stars',c[0],c[1],clamp(u/0.9),16),('fire',c[0],c[1]+40,clamp(u/1.2)),('pump',c[0]+60+300*clamp(u),c[1]-300*math.sin(math.pi*clamp(u/1.1))+200*clamp(u),1.1,u*900)]
            post.append(('debris',c[0],c[1],clamp(u/1.4),17)); shk=14 if u<0.6 else 0
            if e>=0.98: toe=True
        z0,z1,fx,fy=1.0,1.05,0.48,0.62
    elif li==20:  # in the drawer
        showG=False; toe=True; drw=1.0; post.append(('dizzy',240,1150,lt)); post.append(('pumpret',lt))
        if lt<0.6: shk=8
        z0,z1,fx,fy=1.08,1.0,0.35,0.62; HH['ph']='none' if lt<0.8 else 'hold'
    elif li==21:  # turns to kid
        showG=False; toe=True; p=sm(clamp(lt/(ld*0.9))); HH.update(x=lerp(HX,HX+70,p)); post.append(('dizzy',240,1150,lt)); z0,z1,fx,fy=1.0,1.14,0.6,0.62
    elif li==23:  # reaches under cape
        showG=False; toe=True; HH.update(x=HX+70,rot=-3*sm(clamp(lt/1.5))); ke='scared'; z0,z1,fx,fy=1.0,1.25,0.66,0.62; pre.append(('dim',60))
    elif li==27:  # can't pull alone
        showG=False; toe=True; HH.update(x=HX+70,lit=False,fire=False,cracker=-20+6*math.sin(lt*2)); ke='calm'; post.append(('sad',HX+70,GY-760,lt))
        z0,z1,fx,fy=1.0,1.14,0.6,0.62
    elif li==28:  # kid grabs the other end
        showG=False; toe=True; HH.update(x=HX+70,lit=True,fire=True); ke='calm'; post.append(('pullcr',0.0,lt))
        z0,z1,fx,fy=1.0,1.22,0.68,0.62
    elif li==29:  # snap!
        showG=False; toe=True; HH.update(x=HX+70,gold=lt>1.0); ke='calm'; sp=sm(clamp((lt-1.0)/0.2)) if lt>0.95 else 0.0
        post.append(('pullcr',sp,lt))
        if lt>1.0: post+=[('confetti',770,1250,clamp((lt-1.0)/1.4)),('crownfly',lt-1.0),('ring',770,1250,clamp((lt-1.0)/0.5),600)]; shk=10 if lt<1.3 else 0
        z0,z1,fx,fy=1.0,1.12,0.66,0.62
    elif li==30:  # crown on the pumpkin
        showG=False; toe=True; p=sm(clamp((lt-0.3)/1.0)); hx2,hy2=hand_l(HX+70,GY); ke='calm'
        if p<1: HH.update(x=HX+70,gold=True); post.append(('crown',lerp(KX-40,hx2,p),lerp(1250,hy2-55,p)-200*math.sin(math.pi*p),0.9,-20*(1-p)))
        else: HH.update(x=HX+70,crowned=True,gold=True); post.append(('hearts',hx2,hy2-140,lt)); post.append(('stars',hx2,hy2-60,clamp((lt-1.3)/0.8),12))
        z0,z1,fx,fy=1.0,1.14,0.5,0.6
    elif li==31:  # gremlin wakes, plastic toy
        HH.update(x=HX+70,crowned=True,gold=True); ke='calm'; e=sm(clamp((lt-0.2)/0.8)); G.update(x=lerp(240,GX,e),base=lerp(1240,GB,e)-220*math.sin(math.pi*e),mood='happy',tint=((40,30,30),0.15))
        post.append(('toy',GX+90,GB-260+10*math.sin(lt*5))) if lt>1.0 else None
        if lt>1.0: post.append(('hearts',GX,GB-420,lt))
        z0,z1,fx,fy=1.0,1.1,0.45,0.62
    elif li==32:  # end
        HH.update(x=HX+70,crowned=True,gold=True,base=GY-6*abs(math.sin(lt*3))); ke='calm'; G.update(x=GX,mood='happy',base=GB-14*abs(math.sin(lt*4))); post.append(('toy',GX+90,GB-260))
        post.append(('hearts',HX,GY-760,lt*0.7)); z0,z1,fx,fy=1.0,1.18,0.32,0.6
    # ---- draw
    tf=None
    if toe:
        def tf(im_,d_): grem(im_,240,DRAW[1]+40,0.5,'dizzy',rot=180+8*math.sin(t*3),tint=((40,30,30),0.3),shadow=False)
    im=BG(t,win,rat,drw,dsh,toe=tf)
    for p in pre:
        if p[0]=='dim': im.alpha_composite(Image.new('RGBA',(W,H),(10,10,40,p[1])))
    for p in post:
        if p[0]=='aura': aura(im,p[1],p[2],p[3],t,p[4],k=1.0)
    kid(im,t,ke,ksleep)
    if showH: horse(im,t,**HH)
    if showG and G.get('a',1)>0: grem(im,G.pop('x'),G.pop('base'),**G)
    d=ImageDraw.Draw(im,'RGBA')
    for p in post:
        n=p[0]
        if n=='ring': shock_ring(im,p[1],p[2],p[3],rmax=p[4])
        elif n=='stars': stars_burst(im,p[1],p[2],p[3],n=p[4]) if 0<p[3]<1 else None
        elif n=='debris': debris(im,p[1],p[2],p[3],seed=p[4],n=20,col=(240,240,255) if li==0 else (255,170,60)) if 0<p[3]<1 else None
        elif n=='speed': speedlines(im,t,p[1],p[2],n=14,a=120)
        elif n=='dizzy': dizzy(im,p[1],p[2],p[3])
        elif n=='smoke': smoke(im,p[1],p[2],p[3])
        elif n=='hearts': hearts(im,p[1],p[2],p[3])
        elif n=='pump': pump(im,p[1],p[2],t,p[3],True,p[4] if len(p)>4 else 0)
        elif n=='fire':
            if 0<p[3]<1: halo(im,p[1],p[2],int(260*(1-p[3])+60),(255,140,40),int(220*(1-p[3]))); flames(im,p[1],p[2],t,1.6*(1-p[3])+0.2,1-p[3])
        elif n=='socks_fly':
            r=random.Random(40); e=clamp(p[1]/1.4)
            for q in range(10): sockshape(d,lerp(240,240+r.uniform(-200,700),e),lerp(1220,1220+r.uniform(-500,200),e)-300*math.sin(math.pi*e)+400*e*e,e*8+q,0.9,col=SCOL[q%5],a=int(255*clamp(2-2*e)))
        elif n=='barrage':
            r=random.Random(9); lt_=p[1]
            for q in range(14):
                st=p[2]+q*0.1; e=clamp((lt_-st)/0.45)
                if 0<e<1: sockshape(d,lerp(GX+60,HX-40,e)+r.uniform(-20,20),lerp(GB-260,GY-420+r.uniform(-140,140),e)-120*math.sin(math.pi*e),lt_*12+q,1.2,col=SCOL[q%5])
            if lt_>0.9: debris(im,HX-40,GY-420,clamp((lt_-0.9)/1.2),seed=10,n=16,col=(240,240,240))
        elif n=='fallsocks':
            r=random.Random(12)
            for q in range(10): e=clamp(p[1]/1.2+r.uniform(-0.2,0)); sockshape(d,HX-80+q*20+r.uniform(-30,30),lerp(GY-480+r.uniform(-60,60),GY-30,e*e),q+e*3,1.0,col=SCOL[q%5])
        elif n=='lassoup':
            lt_,e=p[3],p[4]; tip=whip_rope(im,p[1],p[2],lerp(p[1],p[1]+60,e),lerp(p[2],p[2]-500,e),t); loop_(im,tip[0],tip[1]-30,lerp(30,120,e),t)
        elif n=='rope': whip_rope(im,p[1],p[2],p[3],p[4],t*0.4,amp=10*math.sin(p[5]*9))
        elif n=='loop': loop_(im,p[1],p[2],60,t)
        elif n=='pumpret':
            u=p[1]
            if u<0.8: e=sm(clamp(u/0.8)); pump(im,lerp(780,hx,e),lerp(1100,hy,e)-200*math.sin(math.pi*e),t,1.0,True,u*700)
        elif n=='sad':
            dd=ImageDraw.Draw(im,'RGBA'); e=(p[3]*0.6)%1; dd.ellipse([p[1]-150-12,p[2]+e*120-18,p[1]-150+12,p[2]+e*120+18],fill=(140,200,255,int(230*(1-e))))
        elif n=='pullcr':
            hr=hand_r(HX+70,GY); kx,ky=KX-40,1330; sp=p[1]; mx,my=(hr[0]+kx)/2,(hr[1]-30+ky)/2
            ang=-math.degrees(math.atan2(ky-(hr[1]-30),kx-hr[0])); cr(im,mx,my,0.5,ang,split=sp*3)
            dd=ImageDraw.Draw(im,'RGBA'); dd.ellipse([kx+10,ky-18,kx+44,ky+18],fill=(244,222,200,255),outline=(30,30,40,255),width=4)
        elif n=='confetti': confetti(im,p[1],p[2],p[3],seed=29)
        elif n=='crownfly':
            u=p[1]; e=clamp(u/1.6); crown(im,770+40*e,1250-420*math.sin(math.pi*min(1,e*0.9))+120*e,0.9,rot=u*200 if e<1 else 0)
        elif n=='crown': crown(im,p[1],p[2],p[3],p[4])
        elif n=='toy': toy(im,p[1],p[2],1.0)
    if li in HITS: z0=z1=punch(lt0,hs,0.12)
    frm=cam(im,lt,ld,z0,z1,fx,fy,shake=shk,sd=li)
    hp={0:(HX,GY-60),7:(HX-80,GY-60),8:(HX-110,GY-60),9:(HX-40,GY-420),11:(GX,GB-200),17:(HX-90,GY-420),19:(420,1200),29:(770,1250)}
    for h in hs: frm=hit(frm,lt0,h,*hp[li],seed=li+int(h*10),big=1.9 if li==19 else 0.9)
    if li==0: frm=sticker(frm,"KRASH!",640,500,lt-0.4,seed=30,col=(200,235,255),size=0.85)
    if li==4: frm=sticker(frm,"BOING!",560,760,lt-0.2,seed=4,col=(140,230,120),size=0.8)
    if li==7: frm=sticker(frm,"CHOMP!",640,900,lt0-1.0,seed=7,col=(255,214,60),size=0.85)
    if li==8: frm=sticker(frm,"FLICK!",560,860,lt0-0.8,seed=8,col=(255,255,255),size=0.7)
    if li==9: combo(frm,3,lt0-1.7,y=820)
    if li==11: frm=sticker(frm,"FWOOSH!",440,760,lt0-1.4,seed=11,col=(255,150,50),size=0.9)
    if li==13: frm=sticker(frm,"TSSSSS!",620,620,lt-0.6,seed=13,col=(200,235,255),size=0.85)
    if li==17: frm=sticker(frm,"BONK!",560,800,lt0-1.6,seed=17,col=(255,214,60),size=0.85)
    if li==19: frm=sticker(frm,"KA-BOOOM!",560,760,lt0-0.8,seed=19,col=(255,214,60),size=1.05)
    if li==20: frm=sticker(frm,"THUNK!",420,900,lt-0.1,seed=20,col=(255,255,255),size=0.7)
    if li==29: frm=sticker(frm,"KRAK!",640,820,lt0-1.0,seed=29,col=(255,90,90),size=0.95)
    return frm
def overlay(li,lt,ld,t,frm,full):
    if 7<=li<=20 and not full:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"GREMLIN","HORSEMAN",dl,dr)
    pills={7:("BOOT BITE",(60,110,200)),8:("CRUMB FLICK",(170,40,40)),9:("SOCK BARRAGE",(60,110,200)),11:("PUMPKIN FIREBALL",(170,40,40)),
           15:("SOCK LASSO",(60,110,200)),18:("FINAL THROW",(170,40,40))}
    if li in pills and not full: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
SFX=[(0,0.0,'rumble',.6),(0,0.1,'clink',.6),(0,0.4,'crack',1.0),(0,0.42,'whoosh2',1.0),(0,0.5,'clink',.9),(0,1.3,'boom',1.3),(0,1.35,'boomS',.8),(0,2.0,'growl',.6),
 (1,0.0,'boom',1.0),(1,0.2,'sizzle',.6),(1,0.8,'growl',.8),(2,0.1,'heart',.8),(2,0.9,'heart',.8),(2,1.6,'heart',.8),(3,0.1,'rumble',.5),(3,0.3,'clink',.5),(3,0.7,'clink',.5),(3,1.1,'clink',.6),(3,1.5,'clink',.6),(3,2.0,'riser',.6),
 (4,0.2,'pop',1.0),(4,0.25,'whoosh2',.9),(4,1.0,'boomS',.9),(4,1.1,'womp',.6),(5,0.0,'shimmer',.9),(5,0.3,'bell',.5),(5,1.4,'growl',.5),(6,0.2,'riser',.6),(6,1.6,'heart',.6),(6,2.3,'heart',.7),
 (7,0.3,'whoosh',.8),(7,1.0,'boomS',1.0),(7,1.02,'clap',.9),(7,1.6,'growl',.5),(8,0.6,'pop',.6),(8,0.8,'boom',1.0),(8,0.9,'whoosh2',.9),(8,1.8,'womp',.6),
 (9,0.4,'whoosh',.6),(9,0.6,'whoosh',.6),(9,0.8,'whoosh',.6),(9,0.9,'boomS',.8),(9,1.3,'boomS',.8),(9,1.7,'boom',1.0),(10,0.2,'pop',.4),(10,0.5,'pop',.4),(10,0.8,'pop',.4),(10,1.6,'womp',.7),
 (11,0.0,'riser',.8),(11,0.4,'sizzle',.6),(11,0.9,'whoosh2',1.0),(11,1.4,'boom',1.4),(11,1.42,'crack',.9),(11,1.5,'sizzle',.8),(12,0.0,'whoosh',.8),(12,0.5,'whoosh',.6),(12,1.0,'clap',.7),(12,1.5,'sizzle',.6),(12,2.4,'womp',.6),
 (13,0.0,'splash',.8),(13,0.6,'sizzle',1.0),(13,1.4,'bell',.4),(14,0.0,'boom',1.0),(14,0.3,'growl',1.0),(14,1.0,'sizzle',.6),(15,0.1,'riser',.6),(15,0.3,'whoosh2',.9),(15,0.8,'crack',.9),
 (16,0.2,'whoosh',.7),(16,0.5,'clap',.6),(16,1.0,'growl',.6),(16,1.4,'clap',.6),(16,2.2,'clap',.6),(17,0.4,'heart',.6),(17,1.2,'pop',1.0),(17,1.25,'whoosh2',1.0),(17,1.6,'boomS',1.1),(17,1.62,'bell',.6),(17,2.4,'womp',.6),
 (18,0.0,'rumble',1.0),(18,0.2,'heart',.9),(18,0.9,'riser',1.2),(18,1.0,'heart',1.0),(18,1.7,'heart',1.0),(18,1.6,'sizzle',.7),
 (19,0.1,'whoosh2',1.0),(19,0.4,'sizzle',.8),(19,0.8,'boom',1.6),(19,0.82,'crack',1.2),(19,0.9,'rumble',1.0),(19,1.3,'whoosh',.8),(20,0.1,'boomS',1.0),(20,0.2,'clink',.6),(20,1.0,'bell',.4),
 (21,0.3,'rumble',.6),(21,1.0,'heart',.7),(21,1.8,'heart',.7),(21,2.6,'heart',.8),(22,0.1,'heart',.9),(22,0.6,'heart',.9),(22,1.2,'heart',.9),(23,0.2,'riser',.8),(23,1.2,'heart',.9),(23,2.0,'heart',1.0),
 (24,0.0,'shimmer',1.0),(24,0.3,'bell',.7),(25,0.3,'pop',.6),(25,1.2,'pop',.5),(26,0.0,'shimmer',.6),(26,0.5,'clap',.4),(26,0.8,'clap',.4),(26,1.3,'boomS',.6),(26,1.5,'whoosh',.6),
 (27,0.4,'bell',.3),(27,1.6,'womp',.4),(28,0.4,'pop',.6),(28,1.2,'shimmer',.6),(29,0.2,'riser',.8),(29,1.0,'boom',1.2),(29,1.02,'crack',1.0),(29,1.1,'shimmer',1.0),(29,1.3,'bell',.6),
 (30,0.3,'whoosh',.5),(30,1.3,'pop',.8),(30,1.35,'shimmer',.8),(30,1.5,'bell',.5),(31,0.2,'pop',.8),(31,0.3,'whoosh2',.6),(31,1.0,'boomS',.5),(31,1.2,'bell',.4),(32,0.6,'bell',.4),(32,2.2,'bell',.3),(32,3.6,'shimmer',.4)]
ST=S7(LINES,SHOTS,scene,overlay,SFX,intro,IL,seed=831,
      Y={'KID','KID.',"KID'S",'SAFE.','CRACKER.','CRACKER?','CRACKER','BUDDY.','CROWN.','FIT.','TOY.','CHRISTMAS','PULL!','SNAPS!','BACK.','BACK!'},
      R={'HORSEMAN.','HORSEMAN','HORSEMAN\'S','HEADLESS','HEAD.','HEAD!','PUMPKIN','FLAMING','WINDOW','THROW...'},
      B={'GREMLIN!','GREMLIN','SOCK','BARRAGE!','LASSO!','BOOT!','ANGRY.','DRAWER.'},minD=MIN,intro_caps=INTRO_CAPS,fade=0.01)
ST.D=[max(0.24*G6.words(x)+0.75,MIN.get(i,0)*0.9,2.0) for i,(m,x) in enumerate(LINES)]
ST.L=[]; _c=IL
for _d in ST.D: ST.L.append(_c); _c+=_d
ST.END=_c+0.6
if __name__=='__main__': print(round(ST.END,1),[round(x,1) for x in ST.L])
