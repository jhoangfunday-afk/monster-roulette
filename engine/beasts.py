"""Animal Battles test: Gorilla vs Grizzly. Side-view puppets with joints, full-frame (1080x1920) scenes."""
import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from gen6 import W,H,clamp,lerp,sm,halo,S_
from fx6 import *
from fx6 import cam, remap, punch, hit, hp_from, speedlines, debris
from eng7 import S7
from shots import sticker
from dualwheel import A
GY=1290
def _rot(p,c,a):
    a=math.radians(a); x,y=p[0]-c[0],p[1]-c[1]; return (c[0]+x*math.cos(a)-y*math.sin(a),c[1]+x*math.sin(a)+y*math.cos(a))
def limb(d,p0,ang,l1,a2,l2,w,col,ol=(25,18,12)):
    p1=(p0[0]+math.sin(math.radians(ang))*l1,p0[1]+math.cos(math.radians(ang))*l1)
    p2=(p1[0]+math.sin(math.radians(ang+a2))*l2,p1[1]+math.cos(math.radians(ang+a2))*l2)
    for a,b in ((p0,p1),(p1,p2)):
        d.line([a,b],fill=ol,width=int(w+8));
    for q in (p0,p1,p2): d.ellipse([q[0]-(w+8)/2,q[1]-(w+8)/2,q[0]+(w+8)/2,q[1]+(w+8)/2],fill=ol)
    for a,b in ((p0,p1),(p1,p2)): d.line([a,b],fill=col,width=int(w))
    for q in (p0,p1,p2): d.ellipse([q[0]-w/2,q[1]-w/2,q[0]+w/2,q[1]+w/2],fill=col)
    return p2
OL=(25,18,12)
def oval(d,box,col): d.ellipse([box[0]-4,box[1]-4,box[2]+4,box[3]+4],fill=OL); d.ellipse(box,fill=col)
# ---------------- GRIZZLY (faces right) ----------------
BF=(128,84,48); BD=(96,60,34); BM=(176,134,92)
def bear(rear=0.0,fl=0.0,fl2=0.0,mouth=0.0,t=0.0,hurt=0.0):
    S=2; Wd,Hd=900*S,760*S; im=Image.new('RGBA',(Wd,Hd),(0,0,0,0)); d=ImageDraw.Draw(im)
    def P(x,y): return (x*S,y*S)
    br=3*math.sin(t*3)
    # back legs (far, near)
    for dx,col in ((40,BD),(0,BF)):
        limb(d,P(250+dx,470),-8,95*S,14,85*S,58*S,col)
        d.ellipse([*P(222+dx,622),*P(302+dx,660)],fill=OL); d.ellipse([*P(226+dx,626),*P(298+dx,656)],fill=col)
    # upper body layer rotates about hip
    up=Image.new('RGBA',(Wd,Hd),(0,0,0,0)); u=ImageDraw.Draw(up)
    def Q(x,y): return (x*S,y*S)
    # far front leg
    pf=limb(u,Q(560,460),fl2*0.7-5,95*S,10,90*S,56*S,BD)
    for k in range(4): u.line([(pf[0]+(k-1.5)*14*S,pf[1]+20*S),(pf[0]+(k-1.5)*16*S+18*S,pf[1]+40*S)],fill=(240,236,220),width=7*S)
    oval(u,[*Q(200,300+br),*Q(640,560)],BF); oval(u,[*Q(420,250+br),*Q(620,430)],BF)
    u.ellipse([*Q(230,380),*Q(560,555)],fill=BD)
    # head
    hx,hy=650,330+br
    oval(u,[*Q(hx-95,hy-90),*Q(hx+70,hy+70)],BF)
    for ex in (-60,0): oval(u,[*Q(hx+ex-24,hy-118),*Q(hx+ex+24,hy-72)],BF); u.ellipse([*Q(hx+ex-12,hy-106),*Q(hx+ex+12,hy-84)],fill=BD)
    jaw=mouth*40
    oval(u,[*Q(hx+20,hy-15),*Q(hx+150,hy+50)],BM)
    if mouth>0.05:
        u.polygon([Q(hx+30,hy+30),Q(hx+150,hy+30),Q(hx+120,hy+40+jaw),Q(hx+40,hy+50+jaw*0.6)],fill=(70,20,20),outline=OL)
        for k in range(4): x=hx+60+k*22; u.polygon([Q(x,hy+30),Q(x+8,hy+30),Q(x+4,hy+44)],fill=(250,250,240))
        oval(u,[*Q(hx+30,hy+36+jaw*0.6),*Q(hx+140,hy+70+jaw)],BM)
    u.ellipse([*Q(hx+128,hy-6),*Q(hx+158,hy+18)],fill=(20,14,10))
    u.ellipse([*Q(hx+5,hy-40),*Q(hx+29,hy-16)],fill=(20,14,10)); u.ellipse([*Q(hx+12,hy-36),*Q(hx+20,hy-28)],fill=(255,255,255))
    if hurt>0: u.line([Q(hx-5,hy-45),Q(hx+35,hy-20)],fill=(20,14,10),width=8*S)
    # near front leg + claws
    pn=limb(u,Q(500,470),fl-4,95*S,8,92*S,62*S,BF)
    a=math.radians(fl+8)
    for k in range(4):
        bx=pn[0]+(k-1.5)*15*S; by=pn[1]+18*S
        u.line([(bx,by),(bx+math.sin(a+0.4)*40*S+12*S,by+math.cos(a+0.4)*40*S)],fill=(245,240,226),width=8*S)
    up=up.rotate(48*rear,center=Q(250,470),resample=Image.BICUBIC)
    im.alpha_composite(up)
    out=im.resize((900,760),Image.LANCZOS); out.info['foot']=(270,660); return out
