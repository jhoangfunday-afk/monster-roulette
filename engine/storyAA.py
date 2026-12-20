from gen6 import *
from fx6 import *
from eng7 import S7, sheet
from shots import shade, closeup, reaction, sticker
from dualwheel import card, frame as dwframe, A, spin_pos_n, BCY, RCY, BLAB, RLAB
from bg6 import fog, street
import rar as RR, intro6 as I6, sprites7 as M7
from chars2 import SS, INK
import numpy as np
I6.ART.update({'wolf':M7.werewolf,'horse':M7.horseman,'ban':M7.banshee,'gasha':M7.gashadokuro,'moth':M7.mothman,'wen':M7.wendigo})
# Sock Gremlin (COMMON) vs Banshee (RARE) on the kid's street, bin night. FAIR 1V1 - ends in a draw.
# Surprise: the gremlin was never hunting the kid. It was bringing back the kid's tiny dinosaur sock, lost years ago -
# returning lost socks is its job. It gives the freezing Banshee fluffy socks and she hums instead of screaming.
# Standalone: calm ending, no twist.
# Experiment: PREDICTION PROMPT - at ~20 s a VS screen asks "Who wins? Comment GREMLIN or BANSHEE", paid off by the draw.
REDS=[('wolf','WEREWOLF'),('silbon','EL SILBON'),('horse','HEADLESS HORSEMAN'),('sock','SOCK GREMLIN'),('moth','MOTHMAN'),('wen','WENDIGO'),('chupa','CHUPACABRA'),('reaper','GRIM REAPER'),('kappa','KAPPA'),('gasha','GASHADOKURO')]
BLUES=[('mum','MUM'),('roomba','ROOMBA'),('reaper','GRIM REAPER'),('keys','THE KEYS'),('static','STATIC MAN'),('dad','DAD'),('ban','BANSHEE'),('krampus','KRAMPUS'),('shuck','BLACK SHUCK'),('hut',"BABA YAGA'S HUT")]
RT,BT=3,6
RC=[card(shade(I6.ART[k]()),n,i+1,(255,80,80),(255,80,80)) for i,(k,n) in enumerate(REDS)]
BC=[card(shade(I6.ART[k]()),n,i+11,(90,150,255),(90,150,255)) for i,(k,n) in enumerate(BLUES)]
TZ=1.3; RLAND=(1.35,2.9); BLAND=(1.45,3.3); IL=5.0
GK=17  # the whip-vs-scream collision (teaser source)
GY=1470; KX,KB,KS=250,1476,0.5; GX,GS=740,0.8; BX,BYB,BS=470,1360,0.56; BINX=880; LAMP=(181,805)
def teaser(t):
    lt0=0.75+t*0.45; li=GK
    frm=scene(li,lt0,ST.D[li],ST.L[li]+lt0)
    frm=safe_shift(frm); overlay(li,lt0,ST.D[li],ST.L[li]+lt0,frm,True)
    d=ImageDraw.Draw(frm,'RGBA'); pop=0.85+0.15*sm(clamp(t/0.12))
    for k,(txt,col) in enumerate((("CAN A SOCK BEAT",(255,255,255)),("A BANSHEE?",(255,214,60)))):
        sz=int(108*pop)
        while d.textlength(txt,font=A(sz))>860: sz-=2
        d.text((W/2,1170+k*122),txt,font=A(sz),fill=col,anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
    if t<0.08: frm=flash(frm,0.45*(1-t/0.08))
    return frm
def intro(t):
    if t<TZ: return teaser(t)
    frm=dwframe(t,BC,RC,BT,RT,BLAND,RLAND,"17 - BANSHEE","4 - SOCK GREMLIN")
    if t<TZ+0.12: frm=flash(frm,1-(t-TZ)/0.12)
    if t>=RLAND[1] and t-RLAND[1]<2.6: frm=RR.rarity_fx(frm,'COMMON',t-RLAND[1],cy=RCY,seed=2,lab_y=RLAB)
    if t>=BLAND[1] and t-BLAND[1]<2.4: frm=RR.rarity_fx(frm,'RARE',t-BLAND[1],cy=BCY,seed=3,lab_y=BLAB)
    return frm
def intro_events():
    ev=[('whoosh2',0.1,.9),('boom',0.3,1.3),('crack',0.32,.8),('pop',0.05,.6),('whoosh',TZ-0.05,.8)]
    for (a,b),n,T in ((RLAND,len(RC),RT),(BLAND,len(BC),BT)):
        last=0
        for k in range(int((b-a)*30)):
            tt=a+k/30; p=spin_pos_n(tt,a,b,T,n)
            if int(p)>last: last=int(p); ev.append(('tick',tt,.45))
    for nm,off,g in RR.RSFX['COMMON']: ev.append((nm,RLAND[1]+off,g))
    for nm,off,g in RR.RSFX['RARE']: ev.append((nm,BLAND[1]+off,g))
    ev+=[('womp',RLAND[1]+0.3,.6),('riser',IL-0.9,.6),('boom',IL-0.05,1.0)]
    return ev
INTRO_CAPS=[(TZ+0.1,2.6,"Red wheel: the nightmare..."),(2.6,3.4,"Blue wheel: the saviour..."),(3.4,IL,"Can she save the kid?")]
INTRO_MOODS=[(0.0,'fight'),(TZ,'tense'),(2.9,'whimsical'),(3.3,'ominous')]
LINES=[('ominous',"Bin night. Something bursts out of the wheelie bin."),  #0 threat first
('ominous',"The Sock Gremlin. It hunts anything with feet."),            #1 close
('tense',"And it's staring at the kid."),                                #2 react
('ominous',"Then the streetlight flickers..."),                          #3
('fight',"A scream from the sky. The Banshee!"),                         #4
('fight',"She's here to save the kid."),                                 #5 close
('tense',"Who wins? Comment GREMLIN or BANSHEE now."),                   #6 EXPERIMENT: prediction prompt
('tense',"Keep watching. This won't end how anyone thinks."),            #7 open loop (no hint)
('fight',"Round one. The Banshee wails!"),                               #8
('chaos',"The gremlin stretches... and snaps back like elastic!"),       #9
('fight',"Round two. A sock barrage!"),                                  #10
('chaos',"Smelly socks! The Banshee turns green."),                      #11
('fight',"She blasts them away with one screech."),                      #12
('chaos',"Every window on the street cracks."),                          #13
('ominous',"Now the gremlin is really angry."),                          #14 close
('fight',"Final round. It twists into a giant sock whip!"),              #15
('tense',"The Banshee charges her biggest scream ever..."),              #16
('chaos',"They hit at exactly the same time!"),                          #17 GK
('chaos',"Both crash down. Neither can get up."),                        #18
('tense',"A draw. Then the gremlin crawls towards the kid..."),          #19
('tense',"The kid backs into the lamp post."),                           #20 react
('whimsical',"The gremlin holds something out."),                        #21
('whimsical',"A tiny blue sock. With a dinosaur on it."),                #22 insert
('warm',"It's the kid's. Lost in the wash years ago."),                  #23 react
('warm',"The gremlin wasn't hunting. It was bringing it back."),         #24
('warm',"Returning lost socks is its whole job."),                       #25
('warm',"The kid hugs the gremlin. It smells... okay."),                 #26
('whimsical',"Then the Banshee sneezes. She's freezing."),               #27
('warm',"The gremlin gives her fluffy socks."),                          #28
('warm',"For the first time in 300 years, she doesn't scream. She hums."),#29
('calm',"The kid is safe. And every lost sock finds its way home.")]     #30 end
SHOTS=['wide','close','react','wide','wide','close','insert','wide']+['wide']*6+['close','wide','wide','wide','wide','wide','react','wide','insert','react']+['wide']*6+['end']
MIN={0:3.4,4:3.0,6:3.6,8:3.0,9:3.4,10:3.4,11:3.0,12:3.2,13:3.0,15:3.2,16:3.2,17:3.8,18:3.2,21:2.8,22:3.4,24:3.4,25:3.4,28:3.2,29:4.4,30:4.8}
HP=[(100,100)]*8+[(82,100),(82,86),(82,86),(82,72),(62,72),(62,72),(62,72),(62,72),(62,72),(62,72),(0,0)]+[(0,0)]*12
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
def grem(im,x,base,s=GS,t=0,mood='angry',rot=0,sx=1.0,sy=1.0,a=1.0,tint=None):
    sp=GSP(mood)
    if tint: sp=STINT(sp,tint[0],tint[1])
    return put(im,sp,x,base,s,rot=rot,sx=sx,sy=sy,a=a)
def gface(mood='angry'): return S_('gface'+mood,lambda:GSP(mood).crop((20,20,320,330)))
BAN=lambda scream=False: S_('banA'+str(scream),lambda:shade(M7.banshee(scream=scream)))
def ban(im,x,yb,s,t,scream=False,a=1.0,rot=0,glow=True,tint=None,bob=True,socks=False):
    sp=BAN(scream)
    if tint: sp=STINT(sp,tint[0],tint[1])
    yb=yb+(14*math.sin(t*2.4) if bob else 0)
    w=int(sp.width*s); h=int(sp.height*s); p=sp.resize((w,h),Image.BILINEAR)
    if socks:
        q=Image.new('RGBA',(w,h+int(90*s)),(0,0,0,0)); dq=ImageDraw.Draw(q)
        for sg in(-1,1):
            fx=w/2+sg*60*s; dq.rounded_rectangle([fx-26*s,h-120*s,fx+26*s,h+40*s],int(22*s),fill=(255,150,190,255),outline=(60,30,40,255),width=4)
            dq.ellipse([fx-40*s+sg*14*s,h+10*s,fx+40*s+sg*14*s,h+70*s],fill=(255,150,190,255),outline=(60,30,40,255),width=4)
            for k in range(3): dq.line([(fx-22*s,h-90*s+k*26*s),(fx+22*s,h-90*s+k*26*s)],fill=(255,230,240,255),width=5)
        q.alpha_composite(p,(0,0)); p=q
    if rot: p=p.rotate(rot,expand=True,resample=Image.BICUBIC)
    if a<1: p.putalpha(p.getchannel('A').point(lambda v:int(v*a)))
    if glow: halo(im,x,yb-h*0.55,int(h*0.45),(170,220,255),int(70*a))
    im.alpha_composite(p,(int(x-p.width/2),int(yb-p.height/2-h/2)))
def bface(scream=False): return S_('bface'+str(scream),lambda:BAN(scream).crop((50,35,410,430)))
KIDS=lambda e: S_('kidAA'+e,lambda:shade(kidA(e)))
def kid(im,t,x=KX,base=KB,s=KS,e='calm',shake=0,dy=0):
    put(im,KIDS(e),x+math.sin(t*50)*shake,base,s,dy=dy)
# ---------- props / fx
def sockshape(d,x,y,ang,s=1.0,col=(240,240,240),stripe=(90,170,90),a=255):
    ca,sa=math.cos(ang),math.sin(ang)
    def T(px,py): return (x+(px*ca-py*sa)*s,y+(px*sa+py*ca)*s)
    d.polygon([T(-22,-50),T(22,-50),T(22,20),T(50,30),T(50,52),T(-22,52)],fill=col+(a,),outline=(30,30,40,a))
    d.line([T(-22,-34),T(22,-34)],fill=stripe+(a,),width=max(2,int(8*s))); d.line([T(-22,-18),T(22,-18)],fill=stripe+(a,),width=max(2,int(8*s)))
SCOL=[(240,240,240),(230,90,90),(90,140,230),(240,200,80),(200,120,220)]
def dino_sock(im,x,y,s=1.0,ang=0.0):
    c=Image.new('RGBA',(int(220*s),int(260*s)),(0,0,0,0)); d=ImageDraw.Draw(c); k=s
    d.polygon([(60*k,10*k),(140*k,10*k),(140*k,150*k),(200*k,175*k),(200*k,240*k),(60*k,240*k)],fill=(90,150,240,255),outline=(20,30,60,255))
    d.rectangle([60*k,10*k,140*k,40*k],fill=(255,255,255,255),outline=(20,30,60,255),width=4)
    # little dinosaur
    g=(90,200,110,255)
    d.ellipse([78*k,110*k,140*k,150*k],fill=g); d.ellipse([122*k,88*k,152*k,116*k],fill=g); d.polygon([(80*k,128*k),(56*k,118*k),(80*k,140*k)],fill=g)
    for q in range(3): d.polygon([(90*k+q*14*k,112*k),(97*k+q*14*k,98*k),(104*k+q*14*k,112*k)],fill=(240,140,60,255))
    d.ellipse([140*k,96*k,146*k,102*k],fill=(10,10,10,255))
    for q in range(2): d.rectangle([92*k+q*26*k,146*k,100*k+q*26*k,160*k],fill=g)
    if ang: c=c.rotate(ang,expand=True,resample=Image.BICUBIC)
    im.alpha_composite(c,(int(x-c.width/2),int(y-c.height/2)))
def wbin(im,x,base=GY,lid=0.0,shake=0,t=0,full=False):
    d=ImageDraw.Draw(im,'RGBA'); x=x+shake*math.sin(t*55)
    if full:
        r=random.Random(9)
        for q in range(9): sockshape(d,x-80+q*20,base-300-r.uniform(0,50),r.uniform(-1,1),0.9,col=SCOL[q%5])
    d.polygon([(x-100,base-300),(x+100,base-300),(x+88,base),(x-88,base)],fill=(40,90,60,255),outline=(10,24,16,255))
    for q in range(3): d.line([(x-80+q*4,base-240+q*70),(x+80-q*4,base-240+q*70)],fill=(30,70,46,255),width=6)
    d.ellipse([x-96,base-36,x-50,base+8],fill=(20,20,24,255))
    if lid<=0: d.rounded_rectangle([x-110,base-326,x+110,base-296],10,fill=(30,74,48,255),outline=(10,24,16,255),width=5)
def flying_lid(im,x,y,rot):
    c=Image.new('RGBA',(240,60),(0,0,0,0)); ImageDraw.Draw(c).rounded_rectangle([10,10,230,46],10,fill=(30,74,48,255),outline=(10,24,16,255),width=5)
    c=c.rotate(rot,expand=True,resample=Image.BICUBIC); im.alpha_composite(c,(int(x-c.width/2),int(y-c.height/2)))
def lamp(im,t,flick=0.0):
    on=1.0
    if flick>0: on=1.0 if (int(t*14)%3) else 0.15
    halo(im,LAMP[0],LAMP[1],int(150+10*math.sin(t*6)),(255,210,130),int(150*on))
    if on<0.5: d=ImageDraw.Draw(im,'RGBA'); d.ellipse([136,760,226,850],fill=(60,50,40,255))
def wail(im,x,y,lt,dirx=1,n=4,a=230,spread=55,rmax=520,col=(200,235,255)):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*2.2+q/n)%1); r=50+rmax*e; ang=0 if dirx>0 else 180
        d.arc([x-r,y-r,x+r,y+r],ang-spread,ang+spread,fill=col+(int(a*(1-e)),),width=int(14*(1-e))+4)
