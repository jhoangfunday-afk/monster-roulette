from gen6 import *
from fx6 import *
from chars3 import chain
import storyA as Aa, storyE as Ee
cfg=dict(hk='silbon',sk='krampus',hname='EL SILBON',sname='KRAMPUS',ticker="WHISTLING HEARD ON ALLOTMENTS  -  TIKTOK: 'IF IT'S FAR HE'S CLOSE'  -  EXPERTS: 'HIDE'",
 joke="RARITY: *LEGENDARY. MYTHIC VERSUS LEGENDARY.",vs="*EL *SILBON VERSUS *KRAMPUS. LET'S GO.")
LINES=[('calm', 'Dawn on the allotment. A kid is watering the plants.'), ('ominous', 'A whistle drifts across the mist. Do, re, mi.'), ('tense', "Legend says: if the whistle sounds far away, he's close."), ('ominous', 'El Silbon. Mythic rarity. He carries a sack of bones.'), ('fight', 'Chains rattle behind the shed. Krampus arrives to protect the kid.'), ('fight', 'Mythic versus legendary. This will be close.'), ('chaos', 'Round one. Silbon empties his sack. The bones stand up.'), ('chaos', 'A skeleton army, holding spades.'), ('fight', 'Krampus swings his chains. Bones fly everywhere.'), ('fight', 'Ribs in the cabbages. A skull on the shed.'), ('tense', 'Round two. Silbon whistles. The bones rebuild themselves.'), ('fight', 'Krampus rings his bells. The skeletons fall asleep.'), ('chaos', 'Final round. They charge at each other.'), ('chaos', 'Birch against bone. Neither backs down.'), ('whimsical', 'Then they both slip in the compost heap.'), ('whimsical', 'Double knockout. Both covered in compost.'), ('calm', 'Neither of them can stand up.'), ('warm', 'Silbon offers a bone. Krampus offers a sweet.'), ('warm', 'A draw. They watch the sun rise together.'), ('warm', 'The kid is safe. The skeletons do the gardening.')]
HP=[(100,100)]*6+[(100,100),(100,88),(78,88),(70,88),(85,70),(85,55),(55,45),(30,30),(12,12),(12,12)]+[(12,12)]*4
SFX=[(0,0.0,'shimmer',.4),(1,0.2,'bell',.6),(1,0.7,'bell',.5),(1,1.2,'bell',.4),(2,0.5,'heart',.7),(3,0.0,'boom',1.0),(3,0.3,'rumble',.6),(4,0.2,'clink',.7),(4,0.5,'clink',.7),(4,0.8,'clink',.7),(4,1.2,'boom',1.0),
 (5,0.2,'riser',.8),(6,0.3,'rumble',.8),(6,1.0,'clink',.7),(6,1.3,'clink',.7),(6,1.6,'clink',.7),(7,0.3,'boomS',.7),(8,0.2,'whoosh2',.9),(8,0.6,'crack',1.0),(8,0.6,'boom',1.0),(9,0.3,'clink',.8),(9,0.8,'pop',.6),
 (10,0.2,'bell',.7),(10,0.8,'riser',.6),(11,0.2,'bell',.9),(11,0.5,'bell',.8),(11,0.8,'bell',.7),(11,1.3,'womp',.6),(12,0.2,'whoosh',.9),(12,0.9,'boom',1.1),(12,1.4,'crack',1.0),(13,0.3,'whoosh',.8),(13,0.8,'crack',1.0),(13,1.3,'boom',1.1),
 (14,0.4,'whoosh2',.8),(14,1.0,'splash',.9),(15,0.2,'womp',.9),(16,0.3,'shimmer',.5),(17,0.5,'pop',.6),(18,0.3,'shimmer',.7),(19,0.4,'clink',.5)]
SB=lambda m=False: S_('sb',elsilbon,420,900,m,True); SBn=lambda: S_('sbn',elsilbon,420,900,False,False)
KR=lambda: S_('kr',krampus); SK=lambda p=0: S_('sk',skeleton,p)
def dawn(t,k=0.0):
    im=allotment().copy(); im=TNT(im,(60,70,120),0.45*(1-k)); halo(im,420,810,int(260+80*k),(255,210,150),int(110+60*k)); return im
