from gen6 import *
cfg=dict(hk='chupa',sk='grandad',hname='CHUPACABRA',sname='GRANDAD',ticker="CHUPACABRA SPOTTED  -  TIKTOK: 'NOT THE GOATS'  -  EXPERTS: 'RUN'",
 joke="RARITY: ^UNRANKED. HE HAS A *FLAT *CAP AND A *FOLDING *CHAIR.",vs="*CHUPACABRA VERSUS *GRANDAD. LET'S GO.")
LINES=[('calm', 'Sunrise on the allotment. A kid helps Grandad pick onions.'), ('ominous', 'Something hairy creeps between the cabbages.'), ('tense', "It's the Chupacabra. Red eyes, spikes and sharp teeth."), ('fight', 'He crouches, jumps, and heads straight for the kid.'), ('tense', 'Then Grandad says one word: oi.'), ('ominous', 'The whole allotment goes silent.'), ('tense', "Grandad doesn't even get up. He just stares."), ('whimsical', 'The Chupacabra freezes. His spikes go floppy.'), ('whimsical', 'Grandad points at him: those are my onions.'), ('whimsical', 'The Chupacabra puts the onion back. Very carefully.'), ('whimsical', 'As punishment, Grandad makes him turn the compost heap.'), ('whimsical', "The Chupacabra gets a straw hat. He's a gardener now."), ('whimsical', 'He weeds and waters. The kid shows him how.'), ('party', "By lunchtime, there's a barbecue."), ('party', 'The neighbours come. The Chupacabra wears a party hat.'), ('warm', 'Grandad never left his chair.'), ('warm', 'The kid is safe. Not one goat was harmed.')]
SFX=[(0,0.0,'shimmer',.5),(1,0.3,'rumble',.5),(2,0.3,'boomS',.6),(2,2.5,'heart',.6),(3,0.6,'whoosh',.8),(3,2.2,'boom',.9),(4,0.0,'crack',1.0),(4,0.0,'boom',1.0),(4,0.1,'whoosh2',.6),(7,0.4,'womp',.9),(8,0.0,'boomS',.8),(9,0.8,'clink',.6),
 (10,0.5,'clink',.6),(11,0.6,'pop',.7),(12,0.5,'splash',.5),(13,0.0,'sizzle',.7),(13,1.8,'shimmer',.7),(14,0.5,'clink',.7),(14,1.6,'pop',.6),(15,0.6,'clink',.5),(16,0.2,'shimmer',.6)]
C_=lambda limp=False,mouth=True: S_('c',SP.chupacabra,460,660,limp,mouth)
GS=lambda: S_('gs',SP.grandad,True)
KID=lambda e='calm': S_('kid'+e,kidA,e); GRAN=lambda: S_('gran',granA)
def fg_cabs(im):
    d=ImageDraw.Draw(im,'RGBA')
    for k in range(7):
        x=k*170-20; d.ellipse([x-90,1650,x+110,1790],fill=(96,160,120,255),outline=(30,60,44,255),width=5); d.ellipse([x-50,1670,x+70,1760],fill=(130,190,140,255))
def grill(im,x,gy,t):
    d=ImageDraw.Draw(im,'RGBA')
    for sg in(-1,1): d.line([(x+sg*60,gy-100),(x+sg*90,gy)],fill=(40,40,50,255),width=10)
    d.pieslice([x-110,gy-220,x+110,gy-20],0,180,fill=(40,40,52,255),outline=(10,10,14,255),width=5); d.rectangle([x-110,gy-124,x+110,gy-114],fill=(220,220,230,255))
    for k in range(5):
        h=40+30*abs(math.sin(t*9+k*1.7)); d.polygon([(x-70+k*35-14,gy-124),(x-70+k*35,gy-124-h),(x-70+k*35+14,gy-124)],fill=(255,150+int(70*math.sin(t*7+k)),40,230))
    for k in range(6):
        p=((t*0.6+k*0.17)%1); d.ellipse([x-30+k*10+math.sin(t*3+k)*20-20*p,gy-260-p*320,x+30+k*10+math.sin(t*3+k)*20+20*p,gy-200-p*320],fill=(200,200,210,int(110*(1-p))))