def stink(im,x,y,lt,n=6,a=200):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*0.9+q/n)%1); px=x-120+q*48+20*math.sin(lt*4+q); py=y-e*260
        pts=[(px+18*math.sin(e*12+k*0.8),py-k*16) for k in range(6)]
        d.line(pts,fill=(150,220,90,int(a*math.sin(math.pi*e))),width=8)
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
def notes(im,x0,y0,x1,y1,lt,n=4,a=220):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*0.45+q/n)%1); x=lerp(x0,x1,e)+30*math.sin(lt*3+q); y=lerp(y0,y1,e)+40*math.sin(lt*2+q*1.3); al=int(a*math.sin(math.pi*e))
        d.ellipse([x-18,y-12,x+18,y+12],fill=(255,255,255,al)); d.line([(x+16,y),(x+16,y-60)],fill=(255,255,255,al),width=6); d.line([(x+16,y-60),(x+40,y-44)],fill=(255,255,255,al),width=6)
def dizzy(im,x,y,lt):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(4):
        a=lt*4+q*math.pi/2; px=x+math.cos(a)*70; py=y+math.sin(a)*22
        d.regular_polygon((px,py,16),5,rotation=lt*200,fill=(255,230,90,255),outline=(0,0,0,255))
def shiver(im,x,y,lt):
    d=ImageDraw.Draw(im,'RGBA')
    for sg in(-1,1):
        for q in range(3):
            xx=x+sg*(120+q*22); d.line([(xx,y-40+q*10),(xx+sg*14,y-20+q*10),(xx,y+q*10)],fill=(200,235,255,220),width=5)