def bones(im,x,y,t,n=10,seed=1,e=1.0):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for i in range(n):
        a=r.uniform(-3.0,-0.1); v=r.uniform(400,900); px=x+math.cos(a)*v*e; py=y+math.sin(a)*v*e+900*e*e; ln=r.uniform(30,60); ang=r.uniform(0,6.28)+t*8
        d.line([(px-math.cos(ang)*ln,py-math.sin(ang)*ln),(px+math.cos(ang)*ln,py+math.sin(ang)*ln)],fill=(236,232,216,255),width=12)
def army(im,t,xs,gy,s=1.3,sleep=False,rise=1.0):
    for k,x in enumerate(xs):
        if sleep: put(im,SK(k%2),x,gy,s,rot=-85,shadow=False)
        else: put(im,SK(int(t*4+k)%2),x,gy+ (1-rise)*300,s,a=min(1,rise*1.5))
def zzz(im,x,y,t):
    d=ImageDraw.Draw(im,'RGBA')
    for n in range(3): p=((t*0.6+n*0.33)%1); d.text((x+n*20+p*30,y-p*120),"Z",font=font(34+n*10),fill=(255,255,255,int(230*(1-p))),anchor='mm',stroke_width=3,stroke_fill=(40,40,90))
def scene(li,lt,ld,t,st):
    gy=1740; fx,fy,z0,z1=0.5,0.62,1.0,1.05; k=clamp((li-12)/8) if li>=12 else 0
    im=dawn(t,k)
    if li==0: z1=1.1
    elif li==1:
        x=kf(lt,[(0,1150),(ld,960)]); lay=Image.new('RGBA',(W,H),(0,0,0,0)); put(lay,SBn(),x,1380,0.6,shadow=False); im.alpha_composite(silhouette(lay,(30,24,50)).point(lambda v:v) ) ;fx=0.7
        d=ImageDraw.Draw(im,'RGBA')
        for n in range(3): p=((lt*0.7+n*0.33)%1); d.text((x-120-p*200,1000-p*120),"♪",font=font(60),fill=(255,255,255,int(220*(1-p))),anchor='mm') if False else d.ellipse([x-140-p*220,980-p*140,x-120-p*220,1000-p*140],fill=(255,255,255,int(220*(1-p))))
    elif li==2:
        s=kf(lt,[(0,0.7),(ld,1.0)]); put(im,SBn(),600,gy,s); z0,z1,fx,fy=1.0,1.25,0.55,0.45; im=TNT(im,(20,0,30),0.2)
    elif li==3:
        put(im,SB(True),600,gy,1.0); halo(im,600,gy-820,180,(160,255,160),80); rays_fx(im,600,1100,a=30,n=12,seed=2,col=(170,255,170))
    elif li==4:
        put(im,SB(),300,gy,0.95); x=kf(lt,[(0,1200),(0.9,800)]); lay=Image.new('RGBA',(W,H),(0,0,0,0)); put(lay,KR(),x,gy,1.0,shadow=False)
        im.alpha_composite(silhouette(lay,(18,10,14)) if lt<1.2 else lay)
        for sg in(-1,1): halo(im,x+sg*50,gy-570,26,(255,80,50),255)
        if lt>0.4: chain(im,x-140,gy-420,x-260,gy-200,t,10)
    elif li==5:
        put(im,SB(),300,gy,0.95); put(im,KR(),800,gy,1.0); rays_fx(im,540,1200,a=40,n=16,seed=8,col=(255,200,120))
        d=ImageDraw.Draw(im,'RGBA'); d.line([(540,600),(500,1000),(580,1100),(520,1700)],fill=(255,255,255,255),width=10)
    elif li==6:
        put(im,SB(),260,gy,0.95,rot=-10*sm(clamp(lt/0.6))); bones(im,400,gy-500,t,14,3,clamp(lt/1.0)*0.6) if lt<1.0 else army(im,t,[480,600,720],gy,1.3,rise=clamp((lt-1.0)/0.6)); put(im,KR(),880,gy,1.0)
    elif li==7:
        put(im,SB(),200,gy,0.95); army(im,t,[380,480,580,680],gy,1.3); put(im,KR(),900,gy,1.0); halo(im,520,gy-280,300,(140,255,140),40)
        for q,x in enumerate([380,480,580,680]): Aa.spade(im,x+40,gy-260,20*math.sin(t*6+q))
    elif li==8:
        put(im,SB(),200,gy,0.95); put(im,KR(),860,gy,1.0); p=clamp((lt-0.2)/0.5); chain(im,760,gy-420,lerp(760,380,p),gy-300+80*math.sin(lt*8),t,10)
        if lt<0.6: army(im,t,[380,480,580,680],gy,1.3)
        else: bones(im,520,gy-300,t,26,5,clamp((lt-0.6)/1.2))
    elif li==9:
        put(im,SB(),200,gy,0.95); put(im,KR(),860,gy,1.0); d=ImageDraw.Draw(im,'RGBA')
        for q,(x,y) in enumerate([(300,1720),(420,1700),(560,1730),(660,1690)]): d.line([(x-40,y),(x+40,y-10)],fill=(236,232,216,255),width=12)
        im.alpha_composite(S_('skl',lambda:SK(0).crop((50,0,150,120))),(870,960)); Aa.fg_cabs(im)
    elif li==10:
        put(im,SB(True),220,gy,0.95); put(im,KR(),860,gy,1.0); halo(im,220,gy-800,200,(160,255,160),120); e=clamp(lt/1.5)
        if e<1: bones(im,520,gy-300,-t,18,7,1-e)
        else: army(im,t,[400,520,640],gy,1.3)
    elif li==11:
        put(im,SB(),220,gy,0.95); put(im,KR(),860,gy,1.0,rot=6*math.sin(t*14)); army(im,t,[400,520,640],gy,1.3,sleep=lt>0.9)
        d=ImageDraw.Draw(im,'RGBA')
        for r_ in range(3): e=((lt*1.3+r_*0.33)%1); d.ellipse([860-500*e,gy-700-200*e,860+500*e,gy-700+200*e],outline=(255,230,120,int(200*(1-e))),width=6)
        if lt>0.9: zzz(im,520,gy-200,t)
    elif li==12:
        p=clamp(lt/0.8); put(im,SB(),lerp(200,420,p),gy,0.95,rot=8*p); put(im,KR(),lerp(880,640,p),gy,1.0,rot=-8*p); army(im,t,[300,700],gy+60,1.1,sleep=True)
    elif li==13:
        ph=int(lt*3)%2; put(im,SB(),420+(30 if ph else -10),gy,0.95,rot=10 if ph else -4); put(im,KR(),660-(30 if not ph else -10),gy,1.0,rot=-10 if not ph else 4)
        Ee.birch(im,600,gy-700,40+40*math.sin(t*10)); stars_burst(im,540,gy-600,(lt*3)%1,8,(255,240,180))
    elif li==14:
        Aa.heap(im,540,gy,t); p=kf(lt,[(0.3,0),(1.0,1)]); put(im,SB(),lerp(380,470,p),gy,0.95,rot=-80*p,dy=-110*p); put(im,KR(),lerp(700,610,p),gy,1.0,rot=80*p,dy=-110*p)
    elif li==15:
        Aa.heap(im,540,gy,t); put(im,SB(),470,gy,0.95,rot=-80,dy=-110); put(im,KR(),610,gy,1.0,rot=80,dy=-110); d=ImageDraw.Draw(im,'RGBA')
        for q in range(12):
            r=random.Random(q); cx_=r.uniform(300,800); cy_=r.uniform(1500,1720); d.ellipse([cx_-20,cy_-14,cx_+20,cy_+14],fill=(90,62,42,255))
        z0,z1,fy=1.15,1.3,0.7
    elif li==16:
        Aa.heap(im,540,gy,t); put(im,SB(),400,gy,0.95,rot=-88,dy=-110); put(im,KR(),680,gy,1.0,rot=88,dy=-110); z0,z1=1.1,1.0
    elif li==17:
        put(im,SB(),330,gy,0.85); put(im,KR(),750,gy,0.9); d=ImageDraw.Draw(im,'RGBA'); p=clamp(lt/1.0)
        d.line([(lerp(400,500,p),1300),(lerp(460,560,p),1290)],fill=(236,232,216,255),width=14); d.ellipse([lerp(620,560,p)-16,1300,lerp(620,560,p)+16,1330],fill=(255,80,120,255))
    elif li==18:
        put(im,SB(),330,gy,0.85); put(im,KR(),750,gy,0.9); rays_fx(im,420,820,a=int(30+30*lt/ld),n=14,seed=3,col=(255,220,150)); particles(im,t,30,4,(255,240,200),(2,5),(8,30)); z0,z1,fy=1.0,1.1,0.5
    else:
        put(im,SB(),260,gy,0.8); put(im,KR(),820,gy,0.85); army(im,t,[420,560,680],gy-60,1.1); 
        for q,x in enumerate([420,560,680]): Aa.spade(im,x+40,gy-320,20*math.sin(t*5+q))
        im=TNT(im,(255,210,130),0.1)
    haze(im,t,1050,1650,(220,220,240),55 if li<12 else 35)
    KIDP(im,li,lt,t)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    if li==8: frm=hit(frm,lt,0.6,520,1400,seed=8,big=1.2)
    if li==12: frm=hit(frm,lt,0.9,540,1300,seed=12,big=1.6); speedlines(frm,t,540,1200,n=30) if lt<0.9 else None
    if li==13: frm=hit(frm,lt,0.8,540,1250,seed=13,big=1.0); frm=hit(frm,lt,1.3,540,1250,seed=14,big=1.2)
    if li==5: speedlines(frm,t,540,1100,n=30,a=90)
    return frm