# ---------------- GORILLA (drawn facing right) ----------------
GF=(46,44,50); GD=(30,28,34); GS=(170,170,176); GK=(70,58,58)
def gorilla(sh=30,el=-20,sh2=20,el2=-10,lean=0.0,mouth=0.0,t=0.0,hurt=0.0,crouch=0.0):
    S=2; Wd,Hd=800*S,820*S; im=Image.new('RGBA',(Wd,Hd),(0,0,0,0)); d=ImageDraw.Draw(im)
    def P(x,y): return (x*S,y*S)
    br=3*math.sin(t*2.6); cy=crouch*50
    # legs
    for dx,col in ((40,GD),(0,GF)):
        limb(d,P(300+dx,470+cy),-5,90*S,20,80*S-cy*S*0.5,64*S,col)
        d.ellipse([*P(270+dx,612),*P(360+dx,660)],fill=OL); d.ellipse([*P(274+dx,616),*P(356+dx,656)],fill=GK)
    up=Image.new('RGBA',(Wd,Hd),(0,0,0,0)); u=ImageDraw.Draw(up)
    def Q(x,y): return (x*S,y*S)
    # far arm
    pf=limb(u,Q(430,260+cy),sh2,150*S,el2,140*S,70*S,GD); u.ellipse([pf[0]-40*S,pf[1]-34*S,pf[0]+40*S,pf[1]+34*S],fill=GK,outline=OL,width=6)
    oval(u,[*Q(220,190+br+cy),*Q(520,520+cy)],GF)
    u.ellipse([*Q(230,210+br+cy),*Q(420,420+cy)],fill=GS)
    oval(u,[*Q(380,230+cy),*Q(520,430+cy)],GK)  # chest
    hx,hy=470,170+br+cy
    oval(u,[*Q(hx-80,hy-100),*Q(hx+70,hy+60)],GF); u.polygon([Q(hx-50,hy-95),Q(hx-10,hy-130),Q(hx+20,hy-95)],fill=GF,outline=OL)
    oval(u,[*Q(hx-20,hy-50),*Q(hx+95,hy+70)],GK)
    u.rounded_rectangle([*Q(hx-10,hy-55),*Q(hx+95,hy-30)],10*S,fill=(30,24,24))
    u.ellipse([*Q(hx+30,hy-36),*Q(hx+52,hy-14)],fill=(255,255,255)); u.ellipse([*Q(hx+38,hy-30),*Q(hx+50,hy-18)],fill=(60,30,20))
    if hurt>0: u.line([Q(hx+26,hy-40),Q(hx+56,hy-14)],fill=(20,14,10),width=8*S)
    u.ellipse([*Q(hx+70,hy-10),*Q(hx+90,hy+6)],fill=(20,14,10))
    if mouth>0.05:
        u.ellipse([*Q(hx+30,hy+20),*Q(hx+95,hy+20+mouth*45)],fill=(90,20,25),outline=OL,width=6)
        for k in range(2): x=hx+42+k*34; u.polygon([Q(x,hy+22),Q(x+12,hy+22),Q(x+6,hy+40)],fill=(250,250,240))
    pn=limb(u,Q(410,270+cy),sh,150*S,el,140*S,78*S,GF); u.ellipse([pn[0]-44*S,pn[1]-38*S,pn[0]+44*S,pn[1]+38*S],fill=GK,outline=OL,width=6)
    up=up.rotate(-14*lean,center=Q(320,470),resample=Image.BICUBIC)
    im.alpha_composite(up)
    out=im.resize((800,820),Image.LANCZOS); out.info['foot']=(330,660); return out
