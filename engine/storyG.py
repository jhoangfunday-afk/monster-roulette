from gen6 import *
from fx6 import *
from story import draw_shuck
import storyA as Aa, storyB as Bb, storyC as Cc, storyD as Dd, storyF as Ff
cfg=dict(hk='shuck',sk='silbon',hname='BLACK SHUCK',sname='EL SILBON',ticker="GIANT BLACK DOG ON THE COAST ROAD  -  LOCALS: 'DON'T LOOK AT HIS EYES'",
 joke="YOUR SAVIOUR IS *EL *SILBON. RARITY: ^MYTHIC.",vs="^BLACK ^SHUCK VERSUS *EL *SILBON.")
LINES=[('calm',"A kid walks home along the coast at midnight."),('ominous',"A giant black dog steps out of the fog behind him."),('tense',"It's Black Shuck. His red eyes lock onto the kid."),
('fight',"He growls and runs straight at the kid."),('tense',"A whistle echoes across the field. Shuck stops."),('ominous',"El Silbon arrives. Your saviour. Mythic rarity."),
('fight',"Shuck jumps at El Silbon. Silbon doesn't even move."),('whimsical',"Silbon opens his sack. It is full of bones."),('whimsical',"He throws one bone across the field."),
('whimsical',"Shuck can't help it. He has to fetch it."),('whimsical',"He brings it back. Silbon throws it again. And again."),('whimsical',"Shuck's tail is wagging. He is just a big dog."),
('warm',"Silbon wins without a single hit."),('warm',"The kid pats Shuck on the head. Shuck licks his face."),('party',"Shuck walks the kid home. Silbon whistles the way."),('warm',"The kid gets home safe. With a new dog.")]
HP=[(100,100)]*7+[(100,100),(80,100),(60,100),(30,100),(10,100),(0,100)]+[(0,100)]*3
SFX=[(0,0.0,'shimmer',.4),(1,0.3,'rumble',.7),(1,1.4,'heart',.7),(2,0.2,'boomS',.8),(2,0.5,'growl',.7),(3,0.0,'growl',1.0),(3,0.6,'whoosh2',.8),(4,0.2,'bell',.7),(4,0.6,'bell',.6),(4,1.0,'bell',.5),(5,0.0,'boom',1.0),(5,0.3,'shimmer',.6),
 (6,0.3,'whoosh',.9),(6,0.9,'boomS',.7),(7,0.4,'clink',.7),(7,0.8,'clink',.6),(8,0.3,'whoosh',.8),(9,0.3,'whoosh2',.7),(9,1.0,'bark',.8),(10,0.4,'whoosh',.6),(10,1.4,'bark',.7),(10,2.2,'whoosh',.6),(11,0.4,'bark',.6),(11,1.0,'pop',.6),
 (12,0.2,'shimmer',.8),(13,0.4,'pop',.6),(13,1.0,'bark',.5),(14,0.2,'bell',.5),(14,0.8,'bell',.4),(15,0.3,'shimmer',.7)]
SB=lambda bag=True: S_('sb',elsilbon,420,900,False,bag)
def shuck(im,x,gy,s,t,face_left=True,**k):
    lay=Image.new("RGBA",(W,H),(0,0,0,0)); draw_shuck(lay,x,gy,s*0.72,t,flip=face_left,**k); bb=lay.getbbox()
    if bb:
        bb=(max(0,bb[0]-50),max(0,bb[1]-50),min(W,bb[2]+50),min(H,bb[3]+50)); sub=lay.crop(bb); o=sub.getchannel('A').filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(5))
        rim=Image.new('RGBA',sub.size,(150,190,255,0)); rim.putalpha(o.point(lambda v:int(v*0.85))); im.alpha_composite(rim,bb[:2]); im.alpha_composite(sub,bb[:2])
def bone(im,x,y,rot):
    s=SS(180,70); s.rr([30,26,150,44],8,(236,232,216)); 
    for cx in (30,150):
        for cy in (22,48): s.ell([cx-18,cy-16,cx+18,cy+16],(236,232,216))
    p=s.out().rotate(rot,expand=True,resample=Image.BICUBIC); im.alpha_composite(p,(int(x-p.width/2),int(y-p.height/2)))