def overlay(li,lt,ld,t,frm):
    if 6<=li<=16:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"EL SILBON","KRAMPUS",dl,dr)
    pills={6:("SPECIAL: SKELETON ARMY",(60,140,70)),8:("CHAIN SWEEP",(170,40,40)),10:("SPECIAL: THE WHISTLE",(60,140,70)),11:("COUNTER: SLEIGH BELLS",(170,40,40)),12:("FINAL ROUND",(120,60,170)),15:("DOUBLE K.O.",(120,90,40))}
    if li in pills: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
KIDP=kid_hook({0: (540, 1740, 0.55, 'calm'), 1: (300, 1740, 0.55, 'calm'), 2: (240, 1740, 0.55, 'scared'), 3: (240, 1740, 0.55, 'scared'), 4: (560, 1740, 0.5, 'shock'), 5: (560, 1740, 0.5, 'shock'), 6: (865, 1050, 0.3, 'shock'), 7: (865, 1050, 0.3, 'shock'), 8: (865, 1050, 0.3, 'shock'), 9: (865, 1050, 0.3, 'shock'), 10: (865, 1050, 0.3, 'shock'), 11: (865, 1050, 0.3, 'shock'), 12: (865, 1050, 0.3, 'shock'), 13: (865, 1050, 0.3, 'shock'), 14: (865, 1050, 0.3, 'shock'), 15: (865, 1050, 0.3, 'shock'), 16: (865, 1050, 0.3, 'shock'), 17: (540, 1760, 0.5, 'calm'), 18: (540, 1760, 0.5, 'calm'), 19: (120, 1760, 0.5, 'calm')})
ST=Story(cfg,LINES,scene,SFX,seed=71,Y=['KRAMPUS','BELLS','SWEET','DRAW','SUN','CHAINS','BIRCH'],R=['SILBON','BONES','SKELETON','WHISTLES','WHISTLE','MYTHIC','SH*T'],title='El Silbon vs Krampus',overlay=overlay)
ST.cap_y=660
if __name__=='__main__':
    ts=[13.2]+[ST.L[i]+ST.D[i]*0.6 for i in range(len(LINES))]
    sheet(ST,ts,'qF.jpg',cols=11); print(round(ST.END,1))