def hat_straw(im,x,y,s=1.0):
    d=ImageDraw.Draw(im,'RGBA'); d.ellipse([x-95*s,y-16*s,x+95*s,y+22*s],fill=(236,200,110,255),outline=(100,70,30,255),width=4); d.pieslice([x-52*s,y-62*s,x+52*s,y+30*s],180,360,fill=(236,200,110,255),outline=(100,70,30,255),width=4); d.rectangle([x-52*s,y-14*s,x+52*s,y+2*s],fill=(200,50,50,255))
def hat_party(im,x,y,col=(255,80,160),s=1.0):
    d=ImageDraw.Draw(im,'RGBA'); d.polygon([(x-38*s,y),(x+38*s,y),(x,y-110*s)],fill=col+(255,),outline=(20,10,30,255)); d.ellipse([x-10*s,y-124*s,x+10*s,y-104*s],fill=(255,230,80,255))
def spade(im,x,y,rot):
    s=SS(60,300); s.rr([26,0,34,190],4,(150,110,70)); s.poly_o([(6,180),(54,180),(46,270),(30,296),(14,270)],(190,190,200)); p=s.out().rotate(rot,expand=True,resample=Image.BICUBIC); im.alpha_composite(p,(int(x-p.width/2),int(y-p.height/2)))
def heap(im,x,gy,t):
    d=ImageDraw.Draw(im,'RGBA'); d.polygon([(x-130,gy),(x-60,gy-90),(x,gy-120),(x+70,gy-80),(x+140,gy)],fill=(90,62,42,255),outline=(40,28,20,255))
    for k in range(4):
        p=((t*0.5+k*0.25)%1); d.ellipse([x-30+k*18+math.sin(t*3+k)*14,gy-130-p*160,x+10+k*18+math.sin(t*3+k)*14,gy-100-p*160],fill=(220,220,230,int(90*(1-p))))
def onions(im,x,gy,n=5):
    o=S_('on',SP.onion)
    for k in range(n): im.alpha_composite(o,(int(x-90+k*38+(k%2)*10),int(gy-84-(k%2)*30)))