def place(im,sp,x,gy,s=1.0,flip=False,rot=0,dx=0,shadow=True):
    fx,fy=sp.info['foot']
    if flip: sp=sp.transpose(Image.FLIP_LEFT_RIGHT); fx=sp.width-fx
    sp=sp.resize((int(sp.width*s),int(sp.height*s)))
    if rot: sp=sp.rotate(rot,resample=Image.BICUBIC,center=(fx*s,fy*s))
    if shadow:
        sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).ellipse([x-200*s,gy-24*s,x+200*s,gy+24*s],fill=(0,0,0,90)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    im.alpha_composite(sp,(int(x-fx*s+dx),int(gy-fy*s)))
# ---------------- arena ----------------
def arena():
    def mk():
        im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im)
        for y in range(H): k=y/1300; d.line([(0,y),(W,y)],fill=(int(255-150*k),int(150-90*k),int(90+20*k),255) if y<1300 else (0,0,0,255))
        halo(im,540,900,420,(255,200,120),120); d=ImageDraw.Draw(im); d.ellipse([440,800,640,1000],fill=(255,226,160))
        d.polygon([(0,1050),(260,760),(520,1000),(760,720),(1080,980),(1080,1300),(0,1300)],fill=(110,70,90))
        r=random.Random(3)
        for k in range(9):  # pines (grizzly side)
            x=k*60-20; h=r.uniform(260,420); y=1150+r.uniform(0,60)
            for q in range(4): w=h*(0.28-q*0.05); yy=y-q*h*0.2; d.polygon([(x-w,yy),(x+w,yy),(x,yy-h*0.35)],fill=(40,60,50))
        for k in range(9):  # jungle (gorilla side)
            x=600+k*60; y=1180+r.uniform(-20,40)
            d.rectangle([x-8,y-300,x+8,y],fill=(60,50,40))
            for q in range(6): a=q*math.pi/5+0.3; d.ellipse([x+math.cos(a)*90-70,y-300+math.sin(a)*40-24,x+math.cos(a)*90+70,y-300+math.sin(a)*40+24],fill=(40,90,50))
        d.rectangle([0,1260,W,H],fill=(110,88,60))
        for k in range(160): x=r.uniform(0,W); y=r.uniform(1270,H); d.line([(x,y),(x+r.uniform(-6,6),y-r.uniform(8,24))],fill=(90,110,60),width=3)
        d.rectangle([0,1250,W,1270],fill=(90,110,60))
        return im
    return S_('arena',mk).copy()
