from gen6 import *
from fx6 import *
from eng7 import S7, sheet
from shots import shade, closeup, reaction, sticker
from dualwheel import card, frame as dwframe, A, spin_pos_n, BCY, RCY, BLAB, RLAB
import rig as R, rigdemo as RD, rar as RR, intro6 as I6, sprites7 as M7, gen6 as G6
from chars2 import SS, INK
import numpy as np
I6.ART.update({'wolf':M7.werewolf,'horse':M7.horseman,'ban':M7.banshee,'gasha':M7.gashadokuro,'moth':M7.mothman,'wen':M7.wendigo})
# Gashadokuro (LEGENDARY) vs Grandad (UNRANKED saviour) on the frozen river, aurora night. Grandad LOSES the fight.
# Surprise: every "attack" was a move in noughts and crosses - the game a little boy (Grandad) and the giant never finished
# 75 winters ago. It thought the kid was him. Standalone: calm ending, no twist.
# Experiment: HIDDEN REPLAY CLUE - the scratches, fist holes and stick marks really build the board during the fight
# (never named, pointed at or highlighted), so a second watch looks completely different.
REDS=[('wolf','WEREWOLF'),('silbon','EL SILBON'),('horse','HEADLESS HORSEMAN'),('krampus','KRAMPUS'),('moth','MOTHMAN'),('wen','WENDIGO'),('gasha','GASHADOKURO'),('reaper','GRIM REAPER'),('ban','BANSHEE'),('chupa','CHUPACABRA')]
BLUES=[('mum','MUM'),('roomba','ROOMBA'),('kappa','KAPPA'),('grandad','GRANDAD'),('static','STATIC MAN'),('dad','DAD'),('silbon','EL SILBON'),('krampus','KRAMPUS'),('shuck','BLACK SHUCK'),('keys','THE KEYS')]
RT,BT=6,3
RC=[card(shade(I6.ART[k]()),n,i+1,(255,80,80),(255,80,80)) for i,(k,n) in enumerate(REDS)]
BC=[card(shade(I6.ART[k]()),n,i+11,(90,150,255),(90,150,255)) for i,(k,n) in enumerate(BLUES)]
TZ=1.3; RLAND=(1.35,2.9); BLAND=(1.45,3.3); IL=5.0
GK=21
GY=1600; GX=745; GS=0.62; BX=285; BB=1350; BS=0.72; KX=905; KB=1545; KS=0.42
NOBOARD=[False]
def teaser(t):
    li=GK; lt0=0.62+t*0.55; NOBOARD[0]=True; frm=safe_shift(scene(li,lt0,ST.D[li],ST.L[li]+lt0)); NOBOARD[0]=False  # never show the marks early (spoiler)
    d=ImageDraw.Draw(frm,'RGBA'); pop=0.85+0.15*sm(clamp(t/0.12))
    for k,(txt,col) in enumerate((("CAN GRANDAD BEAT",(255,255,255)),("A GIANT SKELETON?",(255,214,60)))):
        sz=int(108*pop)
        while d.textlength(txt,font=A(sz))>860: sz-=2
        d.text((W/2,1300+k*118),txt,font=A(sz),fill=col,anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
    if t<0.08: frm=flash(frm,0.45*(1-t/0.08))
    return frm
def intro(t):
    if t<TZ: return teaser(t)
    frm=dwframe(t,BC,RC,BT,RT,BLAND,RLAND,"14 - GRANDAD","7 - GASHADOKURO")
    if t<TZ+0.12: frm=flash(frm,1-(t-TZ)/0.12)
    if t>=RLAND[1] and t-RLAND[1]<2.6: frm=RR.rarity_fx(frm,'LEGENDARY',t-RLAND[1],cy=RCY,seed=2,lab_y=RLAB)
    if t>=BLAND[1] and t-BLAND[1]<2.4: frm=RR.rarity_fx(frm,'UNRANKED',t-BLAND[1],cy=-70,seed=3,lab_y=BLAB)
    return frm
def intro_events():
    ev=[('whoosh2',0.0,.9),('boom',0.12,1.4),('crack',0.14,1.0),('pop',0.05,.6),('whoosh',TZ-0.05,.8)]
    for (a,b),n,T in ((RLAND,len(RC),RT),(BLAND,len(BC),BT)):
        last=0
        for k in range(int((b-a)*30)):
            tt=a+k/30; p=spin_pos_n(tt,a,b,T,n)
            if int(p)>last: last=int(p); ev.append(('tick',tt,.45))
    for nm,off,g in RR.RSFX['LEGENDARY']: ev.append((nm,RLAND[1]+off,g))
    for nm,off,g in RR.RSFX['UNRANKED']: ev.append((nm,BLAND[1]+off,g))
    ev+=[('riser',IL-0.9,.6),('boom',IL-0.05,1.0)]
    return ev
INTRO_CAPS=[(TZ+0.1,2.6,"Red wheel: the nightmare..."),(2.6,3.4,"Blue wheel: the saviour..."),(3.4,IL,"Wait... who is that?")]
INTRO_MOODS=[(0.0,'fight'),(TZ,'tense'),(2.9,'ominous'),(3.3,'whimsical')]
LINES=[('chaos',"A giant hand smashes up through the frozen river!"),  #0 threat first
('chaos',"It grabs the kid!"),                                         #1
('ominous',"The Gashadokuro. A skeleton as tall as a house."),         #2 close
('tense',"The kid yells for help!"),                                   #3 react
('tense',"And someone comes sliding down the hill..."),                #4
('whimsical',"It's Grandad. He's eighty-two."),                        #5 close
('tense',"Keep watching. This won't end how anyone thinks."),          #6 open loop (no hint)
('fight',"Grandad whacks its thumb with his walking stick!"),          #7
('chaos',"The giant claws at him! Left! Right!"),                      #8  V lines
('whimsical',"Grandad swings back. He misses. Twice."),                #9  X
('chaos',"So the giant punches! And punches!"),                        #10 O O
('whimsical',"Grandad unpacks last year's frozen sprouts."),           #11 insert
('chaos',"Whack! One! Two! Three!"),                                   #12
('whimsical',"Then he plays its ribs like a xylophone!"),              #13 insert
('ominous',"Now the giant is angry."),                                 #14 close
('chaos',"It roars so hard his hat blows off!"),                       #15
('fight',"It claws again! This time, sideways!"),                      #16 H lines
('fight',"Grandad digs in his stick... and spins!"),                   #17 X
('chaos',"The giant flicks him away. With one finger."),               #18
('fight',"He gets back up. Nobody flicks Grandad."),                   #19
('tense',"Final round. They both wind up..."),                         #20
('chaos',"Fist meets walking stick!"),                                 #21 GK
('tense',"The stick snaps. Grandad is down."),                         #22
('ominous',"The giant leans over the kid..."),                         #23
('tense',"The kid can't even move."),                                  #24 react
('tense',"It lifts one long finger..."),                               #25
('whimsical',"And draws a circle in the ice."),                        #26 insert
('tense',"Grandad stares at the ice. He knows this."),                 #27 close
('whimsical',"It was never attacking. It's noughts and crosses!"),     #28 insert
('warm',"Seventy-five winters ago, a little boy played it here."),     #29 flashback
('warm',"With his best friend. But the ice melted too soon."),         #30 flashback
('warm',"It thought the kid was him. It only wanted to finish."),      #31
('warm',"So Grandad draws one last cross."),                           #32 insert
('warm',"Grandad wins! The giant claps so hard, it snows."),           #33
('calm',"The next game is with the kid. Safe and sound."),             #34
('calm',"And nobody waits seventy-five winters ever again.")]          #35 end
SHOTS=['wide','wide','close','react','wide','close','wide','wide','wide','wide','wide','insert','wide','insert','close']+['wide']*8+['wide','react','wide','insert','close','insert','flash','flash','wide','insert','wide','wide','end']
MIN={0:3.1,1:2.6,3:2.4,4:3.2,5:2.8,6:3.5,7:3.0,8:3.2,9:3.2,10:3.2,11:3.0,12:3.0,13:3.4,14:2.4,15:3.2,16:3.2,17:3.5,18:3.4,19:3.2,20:3.0,21:3.2,22:3.2,23:3.0,24:2.4,25:2.6,26:3.0,27:3.2,28:3.8,29:3.6,30:3.8,31:3.8,32:3.4,33:3.6,34:3.6,35:4.4}
HP=[(100,100)]*7+[(92,100),(92,100),(92,100),(92,88),(92,88),(74,88),(62,88),(62,88),(62,76),(62,76),(44,76),(44,40),(44,40),(44,40),(38,14),(38,0)]+[(38,0)]*13
BONE=(238,231,212); BSH=(196,186,168); ICE=(176,214,240)
# ---------- the giant
def skull(eyes='red',jaw=0):
    s=SS(500,600); cx=250; dk=(28,20,34)
    s.rr([128,392+jaw,372,488+jaw],36,BSH)
    for k in range(6): s.rr([142+k*37,396+jaw,172+k*37,432+jaw],6,(250,246,232),INK,4)
    s.ell([20,20,480,420],BONE); s.rr([104,318,396,428],34,BONE); s.rr([110,310,390,370],10,BONE,None)
    for k in range(7): s.rr([112+k*40,396,146+k*40,440],7,(252,248,236),INK,4)
    s.line([(90,86),(140,130),(126,168)],BSH,7); s.line([(372,70),(392,122)],BSH,7)
    s.poly_o([(cx-28,318),(cx+28,318),(cx,364)],dk)
    for sg in(-1,1):
        ex=cx+sg*98; s.ell([ex-74,172,ex+74,318],dk)
        if eyes in('red','angry'):
            r=20 if eyes=='red' else 30; s.ell([ex-r-12,245-r-12,ex+r+12,245+r+12],(120,20,24),None); s.ell([ex-r,245-r,ex+r,245+r],(255,56,44),None); s.ell([ex-7,234,ex+5,246],(255,220,200),None)
            if eyes=='angry': s.poly_o([(cx+sg*14,232),(cx+sg*184,168),(cx+sg*176,140),(cx+sg*10,190)],BONE)
        elif eyes in('warm','sad'):
            s.ell([ex-46,198,ex+46,298],(120,74,24),None); s.ell([ex-38,204,ex+38,290],(255,196,84),None); s.ell([ex-20,222,ex+20,270],(60,34,20),None); s.ell([ex-16,220,ex+6,242],(255,255,255),None)
            if eyes=='sad': s.poly_o([(cx+sg*16,164),(cx+sg*180,206),(cx+sg*186,176),(cx+sg*20,136)],BONE)
        elif eyes=='happy': s.arc([ex-46,216,ex+46,306],195,345,(255,206,96),16)
    return s.out()
def SK(e='red',j=0): j=int(j/12)*12; return S_('skAD%s%d'%(e,j),lambda:shade(skull(e,j)))
def _body():
    s=SS(640,680); cx=320
    for k in range(9): s.rr([cx-24,60+k*68,cx+24,116+k*68],10,BONE)
    for k in range(6): s.arc([cx-222+k*18,62+k*66,cx+222-k*18,206+k*62],188,352,INK,34); s.arc([cx-222+k*18,67+k*66,cx+222-k*18,201+k*62],189,351,BONE,24)
    s.rr([cx-20,70,cx+20,440],12,BONE)
    s.line([(66,46),(574,46)],INK,46); s.line([(66,46),(574,46)],BONE,34)
    for x in(66,574): s.ell([x-34,12,x+34,80],BONE)
    return shade(s.out())
def _hand(pose):
    """wrist at (150,40), hand hangs down"""
    s=SS(300,380)
    def fing(pts,w=30):
        s.line(pts,INK,w+12)
        for p in pts: s.ell([p[0]-w/2-6,p[1]-w/2-6,p[0]+w/2+6,p[1]+w/2+6],INK,None)
        s.line(pts,BONE,w)
        for p in pts[1:]: s.ell([p[0]-w/2-1,p[1]-w/2-1,p[0]+w/2+1,p[1]+w/2+1],BONE,None); 
        for p in pts[1:-1]: s.arc([p[0]-w/2,p[1]-w/2,p[0]+w/2,p[1]+w/2],20,160,BSH,5)
    if pose=='open':
        fing([(92,120),(34,170),(16,226)])
        for k,(dx,L) in enumerate(((-52,1),(-18,1.12),(18,1.1),(52,.95))): fing([(150+dx*.9,150),(150+dx*1.35,150+80*L),(150+dx*1.6,150+165*L)],27)
        s.rr([84,40,216,176],40,BONE)
        for k in range(3): s.line([(122+k*28,70),(118+k*32,160)],BSH,6)
    elif pose=='fist':
        s.rr([58,46,242,212],56,BONE)
        for k in range(4): s.rr([62+k*45,128,104+k*45,232],20,BONE)
        s.rr([40,104,120,150],22,BONE)
    elif pose=='point':
        for k in range(3): s.rr([128+k*36,126,164+k*36,206],18,BONE)
        fing([(104,150),(104,236),(104,322)],32); s.rr([70,46,236,170],46,BONE); s.rr([60,112,150,156],22,BONE)
    elif pose=='flat':
        for k in range(4): s.rr([20+k*10,96+k*20,250,130+k*20],16,BONE)
        s.rr([110,40,240,190],40,BONE)
    return shade(s.out())
ANCH={'open':(150,210),'fist':(150,150),'point':(104,336),'flat':(120,140)}
def ghand(im,x,y,pose,ang=0,s=BS,flip=False,draw=True):
    """place the hand so its anchor (fist centre / fingertip) is at x,y. ang 0 = pointing down. returns wrist"""
    sp=S_('ghAD'+pose,lambda:_hand(pose)); ax,ay=ANCH[pose]
    if flip: ax=300-ax
    th=math.radians(ang); vx,vy=((150)-ax)*s,(46-ay)*s; wx,wy=x+vx*math.cos(th)+vy*math.sin(th),y-vx*math.sin(th)+vy*math.cos(th)
    if draw:
        q=sp.transpose(Image.FLIP_LEFT_RIGHT) if flip else sp; q=q.resize((int(300*s),int(380*s)),Image.BILINEAR)
        k=int(1100*s); c=Image.new('RGBA',(k,k),(0,0,0,0)); c.alpha_composite(q,(int(k/2-ax*s),int(k/2-ay*s)))
        if ang: c=c.rotate(ang,resample=Image.BICUBIC)
        bx=c.getbbox(); c=c.crop(bx); blit(im,c,int(x-k/2+bx[0]),int(y-k/2+bx[1]))
    return wx,wy
def blit(im,c,X,Y):
    a=max(0,-X); b=max(0,-Y)
    if a<c.width and b<c.height and X<W and Y<H: im.alpha_composite(c.crop((a,b,min(c.width,W-X),min(c.height,H-Y))),(X+a,Y+b))
def arm(im,sx,sy,wx,wy,s,side,straight=False):
    dx,dy=wx-sx,wy-sy; D=max(1,math.hypot(dx,dy)); L=D/1.9 if straight else max(400*s,D/1.96); h=math.sqrt(max(0,L*L-D*D/4)); nx,ny=-dy/D,dx/D
    if nx*side<0: nx,ny=-nx,-ny
    ex,ey=(sx+wx)/2+nx*h,(sy+wy)/2+ny*h; d=ImageDraw.Draw(im,'RGBA')
    for col,q in((INK,12),(BONE,0)):
        c=tuple(col[:3])+(255,)
        for (a,b),w in((((sx,sy),(ex,ey)),40*s),(((ex,ey),(wx,wy)),34*s)): d.line([a,b],fill=c,width=int(w+q))
        for (px,py),r in(((ex,ey),31*s),((sx,sy),30*s),((wx,wy),24*s)): r+=q/2; d.ellipse([px-r,py-r,px+r,py+r],fill=c)
def hole(im,x,y,k=1.0,t=0):
    if k<=0: return
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(3)
    pts=lambda m:[(x+math.cos(q*math.pi/10)*260*k*m*(1+0.10*(q%2)),y+math.sin(q*math.pi/10)*62*k*m*(1+0.14*(q%2))) for q in range(20)]
    d.polygon(pts(1.12),fill=(232,246,255,255)); d.polygon(pts(1.0),fill=(12,34,74,255)); d.polygon(pts(0.8),fill=(8,22,54,255))
    for q in range(3): w=max(6,(120+50*q)*k+10*math.sin(t*3+q)); d.arc([x-w,y-w*0.2,x+w,y+w*0.2],10,170,fill=(120,180,230,150),width=4)
def lip(im,x,y,k=1.0):
    """front edge of the hole, drawn over the giant's waist"""
    d=ImageDraw.Draw(im,'RGBA')
    up=[(x+math.cos(q*math.pi/10)*250*k,y+math.sin(q*math.pi/10)*40*k) for q in range(11)]; dn=[(x+math.cos(q*math.pi/10)*250*k,y+math.sin(q*math.pi/10)*62*k) for q in range(10,-1,-1)]
    d.polygon(up+dn,fill=(12,34,74,235))
def giant(im,t,x=BX,base=BB,s=BS,eyes='red',jaw=0,head=0,lh=None,rh=None,lp='open',rp='open',la=0,ra=0,hx=0,hy=0,rise=1.0,front=None,tophat=False,glow=True,hk=1.0):
    """rise 0..1 = out of the hole. lh/rh = screen targets of the hands"""
    br=5*math.sin(t*2.0); by=base+(1-rise)*760*s; shy=by-600*s+br
    lay=Image.new('RGBA',(W,H),(0,0,0,0)) if rise<1 else im
    b=S_('bodyAD',_body); w=b.resize((int(640*s),int(680*s)),Image.BILINEAR); 
    blit(lay,w,int(x-w.width/2),int(shy-46*s))
    lx,rx=x-254*s,x+254*s
    lh=lh or (max(70,x-250),base+66); rh=rh or (x+230,base+60)
    lw=ghand(im,lh[0],lh[1],lp,la,s,True,False); rw=ghand(im,rh[0],rh[1],rp,ra,s,False,False)
    arm(lay,lx,shy,lw[0],lw[1],s,-1)
    sk=SK(eyes,jaw); q=sk.resize((int(500*s*.98),int(600*s*.98)),Image.BILINEAR)
    if head: q=q.rotate(head,resample=Image.BICUBIC,expand=True)
    X=x+hx-q.width/2; Y=shy+26*s+hy-300*s-q.height/2+math.sin(t*1.7)*4
    if glow and eyes in('red','angry'): halo(lay,x+hx,Y+q.height*.4,int(150*s*(1.3 if eyes=='angry' else 1)),(255,50,40),110)
    blit(lay,q,int(X),int(Y))
    if tophat: h=S_('hatAD',_hat).resize((int(170*s*1.3),int(80*s*1.3)),Image.LANCZOS); blit(lay,h.rotate(-8,expand=True,resample=Image.BICUBIC),int(x+hx-h.width/2+20),int(Y-24*s))
    if rise<1: blit(im,lay.crop((0,0,W,int(base+30))),0,0)
    lip(im,x,base,hk)
    def hands():
        if rise>=0.6:
            arm(im,rx,shy,rw[0],rw[1],s,1)
            ghand(im,lh[0],lh[1],lp,la,s,True); ghand(im,rh[0],rh[1],rp,ra,s,False)
    if front is None: hands()
    else: front.append(hands)
# ---------- Grandad
SKIN=(240,200,170); CARD=(84,130,90)
def _hat():
    s=SS(270,120); cx=140; s.poly_o([(cx-100,72),(cx-70,8),(cx+80,8),(cx+102,72)],(70,86,110)); s.rr([cx-130,66,cx+120,110],18,(70,86,110)); s.line([(cx-92,58),(cx+92,58)],(40,52,76),12); return s.out()
def gdhead(m='grump',hat=True):
    s=SS(300,300); cx=150; top=110
    s.ell([cx-92,top-30,cx+92,top+170],SKIN)
    for sg in(-1,1): s.ell([cx+sg*92-15,top+54,cx+sg*92+15,top+100],SKIN); s.ell([cx+sg*92-14,top+24,cx+sg*92+14,top+58],(226,226,232),INK,3)
    if not hat:
        for k in(-1,0,1): s.arc([cx-20+k*16,top-44,cx+16+k*16,top+6],200,320,(200,200,210),6)
    for sg in(-1,1):
        ex=cx+sg*40; big=8 if m in('shock','teary') else 0
        s.ell([ex-28-big/2,top+50-big,ex+28+big/2,top+102],(255,255,255),INK,5)
        if m=='dizzy': s.line([(ex-13,top+64),(ex+13,top+90)],INK,6); s.line([(ex-13,top+90),(ex+13,top+64)],INK,6)
        elif m=='happy': s.arc([ex-18,top+64,ex+18,top+100],195,345,INK,7)
        else:
            r=(9 if m!='teary' else 13); s.ell([ex-r-3,top+75-r,ex+r-3,top+77+r],(30,30,40),None); s.ell([ex-6,top+68,ex,top+74],(255,255,255),None)
            if m=='teary': s.ell([ex+sg*20-8,top+94,ex+sg*20+8,top+118],(140,205,255),INK,3)
        yo={'grump':(18,-2),'fierce':(26,-8),'shock':(-10,-14),'teary':(-12,4)}.get(m,(4,0)); s.line([(cx+sg*12,top+30+yo[0]),(cx+sg*70,top+30+yo[1])],(214,214,222),12)
    s.line([(cx-13,top+76),(cx+13,top+76)],INK,5)
    s.ell([cx-17,top+84,cx+17,top+116],(232,170,146),INK,4)
    if m in('shock','fierce'): s.ell([cx-20,top+124,cx+20,top+158],(80,30,40),INK,4)
    s.poly_o([(cx-62,top+118),(cx,top+104),(cx+62,top+118),(cx+50,top+144),(cx,top+128),(cx-50,top+144)],(226,226,232),INK,4)
    if m in('happy','teary'): s.arc([cx-28,top+120,cx+28,top+156],20,160,INK,6)
    o=s.out()
    if hat: o.alpha_composite(_hat(),(10,8))
    return o
def _reg(m,hat):
    R.CH['gd_%s%d'%(m,hat)]=dict(W=500,H=800,sh_y=290,sh_dx=112,hip_y=560,hip_dx=44,ua=108,la=100,aw=44,th=92,sn=92,lw=42,arm=CARD,hand=SKIN,hr=26,leg=(96,90,100),foot=(150,90,60),
        head=('gd_%s%d'%(m,hat),lambda:gdhead(m,hat),(0,0,300,300)),neck=(150,274),neck_y=280,torso='cardi',col=CARD)
for _m in('grump','fierce','shock','dizzy','happy','teary'): _reg(_m,1); _reg(_m,0)
_pt=R.torso
def _torso(s,c,cx,P,t):
    if c['torso']=='cardi':
        top=c['neck_y']-8; hy=c['hip_y']; L=P.get('lean',0)*2
        s.rr([cx-118+L,top,cx+118+L,hy+34],38,CARD); s.poly_o([(cx-34+L,top),(cx+34+L,top),(cx+L,top+80)],(250,240,214)); s.poly_o([(cx-9+L,top+4),(cx+9+L,top+4),(cx+12+L,top+58),(cx+L,top+72),(cx-12+L,top+58)],(190,60,60),INK,3)
        for k in range(3): s.ell([cx-8+L*.5,top+110+k*54,cx+8+L*.5,top+126+k*54],(250,240,210))
        for sg in(-1,1): s.rr([cx+sg*62-32,hy-70,cx+sg*62+32,hy-14],10,(70,112,78),INK,4)
        return
    return _pt(s,c,cx,P,t)
R.torso=_torso
def gkey(m,hat): return 'gd_%s%d'%(m,1 if hat else 0)
def hand(x,base,s,face,P):
    c=R.CH['gd_grump1']; L=P.get('lean',0)*2; a=math.radians(P.get('rsh',8)); b=a+math.radians(P.get('rel',0))
    return x+face*s*(c['sh_dx']+L+c['ua']*math.sin(a)+c['la']*math.sin(b)), base+s*(c['sh_y']+P.get('bob',0)-c['H']-30+c['ua']*math.cos(a)+c['la']*math.cos(b))
def plc(im,sp,x,base,s,face=1,rot=0,hc=400):
    if not rot: RD.place(im,sp,x,base,s,face=face); return
    fx_,fy_=sp.info['foot']; w=max(2,int(sp.width*s)); h=max(2,int(sp.height*s)); q=sp.resize((w,h),Image.BILINEAR)
    if face<0: q=q.transpose(Image.FLIP_LEFT_RIGHT)
    k=2*int(max(h,w)); c=Image.new('RGBA',(k,k),(0,0,0,0)); ax=fx_*s if face>0 else w-fx_*s; c.paste(q,(int(k/2-ax),int(k/2-(fy_-hc)*s)))
    c=c.rotate(rot,resample=Image.BICUBIC); bx=c.getbbox()
    if bx: blit(im,c.crop(bx),int(x-k/2+bx[0]),int(base-hc*s-k/2+bx[1]))
def cane(im,hx,hy,ang,L=250,s=GS,broken=False,glow=0):
    """walking stick held at the crook; ang 0 = straight down, positive = toward screen-right"""
    a=math.radians(ang); dx,dy=math.sin(a),math.cos(a); L=L*s*(0.45 if broken else 1); x1,y1=hx+dx*L,hy+dy*L; d=ImageDraw.Draw(im,'RGBA')
    x0,y0=hx-dx*26*s,hy-dy*26*s; nx,ny=dy,-dx; hk=[(x0+nx*(22-22*math.cos(q))*s-dx*22*math.sin(q)*s*1.2,y0+ny*(22-22*math.cos(q))*s-dy*22*math.sin(q)*s*1.2) for q in [k*math.pi/8 for k in range(9)]]
    if glow>0.05: halo(im,x1,y1,int(90*glow),(255,220,120),int(200*min(1,glow))); d=ImageDraw.Draw(im,'RGBA')
    for c,w in(((16,14,30,255),26*s+8),((150,92,48,255),26*s)): d.line([(x1,y1),(x0,y0)]+hk,fill=c,width=int(w),joint='curve')
    if broken: d.polygon([(x1-10,y1),(x1+dx*16-6,y1+dy*16),(x1,y1+4),(x1+dx*18+8,y1+dy*18),(x1+10,y1)],fill=(214,164,104,255))
    else: r=9*s+4; d.ellipse([x1-r,y1-r,x1+r,y1+r],fill=(30,30,36,255))
    return x1,y1
def gran(im,t,x=GX,base=GY,P=None,s=GS,face=-1,rot=0,m='grump',hat=True,stick=0,broken=False,glow=0,a=1.0,sil=0):
    P=dict(P or R.idle(t)); sp=shade(R.render(gkey(m,hat),P,t)); inf=dict(sp.info)
    if sil: sp=Image.blend(sp,silhouette(sp,(10,10,30)),sil); sp.info.update(inf)
    plc(im,sp,x,base,s,face,rot)
    if stick is not None and not rot: h=hand(x,base,s,face,P); return cane(im,h[0],h[1],stick,s=s,broken=broken,glow=glow)
def GFACE(m,hat=True):
    def f(): sp=shade(R.render(gkey(m,hat),R.idle(0),0)); c=sp.width//2; return sp.crop((c-240,sp.info['foot'][1]-840,c+240,sp.info['foot'][1]-330))
    return S_('gfAD%s%d'%(m,hat),f)
# ---------- kid
def _kid(e,hat,pj=(70,100,190),sc=(255,196,60)):
    k=kidA(e,pj=pj).copy(); s=SS(380,560); cx=190
    s.rr([cx-84,268,cx+84,312],20,sc); s.rr([cx+26,292,cx+66,372],12,sc)
    for j in range(3): s.line([(cx-50+j*44,272),(cx-56+j*44,308)],(214,150,30) if sc[2]==60 else (150,40,40),6)
    k.alpha_composite(s.out()); o=Image.new('RGBA',(380,600),(0,0,0,0)); o.alpha_composite(k,(0,40))
    if hat: o.alpha_composite(_hat().resize((300,133),Image.LANCZOS),(34,24))
    return shade(o)
def KID(e='calm',hat=False): return S_('kAD%s%d'%(e,hat),lambda:_kid(e,hat))
def BOY(e='calm'): return S_('kbAD'+e,lambda:_kid(e,True,(150,104,64),(190,60,60)))
# ---------- the ice board
def iu(u,v):  # board coords -> perspective ice
    y=1428+190*(v**1.12); w=lerp(330,440,v); cx=lerp(560,556,v); return cx+(u-0.5)*w,y
def flat(u,v): return 170+u*740,470+v*740
def scratch(d,f,p0,p1,p,w,seed=0,curve=False):
    if p<=0: return
    r=random.Random(seed); n=16; k=max(1,int(n*min(1,p))); pts=[]
    for q in range(k+1):
        e=min(p,q/n); pts.append(f(lerp(p0[0],p1[0],e)+r.uniform(-.006,.006),lerp(p0[1],p1[1],e)+r.uniform(-.006,.006)))
    pl(d,pts,w)
def pl(d,pts,w):
    if len(pts)<2: return
    d.line([(x+w*.25,y+w*.35) for x,y in pts],fill=(250,254,255,255),width=int(w*1.1),joint='curve'); d.line(pts,fill=(38,78,138,255),width=int(w),joint='curve'); d.line(pts,fill=(16,40,90,255),width=max(2,int(w*.4)),joint='curve')
def board(im,st,f=iu,w=13):
    d=ImageDraw.Draw(im,'RGBA')
    for k,p in enumerate(st['v']): scratch(d,f,((k+1)/3,0.0),((k+1)/3,1.0),p,w,seed=k)
    for k,p in enumerate(st['h']): scratch(d,f,(0.0,(k+1)/3),(1.0,(k+1)/3),p,w,seed=k+5)
    for c,r_,p in st['o']:
        if p>0: n=max(2,int(26*min(1,p))); pl(d,[f((c+.5)/3+.10*math.cos(q*2*math.pi/26-1.57),(r_+.5)/3+.10*math.sin(q*2*math.pi/26-1.57)) for q in range(n+1)],w)
    for c,r_,p in st['x']:
        u,v=(c+.5)/3,(r_+.5)/3; scratch(d,f,(u-.10,v-.10),(u+.10,v+.10),clamp(p*2),w,seed=c+20); scratch(d,f,(u+.10,v-.10),(u-.10,v+.10),clamp(p*2-1),w,seed=c+30)
def bstate(li,lt):
    g=lambda l,a,b: 1.0 if li>l else 0.0 if li<l else clamp((lt-a)/(b-a))
    return dict(v=(g(8,0.45,0.85),g(8,1.55,1.95)),h=(g(16,0.5,0.95),g(16,1.65,2.1)),x=[(0,0,g(9,0.7,1.9)),(1,1,g(17,0.7,1.5)),(2,2,g(32,0.4,1.4))],o=[(1,0,g(10,0.7,0.72)),(2,0,g(10,1.8,1.82)),(0,2,g(26,0.5,2.0))])
OLD=dict(v=(1,1),h=(1,1),x=[(0,0,1),(1,1,1)],o=[(1,0,1),(2,0,1)])
# ---------- frozen river
def _river():
    im=vgrad(W,H,(8,10,38),(40,64,120)).convert('RGBA'); d=ImageDraw.Draw(im,'RGBA'); r=random.Random(21)
    for _ in range(130): x,y,q=r.uniform(0,W),r.uniform(200,980),r.uniform(1,3); d.ellipse([x-q,y-q,x+q,y+q],fill=(255,255,255,int(r.uniform(80,230))))
    halo(im,900,700,130,(220,230,255),130); d=ImageDraw.Draw(im,'RGBA'); d.ellipse([840,640,960,760],fill=(246,248,255,255)); d.ellipse([870,670,900,698],fill=(222,230,246,255)); d.ellipse([914,710,934,728],fill=(222,230,246,255))
    d.polygon([(0,1080),(0,960),(200,880),(420,980),(640,900),(860,820),(W,900),(W,1080)],fill=(78,98,158,255)); d.polygon([(200,880),(250,920),(210,940),(150,910)],fill=(220,232,252,255)); d.polygon([(860,820),(930,862),(870,890),(780,860)],fill=(220,232,252,255))
    d.polygon([(0,1040),(220,1000),(500,1040),(760,980),(W,930),(W,1200),(0,1200)],fill=(204,220,248,255))
    # little village
    for x,y,c in((500,1030,(150,80,70)),(590,1034,(96,90,130)),(420,1036,(120,96,80))):
        d.rectangle([x,y-50,x+66,y+8],fill=c+(255,),outline=(20,16,34,255),width=4); d.polygon([(x-10,y-50),(x+33,y-88),(x+76,y-50)],fill=(238,244,255,255),outline=(20,16,34,255)); d.rectangle([x+12,y-34,x+28,y-14],fill=(255,214,120,255)); d.rectangle([x+40,y-34,x+56,y-14],fill=(255,214,120,255))
    for x,h,b in((60,300,1110),(150,220,1100),(1020,330,1120),(940,220,1100),(730,170,1050)):
        d.rectangle([x-9,b-40,x+9,b+14],fill=(50,40,50,255))
        for k in range(3): w=80-k*20; y=b-30-k*h*0.26; d.polygon([(x-w,y),(x+w,y),(x,y-h*0.42)],fill=(34,66,86,255)); d.polygon([(x-w*0.42,y-h*0.24),(x+w*0.42,y-h*0.24),(x,y-h*0.42)],fill=(236,242,255,255))
    # the ice
    g=vgrad(W,H-1130,(126,176,222),(196,226,246)).convert('RGBA'); im.paste(g,(0,1130)); d=ImageDraw.Draw(im,'RGBA')
    d.polygon([(0,1130)]+[(k*60,1136+10*math.sin(k*1.3)) for k in range(20)]+[(W,1110),(0,1110)],fill=(226,236,254,255))
    for q in range(26):
        y=r.uniform(1160,1700); x=r.uniform(-60,W); L=r.uniform(60,260); d.line([(x,y),(x+L,y-L*0.12)],fill=(255,255,255,int(r.uniform(40,110))),width=int(r.uniform(3,9)))
    for q in range(7): y=1180+q*70; x=r.uniform(0,W); d.ellipse([x-150,y-14,x+150,y+14],fill=(255,255,255,46))
    for x,y,s in((1040,1330,1.0),(20,1500,0.9)): d.ellipse([x-150*s,y-44*s,x+150*s,y+44*s],fill=(240,247,255,255)); d.ellipse([x-90*s,y-80*s,x+80*s,y+20*s],fill=(250,253,255,255))
    return im
def aurora(im,t):
    k=8; w,h=W//k,110; x=np.linspace(0,1,w)[None,:]; y=np.linspace(0,1,h)[:,None]; a=np.zeros((h,w,4),'float32')
    for q,(c,ph,yy) in enumerate((((80,255,170),0,.42),((90,190,255),2.1,.58),((190,110,255),4.0,.30))):
        yc=yy+0.13*np.sin(x*7+t*0.6+ph)+0.05*np.sin(x*17-t*0.9+ph); g=np.where(y<yc,np.exp(-((yc-y)/0.26)**2),np.exp(-((y-yc)/0.05)**2))*(0.55+0.45*np.sin(x*24+t*1.4+ph*2))
        for i in range(3): a[...,i]+=c[i]*g
        a[...,3]+=g*135*np.clip(y/0.16,0,1)
    al=np.maximum(a[...,3],1e-3)/135; 
    for i in range(3): a[...,i]/=np.maximum(al,.02)
    im.alpha_composite(Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA').resize((W,h*k),Image.BICUBIC).crop((0,0,W,820)),(0,250))
def _front():
    """only the part of the scene in front of the aurora"""
    f=S_('rivAD',_river).copy(); m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([(0,960),(200,880),(420,980),(640,900),(860,820),(W,900),(W,H),(0,H)],fill=255)
    d=ImageDraw.Draw(m)
    for x,h,b in((60,300,1110),(1020,330,1120),(940,220,1100),(150,220,1100)):
        for k in range(3): w=80-k*20; y=b-30-k*h*0.26; d.polygon([(x-w,y),(x+w,y),(x,y-h*0.42)],fill=255)
    f.putalpha(m); return f
def snow(im,t,k=1.0,n=46,seed=5):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for q in range(n): z=r.uniform(2,6); x=(r.uniform(0,W)+34*math.sin(t*0.9+q))%W; y=(r.uniform(0,1500)+t*r.uniform(60,150))%1500+300; d.ellipse([x-z,y-z,x+z,y+z],fill=(255,255,255,int(210*k)))
def ice(t): im=S_('rivAD',_river).copy(); aurora(im,t); im.alpha_composite(S_('frAD',_front)); return im
def blurbg(t,sh=(0,0,0,130)): f=ice(t).convert('RGB').resize((W//6,H//6)).filter(ImageFilter.GaussianBlur(3)).resize((W,H)).convert('RGBA'); f.alpha_composite(Image.new('RGBA',(W,H),sh)); return f
def _slab():
    im=vgrad(W,H,(150,196,234),(190,222,246)).convert('RGBA'); d=ImageDraw.Draw(im,'RGBA'); r=random.Random(9)
    for q in range(60): x,y=r.uniform(-60,W),r.uniform(0,H); L=r.uniform(80,360); d.line([(x,y),(x+L,y-L*.35)],fill=(255,255,255,int(r.uniform(40,110))),width=int(r.uniform(4,14)))
    for q in range(40): x,y,z=r.uniform(0,W),r.uniform(0,H),r.uniform(4,16); d.ellipse([x-z,y-z,x+z,y+z],outline=(255,255,255,120),width=3)
    return im
# ---------- fx
def shock_ring(im,x,y,e,col=(235,248,255),rmax=520):
    if 0<e<1: d=ImageDraw.Draw(im,'RGBA'); r=rmax*e; d.ellipse([x-r,y-r*0.32,x+r,y+r*0.32],outline=col+(int(235*(1-e)),),width=int(20*(1-e))+2)
def dizzy(im,x,y,lt):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(4): a=lt*4+q*math.pi/2; d.regular_polygon((x+math.cos(a)*84,y+math.sin(a)*24,17),5,rotation=lt*200,fill=(255,230,90,255),outline=(0,0,0,255))
def hearts(im,x,y,lt,n=4):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*0.6+q/n)%1); hx=x+(q-n/2)*50+20*math.sin(lt*3+q); hy=y-e*200; s=16+10*e; a=int(255*math.sin(math.pi*e))
        d.ellipse([hx-s,hy-s,hx,hy],fill=(255,90,120,a)); d.ellipse([hx,hy-s,hx+s,hy],fill=(255,90,120,a)); d.polygon([(hx-s,hy-s/2),(hx+s,hy-s/2),(hx,hy+s)],fill=(255,90,120,a))
def notes(im,x0,y0,x1,y1,lt,n=5,a=240,s=1.0,col=(255,255,255)):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(n):
        e=((lt*0.6+q/n)%1); x=lerp(x0,x1,e)+30*math.sin(lt*3+q); y=lerp(y0,y1,e)+36*math.sin(lt*2+q*1.3); c=col+(int(a*math.sin(math.pi*e)),)
        d.ellipse([x-18*s,y-12*s,x+18*s,y+12*s],fill=c); d.line([(x+16*s,y),(x+16*s,y-60*s)],fill=c,width=int(6*s)+1); d.line([(x+16*s,y-60*s),(x+40*s,y-44*s)],fill=c,width=int(6*s)+1)
def sprout(im,x,y,r,rot=0):
    d=ImageDraw.Draw(im,'RGBA'); d.ellipse([x-r,y-r,x+r,y+r],fill=(110,180,80,255),outline=(24,56,30,255),width=max(2,int(r*.14)))
    for q in range(3): a=rot+q*2.1; d.arc([x-r*.7+math.cos(a)*r*.3,y-r*.7+math.sin(a)*r*.3,x+r*.7+math.cos(a)*r*.3,y+r*.7+math.sin(a)*r*.3],math.degrees(a),math.degrees(a)+130,fill=(196,236,150,255),width=max(2,int(r*.13)))
    d.ellipse([x-r*.55,y-r*.6,x-r*.2,y-r*.3],fill=(255,255,255,190))
def tray(im,x,y,s=1.0): d=ImageDraw.Draw(im,'RGBA'); d.ellipse([x-120*s,y-22*s,x+120*s,y+24*s],fill=(200,208,222,255),outline=(30,30,50,255),width=5); d.ellipse([x-88*s,y-14*s,x+88*s,y+12*s],outline=(240,246,255,255),width=4)
def mug(im,x,y,t,s=1.0):
    d=ImageDraw.Draw(im,'RGBA'); d.arc([x+10*s,y-22*s,x+44*s,y+14*s],250,110,fill=(20,16,34,255),width=int(9*s)); d.rounded_rectangle([x-26*s,y-32*s,x+24*s,y+26*s],int(8*s),fill=(220,70,70,255),outline=(20,16,34,255),width=int(5*s))
    for q in range(3): e=((t*.7+q/3)%1); d.line([(x-14*s+q*12*s+8*math.sin(t*4+q),y-40*s-e*60*s),(x-14*s+q*12*s+8*math.sin(t*4+q+1),y-60*s-e*60*s)],fill=(255,255,255,int(190*(1-e))),width=5)
def chips(im,x,y,e,seed=1,n=16): debris(im,x,y,e,seed=seed,n=n,col=(214,238,255)) if 0<e<1 else None
def react(bg,face,u,shake=0):
    f=bg.convert('RGB').resize((W//6,H//6)).filter(ImageFilter.GaussianBlur(3)).resize((W,H)).convert('RGBA'); f.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,90)))
    k=2.62*(1+0.06*u); q=face.resize((int(face.width*k),int(face.height*k)),Image.LANCZOS); blit(f,q,int(W/2-q.width/2+random.Random(int(u*30)).uniform(-shake,shake)),int(1325-318*k)); return f.convert('RGB')
def grabkid(im,hx,hy,t,e='shock',s=0.44,ang=0):
    """kid held in the giant's fist"""
    d=ImageDraw.Draw(im,'RGBA'); put(im,KID(e),hx,hy+150,s,rot=ang+5*math.sin(t*9),shadow=False)
    d=ImageDraw.Draw(im,'RGBA')
    for k in range(4): y=hy+22+k*27; d.rounded_rectangle([hx-66,y,hx+58,y+27],13,fill=BONE+(255,),outline=INK+(255,) if len(INK)==3 else INK,width=5)
    d.rounded_rectangle([hx-22,hy+2,hx+74,hy+32],15,fill=BONE+(255,),outline=(20,14,30,255),width=5)
# ---------- scenes
def topdown(li,lt,ld,t):
    im=S_('slabAD',_slab).copy(); st=bstate(li,lt)
    board(im,st,flat,30)
    if li==26:
        p=st['o'][2][2]; a=p*2*math.pi-1.57; tx,ty=flat(1/6+.10*math.cos(a),5/6+.10*math.sin(a))
        if lt>2.0: e=sm(clamp((lt-2.0)/0.6)); tx+=300*e; ty-=500*e
        w=ghand(im,tx,ty,'point',-34,1.5); arm(im,w[0]+260,w[1]-700,w[0],w[1],1.5,1); ghand(im,tx,ty,'point',-34,1.5)
        chips(im,tx,ty,(lt*2)%1,seed=int(lt*2),n=6) if 0<p<1 else None
        return cam(im,lt,ld,1.75,1.5,0.24,0.62),True
    if li==28:
        d=ImageDraw.Draw(im,'RGBA')
        z=lerp(1.5,1.0,sm(clamp(lt/1.5))); f=cam(im,0,1,z,z,0.5,0.44).convert('RGBA')
        if lt>1.5: stars_burst(f,540,840,clamp((lt-1.5)/0.9),n=14)
        return f.convert('RGB'),True
    if li==32:
        p=st['x'][2][2]; q=clamp(p*2) if p<.5 else clamp(p*2-1); u,v=5/6,5/6
        tx,ty=flat(u-.10+.20*q,v-.10+.20*q) if p<.5 else flat(u+.10-.20*q,v-.10+.20*q)
        if lt>1.45: k=sm(clamp((lt-1.45)/0.5)); tx+=200*k; ty+=520*k
        if lt>1.7:
            e=sm(clamp((lt-1.7)/0.45)); a=flat(0.03,0.03); b=flat(0.97,0.97); d=ImageDraw.Draw(im,'RGBA'); c=(lerp(a[0],b[0],e),lerp(a[1],b[1],e)); d.line([a,c],fill=(120,30,30,255),width=50); d.line([a,c],fill=(255,96,80,255),width=34)
        d=ImageDraw.Draw(im,'RGBA')
        for c,w in(((16,14,30,255),70),((150,92,48,255),52)): d.line([(tx+14,ty+18),(tx+330,ty+420)],fill=c,width=w)
        d.polygon([(tx,ty),(tx+50,ty+22),(tx+10,ty+58)],fill=(214,164,104,255),outline=(16,14,30,255))
        for c,w in(((16,14,30,255),150),((84,130,90,255),130)): d.line([(tx+330,ty+420),(tx+640,ty+800)],fill=c,width=w)
        d.ellipse([tx+240,ty+330,tx+420,ty+510],fill=SKIN+(255,),outline=(16,14,30,255),width=10)
        f=cam(im,lt,ld,1.12,1.0,0.6,0.5).convert('RGBA')
        if lt>2.1: stars_burst(f,540,840,clamp((lt-2.1)/0.9),n=16)
        return f.convert('RGB'),True
def sepia(im,k=0.8):
    a=np.asarray(im.convert('L')).astype('float32')[...,None]/255; s=np.clip(a*np.array([[[272,226,168]]])+np.array([[[14,6,0]]]),0,255).astype('uint8'); return Image.blend(im.convert('RGB'),Image.fromarray(s),k)
def _spring():
    im=vgrad(W,H,(120,190,240),(220,240,255)).convert('RGBA'); d=ImageDraw.Draw(im,'RGBA'); r=random.Random(4)
    halo(im,820,680,160,(255,240,180),200); d=ImageDraw.Draw(im,'RGBA'); d.ellipse([760,620,880,740],fill=(255,244,200,255))
    d.polygon([(0,1000),(250,900),(520,1010),(800,900),(W,980),(W,1200),(0,1200)],fill=(120,180,110,255)); d.rectangle([0,1130,W,H],fill=(70,140,200,255))
    for q in range(40): x,y=r.uniform(0,W),r.uniform(1150,1700); d.line([(x,y),(x+r.uniform(60,160),y)],fill=(255,255,255,120),width=5)
    d.polygon([(560,H),(620,1420),(760,1360),(W,1340),(W,H)],fill=(110,176,96,255),outline=(50,90,50,255))
    for q in range(16): x,y=r.uniform(680,1040),r.uniform(1400,1640); d.ellipse([x-9,y-9,x+9,y+9],fill=((255,230,110),(255,255,255),(255,160,190))[q%3]+(255,))
    return im
def flashback(li,lt,ld,t):
    if li==29:
        im=ice(t); hole(im,BX,BB,1.0,t); board(im,OLD); fr=[]
        k=0.5+0.5*math.sin(lt*3); tx,ty=iu(5/6,.5); giant(im,t,eyes='warm',jaw=12*(math.sin(lt*6)>0),head=-4+3*math.sin(lt*2),rh=(tx+20*math.sin(lt*5),ty+10*math.cos(lt*5)),rp='point',ra=30,hx=30,front=fr,glow=False)
        for f in fr: f()
        put(im,BOY('calm'),800,1600,0.62,dy=-14*abs(math.sin(lt*6)))
        hearts(im,560,1130,lt,3); snow(im,t); z=(1.0,1.07,0.5,0.6)
    else:
        im=S_('sprAD',_spring).copy(); d=ImageDraw.Draw(im,'RGBA'); r=random.Random(2)
        for q in range(9): x,y=(r.uniform(0,620)+lt*26)%640,1230+q*44; w=r.uniform(50,110)*(1-0.4*lt/ld); d.ellipse([x-w,y-w*.22,x+w,y+w*.22],fill=(236,248,255,255),outline=(150,190,226,255),width=4)
        sink=sm(clamp((lt-0.3)/(ld-0.6)))*0.62; fr=[]
        giant(im,t,x=300,base=1390,eyes='sad',head=5*math.sin(lt*2),rise=1-sink,front=fr,glow=False,hk=1.0)
        wx,wy=470+50*math.sin(lt*6),900+sink*260; w=ghand(im,wx,wy,'open',180+14*math.sin(lt*6),BS,False,False); arm(im,300+254*BS,1390-600*BS+sink*760*BS,w[0],w[1],BS,1); ghand(im,wx,wy,'open',180+14*math.sin(lt*6),BS)
        k=BOY('scared' if lt<1.4 else 'calm'); put(im,k,800,1560,0.62); d=ImageDraw.Draw(im,'RGBA'); a=(842,1430); b=(905+26*math.sin(lt*8),1320)
        for c,w in(((20,14,30,255),34),((150,104,64,255),24)): d.line([a,b],fill=c,width=w)
        d.ellipse([b[0]-15,b[1]-15,b[0]+15,b[1]+15],fill=(244,222,200,255),outline=(20,14,30,255),width=4); z=(1.12,1.0,0.5,0.66)
    f=safe_shift(cam(im,lt,ld,*z)); f=sepia(f); m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rounded_rectangle([50,190,W-50,1560],70,fill=255); m=m.filter(ImageFilter.GaussianBlur(30))
    f=Image.composite(f,Image.new('RGB',(W,H),(246,232,206)),m)
    return flash(f,1-lt/0.25) if lt<0.25 and li==29 else f
def scene(li,lt0,ld,t):
    HITS={0:[0.55],7:[1.0],8:[0.45,1.55],9:[],10:[0.7,1.8],12:[0.6,1.2,1.8],15:[0.5],16:[],17:[1.7],18:[1.1],21:[0.7]}
    hs=HITS.get(li,[]); lt=remap(lt0,hs,stop=0.08,slow=0.25) if len(hs)==1 else lt0; z0,z1,fx,fy,shk=1.0,1.08,0.5,0.62,0
    if li==2: return closeup(ice(t),SK('red',30*abs(math.sin(lt*5)) if lt<1.6 else 0),None,lt),True
    if li==14:
        f=closeup(ice(t),SK('angry',60*sm(clamp((lt-0.5)/0.6))),None,lt).convert('RGBA'); halo(f,540-0,860,300,(255,40,30),int(90+60*math.sin(lt*14))); return cam(f,lt,ld,1.0,1.1,0.5,0.5,shake=int(10*clamp(lt))),True
    if li==3: return react(ice(t),KID('shock'),lt,shake=6),True
    if li==24: return react(ice(t),KID('scared',True),lt,shake=9),True
    if li==5: return closeup(ice(t),GFACE('grump'),None,lt,col=(255,214,120)),True
    if li==27:
        f=closeup(ice(t),GFACE('shock' if lt<1.7 else 'teary',False),None,lt,col=(150,200,255)); return f,True
    if li in(26,28,32): return topdown(li,lt,ld,t)
    if li in(29,30): return flashback(li,lt,ld,t),'mid0'
    if li==11:
        f=blurbg(t,(10,30,40,120)); stars_burst(f,540,900,(lt*0.6)%1,n=12,col=(200,255,170)); d=ImageDraw.Draw(f,'RGBA'); p=0.75+0.25*sm(clamp(lt/0.25)); sh=8*math.sin(lt*16)*(lt<1.4)
        x,y=540+sh,1000; r=random.Random(6)
        for q in range(15): sprout(f,x-190+(q%6)*76+(q//6)*30,y-190-(q//6)*66-(90*math.sin(math.pi*clamp((lt-0.8-q*.08)/0.6)) if lt>0.8 else 0),50*p,rot=q+lt)
        d=ImageDraw.Draw(f,'RGBA'); d.polygon([(x-250,y-190),(x+250,y-190),(x+290,y+300),(x-290,y+300)],fill=(236,240,248,255),outline=(20,20,40,255)); d.line([(x-250,y-190),(x+250,y-190),(x+290,y+300),(x-290,y+300),(x-250,y-190)],fill=(20,20,40,255),width=10,joint='curve')
        d.text((x,y+10),"SPROUTS",font=A(int(130*p)),fill=(70,140,70),anchor='mm',stroke_width=6,stroke_fill=(20,50,30)); d.text((x,y+140),"BEST BEFORE: LAST XMAS",font=A(46),fill=(200,60,60),anchor='mm')
        for q in range(8): a=lt*1.2+q*.785; px,py=x+math.cos(a)*400,y-60+math.sin(a)*420; d.regular_polygon((px,py,14),6,rotation=lt*90,fill=(220,244,255,200))
        return f.convert('RGB'),True
    if li==13:
        f=blurbg(t,(30,10,40,120)); d=ImageDraw.Draw(f,'RGBA'); cols=((255,90,90),(255,170,70),(255,230,90),(110,230,130),(100,180,255),(190,130,255)); n=int(lt/0.21); k=[0,2,4,5,4,2,1,3,5,3,1,0,2,4,5,5][n%16]; u=(lt/0.21)%1
        d.rounded_rectangle([505,460,575,1330],30,fill=BONE+(255,),outline=(20,14,30,255),width=8)
        for q in range(6):
            y=520+q*132; w=400-q*26; sh=10*math.sin(lt*70)*(1-u) if q==k else 0; c=cols[q] if q==k or q in [[0,2,4,5,4,2,1,3,5,3,1,0,2,4,5,5][m%16] for m in range(max(0,n-2),n)] else BONE
            pts=[(540-w*math.cos(z)+0,y+sh+90*math.sin(z)) for z in [m*math.pi/12 for m in range(13)]]; d.line(pts,fill=(20,14,30,255),width=62,joint='curve'); d.line(pts,fill=c+(255,),width=44,joint='curve')
        hx=lerp(700,760,u); y=520+k*132+60; sw=60*math.sin(math.pi*u); a0=(hx+30,y-10-sw); a1=(hx+250,y+230-sw)
        for c,w in(((16,14,30,255),44),((150,92,48,255),30)): d.line([a0,a1],fill=c,width=w)
        d.ellipse([a1[0]-60,a1[1]-50,a1[0]+60,a1[1]+60],fill=SKIN+(255,),outline=(16,14,30,255),width=8)
        stars_burst(f,hx,y,u,n=6,col=cols[k]); notes(f,420,900,160,440,lt,n=5,s=1.6); notes(f,600,700,900,400,lt+.4,n=4,s=1.6,col=(255,230,120))
        return cam(f,lt,ld,1.0,1.06,0.5,0.5),True
    # ---- the river
    im=ice(t); st=bstate(li,lt); d=ImageDraw.Draw(im,'RGBA'); hopen=1.0 if li>0 else sm(clamp((lt-0.5)/0.25)); hole(im,BX,BB,hopen,t); board(im,st) if not NOBOARD[0] else None
    Gt=dict(eyes='red'); G=dict(stick=0,P=R.idle(t)); hat=li<15; G['hat']=hat; khat=li>15; showG=li>=6; kid=(KX,KB,'shock' if li<23 else 'calm'); post=[]; front=[]; showB=True
    if li==0:
        showB=False; kid=(700,1580,'calm' if lt<0.5 else 'shock'); k=sm(clamp((lt-0.5)/0.35)); 
        if lt<0.5: ground_crack(im,BX,BB,clamp(lt/0.5)*1.1,seed=4,col=(40,90,150)); shk=int(14*lt)
        else:
            u=lt-0.5; hy=lerp(1500,900,k)+16*math.sin(lt*5); lay=Image.new('RGBA',(W,H),(0,0,0,0)); w=ghand(lay,BX+20,hy,'open',180+8*math.sin(lt*4),1.15,False,False); arm(lay,BX-20,BB+30,w[0],w[1],1.1,-1,True) if w[1]<BB-20 else None; ghand(lay,BX+20,hy,'open',180+8*math.sin(lt*4),1.15); im.alpha_composite(lay.crop((0,0,W,BB+25)),(0,0)); lip(im,BX,BB)
            post+=[('ring',BX,BB,clamp(u/0.7),900),('chips',BX,BB,clamp(u/1.2),3,34),('chips',BX,BB-60,clamp((u-0.15)/1.2),8,24)]; shk=18 if u<0.5 else 0; kid=(kid[0]+20*clamp(u*3),1580,'shock',-60*math.sin(math.pi*clamp(u/0.5)))
        z0,z1,fx,fy=1.0,1.12,0.4,0.62
    elif li==1:
        p=sm(clamp((lt-0.2)/0.35)); q=sm(clamp((lt-0.75)/1.0)); hx=lerp(lerp(BX+160,710,p),560,q); hy=lerp(lerp(900,1430,p),860,q); Gt.update(rise=max(0.62,q) if q>0 else 0.0,rh=(hx,hy),rp='fist',ra=20,front=front,jaw=24*q)
        if q<=0: showB=False; w=ghand(im,hx,hy,'open',30,BS,False,False); arm(im,BX+10,BB+20,w[0],w[1],1.0,-1,True); lip(im,BX,BB); post.append(('hand',hx,hy,'open',30)); kid=(720,1580,'shock')
        else: kid=None; post.append(('grab',hx,hy))
        if q>0: post.append(('chips',BX,BB,clamp((lt-0.75)/1.2),9,30))
        shk=8 if q>0 and q<1 else 0; z0,z1,fx,fy=1.0,1.08,0.45,0.62
    elif li==4:
        kid=None; Gt.update(rh=(560,870),rp='fist',ra=20,front=front,head=-6*clamp(lt-1)); post.append(('grab',560,870)); e=clamp((lt-0.2)/2.4); ee=e*e*(3-2*e)
        x=lerp(1000,GX,ee)-90*math.sin(math.pi*e); y=lerp(1010,GY,ee); s=lerp(0.16,GS,ee); tray(im,x,y+4,s/GS*0.9)
        showG=False; gran(im,t,x,y-6,dict(R.idle(t),lsh=-95+10*math.sin(t*9),rsh=95+10*math.sin(t*8),lean=8),s,-1,m='fierce',stick=60,sil=0.88*(1-clamp((e-0.75)/0.25))); 
        for q in range(8): e2=(lt*3+q/8)%1; d.ellipse([x+40+e2*120-14*e2,y-e2*60-14*e2,x+40+e2*120+14*e2,y-e2*60+14*e2],fill=(255,255,255,int(200*(1-e2)*(e<1))))
        z0,z1,fx,fy=1.0,1.14,0.6,0.64
    elif li==6:
        kid=None; Gt.update(rh=(540,880),rp='fist',ra=20,front=front,head=5*math.sin(lt*2),jaw=20*abs(math.sin(lt*3)),hx=20*math.sin(lt)); post.append(('grab',540,880)); G.update(m='fierce',P=dict(R.idle(t),rsh=60+4*math.sin(t*3),rel=30),stick=-120)
        aura(im,BX,960,250,t,(255,80,60),k=0.8); aura(im,GX,GY-250,190,t,(255,214,120),k=0.8); z0,z1,fx,fy=1.0,1.15,0.5,0.62
    elif li==7:
        u=lt-1.0; hx,hy=560,1330
        if lt<1.0: e=lt; Gt.update(rh=(hx,lerp(880,hy,sm(clamp(lt/0.6)))),rp='fist',ra=20,front=front); hy=Gt['rh'][1]; post.append(('grab',hx,hy)); kid=None; G.update(m='fierce',x=lerp(GX,GX+0,e),P=dict(R.idle(t),rsh=lerp(20,165,sm(clamp((lt-.3)/.6))),rel=10,lean=-8),stick=lerp(0,-200,sm(clamp((lt-.3)/.6))))
        else:
            k=clamp(u/0.12); G.update(m='fierce',P=dict(R.idle(t),rsh=lerp(165,70,k),lean=10),stick=lerp(-200,-75,k)); q=sm(clamp((u-0.1)/0.4)); Gt.update(rh=(hx-150*q,hy-330*q+14*math.sin(t*40)*(1-clamp(u-.5))),rp='open',ra=60*math.sin(t*22)*(1-clamp((u-.4)/1.0)),front=front,jaw=60,eyes='red',head=8)
            e=clamp(u/0.8); kid=(lerp(hx,KX,sm(e)),lerp(hy+150,KB,e)-230*math.sin(math.pi*e),'shock' if e<1 else 'calm'); post+=[('stars',hx,hy,clamp(u/0.7),12)]
        fx,fy=0.55,0.64
    elif li==8:
        Gt.update(front=front,eyes='angry',jaw=30); u0,p0=(1/3,st['v'][0]) if lt<1.2 else (2/3,st['v'][1]); t0=0.45 if lt<1.2 else 1.55; x,y=iu(u0,p0); w=clamp((t0-lt)/0.45); up=clamp((lt-t0-0.5)/0.3)
        Gt.update(rh=(x-60*w,y-330*w-200*up),rp='open',ra=-10+30*w); 
        if 0<p0<1: chips(im,x,y,(lt*4)%1,seed=int(lt*4),n=12); shk=10
        if lt>t0: post+=[('chips',x,y,clamp((lt-t0)/0.9),int(t0*9),18)]
        h=lambda a:math.sin(math.pi*clamp((lt-a)/0.5)); G.update(m='shock',x=lerp(lerp(640,770,clamp((lt-0.4)/.35)),830,clamp((lt-1.5)/.35)),base=GY-90*(h(0.4)+h(1.5)),P=dict(R.run(t),lsh=-90,rsh=100),stick=30); fx,fy=0.55,0.64
    elif li==9:
        c=iu(1/6,1/6); G['x']=lerp(830,590,sm(clamp(lt/0.55))); G['base']=1575
        k=lt-0.7 if lt<1.35 else lt-1.35; sw=clamp((k+0.25)/0.3); ph=0 if lt<1.35 else 1
        if lt<0.45: G.update(P=dict(R.run(t),rsh=150),stick=-200,m='fierce')
        elif lt<2.0: G.update(m='fierce',P=dict(R.idle(t),rsh=lerp(150,52,sw),lean=lerp(-6,12,sw)),stick=lerp(-190,-46,sw))
        else: G.update(m='shock',P=dict(R.idle(t),rsh=30,head=-8),stick=-20)
        Gt.update(hx=-60*math.sin(math.pi*clamp((lt-.5)/.6))+60*math.sin(math.pi*clamp((lt-1.2)/.6)),head=10*math.sin(math.pi*clamp((lt-.5)/.6))-10*math.sin(math.pi*clamp((lt-1.2)/.6)),rh=(BX+250,850),rp='open',ra=165,front=front)
        for a in(0.7,1.35): post.append(('chips',c[0],c[1],clamp((lt-a)/0.7),int(a*10),14))
        z0,z1,fx,fy=1.06,1.16,0.42,0.64
    elif li==10:
        n=0 if lt<1.25 else 1; c=iu((1.5+n)/3,1/6); h0=(0.7,1.8)[n]; u=lt-h0; w=sm(clamp(-u/0.4)) if u<0 else 0; up=sm(clamp((u-0.35)/0.3)) if n==0 else 0
        Gt.update(eyes='angry',jaw=36,rh=(c[0]-90*w,c[1]-30-420*max(w,up)),rp='fist',ra=20*w,front=front,head=-6*w)
        G.update(m='shock',x=lerp(lerp(560,730,clamp((lt-0.45)/.3)),850,clamp((lt-1.55)/.3)),base=GY-110*(math.sin(math.pi*clamp((lt-.45)/.5))+math.sin(math.pi*clamp((lt-1.55)/.5))),P=dict(R.run(t),lsh=-120,rsh=120),stick=40)
        if 0<=u<0.35: shk=20
        for q,a in enumerate((0.7,1.8)): cc=iu((1.5+q)/3,1/6); post+=[('ring',cc[0],cc[1],clamp((lt-a)/0.6),620),('chips',cc[0],cc[1],clamp((lt-a)/1.0),q+30,26)]
        kid=(KX+20,KB,'shock',-50*abs(math.sin(math.pi*clamp((lt-.75)/.4)))-50*abs(math.sin(math.pi*clamp((lt-1.85)/.4)))); fx,fy=0.5,0.64
    elif li==12:
        n=sum(lt>=q for q in(0.6,1.2,1.8)); ph=min(2,n); hh=(0.6,1.2,1.8); G.update(x=GX+20,m='fierce'); tx,ty=BX+20,760
        nx=min(hh,key=lambda q:abs(lt-(q-0.28))); u=lt-(nx-0.28); sw=clamp((u+0.12)/0.2); hd=(GX-120,GY-190)
        G.update(P=dict(R.idle(t),rsh=lerp(20,110,sw),rel=0,lean=lerp(-8,10,sw)),stick=lerp(60,-110,sw))
        for q in hh:
            e=(lt-(q-0.28))/0.28
            if -0.8<e<0: sprout(im,hd[0],hd[1]-50*(-e),24,t*8)
            elif 0<=e<1: x,y=lerp(hd[0],tx,e),lerp(hd[1],ty,e); d.line([(lerp(hd[0],tx,max(0,e-.3)),lerp(hd[1],ty,max(0,e-.3))),(x,y)],fill=(190,255,160,170),width=22); post.append(('spr',x,y,28,t*20))
            elif e>=1: f=lt-q; post.append(('spr',tx+f*260*(1 if q!=1.2 else -1),ty+900*f*f-260*f,24,t*9)) if f<0.9 else None; post.append(('stars',tx,ty,clamp(f/0.6),9))
        near=min((lt-q for q in hh if lt>=q),default=9); Gt.update(head=14*math.exp(-near*7)*(1 if n%2 else -1),hx=-26*math.exp(-near*6),jaw=48 if near<0.3 else 0,front=front); post.append(('dizzy',BX,600,lt)) if lt>2.1 else None; fx,fy=0.45,0.6
        kid=(KX,KB,'calm',-30*abs(math.sin(lt*8)))
    elif li==15:
        u=lt-0.5; Gt.update(eyes='angry',jaw=int(84*clamp((lt-0.2)/0.3)),head=-4 if u<0 else 5*math.sin(t*30)*.3,hy=-20*clamp(lt/.5) if u<0 else 14,front=front,lh=(70,1390),rh=(BX+240,1400))
        G.update(m='shock',x=GX-30+20*clamp(u*2),P=dict(R.idle(t),lean=-14*clamp(u*4),lsh=-60,rsh=70,rel=30),stick=-40)
        if u>0:
            for q in range(4): post.append(('ringw',lerp(BX+40,760,clamp((u*1.6-q*.3)%1.6)),930+70*q*.5,(u*1.4+q/4)%1,500))
            speedlines(im,t,BX,850,n=22,a=150); shk=9
            e=clamp(u/1.5); hx,hy=lerp(GX,KX+22,e)+80*math.sin(e*7)*(1-e),lerp(GY-480,KB-214,e)-260*math.sin(math.pi*e); post.append(('hat',hx,hy,720*e if e<1 else 0,0.46))
        kid=(KX+22,KB,'shock'); fx,fy=0.5,0.63
    elif li==16:
        Gt.update(front=front,eyes='angry',jaw=30); n=0 if lt<1.3 else 1; p=st['h'][n]; t0=(0.5,1.65)[n]; x,y=iu(p,(n+1)/3); w=clamp((t0-lt)/0.45); Gt.update(rh=(x-120*w,y-160*w),rp='open',ra=40)
        if 0<p<1: speedlines(im,t,x,y,n=8,a=110); shk=10
        for q,a in enumerate((0.5,1.65)): post.append(('chips',iu(.6,(q+1)/3)[0],iu(.6,(q+1)/3)[1],clamp((lt-a-.1)/0.9),40+q,22))
        j=math.sin(math.pi*clamp((lt-0.55)/0.6))+math.sin(math.pi*clamp((lt-1.7)/0.6)); G.update(m='fierce' if j<.1 else 'shock',x=700,base=GY-190*j,P=dict(R.idle(t),lsh=-120*j-6,rsh=110*j+6,lhip=-50*j,lkn=70*j,rhip=50*j,rkn=-70*j),stick=-40*j); kid=(KX,KB,'shock'); fx,fy=0.52,0.64
    elif li==17:
        c=iu(.5,.5); u=lt-1.7
        if lt<0.7: G.update(x=lerp(700,c[0]+80,sm(lt/.7)),base=1580,m='fierce',P=dict(R.idle(t),rsh=30,lean=10),stick=-20); Gt.update(front=front)
        else:
            f=math.cos(lt*26); e=sm(clamp((lt-1.35)/0.35)); x=lerp(c[0]+20,400,e) if u<0 else lerp(400,640,sm(clamp(u/.7))); fc=f if abs(f)>.25 else .25*(1 if f>=0 else -1)
            showG=False; Gt.update(front=front)
            if u<.8:
                for q in range(7): y=1590-q*66; rr=(60+q*20)*(1+.1*math.sin(t*20+q)); post.append(('arc',x,y,rr,(t*900+q*50)%360))
                post.append(('gspin',x,1585,fc)); 
            else: showG=True; G.update(x=640,m='dizzy',P=dict(R.idle(t),head=10*math.sin(lt*6)),stick=-10); 
            if 0.7<lt<1.5: post.append(('chips',c[0],c[1],(lt*3)%1,int(lt*3),14))
            if u>0: Gt.update(jaw=60*math.exp(-u*2),head=-14*math.exp(-u*2),hx=-50*math.exp(-u*2)); post+=[('ring',400,1240,clamp(u/.6),620),('stars',390,1180,clamp(u/.8),14)]
        fx,fy=0.45,0.64
    elif li==18:
        u=lt-1.1; fx_=(600,1420)
        if u<0: Gt.update(rh=(lerp(480,585,clamp((lt-.95)/.15)),1400),rp='point',ra=62,front=front,head=6); G.update(x=690,m='dizzy',P=dict(R.idle(t),head=12*math.sin(lt*6)),stick=-10)
        else:
            e=clamp(u/1.0); Gt.update(rh=(640-40*clamp(u*2),1390),rp='point',ra=78,front=front,eyes='red'); showG=False
            if e<1: post+=[('gfly',lerp(690,735,e)+90*math.sin(math.pi*e),1360-560*math.sin(math.pi*e),-900*e,GS)]; speedlines(im,t,800,1200,n=20,a=150)
            else: post+=[('gfly',735,1375+6*math.sin(lt*30)*math.exp(-(u-1)*4),180,GS),('mound',735,1590),('puff',735,1570,clamp((u-1)/.8))]; shk=14 if u<1.2 else 0
            post+=[('ring',670,1400,clamp(u/.5),520),('stars',670,1400,clamp(u/.6),10)]
        kid=(KX+25,KB,'shock'); fx,fy=0.55,0.63
    elif li==19:
        p=sm(clamp(lt/0.8)); G.update(x=lerp(850,GX,p),base=GY,m='grump' if lt<1.2 else 'fierce',P=dict(R.idle(t),lean=-16*(1-p),rsh=lerp(40,150,sm(clamp((lt-1.3)/.4))),head=-10*(1-p)),stick=lerp(20,-150,sm(clamp((lt-1.3)/.4))),glow=clamp((lt-1.3)/.6)*1.2); Gt.update(front=front,head=6*clamp(lt-1.3),hx=-30*clamp((lt-1.4)*2))
        if lt>1.3: aura(im,G['x'],GY-250,210,t,(255,214,90),k=clamp(lt-1.0)); speedlines(im,t,GX,GY-260,n=10,a=80); shk=4
        z0,z1,fx,fy=1.0,1.22,0.62,0.66
    elif li==20:
        w=sm(clamp(lt/2.4)); Gt.update(eyes='angry',jaw=int(48*w),rh=(BX+170-190*w,1200-330*w),rp='fist',ra=130*w,head=-8*w,hx=-30*w,front=front); aura(im,BX,960,int(200+110*w),t,(255,70,50),k=w); 
        G.update(m='fierce',x=GX+50*w,P=dict(R.idle(t),rsh=60+110*w,lean=-12*w),stick=lerp(-60,-230,w),glow=1.6*w); aura(im,GX+40,GY-250,int(150+90*w),t,(255,220,100),k=w); shk=int(10*w); fx,fy=0.5,0.62; z1=1.16
        debris(im,540,1600,(lt*.7)%1,seed=7,n=8,col=(214,238,255))
    elif li==21:
        u=lt-0.7; mx,my=560,1290; k=clamp(1+u/0.22) if u<0 else 1
        Gt.update(eyes='angry',jaw=60,rh=(lerp(110,mx-40,k*k),lerp(880,my,k*k)),rp='fist',ra=60,front=front,hx=30*k,head=-10*k)
        G.update(m='fierce',x=GX+lerp(50,0,k)+(26*clamp(u*.8) if u>0 else 0),P=dict(R.idle(t),rsh=lerp(170,88,k),lean=lerp(-12,12,k)),stick=lerp(-230,-116,k),glow=1.6)
        speedlines(im,t,mx,my,n=24,a=170)
        if u>0:
            halo(im,mx+20,my,int(150+60*math.sin(t*40)),(255,240,190),240); post+=[('ring',mx,GY-40,clamp(u/.8),1100),('ring',mx,GY-40,clamp((u-.2)/.8),900),('stars',mx,my,clamp(u/1.0),18),('chips',mx,GY-60,clamp(u/1.2),61,36),('sparks',mx+20,my)]; shk=16; ground_crack(im,540,1500,clamp(u/.4)*1.2,seed=9,col=(70,120,180))
        kid=(KX+10,KB,'shock',-26*abs(math.sin(lt*14)) if u>0 else 0); fx,fy=0.5,0.64
    elif li==22:
        showG=False; e=sm(clamp((lt-0.15)/0.7)); Gt.update(rh=(lerp(560,520,e),lerp(1290,1400,e)),rp='fist' if lt<.9 else 'open',front=front,eyes='red')
        if e<1: post+=[('gfly',lerp(GX,790,e),1460-200*math.sin(math.pi*e)+90*e,-90*e,GS)]
        else: post+=[('gfly',790,1550,-90,GS),('dizzy',905,1410,lt),('puff',790,1580,clamp((lt-.85)/.7))]
        f=clamp((lt-.05)/1.0); 
        for sg in(-1,1): post.append(('halfcane',560+sg*150*f,1290-360*math.sin(math.pi*f*.9)+300*f,sg*600*f,sg))
        shk=12 if .85<lt<1.0 else 0; fx,fy=0.6,0.66; z0,z1=1.0,1.18
    elif li in(23,25):
        showG=False; post+=[('gfly',800,1562,-90,GS)] ; kid=(690,1470,'scared') 
        if li==23: p=sm(clamp(lt/1.6)); Gt.update(x=BX+80*p,hx=150*p,hy=70*p,head=-14*p,eyes='red',front=front,jaw=0,rh=(540,1410),lh=(120,1420)); z0,z1,fx,fy=1.0,1.24,0.58,0.62
        else:
            p=sm(clamp(lt/1.2)); Gt.update(x=BX+80,hx=150,hy=70,head=-14,front=front,rh=(lerp(540,560,p),lerp(1410,1120,p)),rp='point',ra=lerp(0,30,p)+3*math.sin(t*3),lh=(120,1420),eyes='red'); z0,z1,fx,fy=1.1,1.3,0.55,0.6
    elif li==31:
        G.update(x=800,m='teary',P=dict(R.idle(t),rsh=lerp(8,60,sm(clamp((lt-1.6)/.6)))),stick=None); Gt.update(eyes='sad' if lt<2.2 else 'warm',hx=60,hy=36,head=-8,rh=(520,1400),front=front,glow=False); kid=(600,1590,'calm'); hearts(im,480,1050,lt,4) if lt>1.8 else None; z0,z1,fx,fy=1.0,1.16,0.48,0.62
    elif li==33:
        c=abs(math.sin(lt*7.5)); Gt.update(eyes='happy',jaw=30*(1-c),lh=(BX-20-150*c,1130),rh=(BX+20+150*c,1130),la=150,ra=-150,front=front,glow=False,head=5*math.sin(lt*7),hy=-10*c)
        G.update(x=790,m='happy',base=GY-46*abs(math.sin(lt*7)),P=dict(R.idle(t),rsh=165+10*math.sin(lt*14),lsh=-165),stick=None); kid=(600,1590,'calm',-60*abs(math.sin(lt*8))); post.append(('snow2',)); post.append(('ringw',BX,1130,(lt*2.4)%1,420)); shk=3; fx,fy=0.5,0.63; z1=1.12
    elif li in(34,35):
        fr=lt if li==34 else 9; im.paste(S_('rivAD',_river).crop((0,1412,W,1680)),(0,1412)); q=lambda a:clamp((fr-a)/.5); nb=dict(v=(q(.1),q(.5)),h=(q(.9),q(1.3)),x=[(1,1,q(2.2) if li==34 else 1)],o=[(0,0,0 if li==34 else clamp((lt-.8)/1.0))]); board(im,nb)
        if li==34: sq=min(3,int(clamp((lt-.1)/1.6)*4)); tx,ty=iu(*(((1/3,q(.1)),(2/3,q(.5)),(q(.9),1/3),(q(1.3),2/3))[sq])); up=sm(clamp((lt-1.9)/.4)); ty-=170*up; tx-=60*up
        else: a=clamp((lt-.8)/1.0)*6.28-1.57; tx,ty=iu(1/6+.1*math.cos(a),1/6+.1*math.sin(a)); up=sm(clamp((lt-2)/.5)); ty-=120*up
        Gt.update(eyes='warm' if lt<ld-1.2 or li==34 else 'happy',rh=(tx,ty),rp='point',ra=30,hx=50,hy=20,head=-7+3*math.sin(lt*1.6),front=front,glow=False,tophat=True)
        G.update(x=850,m='happy',P=dict(R.idle(t),rsh=60,rel=80+14*math.sin(t*1.6)),stick=None); kid=(690,1610,'calm',-6*abs(math.sin(t*3))); khat=False; post.append(('mug',))
        if li==35: notes(im,820,1060,920,820,lt,n=2,s=.8); hearts(im,470,900,lt*.7,3)
        z0,z1,fx,fy=(1.0,1.14,0.5,0.64) if li==34 else (1.16,1.0,0.5,0.62)
    # ---- draw
    if showB: giant(im,t,**Gt)
    def drawkid():
        if kid: k=tuple(kid)+(0,)*(4-len(kid)); sc=KS if li in(7,8,9,10,12,15,16,17,18,19,20,21,22) and k[0]>800 else 0.5; put(im,KID(k[2],khat),k[0],k[1],sc,dy=k[3])
    behind=li in(1,7) ; 
    if not (kid and kid[1]>=1585): drawkid()
    if li in(34,35,31,33): [f() for f in front]; front=[]
    if showG:
        gran(im,t,**G)
    if kid and kid[1]>=1585: drawkid()
    for f in front: f()
    for p in post:
        n=p[0]; dd=ImageDraw.Draw(im,'RGBA')
        if n=='ring': shock_ring(im,p[1],p[2],p[3],rmax=p[4])
        elif n=='ringw':
            if 0<p[3]<1: r=p[4]*p[3]; dd.ellipse([p[1]-r*.5,p[2]-r,p[1]+r*.5,p[2]+r],outline=(230,245,255,int(200*(1-p[3]))),width=int(14*(1-p[3]))+3)
        elif n=='chips': chips(im,p[1],p[2],p[3],p[4],p[5])
        elif n=='stars': stars_burst(im,p[1],p[2],p[3],n=p[4]) if 0<p[3]<1 else None
        elif n=='dizzy': dizzy(im,p[1],p[2],p[3])
        elif n=='grab': grabkid(im,p[1],p[2]-60,t)
        elif n=='hand': ghand(im,p[1],p[2],p[3],p[4])
        elif n=='spr': sprout(im,p[1],p[2],p[3],p[4])
        elif n=='hat': h=S_('hatAD',_hat); q=h.resize((int(270*p[4]),int(120*p[4])),Image.LANCZOS).rotate(p[3],expand=True,resample=Image.BICUBIC); blit(im,q,int(p[1]-q.width/2),int(p[2]-q.height/2))
        elif n=='arc': dd.arc([p[1]-p[3],p[2]-p[3]*.28,p[1]+p[3],p[2]+p[3]*.28],p[4],p[4]+230,fill=(255,236,170,230),width=11)
        elif n=='gspin': sp=shade(R.render(gkey('fierce',False),dict(R.idle(t),lsh=-95,rsh=95),t)); s=GS*abs(p[3]); q=sp.resize((max(2,int(sp.width*s)),int(sp.height*GS)),Image.BILINEAR); q=q.transpose(Image.FLIP_LEFT_RIGHT) if p[3]<0 else q; blit(im,q,int(p[1]-q.width/2),int(p[2]-sp.info['foot'][1]*GS)); hh=hand(p[1],p[2],GS,p[3],dict(R.idle(t),rsh=95)); cane(im,hh[0],hh[1],90 if p[3]>0 else -90,L=250*abs(p[3])+20)
        elif n=='gfly': sp=shade(R.render(gkey('dizzy',False),dict(R.idle(t),lsh=-110,rsh=110,lhip=-20,rhip=20) if li!=23 and li!=25 else dict(R.idle(0),lsh=-20,rsh=20),t)); plc(im,sp,p[1],p[2]+(400*GS if li==18 else 0)+(330*GS if abs(p[3]+90)<1 else 0),p[4],-1,p[3] or 1)
        elif n=='puff': [dd.ellipse([p[1]+math.cos(a)*220*p[3]-50*(1-p[3]),p[2]-60*p[3]*abs(math.sin(a*2))+math.sin(a)*40*p[3]-50*(1-p[3]),p[1]+math.cos(a)*220*p[3]+50*(1-p[3]),p[2]-60*p[3]*abs(math.sin(a*2))+math.sin(a)*40*p[3]+50*(1-p[3])],fill=(255,255,255,int(230*(1-p[3])))) for a in [k*.52 for k in range(12)]]
        elif n=='mound': [dd.ellipse([p[1]+a-r,p[2]-r*.62,p[1]+a+r,p[2]+r*.5],fill=(250,253,255,255)) for a,r in ((-95,70),(95,70),(0,100))]
        elif n=='halfcane': a=math.radians(p[3]); x,y=p[1],p[2]; L=62; [dd.line([(x-L*math.cos(a),y-L*math.sin(a)),(x+L*math.cos(a),y+L*math.sin(a))],fill=c,width=w) for c,w in(((16,14,30,255),24),((150,92,48,255),16))]
        elif n=='sparks': r=random.Random(int(t*30)); [dd.line([(p[1],p[2]),(p[1]+math.cos(a)*L,p[2]+math.sin(a)*L)],fill=(255,240,170,240),width=6) for a,L in [(r.uniform(0,6.28),r.uniform(80,280)) for k in range(12)]]
        elif n=='shadow': dd.ellipse([430,1400,960,1680],fill=(10,14,50,int(255*p[1]*.5)))
        elif n=='mug': h=hand(G['x'],G.get('base',GY),GS,-1,G['P']); mug(im,h[0],h[1]-12,t,0.9)
    snow(im,t); 
    if li==33: snow(im,t*2.6,1.0,110,seed=8)
    if hs: z0=z1=punch(lt0,hs,0.12)
    frm=cam(im,lt,ld,z0,z1,fx,fy,shake=shk,sd=li)
    c1,c2,c3=iu(.5,.17),iu(.83,.17),iu(1/3,.3)
    hp={0:[(BX,BB)],7:[(560,1330)],8:[c3,iu(2/3,.3)],10:[c1,c2],12:[(BX,760)]*3,15:[(BX,900)],17:[(390,1180)],18:[(670,1400)],21:[(570,1290)]}
    for k,h in enumerate(hs): frm=hit(frm,lt0,h,*hp[li][k],seed=li+int(h*10),big=1.9 if li==21 else 1.2 if li in(0,10) else 0.8)
    if li==0: frm=sticker(frm,"KRAKK!",700,900,lt0-0.6,seed=30,col=(190,230,255),size=0.8)
    if li==4: frm=sticker(frm,"WHEEEE",800,850,lt0-1.0,seed=31,col=(255,236,200),size=0.6)
    if li==7: frm=sticker(frm,"BONK!",790,930,lt0-1.05,seed=9,col=(255,214,60),size=0.8)
    if li==9: frm=sticker(frm,"SWISH!",800,900,lt0-0.7,seed=12,col=(255,255,255),size=0.6)
    if li==10: frm=sticker(frm,"BOOM!",790,900,lt0-1.85,seed=15,col=(255,214,60),size=0.8)
    if li==12: combo(frm,3,lt0-2.0,x=690,y=920)
    if li==15: frm=sticker(frm,"RAAARGH!",690,900,lt0-0.5,seed=14,col=(255,90,80),size=0.75)
    if li==17: frm=sticker(frm,"WHIRRR!",760,900,lt0-0.75,seed=17,col=(255,236,170),size=0.65)
    if li==18: frm=sticker(frm,"PING!",560,1080,lt0-1.15,seed=18,col=(255,255,255),size=0.65); frm=sticker(frm,"FLUMP!",850,900,lt0-2.45,seed=19,col=(190,230,255),size=0.7)
    if li==21: frm=sticker(frm,"KABOOM!",770,880,lt0-0.75,seed=21,col=(255,214,60),size=0.9)
    if li==33: frm=sticker(frm,"CLACK CLACK",720,880,lt0-0.5,seed=33,col=(255,236,200),size=0.62)
    return frm
def overlay(li,lt,ld,t,frm,full):
    if 7<=li<=22 and not full:
        hl,hr,dl,dr=hp_from(HP,li,max(0,lt-{7:1.0,10:1.8,12:0.6,15:0.5,17:1.7,18:1.1,21:0.7,22:0.5}.get(li,0)),ld); hpbar(frm,hl,hr,"GASHADOKURO","GRANDAD",dl,dr)
    pills={7:("BACK IN MY DAY",(60,110,200)),8:("GRAVE RAKE",(170,40,40)),9:("WHIFF. WHIFF.",(60,110,200)),10:("BONE FIST",(170,40,40)),12:("SPROUT STORM",(60,110,200)),15:("BONE BREATH",(170,40,40)),16:("ICE BREAKER",(170,40,40)),17:("TEA-TIME TORNADO",(60,110,200)),18:("GET OFF MY RIVER",(170,40,40)),21:("MAXIMUM GRANDAD",(60,110,200))}
    if li in pills and not full: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
def _note(f,d,v=1.0): n=int(d*44100); t=np.arange(n)/44100; return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*3.9*t)*np.exp(-t*18))*np.exp(-t*7)*.5*v
SFXMAP['xylo']=np.concatenate([_note(f,.21) for f in [[523,659,784,880,1047,1319][q] for q in [5,3,1,0,1,3,4,2,0,2,4,5,3,1]]]+[_note(523,.5)])
SFXMAP['scr']=(lambda n:np.diff(np.random.RandomState(8).randn(n),prepend=0)*(.5+.5*np.sin(np.arange(n)/44100*2*np.pi*46))*np.minimum(1,np.arange(n)/900)*np.minimum(1,(n-np.arange(n))/4000)*.34)(int(.5*44100))
SFXMAP['scrl']=(lambda n:np.diff(np.random.RandomState(9).randn(n),prepend=0)*(.6+.4*np.sin(np.arange(n)/44100*2*np.pi*18))*np.minimum(1,np.arange(n)/2000)*np.minimum(1,(n-np.arange(n))/9000)*.2)(int(1.5*44100))
SFX=[(0,0.0,'rumble',1.0),(0,0.1,'crack',.6),(0,0.55,'boom',1.5),(0,0.57,'crack',1.2),(0,0.6,'splash',.6),(0,1.6,'growl',.7),(1,0.1,'whoosh2',1.0),(1,0.5,'boomS',1.0),(1,0.8,'rumble',.9),(1,1.0,'splash',.6),(1,1.6,'growl',.8),
(2,0.0,'boom',1.2),(2,0.1,'shimmer',.4),(2,0.5,'growl',1.0),(3,0.1,'heart',.8),(3,0.9,'heart',.8),(3,1.6,'heart',.8),(4,0.2,'whoosh2',.6),(4,0.9,'whoosh',.8),(4,1.0,'riser',.6),(4,1.8,'whoosh2',.7),(5,0.0,'pop',.9),(5,0.05,'womp',.7),(5,1.3,'bell',.5),
(6,0.2,'boomS',.6),(6,0.9,'boomS',.6),(6,1.6,'riser',.7),(6,2.4,'heart',.8),(7,0.4,'whoosh',.8),(7,1.0,'boomS',1.2),(7,1.02,'clap',1.0),(7,1.05,'clink',.7),(7,1.5,'growl',.7),(7,2.0,'pop',.6),
(8,0.1,'whoosh',.8),(8,0.45,'scr',1.2),(8,0.5,'crack',.6),(8,1.2,'whoosh',.8),(8,1.55,'scr',1.2),(8,1.6,'crack',.6),(9,0.45,'whoosh',.9),(9,0.7,'scr',.5),(9,1.1,'whoosh',.9),(9,1.35,'scr',.5),(9,2.1,'womp',.9),
(10,0.3,'whoosh2',.8),(10,0.7,'boom',1.3),(10,0.72,'crack',1.0),(10,1.4,'whoosh2',.8),(10,1.8,'boom',1.4),(10,1.82,'crack',1.1),(11,0.0,'pop',.9),(11,0.3,'shimmer',.8),(11,0.9,'pop',.6),(11,1.1,'pop',.6),(11,1.3,'pop',.6),(11,1.7,'bell',.4),
(12,0.32,'clap',1.0),(12,0.6,'boomS',1.0),(12,0.92,'clap',1.0),(12,1.2,'boomS',1.0),(12,1.52,'clap',1.0),(12,1.8,'boom',1.1),(12,2.1,'bell',.5),(13,0.0,'xylo',1.0),(14,0.0,'boom',1.2),(14,0.4,'growl',1.2),(14,0.6,'riser',.8),
(15,0.0,'riser',.5),(15,0.5,'boom',1.2),(15,0.5,'growl',1.4),(15,0.6,'whoosh2',1.2),(15,1.4,'whoosh2',.8),(15,2.0,'pop',.7),(16,0.2,'whoosh',.9),(16,0.5,'scr',1.2),(16,0.6,'crack',.5),(16,1.3,'whoosh',.9),(16,1.65,'scr',1.2),(16,1.75,'crack',.5),
(17,0.1,'riser',.7),(17,0.7,'scr',.6),(17,0.8,'whoosh2',1.0),(17,1.2,'whoosh2',1.0),(17,1.1,'scr',.6),(17,1.7,'boom',1.3),(17,1.72,'crack',.9),(17,2.5,'womp',.6),(18,0.5,'heart',.8),(18,1.1,'boomS',1.1),(18,1.12,'bell',.8),(18,1.2,'whoosh2',1.0),(18,2.45,'boomS',1.0),(18,2.5,'splash',.4),
(19,0.2,'whoosh',.5),(19,1.0,'boomS',.7),(19,1.3,'riser',1.0),(19,1.5,'shimmer',.8),(20,0.0,'rumble',1.0),(20,0.2,'heart',.9),(20,1.0,'heart',1.0),(20,0.9,'riser',1.2),(20,1.7,'heart',1.0),(21,0.45,'whoosh2',1.2),(21,0.7,'boom',1.7),(21,0.72,'crack',1.3),(21,0.8,'rumble',1.1),(21,1.1,'sizzle',.8),
(22,0.05,'crack',1.3),(22,0.1,'clink',.8),(22,0.95,'boom',1.0),(22,1.6,'womp',.9),(23,0.2,'rumble',.6),(23,0.6,'heart',.9),(23,1.4,'heart',1.0),(23,2.2,'heart',1.0),(24,0.1,'heart',1.0),(24,0.8,'heart',1.0),(24,1.5,'heart',1.0),(25,0.0,'riser',.8),(25,1.6,'heart',.9),
(26,0.5,'scrl',.9),(26,2.1,'pop',.8),(27,0.2,'heart',.6),(27,1.7,'shimmer',.8),(28,0.0,'whoosh',.6),(28,1.5,'shimmer',1.0),(28,1.5,'bell',.7),(29,0.0,'shimmer',.8),(29,0.9,'bell',.3),(30,0.3,'splash',.3),(30,2.0,'splash',.25),(31,1.8,'pop',.5),(31,2.2,'shimmer',.5),
(32,0.4,'scr',.6),(32,0.9,'scr',.6),(32,1.7,'whoosh',.7),(32,2.1,'bell',.8),(32,2.1,'shimmer',.8),(33,0.0,'pop',.6)]+[(33,0.21+k*.419,'clap',.8) for k in range(7)]+[(33,0.5,'boomS',.5),(34,0.1,'scr',.3),(34,0.5,'scr',.3),(34,0.9,'scr',.3),(34,1.3,'scr',.3),(34,2.2,'pop',.4),(35,0.8,'scrl',.3),(35,2.6,'bell',.3)]
ST=S7(LINES,SHOTS,scene,overlay,SFX,intro,IL,seed=824,
      Y={'KID','KID.','KID!','KID...','SAFE','SOUND.','SAVIOUR...','SPROUTS.','XYLOPHONE!','NOUGHTS','CROSSES!','CIRCLE','CROSS.','FRIEND.','WINS!','ICE.'},
      R={'GIANT','GIANT,','GASHADOKURO.','SKELETON','NIGHTMARE...','ANGRY.','ROARS','CLAWS','PUNCHES!','FLICKS'},
      B={'GRANDAD','GRANDAD.'},minD=MIN,intro_caps=INTRO_CAPS,fade=0.01)
ST.D=[max(0.24*G6.words(x)+0.75,MIN.get(i,0)*0.9,2.0) for i,(m,x) in enumerate(LINES)]
ST.L=[]; _c=IL
for _d in ST.D: ST.L.append(_c); _c+=_d
ST.END=_c+0.6
if __name__=='__main__': print(round(ST.END,1),[round(x,1) for x in ST.L])