def scene(li,lt,ld,t,st):
    u=lt/ld; im=allotment().copy(); gy=1740; sunk=0.0
    fx,fy,z0,z1=0.5,0.6,1.0,1.06
    if li==0:
        d=ImageDraw.Draw(im,'RGBA')
        particles(im,t,18,5,(255,240,200),(2,4),(8,20))
    elif li==1:
        x=kf(lt,[(0,-140),(ld,340)]); put(im,C_(),x,1700,0.6,sy=0.92+0.04*math.sin(t*8),shadow=False); eyeglow(im,x+0,1700-0.6*660*0.88,0.7); fg_cabs(im); fx,fy,z1=0.3,0.65,1.08
    elif li==2:
        s_=kf(lt,[(0,0.8),(ld,1.05)]); put(im,C_(),420,gy,s_); eyeglow(im,420,gy-s_*660*0.88,1.0); z0,z1,fx,fy=1.0,1.16,0.4,0.6
    elif li==3:
        if lt<0.8: x=420; dy=0; sy=0.82+0.18*(lt/0.8); sx=1.15-0.15*(lt/0.8)
        else:
            p=clamp((lt-0.8)/1.6); x=lerp(420,640,p); dy=-430*math.sin(math.pi*p); sy=1.1 if p<0.9 else 1.0; sx=0.92
        put(im,C_(),x,gy,1.0,dy=dy,sx=sx,sy=sy); eyeglow(im,x,gy+dy-1.0*660*0.88*sy,1.0); fx,fy,z1=0.55,0.6,1.1
        if lt>2.2: stars_burst(im,640,gy,clamp((lt-2.2)/0.5),6,(200,180,150))
    elif li==4:
        sh=70*max(0,1-lt/0.5); gs=S_('gs',SP.grandad,True); k=kf(lt,[(0,0.5),(0.25,0.95),(0.45,0.85)])
        put(im,C_(),640+math.sin(t*60)*6,gy,1.0,flip=True)
        put(im,gs,250,gy,k,a=clamp(lt/0.15)); eyeglow(im,640,gy-1.0*660*0.88,1.0)
        im=cam(im,lt,ld,1.0,1.04,0.45,0.6,shake=sh,sd=3).convert('RGBA') if sh>1 else im
        if lt<0.25: im=flash(im.convert('RGB'),0.7*(1-lt/0.25)).convert('RGBA')
    elif li==5:
        put(im,C_(),640+math.sin(t*50)*3,gy,1.0,flip=True); put(im,GS(),250,gy,0.85); im=TNT(im,(10,10,40),0.3); bubble_sweat(im,640,gy-700,t)
    elif li==6:
        put(im,C_(),640+math.sin(t*50)*3,gy,0.9,flip=True); put(im,GS(),250,gy,kf(lt,[(0,0.85),(ld,1.0)])); z0,z1,fx,fy=1.0,1.22,0.25,0.62
    elif li==7:
        k=kf(lt,[(0,1.0),(1.0,0.82)]); put(im,C_(limp=lt>0.3,mouth=lt<0.3),640,gy,k,flip=True); put(im,GS(),250,gy,0.9); bubble_sweat(im,640,gy-k*600,t); fx,fy,z1=0.5,0.65,1.1
    elif li==8:
        put(im,C_(limp=True,mouth=False),640,gy,0.82,flip=True); put(im,GS(),250+math.sin(t*40)*4,gy,0.95); onions(im,800,gy,5)
        o=S_('on',SP.onion); im.alpha_composite(o,(int(500),int(gy-0.82*660*0.45))); d=ImageDraw.Draw(im,'RGBA')
        for k in range(3): d.line([(330+k*14,gy-760),(350+k*14,gy-800),(332+k*14,gy-820)],fill=(255,60,60,255),width=7)
        im=TNT(im,(255,0,0),0.12*(0.5+0.5*math.sin(t*9))); z0,z1,fx,fy=1.0,1.14,0.4,0.6
    elif li==9:
        p=kf(lt,[(0.8,0),(2.2,1)]); put(im,C_(limp=True,mouth=False),640,gy,0.82,flip=True,rot=10*p); o=S_('on',SP.onion)
        ox=lerp(500,760,p); oy=lerp(gy-0.82*660*0.45,gy-80,p); im.alpha_composite(o,(int(ox),int(oy))); put(im,GS(),250,gy,0.95); onions(im,800,gy,5)
    elif li==10:
        put(im,GS(),250,gy,0.95); heap(im,780,gy,t); 
        wob=math.sin(t*5)
        put(im,C_(limp=True,mouth=False),560,gy,0.82,flip=True,rot=8*wob); spade(im,470,gy-250+30*math.sin(t*5),-20+20*math.sin(t*5))
    elif li==11:
        k=0.82; x=520+8*math.sin(t*4); put(im,C_(limp=False,mouth=False),x,gy,k,rot=3*math.sin(t*6)); hat_straw(im,x+10,gy-k*660+30,1.0); put(im,GS(),250,gy,0.95); heap(im,860,gy,t); spade(im,x+120,gy-300,15*math.sin(t*5))
        stars_burst(im,x,gy-300,clamp(lt/0.7),6)
    elif li==12:
        d=ImageDraw.Draw(im,'RGBA'); k=0.82; rot=22*max(0,math.sin(t*4)); x=420; put(im,C_(mouth=False),x,gy,k,rot=rot); hat_straw(im,x+10+rot*4,gy-k*660*math.cos(math.radians(rot))+30,1.0); put(im,GS(),250+120,gy,0.9,flip=False)
        for q in range(6):
            p=((t*1.2+q*0.17)%1); d.ellipse([x+130+p*220-6,gy-300+p*260-8*math.sin(p*3.14)*30,x+130+p*220+6,gy-300+p*260+8],fill=(110,190,255,200))
        fg_cabs(im)
    elif li==13:
        bunting(im,430,t); put(im,GS(),180,gy,0.9); grill(im,800,gy,t); put(im,C_(mouth=False),520,gy,0.82,rot=2*math.sin(t*6)); hat_straw(im,530,gy-0.82*660+30,1.0); confetti(im,t,30,3)
        d=ImageDraw.Draw(im,'RGBA'); sunk=1
    elif li==14:
        bunting(im,430,t); put(im,KID(),140,gy,0.62,dy=-abs(math.sin(t*6))*20); put(im,GRAN(),960,gy,0.62,dy=-abs(math.sin(t*6+1))*20); put(im,GS(),380,gy,0.85)
        k=0.82; put(im,C_(mouth=False),640,gy,k,dy=-abs(math.sin(t*7))*30); hat_party(im,650,gy-k*660+34,(255,80,160),1.2)
        for q,x in enumerate((300,330)): im.alpha_composite(S_('bt',SP.bottle),(x+q*6,gy-100))
        confetti(im,t,60,5)
    elif li==15:
        bunting(im,430,t); put(im,GS(),500,gy,kf(lt,[(0,1.0),(ld,1.02)])); put(im,C_(mouth=False),820,gy,0.6,dy=-abs(math.sin(t*7))*20); hat_party(im,826,gy-0.6*660+30,(255,80,160),0.9); put(im,KID(),180,gy,0.5,dy=-abs(math.sin(t*6))*16)
        confetti(im,t,30,9); z0,z1,fx,fy=1.12,1.0,0.5,0.6
    else:
        bunting(im,430,t); put(im,GS(),500,gy,1.0); put(im,C_(mouth=False),820,gy,0.6); put(im,KID(),180,gy,0.5); im=TNT(im,(255,210,120),0.14); z0,z1=1.0,1.0; confetti(im,t,30,11)
    KIDP(im,li,lt,t)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    if li==2 and lt>0.7: pill(frm,W/2,560,"EATS GOATS",(170,30,40),40)
    if li==0: pill(frm,W/2,560,"06:30 AM",(60,80,130),40)
    return frm
KIDP=kid_hook({0: (540, 1740, 0.55, 'calm'), 1: (860, 1740, 0.55, 'calm'), 2: (860, 1740, 0.55, 'scared'), 3: (880, 1740, 0.55, 'scared'), 4: (880, 1740, 0.55, 'shock'), 5: (880, 1740, 0.55, 'shock'), 6: (880, 1740, 0.55, 'shock'), 7: (880, 1740, 0.55, 'calm'), 10: (960, 1740, 0.5, 'calm'), 11: (880, 1740, 0.5, 'calm'), 12: (860, 1740, 0.5, 'calm'), 13: (330, 1740, 0.5, 'calm')})
ST=Story(cfg,LINES,scene,SFX,seed=21,Y=['GRANDAD','CHUPACABRA','ONIONS','BARBECUE','GARDENER','HAT','CHAIR','OI'],R=['SPIKES','GOATS','EYES','LIMP'],title='Chupacabra vs Grandad')
ST.cap_y=660
if __name__=='__main__':
    ts=[1,4,7,9,11.5,13.2]+[ST.L[i]+ST.D[i]*0.5 for i in range(len(LINES))]
    sheet(ST,ts,'qA.jpg',cols=12); print(round(ST.END,1))