def T(d,xy,s,size,col=(255,255,255),anc='mm',st=6): d.text(xy,s,font=A(size),fill=col,anchor=anc,stroke_width=st,stroke_fill=(0,0,0))
def statcard(im,x,y,title,col,rows,u):
    if u<=0: return
    s=max(0.05,back(u/0.35)) if u<0.35 else 1.0
    L=Image.new('RGBA',(460,120+len(rows)*86),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle([0,0,L.width-1,L.height-1],26,fill=(0,0,0,200),outline=col+(255,),width=6)
    d.text((230,60),title,font=A(64),fill=col,anchor='mm')
    for q,(k,v) in enumerate(rows):
        yy=140+q*86; d.text((30,yy),k,font=A(40),fill=(210,210,210),anchor='lm'); d.text((430,yy),v,font=A(46),fill=(255,255,255),anchor='rm')
    L=L.resize((int(L.width*s),int(L.height*s))); im.alpha_composite(L,(int(x-L.width/2),int(y-L.height/2)))
def back(u): u=clamp(u); c=1.7; return 1+(c+1)*(u-1)**3+c*(u-1)**2
def tape(im,lt):
    d=ImageDraw.Draw(im,'RGBA'); d.rectangle([0,0,W,H],fill=(10,10,16,220))
    T(d,(270,330),"GORILLA",80,(255,214,90)); T(d,(810,330),"GRIZZLY",80,(255,120,80)); T(d,(540,330),"VS",60,(255,255,255))
    rows=[("WEIGHT","~200 kg",200/360,"~360 kg",1.0),("BITE","~1,300 PSI",1.0,"~1,000 PSI",1000/1300),("TOP SPEED","40 km/h",40/56,"56 km/h",1.0),("CLAWS","none",0.05,"8 cm",1.0)]
    for q,(k,gv,gf,bv,bf) in enumerate(rows):
        e=sm(clamp((lt-0.3-q*0.45)/0.5)); y=520+q*200
        T(d,(540,y-60),k,44,(220,220,220),st=0)
        d.rounded_rectangle([60,y-20,520,y+30],20,fill=(50,50,60,255)); d.rounded_rectangle([560,y-20,1020,y+30],20,fill=(50,50,60,255))
        if e>0:
            d.rounded_rectangle([520-460*gf*e,y-20,520,y+30],20,fill=(255,214,90,255)); d.rounded_rectangle([560,y-20,560+460*bf*e,y+30],20,fill=(255,120,80,255))
            T(d,(290,y+80),gv,46,(255,240,200),st=4); T(d,(790,y+80),bv,46,(255,220,200),st=4)
LINES=[('fight',"Gorilla vs Grizzly. Who wins?"),('tense',"In this corner: the silverback gorilla."),
 ('tense',"Up to 200 kg of muscle, with a bite of about 1,300 PSI."),('ominous',"And in this corner: the grizzly bear."),
 ('ominous',"Up to 360 kg, with 8 cm claws, and it can hit 56 km/h."),('tense',"Here's how they compare."),
 ('fight',"Round 1. The gorilla charges first!"),('fight',"A huge punch... but the bear barely moves."),
 ('chaos',"Round 2. The grizzly rears up and swipes."),('fight',"The gorilla is quicker. It dodges and bites back!"),
 ('chaos',"Round 3. Weight wins. The bear crashes down on top."),('warm',"The winner: the grizzly. Nearly twice the weight, plus claws."),
 ('calm',"Good news: they'll never meet. Gorillas live in Africa. Grizzlies live in North America."),('warm',"Who should fight next? Comment below.")]
GX,BX=760,330
MIN={0:1.8,6:2.6,7:2.6,8:3.0,9:2.6,10:3.0,5:4.6,12:4.2,13:3.2}
HP=[(100,100)]*6+[(100,100),(100,86),(64,86),(64,72),(10,70),(10,70),(10,70),(10,70)]
def hpbar2(im,hg,hb,lt):
    d=ImageDraw.Draw(im,'RGBA')
    for (x0,name,hpv,col,al) in ((40,"GRIZZLY",hb,(255,120,80),'l'),(560,"GORILLA",hg,(255,214,90),'r')):
        d.rounded_rectangle([x0,300,x0+480,350],14,fill=(0,0,0,180)); w=468*hpv/100
        if al=='l': d.rounded_rectangle([x0+6,306,x0+6+w,344],10,fill=col+(255,))
        else: d.rounded_rectangle([x0+474-w,306,x0+474,344],10,fill=col+(255,))
        d.text((x0+(10 if al=='l' else 470),380),name,font=A(40),fill=(255,255,255),anchor='lm' if al=='l' else 'rm',stroke_width=4,stroke_fill=(0,0,0))
def scene(li,lt0,ld,t):
    HITS={0:[0.6],6:[1.5],7:[0.3],8:[1.3],9:[1.2],10:[1.4]}
    hs=HITS.get(li,[]); lt=remap(lt0,hs); im=arena(); z0,z1,fx,fy=1.0,1.05,0.5,0.6
    g=dict(t=t); b=dict(t=t); gx,bx,gy_,by_=GX,BX,GY,GY; grot=brot=0; extra=[]
    if li==0:
        e=clamp(lt/0.6); gx=lerp(1000,640,e); bx=lerp(80,440,e); g.update(sh=-70,el=-40,lean=0.4,mouth=1); b.update(rear=0.7,fl=-80,mouth=1); z0,z1=1.3,1.15
        if lt>0.6: extra.append(('clash',540,1000))
    elif li==1:
        k=int(lt*6)%2; g.update(sh=-150 if k else -120,el=60 if k else 90,sh2=-120 if k else -150,el2=90 if k else 60,mouth=0.8); z0,z1,fx,fy=1.25,1.35,0.7,0.5; bx=-400
    elif li==2: g.update(sh=10,el=-30,mouth=0.2); bx=-400; z0,z1,fx,fy=1.2,1.25,0.68,0.5
    elif li==3:
        e=clamp(lt/0.8); b.update(rear=0.8*e,fl=-60*e,fl2=-40*e,mouth=e); gx=1500; z0,z1,fx,fy=1.2,1.3,0.32,0.5
    elif li==4: b.update(rear=0.3,fl=-20,mouth=0.4); gx=1500; z0,z1,fx,fy=1.2,1.25,0.3,0.5
    elif li==5: tape(im,lt); return cam(im,lt,ld,1.0,1.03,0.5,0.5).convert('RGB'),True
    elif li==6:
        e=clamp(lt/1.4); gx=lerp(1000,560,sm(e)); g.update(sh=lerp(20,-60,e) if lt<1.3 else 80,el=-20 if lt<1.3 else -5,lean=0.5,mouth=0.6)
        b.update(rear=0.1,fl=0); bx=330 if lt<1.5 else 330-80*clamp((lt-1.5)/0.3)
        if 0.3<lt<1.4: speedlines(im,t,gx,1000,n=16,a=100)
    elif li==7: gx=560; g.update(sh=60,el=-10); bx=250; b.update(rear=0.2,mouth=0.7*clamp(lt-0.6),fl=10*math.sin(lt*8)); z0,z1,fx,fy=1.1,1.2,0.35,0.55
    elif li==8:
        e=clamp(lt/1.0); b.update(rear=0.9*e,fl=lerp(-20,-140,e) if lt<1.2 else lerp(-140,60,clamp((lt-1.2)/0.25)),mouth=1); bx=380
        gx=660 if lt<1.3 else lerp(660,900,clamp((lt-1.3)/0.5)); grot=-12*clamp((lt-1.3)/0.5); g.update(hurt=1 if lt>1.3 else 0,sh=-40,el=-60)
        if 1.15<lt<1.5: extra.append(('slash',600,900,lt-1.15))
    elif li==9:
        gx=lerp(900,560,clamp((lt-0.3)/0.7)); gy_=GY-80*math.sin(math.pi*clamp((lt-0.2)/0.6)); g.update(crouch=0.6 if lt<0.3 else 0,sh=-30,el=-40,mouth=1 if lt>0.9 else 0.3,lean=0.4)
        b.update(rear=0.4,fl=70 if lt<0.4 else 20,hurt=1 if lt>1.2 else 0); bx=360
    elif li==10:
        e=clamp(lt/1.4); b.update(rear=lerp(0.9,0,clamp((lt-0.9)/0.5)) if lt>0.9 else 0.9*clamp(lt/0.6),fl=-120 if lt<1.0 else 30,mouth=1); bx=lerp(360,470,clamp((lt-0.9)/0.5))
        gx=600; grot=-70*clamp((lt-1.3)/0.4); gy_=GY+40*clamp((lt-1.3)/0.4); g.update(hurt=1 if lt>1.3 else 0,sh=-120,el=-30)
        z0,z1,fx,fy=1.05,1.2,0.48,0.62
        if lt>1.4: debris(im,560,1260,clamp((lt-1.4)/1.0),seed=10,n=26,col=(160,130,90))
    elif li==11:
        b.update(rear=0.85,fl=-150+10*math.sin(t*6),fl2=-130,mouth=1); bx=470; gx=1500; z0,z1,fx,fy=1.15,1.25,0.42,0.5
        extra.append(('crown',bx+170,560))
    elif li==12:
        e=clamp(lt/(ld*0.9)); bx=lerp(330,-200,e); gx=lerp(760,1300,e); g.update(sh=20+20*math.sin(t*5),sh2=20-20*math.sin(t*5)); b.update(fl=20*math.sin(t*6),fl2=-20*math.sin(t*6))
        extra.append(('map',lt))
    elif li==13:
        d=ImageDraw.Draw(im,'RGBA'); d.rectangle([0,0,W,H],fill=(10,10,16,200)); T(d,(540,560),"NEXT FIGHT?",110,(255,214,90))
        for q,(a,c) in enumerate((("LION","vs TIGER"),("SHARK","vs CROC"),("HIPPO","vs RHINO"))):
            if lt>0.3+q*0.4: d.rounded_rectangle([140,720+q*170,940,850+q*170],30,fill=(255,255,255,235)); T(d,(540,785+q*170),f"{a} {c}",64,(30,26,20),st=0)
        return im.convert('RGB'),True
    if bx>-300: place(im,bear(**b),bx,by_,0.8,rot=brot)
    if gx<1400: place(im,gorilla(**g),gx,gy_,0.8,flip=True,rot=grot)
    for e_ in extra:
        if e_[0]=='clash':
            d=ImageDraw.Draw(im,'RGBA'); u=clamp((lt-0.6)/0.5)
            for q in range(16): a=q*math.pi/8; r1=40+400*u; d.line([(540+math.cos(a)*r1*0.3,1000+math.sin(a)*r1*0.3),(540+math.cos(a)*r1,1000+math.sin(a)*r1)],fill=(255,240,200,int(255*(1-u))),width=10)
            halo(im,540,1000,int(200+300*u),(255,230,150),int(220*(1-u)))
        if e_[0]=='slash':
            d=ImageDraw.Draw(im,'RGBA'); u=clamp(e_[3]/0.35)
            for k in range(4): d.arc([e_[1]-260+k*24,e_[2]-260,e_[1]+260+k*24,e_[2]+260],200,200+140*u,fill=(255,255,255,230),width=12)
        if e_[0]=='crown':
            d=ImageDraw.Draw(im,'RGBA'); x,y=e_[1],e_[2]+8*math.sin(t*4); d.polygon([(x-80,y+40),(x-80,y-30),(x-40,y),(x,y-50),(x+40,y),(x+80,y-30),(x+80,y+40)],fill=(255,214,60),outline=(120,80,0)); confetti(im,lt)
        if e_[0]=='map':
            u=e_[1]; d=ImageDraw.Draw(im,'RGBA')
            if u>0.8:
                a=int(220*clamp((u-0.8)/0.4)); d.rounded_rectangle([90,560,990,860],30,fill=(255,255,255,a))
                T(d,(320,650),"GRIZZLY",56,(200,90,50),st=0); T(d,(320,740),"North America",40,(60,60,60),st=0); T(d,(760,650),"GORILLA",56,(60,60,60),st=0); T(d,(760,740),"Africa",40,(60,60,60),st=0)
                d.line([(540,600),(540,820)],fill=(180,180,180,a),width=4)
    if hs: z0=z1=punch(lt0,hs,0.14)
    frm=cam(im,lt,ld,z0,z1,fx,fy).convert('RGBA')
    if li in (6,7,8,9,10):
        hg,hb,_,_=hp_from(HP,li,lt,ld); hpbar2(frm,hg,hb,lt)
    if li in (1,2,3,4):
        if li==1: statcard(frm,540,560,"SILVERBACK",(255,214,90),[],lt-0.3)
        if li==2: statcard(frm,540,560,"GORILLA",(255,214,90),[("WEIGHT","~200 kg"),("BITE","~1,300 PSI"),("SPEED","40 km/h")],lt-0.2)
        if li==3: statcard(frm,540,560,"GRIZZLY",(255,120,80),[],lt-0.5)
        if li==4: statcard(frm,540,560,"GRIZZLY",(255,120,80),[("WEIGHT","~360 kg"),("CLAWS","8 cm"),("SPEED","56 km/h")],lt-0.2)
    hp_={0:(540,1000),6:(420,950),7:(330,950),8:(700,900),9:(420,930),10:(560,1150)}
    for h in hs: frm=hit(frm,lt0,h,*hp_[li],seed=li,big=1.3)
    stk={6:("POW!",430,780,lt-1.5),8:("SWIPE!",760,700,lt-1.25),9:("CHOMP!",380,760,lt-1.2),10:("THUD!",820,820,lt-1.4),7:("*SHRUG*",640,640,lt-0.8)}
    if li in stk: s_=stk[li]; frm=sticker(frm,s_[0],s_[1],s_[2],s_[3],seed=li,col=(255,220,90),size=0.75)
    return frm.convert('RGB'),True
def confetti(im,lt,seed=1,n=50):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for q in range(n):
        x=r.uniform(0,W)+40*math.sin(lt*3+q); y=200+(lt*r.uniform(300,700)+r.uniform(0,600))
        if y>1300: continue
        d.rectangle([x-10,y-6,x+10,y+6],fill=r.choice([(255,80,80),(255,220,90),(120,200,255),(140,255,140)])+(255,))
SFX=[(0,0.0,'riser',.6),(0,0.6,'boom',1.2),(0,0.62,'crack',.8),(1,0.2,'growl',.6)]+[(1,0.15+k/6*2,'clap',.35) for k in range(8)]+[(3,0.4,'growl',1.0),(3,0.5,'rumble',.6),(5,0.3,'pop',.6),(5,0.75,'pop',.6),(5,1.2,'pop',.6),(5,1.65,'pop',.6),
 (6,0.3,'whoosh2',.9),(6,1.5,'boom',1.2),(7,0.8,'womp',.6),(8,0.2,'growl',1.0),(8,1.2,'whoosh',1.0),(8,1.3,'crack',1.1),(8,1.35,'boom',1.0),(9,0.3,'whoosh2',.8),(9,1.2,'crack',1.0),(9,1.25,'growl',.7),
 (10,0.3,'riser',.8),(10,1.4,'boom',1.3),(10,1.45,'rumble',.9),(11,0.1,'bell',.7),(11,0.15,'shimmer',1.0),(11,0.2,'clap',.8),(12,0.3,'shimmer',.5),(13,0.3,'pop',.6),(13,0.7,'pop',.6),(13,1.1,'pop',.6)]
ST=S7(LINES,['wide']*len(LINES),scene,None,SFX,lambda t:Image.new('RGB',(W,H)),0.0,seed=901,
      Y={'GORILLA','GRIZZLY','WINS?','WINNER:','GRIZZLY.','GORILLA.'},R={'ROUND','1.','2.','3.','PUNCH...','SWIPES.','WINS.'},B={'200','360','1,300','56','8'},minD=MIN,fade=0.8)
LINES_=LINES; INTRO_MOODS=[]
def intro_events(): return []