def cracks(im,k,seed=13):
    if k<=0: return
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for (cx,cy) in ((740,1130),(300,1150),(520,1080),(120,1180),(980,1120)):
        for q in range(6):
            a=r.uniform(0,6.28); L=r.uniform(40,110)*k; mx=cx+math.cos(a)*L*0.5+r.uniform(-12,12); my=cy+math.sin(a)*L*0.5+r.uniform(-12,12)
            d.line([(cx,cy),(mx,my),(cx+math.cos(a)*L,cy+math.sin(a)*L)],fill=(255,255,255,230),width=4)
def whip_rope(im,x0,y0,x1,y1,t,amp=60,w=36):
    d=ImageDraw.Draw(im,'RGBA'); pts=[]
    for k in range(21):
        f=k/20; pts.append((lerp(x0,x1,f)+amp*math.sin(f*7+t*14)*f*0.4,lerp(y0,y1,f)-amp*math.sin(f*3.14)))
    d.line(pts,fill=(30,60,30,255),width=w+8); d.line(pts,fill=GREEN+(255,),width=w)
    for k in range(1,20,2): d.line([pts[k],pts[k+1]],fill=(240,240,240,255),width=w-10)
    return pts[-1]
def BG(t,flick=0.0,crk=0.0):
    im=street(); lamp(im,t,flick)
    if crk>0: cracks(im,crk)
    return im