def scene(li,lt,ld,t,st):
    gy=1740; fx,fy,z0,z1=0.5,0.62,1.0,1.05; im=Dd.night(t)
    if li==0:
        you(im,kf(lt,[(0,200),(ld,460)]),gy,0.75,t,dy=-abs(math.sin(lt*6))*8); z1=1.08
    elif li==1:
        you(im,480,gy,0.75,t); lay=Image.new('RGBA',(W,H),(0,0,0,0)); shuck(lay,kf(lt,[(0,1200),(ld,880)]),1700,0.85,t); 
        im.alpha_composite(silhouette(lay,(8,6,14)) if lt<1.6 else lay); halo(im,kf(lt,[(0,1200),(ld,880)])-140,1460,30,(255,50,40),255)
    elif li==2:
        you(im,260,gy,0.75,t,e='scared'); shuck(im,760,1740,1.0,t); z0,z1,fx,fy=1.0,1.25,0.7,0.55; im=TNT(im,(120,0,0),0.12)
    elif li==3:
        x=kf(lt,[(0,780),(ld,520)]); you(im,200,gy,0.75,t,e='scared',dy=-abs(math.sin(t*12))*6); shuck(im,x,1740,1.0,t,dy=-abs(math.sin(lt*8))*40)
    elif li==4:
        you(im,200,gy,0.75,t,e='shock'); shuck(im,560,1740,1.0,t,rot=8); d=ImageDraw.Draw(im,'RGBA')
        for n in range(4): p=((lt*0.7+n*0.25)%1); d.ellipse([1000-p*260-14,1150-p*80-14,1000-p*260+14,1150-p*80+14],fill=(255,255,255,int(230*(1-p))))
    elif li==5:
        you(im,180,gy,0.7,t,e='shock'); shuck(im,560,1740,0.95,t); x=kf(lt,[(0,1250),(1.2,860)]); lay=Image.new('RGBA',(W,H),(0,0,0,0)); put(lay,SB(),x,gy,1.0,shadow=False)
        im.alpha_composite(silhouette(lay,(20,14,30)) if lt<1.0 else lay); halo(im,x,gy-820,200,(160,255,160),90); rays_fx(im,x,1100,a=28,n=12,seed=5,col=(170,255,170))
    elif li==6:
        p=clamp((lt-0.2)/0.8); you(im,160,gy,0.7,t,e='shock'); put(im,SB(),860,gy,1.0); shuck(im,lerp(520,700,p),1740,0.95,t,dy=-320*math.sin(math.pi*p) if p<1 else 0,rot=-20*math.sin(math.pi*p))
        if p>=1: stars_burst(im,720,1600,clamp((lt-1.0)/0.6),8,(200,200,255))
    elif li==7:
        you(im,160,gy,0.7,t); shuck(im,560,1740,0.95,t); put(im,SB(),860,gy,1.0); halo(im,820,gy-380,160,(236,232,216),110)
        for k in range(4): bone(im,820+k*20-30,gy-420-k*30*clamp(lt/0.8),k*40)
    elif li==8:
        you(im,160,gy,0.7,t); shuck(im,560,1740,0.95,t,face_left=False); put(im,SB(),860,gy,1.0); p=clamp(lt/1.4); bone(im,lerp(800,60,p),lerp(gy-500,gy-150,p)-400*math.sin(math.pi*p),p*900)
    elif li==9:
        you(im,160,gy,0.7,t); x=kf(lt,[(0,560),(1.4,120)]); shuck(im,x,1740,0.95,t,face_left=True,dy=-abs(math.sin(lt*10))*30); put(im,SB(),860,gy,1.0); bone(im,90,gy-60,20)
        speedlines(im,t,x+300,1500,n=16,a=100) if False else None
    elif li==10:
        you(im,160,gy,0.7,t); ph=(lt*0.9)%1; x=lerp(300,700,abs(ph*2-1)); shuck(im,x,1740,0.9,t,face_left=ph<0.5,dy=-abs(math.sin(lt*10))*30); put(im,SB(),860,gy,1.0)
        bone(im,x+(-150 if ph<0.5 else 150),gy-260,t*300)
    elif li==11:
        you(im,160,gy,0.7,t); shuck(im,560,1740,0.95,t,rot=4*math.sin(t*10)); put(im,SB(),860,gy,1.0); Bb.hearts(im,560,gy-700,t,4)
        d=ImageDraw.Draw(im,'RGBA')
        for k in range(3): a_=math.sin(t*14)*0.5; d.line([(330,gy-460),(330-120*math.cos(a_),gy-460-120*math.sin(a_)-30)],fill=(255,255,255,90-k*25),width=4)
    elif li==12:
        you(im,160,gy,0.7,t); shuck(im,560,1740,0.95,t,rot=-80*sm(clamp(lt/0.6)),dy=-80*sm(clamp(lt/0.6))); put(im,SB(),860,gy,1.05); rays_fx(im,860,1100,a=30,n=12,seed=7,col=(170,255,170))
    elif li==13:
        p=clamp(lt/0.8); you(im,lerp(160,360,p),gy,0.7,t,dy=-abs(math.sin(lt*8))*10*(lt>1.0)); shuck(im,620,1740,0.9,t); Bb.hearts(im,500,gy-620,t,5)
    elif li==14:
        x=kf(lt,[(0,300),(ld,-80)]); you(im,x+120,gy,0.7,t,dy=-abs(math.sin(lt*7))*10); shuck(im,x+400,1740,0.9,t,face_left=True,dy=-abs(math.sin(lt*7))*14); put(im,SB(),x+760,gy,0.95,flip=True)
        halo(im,160,1165,180,(255,200,100),160)
    else:
        im=Dd.night(t); halo(im,160,1165,200,(255,210,110),190); you(im,330,gy,0.72,t); shuck(im,620,1740,0.9,t,face_left=True); Bb.hearts(im,480,gy-620,t,4); im=TNT(im,(255,200,120),0.08)
    haze(im,t,1150,1700,(150,170,220),45)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    if li==6: frm=hit(frm,lt,1.0,720,1450,seed=6,big=0.8)
    if li==3: speedlines(frm,t,300,1300,n=24,a=110)
    return frm
def overlay(li,lt,ld,t,frm):
    if 6<=li<=12:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hl,hr,"BLACK SHUCK","EL SILBON",dl,dr)
    pills={3:("BLACK SHUCK: CHARGE",(170,40,40)),6:("POUNCE: NO DAMAGE",(170,40,40)),8:("SPECIAL: FETCH",(60,140,70)),12:("SHUCK: TAMED",(60,140,70))}
    if li in pills: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
ST=Story(cfg,LINES,scene,SFX,seed=81,Y=['KID','SILBON','SAVIOUR','BONE','BONES','FETCH','HOME','SAFE','DOG','WAGGING'],R=['SHUCK','EYES','RED','GROWLS','RUNNING'],title='Black Shuck vs El Silbon',overlay=overlay)
ST.cap_y=660
if __name__=='__main__':
    ts=[13.2]+[ST.L[i]+ST.D[i]*0.6 for i in range(len(LINES))]
    sheet(ST,ts,'qG.jpg',cols=9); print(round(ST.END,1))