# ---------- scenes
def scene(li,lt0,ld,t):
    HITS={8:[0.8],9:[1.0],10:[0.9,1.3,1.7],12:[0.6],13:[0.3],17:[1.0],18:[0.5]}
    hs=HITS.get(li,[]); lt=remap(lt0,hs); z0,z1,fx,fy,shk=1.0,1.06,0.5,0.62,0
    crk=1.0 if 13<=li<=20 else (sm(clamp(lt/0.4)) if li==13 else 0.0)
    if li==13: crk=sm(clamp((lt-0.3)/0.4))
    if li==1:
        f=closeup(BG(t),gface('angry'),None,lt,col=(120,230,120)); return f,True
    if li==2: return reaction(BG(t),KIDS('shock'),lt,shake=6),True
    if li==5: return closeup(BG(t),bface(False),None,lt,col=(150,210,255)),True
    if li==6:  # prediction VS screen
        f=Image.new('RGBA',(W,H),(0,0,0,255)); d=ImageDraw.Draw(f,'RGBA'); sl=40*math.sin(lt*2)
        d.polygon([(0,0),(W,0),(W,760+sl),(0,1160+sl)],fill=(150,30,40,255)); d.polygon([(0,1160+sl),(W,760+sl),(W,H),(0,H)],fill=(30,60,150,255))
        for q in range(14):
            e=((lt*1.4+q/14)%1); d.line([(0,200+q*100+e*60),(W,140+q*100+e*60)],fill=(255,255,255,18),width=10)
        g=gface('angry').resize((420,434)); b=bface(False).resize((380,514))
        p=sm(clamp(lt/0.35)); f.alpha_composite(g,(int(lerp(-420,70,p)),560)); f.alpha_composite(b,(int(lerp(W,600,p)),930))
        sc=1+0.12*math.sin(lt*9) if lt>0.35 else sm(clamp(lt/0.35))*1.3
        d=ImageDraw.Draw(f,'RGBA'); d.text((540,1000),"VS",font=A(max(8,int(200*sc))),fill=(255,214,60),anchor='mm',stroke_width=12,stroke_fill=(0,0,0))
        # comment bubble icon
        bx,by=180,1340; bb=1+0.08*math.sin(lt*7)
        d.rounded_rectangle([bx-80*bb,by-56*bb,bx+80*bb,by+44*bb],30,fill=(255,255,255,255),outline=(0,0,0,255),width=6)
        d.polygon([(bx-30,by+40*bb),(bx-56,by+90*bb),(bx+6,by+40*bb)],fill=(255,255,255,255))
        for q in range(3): d.ellipse([bx-46+q*36,by-12,bx-26+q*36,by+8],fill=(40,40,50,255))
        return f.convert('RGB'),True
    if li==14:
        f=closeup(BG(t,crk=1.0),gface('angry'),None,lt,col=(255,60,40),tilt=-6).convert('RGBA'); bang(f,860,640,lt,"!")
        d=ImageDraw.Draw(f,'RGBA')
        for q in range(6): e=((lt*1.4+q/6)%1); d.ellipse([300+q*90-20*e,820-e*260,340+q*90+20*e,860-e*260],fill=(240,240,240,int(170*(1-e))))
        return f.convert('RGB'),True
    if li==20: return reaction(BG(t,crk=1.0),KIDS('shock'),lt,shake=7),True
    if li==22:  # insert: the tiny sock
        f=BG(t,crk=1.0).convert('RGB').resize((W//6,H//6)).filter(ImageFilter.GaussianBlur(3)).resize((W,H)).convert('RGBA')
        f.alpha_composite(Image.new('RGBA',(W,H),(10,20,60,140))); halo(f,540,960,420,(140,190,255),150)
        stars_burst(f,540,960,(lt*0.5)%1,n=10,col=(200,230,255))
        dino_sock(f,540,960+10*math.sin(lt*3),s=2.6*(0.9+0.1*sm(clamp(lt/0.5))),ang=8*math.sin(lt*1.5))
        return f.convert('RGB'),True
    if li==23:
        f=reaction(BG(t,crk=1.0),KIDS('calm'),lt,shake=0).convert('RGBA'); dino_sock(f,860,1330,1.1,ang=-10); hearts(f,540,700,lt,5); return f.convert('RGB'),True
    # ---- wide street shots
    im=BG(t,1.0 if li==3 else 0.0,crk); d=ImageDraw.Draw(im,'RGBA')
    gx,gb,gm,grot,gsx,gsy,ga,gtint=GX,GY,'angry',0,1.0,1.0,1.0,None
    bx,byb,bsc,brot,ba,btint,bsocks,bscr=BX,BYB,BS,0,1.0,None,False,False
    showb=li>=4; ke,kshake=('scared' if li<=21 else 'calm'),(3 if 2<=li<=21 else 0)
    binlid=1.0; binfull=False; ditem=None; post=[]
    bnc=lambda f=4: 8*abs(math.sin(t*f))
    if li==0:
        showb=False; binlid=1.0 if lt>0.5 else 0.0
        e=sm(clamp((lt-0.5)/0.9)); gx=lerp(BINX,GX,e); gb=lerp(GY-200,GY,e)-280*math.sin(math.pi*e); ga=1.0 if lt>0.5 else 0.0
        if lt<0.5: post.append(('binshake',))
        if 0.5<lt<2.4: e2=(lt-0.5)/1.9; post.append(('lid',BINX-260*e2,GY-330-700*e2+900*e2*e2,e2*600))
        if lt>0.5: debris(im,BINX,GY-320,clamp((lt-0.5)/1.2),seed=3,n=18,col=(120,110,90))
        if lt>1.4 and lt<1.7: shk=10
        z0,z1,fx,fy=1.14,1.0,0.6,0.62; ke='shock'
    elif li==3:
        showb=False; gx=lerp(GX,GX-120,sm(clamp(lt/ld))); gb=GY-bnc(5); z0,z1,fx,fy=1.0,1.1,0.4,0.62
        im.alpha_composite(Image.new('RGBA',(W,H),(0,0,20,int(70+40*math.sin(t*20)))))
    elif li==4:
        p=sm(clamp(lt/1.2)); byb=lerp(500,BYB,p); ba=clamp(lt/0.4); bscr=True; gx=GX-120+lerp(0,140,sm(clamp((lt-0.6)/0.5))); gsx=1+0.2*math.sin(lt*30)*clamp(1-(lt-0.6)) if lt>0.6 else 1.0
        if lt>0.4: post.append(('wail',bx,byb-380,lt,1,5,560))
        shk=6 if 0.6<lt<1.6 else 0; z0,z1,fx,fy=1.0,1.08,0.5,0.6
    elif li==7:
        bscr=False; z0,z1,fx,fy=1.0,1.16,0.55,0.62; gb=GY-bnc(6)
        aura(im,GX,GY-180,200,t,(140,230,120),k=1.0); aura(im,BX,BYB-260,230,t,(170,220,255),k=1.0)
    elif li==8:  # wail
        bscr=lt>0.3; gsx=lerp(1.0,0.55,sm(clamp((lt-0.6)/0.6))); gsy=lerp(1.0,1.45,sm(clamp((lt-0.6)/0.6)))
        if lt>0.3: post.append(('wail',bx+80,byb-380,lt,1,5,520))
        z0,z1,fx,fy=1.0,1.1,0.55,0.62; shk=4 if lt>0.8 else 0
    elif li==9:  # snap back
        e=sm(clamp((lt-0.6)/0.4)); gsx=lerp(0.55,1.0,e) if lt<1.0 else 1.0; gsy=lerp(1.45,1.0,e) if lt<1.0 else 1.0
        if lt<0.6: gsx=0.55+0.05*math.sin(lt*40); gsy=1.45
        if 0.6<=lt<1.0: gx=lerp(GX,BX+150,e); gb=GY-120*math.sin(math.pi*e)
        if lt>=1.0:
            e3=sm(clamp((lt-1.0)/0.8)); gx=lerp(BX+150,GX-40,e3); bx=lerp(BX,BX-170,e3); brot=lerp(0,22,e3)*(1-clamp((lt-2.2)/0.8))
            if lt<1.6: afterimage(im,BAN(True).resize((150,280)),[(lerp(BX,bx,q/4),byb-80) for q in range(1,4)],70)
            shock_ring(im,BX+40,byb-260,clamp((lt-1.0)/0.5),rmax=420)
        if 0.6<=lt<1.0: afterimage(im,GSP().resize((170,260)),[(lerp(GX,gx,q/4),GY) for q in range(1,4)],80); speedlines(im,t,gx,GY-200,n=12,a=110)
        z0,z1,fx,fy=1.0,1.08,0.45,0.62
    elif li==10:  # sock barrage
        gb=GY-bnc(8); bscr=False
        r=random.Random(10)
        for q in range(14):
            st=0.4+q*0.1; e=clamp((lt-st)/0.5)
            if 0<e<1: sockshape(d,lerp(GX-100,BX+60,e)+r.uniform(-20,20),lerp(GY-260,byb-300+r.uniform(-120,120),e)-120*math.sin(math.pi*e),lt*12+q,1.2,col=SCOL[q%5])
        if lt>0.9: debris(im,BX+40,byb-320,clamp((lt-0.9)/1.2),seed=10,n=16,col=(240,240,240))
        bx=BX-30*sm(clamp((lt-0.9)/1.2)); z0,z1,fx,fy=1.0,1.1,0.5,0.62
    elif li==11:  # stink
        bx=BX-30; btint=((120,200,80),0.45*sm(clamp(lt/0.8))); post.append(('stink',bx,byb-420,lt)); gm='happy' if lt>1.4 else 'angry'
        r=random.Random(11)
        for q in range(7): sockshape(d,bx-120+q*42,byb-200+r.uniform(-140,80),r.uniform(-1,1),1.0,col=SCOL[q%5])
        z0,z1,fx,fy=1.0,1.18,0.42,0.62
    elif li==12:  # screech blasts socks away
        bx=BX-30; bscr=True; post.append(('wail',bx+80,byb-380,lt*1.4,1,6,640))
        r=random.Random(12)
        for q in range(10):
            e=clamp((lt-0.6)/1.2); sockshape(d,lerp(bx,1150,e)+q*14,byb-420+r.uniform(-200,140)-200*e,lt*10+q,1.1,col=SCOL[q%5],a=int(255*(1-e)))
        e=sm(clamp((lt-0.6)/0.8)); gx=lerp(GX,GX+110,e); grot=-12*e*(1-clamp((lt-1.6)/0.6))
        if 0.6<lt<1.4: speedlines(im,t,GX,GY-200,n=14,a=120)
        z0,z1,fx,fy=1.0,1.08,0.5,0.62; shk=6 if lt>0.6 else 0
    elif li==13:  # windows crack
        bx=BX-30; bscr=lt<1.6; gx=GX+110
        if lt<1.6: post.append(('wail',bx+80,byb-380,lt*1.4,1,6,700)); post.append(('wail',bx-80,byb-380,lt*1.4,-1,6,700))
        if lt>0.3: debris(im,740,1130,clamp((lt-0.3)/1.4),seed=13,n=24,col=(220,240,255)); debris(im,300,1150,clamp((lt-0.3)/1.4),seed=14,n=14,col=(220,240,255))
        z0,z1,fx,fy=1.06,1.0,0.5,0.6; shk=7 if lt<1.4 else 0
    elif li==15:  # whip
        gx=GX+40; e=sm(clamp(lt/0.8)); grot=lerp(0,-10,e); gsy=1.0+0.1*math.sin(lt*16)
        post.append(('whip',gx,GY-300,lerp(gx,gx-40,e),lerp(GY-300,GY-900,e),t))
        speedlines(im,t,gx,GY-400,n=12,a=100); z0,z1,fx,fy=1.0,1.12,0.55,0.6; bx=BX-30
    elif li==16:  # charge scream (slow-mo)
        gx=GX+40; post.append(('whip',gx,GY-300,gx-40,GY-900,t*0.2))
        im.alpha_composite(Image.new('RGBA',(W,H),(30,40,90,70))); bx=BX-30; bscr=lt>1.6
        aura(im,bx,byb-260,int(260+40*sm(clamp(lt/1.6))),t,(170,220,255),k=sm(clamp(lt/1.0))); speedlines(im,t,bx,byb-260,n=16,a=90)
        if lt>1.6: post.append(('wail',bx+80,byb-380,(lt-1.6)*0.3,1,3,300))
        z0,z1,fx,fy=1.0,1.22,0.38,0.6
    elif li==17:  # collision
        bx=BX-30; bscr=True; gx=GX+40
        if lt<1.0:
            e=sm(clamp(lt/1.0)); post.append(('whip',gx,GY-300,lerp(gx-40,560,e),lerp(GY-900,GY-520,e),t)); post.append(('wail',bx+80,byb-380,lt*1.6,1,5,int(lerp(150,420,e))))
        else:
            e=sm(clamp((lt-1.0)/1.0)); gx=lerp(GX+40,790,e); grot=lerp(0,-70,e); bx=lerp(BX-30,200,e); byb=lerp(BYB,955,e)-200*math.sin(math.pi*e); brot=lerp(0,90,e); bsc=lerp(BS,0.5,e)
            shock_ring(im,560,GY-520,clamp((lt-1.0)/0.7),col=(255,255,255),rmax=900); stars_burst(im,560,GY-520,clamp((lt-1.0)/0.9),n=14,col=(255,230,120))
            debris(im,560,GY-520,clamp((lt-1.0)/1.4),seed=17,n=30,col=(240,240,240)); debris(im,560,GY-520,clamp((lt-1.0)/1.4),seed=18,n=20,col=(120,200,120))
            if e<1: afterimage(im,GSP().resize((170,260)),[(lerp(GX+40,gx,q/4),GY) for q in range(1,4)],70)
        z0,z1,fx,fy=1.0,1.05,0.52,0.62
    elif li==18:  # both down
        gx,grot,gm=790,-80,'dizzy'; bx,byb,brot,bscr,bsc=200,955,90,False,0.5; ke='shock'
        post.append(('dizzy',760,GY-250,lt)); post.append(('dizzy',200,640,lt+1))
        z0,z1,fx,fy=1.08,1.0,0.5,0.62; shk=8 if lt<0.8 else 0
    elif li==19:  # crawl
        bx,byb,brot,bsc=200,955,90,0.5; p=sm(clamp(lt/(ld*0.9))); gx=lerp(790,540,p); grot=lerp(-80,-10,p); gb=GY
        post.append(('dizzy',200,640,lt+1)); z0,z1,fx,fy=1.0,1.12,0.42,0.62
    elif li==21:  # holds something out
        bx,byb,brot,bsc=200,955,90,0.5; gx=480; gm='happy'; z0,z1,fx,fy=1.0,1.16,0.32,0.62
        post.append(('hold',gx-130,GY-250,lt)); bang(im,KX,GY-420,lt,"?") if lt>1.0 else None; kshake=0
    elif li==24:  # gives it back
        bx,byb,brot,bsc=200,955,90,0.5; gx=480; gm='happy'; ke='calm'; hearts(im,gx,GY-420,lt,4)
        p=sm(clamp(lt/1.4)); post.append(('hold',lerp(gx-130,KX+80,p),lerp(GY-250,KB-150,p),lt)); z0,z1,fx,fy=1.0,1.1,0.35,0.62
    elif li==25:  # its job: bin full of lost socks flying home
        bx,byb,brot,bsc=200,955,90,0.5; gx=560; gm='happy'; ke='calm'; binfull=True; binlid=1.0
        r=random.Random(25)
        for q in range(8):
            e=((lt*0.5+q/8)%1); tx,ty=[(740,1130),(560,1000),(300,1050),(980,1000),(120,1100),(820,900),(420,980),(660,880)][q]
            sockshape(d,lerp(BINX,tx,e),lerp(GY-330,ty,e)-260*math.sin(math.pi*e),e*8+q,0.9,col=SCOL[q%5],a=int(255*min(1,(1-e)*3)))
        post.append(('kidsock',)); z0,z1,fx,fy=1.0,1.08,0.5,0.6
    elif li==26:  # hug
        bx,byb,brot,bsc=200,955,90,0.5; gx=KX+170; gm='happy'; ke='calm'; hearts(im,KX+80,GY-380,lt,5); post.append(('kidsock',))
        z0,z1,fx,fy=1.0,1.14,0.3,0.62
        if lt>1.6: post.append(('stinkS',KX+170,GY-300,lt))
    elif li==27:  # sneeze
        gx=KX+190; gm='happy'; ke='calm'; post.append(('kidsock',))
        p=sm(clamp(lt/0.8)); bx=lerp(200,BX+60,p); byb=lerp(955,BYB,p); brot=lerp(90,0,p); bsc=lerp(0.5,BS,p); btint=((150,210,255),0.35)
        if lt>1.2: shk=6 if lt<1.6 else 0; post.append(('shiver',bx,byb-300,lt))
        z0,z1,fx,fy=1.0,1.1,0.55,0.6
    elif li==28:  # socks given
        gx=KX+190; gm='happy'; ke='calm'; bx=BX+60; post.append(('kidsock',))
        bsocks=lt>1.0; btint=((150,210,255),0.35*(1-sm(clamp((lt-1.0)/0.8))))
        if lt<1.0: d2=ImageDraw.Draw(im,'RGBA'); sockshape(d2,lerp(gx,bx,lt),lerp(GY-300,byb-80,lt)-120*math.sin(math.pi*lt),lt*6,1.0,col=(255,150,190)); sockshape(d2,lerp(gx,bx,lt)+40,lerp(GY-300,byb-60,lt)-120*math.sin(math.pi*lt),lt*6+1,1.0,col=(255,150,190))
        if lt>1.0: stars_burst(im,bx,byb,clamp((lt-1.0)/1.2),n=10,col=(255,180,210)); hearts(im,bx,byb-560,lt,3)
        z0,z1,fx,fy=1.0,1.12,0.55,0.6
    elif li in (29,30):
        gx=KX+190; gm='happy'; ke='calm'; bx=BX+60; bsocks=True; post.append(('kidsock',))
        post.append(('notes',bx,byb-520,lt))
        if li==29: z0,z1,fx,fy=1.0,1.16,0.5,0.58
        else:
            fog(im,t,30); z0,z1,fx,fy=1.12,1.0,0.5,0.62
            r=random.Random(30)
            for q in range(5):
                e=((lt*0.35+q/5)%1); sockshape(d,lerp(-60,1140,e),900-240*math.sin(math.pi*e)+q*30,e*6+q,0.8,col=SCOL[q%5])
    # ---- draw
    if li>=21: wbin(im,BINX if li!=0 else BINX,GY,0 if binlid<1 else 1,full=binfull)
    elif li==0: pass
    else: wbin(im,BINX,GY,1)
    if li==0: wbin(im,BINX,GY,0 if lt<0.5 else 1,shake=6 if lt<0.5 else 0,t=t)
    if showb and ba>0: ban(im,bx,byb,bsc,t,scream=bscr,a=ba,rot=brot,tint=btint,bob=brot==0,socks=bsocks)
    if ga>0: grem(im,gx,gb,GS,t,gm,grot,gsx,gsy,ga,gtint)
    kid(im,t,KX,KB,KS,ke,shake=kshake)
    for pr in post:
        if pr[0]=='lid': flying_lid(im,pr[1],pr[2],pr[3])
        elif pr[0]=='wail': wail(im,pr[1],pr[2],pr[3],pr[4],pr[5],rmax=pr[6])
        elif pr[0]=='stink': stink(im,pr[1],pr[2],pr[3])
        elif pr[0]=='stinkS': stink(im,pr[1],pr[2],pr[3],n=3,a=120)
        elif pr[0]=='whip': whip_rope(im,pr[1],pr[2],pr[3],pr[4],pr[5])
        elif pr[0]=='dizzy': dizzy(im,pr[1],pr[2],pr[3])
        elif pr[0]=='hold': dino_sock(im,pr[1],pr[2],0.6,ang=10*math.sin(pr[3]*3))
        elif pr[0]=='kidsock': dino_sock(im,KX+90,KB-150,0.55,ang=-10)
        elif pr[0]=='shiver': shiver(im,pr[1],pr[2],pr[3])
        elif pr[0]=='notes': notes(im,pr[1],pr[2],pr[1]+260,pr[2]-280,pr[3])
    if li in HITS: z0=z1=punch(lt0,hs,0.12)
    frm=cam(im,lt,ld,z0,z1,fx,fy,shake=shk,sd=li)
    hp={8:(GX,GY-260),9:(BX+60,BYB-300),10:(BX+40,BYB-320),12:(GX,GY-260),13:(740,1130),17:(560,GY-520),18:(790,GY-120)}
    for h in hs: frm=hit(frm,lt0,h,*hp[li],seed=li+int(h*10),big=1.8 if li==17 else 0.9)
    if li==0: frm=sticker(frm,"KA-BANG!",560,780,lt-0.5,seed=30,col=(140,230,120),size=0.8)
    if li==4: frm=sticker(frm,"EEEEE!",620,760,lt-0.5,seed=4,col=(150,210,255),size=1.0)
    if li==9: frm=sticker(frm,"TWANG!",560,780,lt0-1.0,seed=9,col=(255,214,60),size=0.95)
    if li==10: combo(frm,3,lt0-1.7,y=820)
    if li==11: frm=sticker(frm,"BLEURGH!",420,760,lt-0.8,seed=11,col=(150,220,90),size=0.8)
    if li==13: frm=sticker(frm,"KRSSSH!",640,760,lt0-0.3,seed=13,col=(200,235,255),size=0.85)
    if li==15: frm=sticker(frm,"CRACK!",560,760,lt-0.8,seed=15,col=(140,230,120),size=0.8)
    if li==17: frm=sticker(frm,"KA-BOOOM!",540,760,lt0-1.0,seed=17,col=(255,214,60),size=1.05)
    if li==27: frm=sticker(frm,"ACHOO!",560,740,lt-1.2,seed=27,col=(150,210,255),size=0.9)
    return frm
def overlay(li,lt,ld,t,frm,full):
    if 8<=li<=19 and not full:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"GREMLIN","BANSHEE",dl,dr)
    pills={8:("BANSHEE WAIL",(60,110,200)),9:("ELASTIC SNAP",(170,40,40)),10:("SOCK BARRAGE",(170,40,40)),12:("SCREECH BLAST",(60,110,200)),
           15:("SOCK WHIP",(170,40,40)),16:("FINAL SCREAM",(60,110,200))}
    if li in pills and not full: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
SFX=[(0,0.0,'rumble',.6),(0,0.5,'boom',1.1),(0,0.52,'clink',.9),(0,0.6,'whoosh2',.8),(0,1.4,'boomS',.8),(0,2.2,'clink',.6),(1,0.0,'boom',1.0),(1,0.2,'growl',.8),(1,1.4,'sizzle',.4),
 (2,0.1,'heart',.8),(2,0.9,'heart',.8),(2,1.6,'heart',.8),(3,0.1,'glitchs',.6),(3,0.8,'glitchs',.5),(3,1.6,'rumble',.6),(4,0.3,'riser',.6),(4,0.5,'siren',.7),(4,0.6,'boom',1.0),(4,1.2,'shimmer',.6),
 (5,0.0,'shimmer',.8),(5,0.3,'bell',.4),(6,0.0,'boom',1.0),(6,0.35,'clap',.8),(6,1.4,'pop',.6),(6,2.2,'pop',.6),(7,0.2,'riser',.6),(7,1.6,'heart',.6),(7,2.3,'heart',.7),
 (8,0.3,'siren',.9),(8,0.8,'boom',1.0),(8,1.0,'womp',.6),(9,0.2,'sizzle',.4),(9,0.6,'whoosh2',.9),(9,1.0,'boom',1.2),(9,1.05,'pop',1.0),(9,1.2,'womp',.6),
 (10,0.4,'whoosh',.6),(10,0.6,'whoosh',.6),(10,0.8,'whoosh',.6),(10,0.9,'boomS',.8),(10,1.3,'boomS',.8),(10,1.7,'boom',1.0),(11,0.3,'sizzle',.6),(11,0.8,'womp',.8),(11,1.4,'pop',.5),
 (12,0.3,'siren',1.0),(12,0.6,'boom',1.1),(12,0.7,'whoosh2',.9),(13,0.2,'siren',.8),(13,0.3,'crack',1.0),(13,0.35,'clink',1.0),(13,0.5,'clink',.8),(13,0.7,'clink',.7),(13,0.9,'clink',.6),
 (14,0.0,'growl',1.1),(14,0.4,'sizzle',.8),(14,1.2,'boomS',.6),(15,0.2,'whoosh2',.9),(15,0.8,'crack',1.1),(15,1.6,'whoosh',.7),(16,0.1,'riser',1.0),(16,0.6,'shimmer',.8),(16,1.6,'siren',.6),
 (17,0.1,'whoosh2',.9),(17,0.4,'siren',.9),(17,1.0,'boom',1.5),(17,1.02,'crack',1.1),(17,1.1,'boom',1.0),(17,1.4,'clink',.6),(18,0.5,'boomS',1.0),(18,0.6,'boomS',.8),(18,1.2,'bell',.4),
 (19,0.3,'rumble',.6),(19,1.0,'heart',.7),(19,1.8,'heart',.7),(19,2.6,'heart',.8),(20,0.1,'heart',.9),(20,0.6,'heart',.9),(21,0.3,'pop',.6),(21,1.0,'pop',.7),
 (22,0.0,'shimmer',1.0),(22,0.4,'bell',.6),(23,0.3,'bell',.5),(23,1.0,'shimmer',.6),(24,0.4,'whoosh',.4),(24,1.4,'pop',.8),(24,1.6,'shimmer',.6),(25,0.3,'pop',.5),(25,1.0,'pop',.5),(25,1.7,'pop',.5),(25,2.4,'pop',.5),
 (26,0.3,'shimmer',.6),(26,1.6,'womp',.4),(27,0.8,'riser',.4),(27,1.2,'pop',1.0),(27,1.25,'boomS',.6),(28,0.3,'whoosh',.5),(28,1.0,'shimmer',.9),(28,1.1,'bell',.5),
 (29,0.4,'bell',.4),(29,1.6,'bell',.3),(30,0.6,'bell',.4),(30,2.2,'bell',.3)]
ST=S7(LINES,SHOTS,scene,overlay,SFX,intro,IL,seed=827,
      Y={'KID','KID.','KID...',"KID'S.",'SAFE.','HOME.','SOCK.','DINOSAUR','JOB.','SOCKS.','HUMS.','OKAY.','BACK.','POST.','TIME!'},
      R={'GREMLIN','GREMLIN.','FEET.','BARRAGE!','WHIP!','ANGRY.','BIN.','ELASTIC!'},
      B={'BANSHEE','BANSHEE!','WAILS!','SCREECH.','SCREAM','EVER...','FREEZING.','GREEN.','CRACKS.'},minD=MIN,intro_caps=INTRO_CAPS,fade=0.01)
if __name__=='__main__':
    print(round(ST.END,1),[round(x,1) for x in ST.L])
