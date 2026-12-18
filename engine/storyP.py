from gen6 import *
from fx6 import *
import rig as R, rigdemo as RD
import storyF as Ff, storyG as Gg, storyB as Bb
cfg=dict(hk='reaper',sk='silbon',hname='GRIM REAPER',sname='EL SILBON',ticker="PLANTS DYING ACROSS TOWN  -  WHISTLING HEARD AT MIDNIGHT  -  EXPERTS: 'STAY INDOORS'",joke="",vs="")
LINES=[('calm',"Midnight. A kid sneaks onto the allotment to find his lost football."),('ominous',"Every plant wilts at once. The air goes freezing cold."),
('tense',"The Grim Reaper floats out of the dark. He opens his book at the kid's name."),('ominous',"A whistle. Do, re, mi. From far away."),
('fight',"El Silbon steps between them. He's here to save the kid."),('fight',"Round one. The Reaper swings his scythe. Silbon ducks under it."),
('fight',"Silbon throws three bones. Bonk, bonk, bonk. Right on the hood."),('ominous',"The Reaper charges up. Dark energy swirls around his scythe."),
('chaos',"One giant slash. It splits the ground in half."),('tense',"Silbon smashes into the shed. His health drops fast."),
('fight',"Round two. Silbon whistles. Bones rise out of the soil."),('chaos',"A skeleton army charges the Reaper from every side."),
('fight',"The Reaper spins his scythe. The skeletons scatter like skittles."),('chaos',"Final round. Scythe against bone. Neither one backs down."),
('tense',"Both are nearly out. The Reaper reaches for the kid."),('whimsical',"Then Silbon grabs the Reaper's book."),
('whimsical',"He tears out the page with the kid's name on it."),('whimsical',"No page, no job. The Reaper just stands there."),
('warm',"He sighs, tips his hood, and floats away."),('warm',"Silbon finds the football and gives it back. The kid is safe.")]
MIN={5:3.4,6:3.8,7:3.4,8:3.6,9:3.0,10:3.2,11:3.6,12:3.6,13:4.2,14:3.0}
HP=[(100,100)]*5+[(100,100),(82,100),(82,100),(82,48),(82,40),(82,40),(66,40),(66,26),(20,18),(20,14),(20,14),(0,14),(0,14)]+[(0,14)]*2
SFX=[(0,0.3,'shimmer',.4),(1,0.2,'womp',.6),(1,0.5,'rumble',.7),(2,0.3,'heart',.7),(2,1.3,'heart',.7),(2,1.8,'riser',.5),(3,0.1,'bell',.7),(3,0.6,'bell',.6),(3,1.1,'bell',.5),
 (4,0.0,'whoosh2',.9),(4,0.5,'boom',1.0),(5,0.4,'riser',.6),(5,1.2,'whoosh2',1.0),(5,1.35,'whoosh',.6),(6,0.6,'whoosh',.7),(6,0.9,'pop',.9),(6,1.0,'boomS',.8),(6,1.5,'pop',.9),(6,1.6,'boomS',.8),(6,2.1,'pop',.9),(6,2.2,'boom',1.0),
 (7,0.0,'riser',1.0),(7,0.3,'rumble',.9),(7,1.6,'sizzle',.7),(8,0.5,'whoosh2',1.0),(8,0.6,'crack',1.2),(8,0.6,'boom',1.4),(8,1.2,'rumble',1.0),(9,0.2,'whoosh2',.8),(9,0.8,'crack',1.1),(9,0.8,'boom',1.2),(9,1.0,'clink',.8),
 (10,0.2,'bell',.8),(10,0.6,'bell',.7),(10,1.0,'rumble',.9),(11,0.3,'whoosh2',.9),(11,0.9,'boomS',.8),(11,1.5,'boomS',.8),(12,0.4,'whoosh',.9),(12,0.9,'clink',1.0),(12,1.1,'clink',1.0),(12,1.3,'clink',1.0),(12,1.5,'boom',1.1),
 (13,0.4,'riser',.9),(13,1.2,'crack',1.2),(13,1.2,'boom',1.4),(13,1.8,'clink',1.0),(13,2.4,'crack',1.1),(13,2.4,'boom',1.3),(14,0.3,'heart',.9),(14,1.2,'heart',.9),(15,0.3,'whoosh',.9),(15,0.5,'pop',.8),
 (16,0.3,'sizzle',.4),(16,0.8,'pop',1.0),(16,0.9,'shimmer',.8),(17,0.6,'womp',.8),(18,0.4,'whoosh',.5),(19,0.4,'pop',.6),(19,1.0,'shimmer',.7)]
gy=1740
def night(t):
    im=allotment().copy(); im=TNT(im,(14,18,60),0.62); halo(im,420,810,180,(220,230,255),90); return im
def rp(P,t,item='scythe'): P=dict(P); P['item']=item; return R.render('reaper',P,t)
def sb(P,t): return R.render('silbon',P,t)
def ball(im,x,y,s=1.0):
    d=ImageDraw.Draw(im,'RGBA'); d.ellipse([x-40*s,y-40*s,x+40*s,y+40*s],fill=(250,250,250,255),outline=(20,20,20,255),width=4)
    d.polygon([(x,y-14*s),(x+13*s,y-4*s),(x+8*s,y+12*s),(x-8*s,y+12*s),(x-13*s,y-4*s)],fill=(20,20,20,255))
def book(im,x,y,rot=0,open_=True):
    s=SS(170,120); s.rr([5,5,165,115],8,(80,20,30)); 
    if open_: s.rr([16,14,84,106],4,(240,228,200),None); s.rr([86,14,154,106],4,(240,228,200),None)
    p=s.out().rotate(rot,expand=True,resample=Image.BICUBIC); im.alpha_composite(p,(int(x-p.width/2),int(y-p.height/2)))
def bonefly(im,x,y,ang):
    d=ImageDraw.Draw(im,'RGBA'); d.line([(x-40*math.cos(ang),y-40*math.sin(ang)),(x+40*math.cos(ang),y+40*math.sin(ang))],fill=(236,232,216,255),width=14)
def scene(li,lt0,ld,t,st):
    fx,fy,z0,z1=0.5,0.62,1.0,1.05; im=night(t); hits=[]
    HITS={6:[0.9,1.5,2.1],8:[0.6],9:[0.8],12:[0.9,1.1,1.3],13:[1.2,2.4],16:[0.8]}
    hs=HITS.get(li,[]); lt=remap(lt0,hs)
    float_=-30+14*math.sin(t*2)
    if li<=2 and li>=1: Ff.army if False else None
    if li==0:
        you(im,kf(lt,[(0,200),(ld,460)]),gy,0.55,t); ball(im,880,gy-40,0.8); z0,z1,fx=1.0,1.1,0.5
    elif li==1:
        you(im,520,gy,0.55,t,e='shock'); ball(im,880,gy-40,0.8); im=TNT(im,(40,60,120),0.25*clamp(lt)); d=ImageDraw.Draw(im,'RGBA')
        for q in range(10): p=((t*0.3+q*0.1)%1); x=60+q*100; d.ellipse([x-6,1250+p*300,x+6,1262+p*300],fill=(140,110,60,int(220*(1-p))))
    elif li==2:
        you(im,300,gy,0.55,t,e='scared'); x=kf(lt,[(0,1200),(1.4,780)]); P=R.idle(t); P['bob']=float_
        if lt>1.6: P['lsh']=-60; P['lel']=-40
        lay=Image.new('RGBA',(W,H),(0,0,0,0)); RD.place(lay,rp(P,t),x,gy,0.85,face=-1); im.alpha_composite(silhouette(lay,(10,6,18)) if lt<1.0 else lay)
        if lt>1.6: book(im,x-190,gy-470+float_); halo(im,x-190,gy-470,90,(255,60,60),120)
        for sg in(-1,1): halo(im,x+sg*30,gy-610+float_,20,(255,40,40),220)
    elif li==3:
        you(im,300,gy,0.55,t,e='scared'); P=R.idle(t); P['bob']=float_; RD.place(im,rp(P,t),780,gy,0.85,face=-1); d=ImageDraw.Draw(im,'RGBA')
        for n in range(4): p=((lt*0.7+n*0.25)%1); d.ellipse([60+p*200-12,1000-p*80-12,60+p*200+12,1000-p*80+12],fill=(255,255,255,int(230*(1-p))))
        z0,z1,fx=1.0,1.12,0.4
    elif li==4:
        you(im,150,gy,0.5,t,e='shock'); P=R.idle(t); P['bob']=float_; RD.place(im,rp(P,t),820,gy,0.85,face=-1)
        p=clamp(lt/1.0); RD.place(im,sb(R.walk(t) if p<1 else R.idle(t),t),lerp(-150,400,p),gy,0.78,face=1); halo(im,400,gy-700,160,(160,255,160),int(80*p))
    else:
        # ---- fight layout: Silbon left (face right), Reaper right (face left)
        sx,rx=340,780; sscale=0.95; Ps=R.idle(t); Pr=R.idle(t); Pr['bob']=float_; extra=None; srot=0; sdy=0; rrot=0
        kidx=110
        if li==5:
            Pr=R.overhead(lt/0.8 if lt<2.2 else 2.5,Pr); duck=clamp((lt-0.9)/0.25)-clamp((lt-1.8)/0.3); Ps=R.idle(t); Ps['bob']=60*duck; Ps['lkn']=-40*duck; Ps['rkn']=40*duck; Ps['head']=-10*duck
            if 1.1<lt<1.6: speedlines(im,t,560,gy-500,n=16,a=120)
        elif li==6:
            k=int(min(2,max(0,(lt-0.5)/0.6))); u=(lt-0.5-k*0.6)/0.4; Ps=R.throw(min(2,max(0,u*1.0)),Ps) if lt>0.3 else Ps
            for j,h in enumerate([0.9,1.5,2.1]):
                if h-0.4<lt<h: p=(lt-(h-0.4))/0.4; bonefly(im,lerp(440,720,p),lerp(gy-560,gy-640,p)-60*math.sin(math.pi*p),lt*14)
            if lt>0.9: rrot=6*math.sin(t*30)*max(0,1-(lt-2.1)) 
        elif li==7:
            k=clamp(lt/2.4); im=TNT(im,(20,0,30),0.35*k); aura(im,rx,gy-520,260,t,(150,40,200),k); Pr=dict(Pr); Pr['rsh']=150; Pr['rel']=-40; Pr['lean']=-6
            d=ImageDraw.Draw(im,'RGBA')
            for q in range(20): p=((t*0.8+q*0.05)%1); a=q*0.9; d.ellipse([rx+math.cos(a)*400*(1-p)-6,gy-520+math.sin(a)*500*(1-p)-6,rx+math.cos(a)*400*(1-p)+6,gy-520+math.sin(a)*500*(1-p)+6],fill=(200,120,255,200))
        elif li==8:
            Pr=R.overhead(1.0+clamp((lt-0.45)/0.15)*0.25 if lt<1.4 else 2.5,dict(Pr,rsh=150)); im=TNT(im,(20,0,30),0.25)
            if lt>0.6:
                ground_crack(im,560,gy-20,clamp((lt-0.6)/0.3)*1.6,seed=3); debris(im,560,gy-40,clamp((lt-0.6)/1.0),seed=4,n=24)
                d=ImageDraw.Draw(im,'RGBA'); e=clamp((lt-0.6)/0.5); d.arc([rx-600,gy-900,rx+200,gy+100],200,320,fill=(220,160,255,int(255*(1-e))),width=int(30*(1-e))+2)
        elif li==9:
            p=clamp((lt-0.1)/0.7); pts=[(lerp(380,880,p*q/5),gy-300*math.sin(math.pi*p*q/5)) for q in range(1,5)]
            spr=sb(dict(R.idle(t),lsh=-120,rsh=120,lel=-30,rel=30),t); sp2=spr.resize((int(spr.width*0.55),int(spr.height*0.55)))
            if p<1: afterimage(im,sp2,pts[:-1]); sx=lerp(340,865,p); sdy=-300*math.sin(math.pi*p)+ lerp(0,-690,p); srot=-30*p; sscale=lerp(0.95,0.42,p)
            else: sx=865; sdy=-690; srot=-80; sscale=0.42
            if lt>0.8: d=ImageDraw.Draw(im,'RGBA'); ground_crack(im,865,1060,1.0,seed=9,col=(30,20,20)); debris(im,865,1000,clamp((lt-0.8)/1.0),seed=5,n=20,col=(158,110,70))
        elif li==10:
            sx=360; Ps=R.idle(t); Ps['head']=8; Ps['rsh']=60; Ps['rel']=-120; halo(im,sx,gy-650,180,(160,255,160),int(120*clamp(lt))); Ff.bones(im,560,gy,-t,14,2,max(0,1-clamp(lt/1.6))) if lt<1.6 else Ff.army(im,t,[300,480,620],gy+40,1.0,rise=clamp((lt-1.6)/0.8))
        elif li==11:
            sx=260; p=clamp(lt/1.4); xs=[lerp(300,620,p),lerp(480,700,p),lerp(620,880,p),lerp(1100,860,p)]; Ff.army(im,t,xs,gy+40,1.0); speedlines(im,t,760,gy-500,n=20,a=100)
        elif li==12:
            Pr=dict(Pr,rsh=90+720*clamp(lt/1.6),rel=0); sx=260
            for j,h in enumerate([0.9,1.1,1.3]):
                if lt<h: Ff.army(im,t,[560+j*120],gy+40,1.0)
                else: Gg.bone(im,560+j*120+(lt-h)*500*(1 if j else -1),gy-400-200*math.sin(min(3,(lt-h)*4)),(lt-h)*800)
        elif li==13:
            ph=lt%1.2; a=ph<0.6; sx=lerp(380,470,clamp(ph/0.3)); rx=lerp(760,650,clamp(ph/0.3))
            Ps=R.overhead(clamp(ph/0.35)+0.9 if ph<0.6 else 2.5,Ps); Ps['item']='bone'; Pr=R.overhead(clamp(ph/0.35)+0.9,Pr)
            if 1.0<lt<2.2:
                k=(lt-1.2); halo(im,560,gy-560,int(140+60*math.sin(t*30)),(255,255,255),200); d=ImageDraw.Draw(im,'RGBA')
                for q in range(10): a2=q*0.63+t*4; d.line([(560,gy-560),(560+math.cos(a2)*260,gy-560+math.sin(a2)*260)],fill=(255,240,200,200),width=6)
            im=TNT(im,(60,0,40),0.15)
        elif li==14:
            Pr=dict(Pr,lsh=-60,lel=-20,lean=8); rx=kf(lt,[(0,760),(ld,560)]); Ps=dict(R.idle(t),head=12,lean=-10); sx=300; kidx=340; Gg.bubble_sweat(im,sx,gy-700,t) if hasattr(Gg,'bubble_sweat') else bubble_sweat(im,sx,gy-700,t)
        elif li==15:
            p=clamp(lt/0.5); sx=lerp(300,520,p); rx=600; Ps=R.throw(0.6+p*0.5); kidx=200
            book(im,lerp(470,sx+120,p),gy-520+float_*(1-p),0)
        elif li==16:
            sx=520; rx=720; kidx=200; Ps=dict(R.idle(t),rsh=100,rel=-40,lsh=-100,lel=40); book(im,560,gy-560,0)
            if lt>0.8:
                p=clamp((lt-0.8)/1.2); d=ImageDraw.Draw(im,'RGBA')
                for k2 in range(2): d.polygon([(620+k2*30+p*260,gy-620-p*200+k2*20),(690+k2*30+p*260,gy-640-p*200),(680+k2*30+p*260,gy-560-p*200),(615+k2*30+p*260,gy-560-p*200)],fill=(240,228,200,255),outline=(40,30,20,255))
        elif li==17:
            sx=460; rx=760; kidx=200; Pr=dict(Pr,lsh=-6,rsh=6,head=-10); Ps=R.idle(t)
        elif li==18:
            sx=420; kidx=200; p=clamp(lt/ld); rx=lerp(760,1250,p); Pr=dict(Pr,head=8*math.sin(t*2),bob=float_-200*p)
        else:
            sx=520; kidx=lerp(200,340,clamp(lt/1.0)); Ps=dict(R.idle(t),rsh=70,rel=-30); ball(im,lerp(620,420,clamp(lt/1.2)),gy-380+(lt>1.2)*300,0.8)
            im=TNT(im,(255,210,140),0.08*clamp(lt))
        # kid
        you(im,kidx,gy,0.5,t,e='scared' if 5<=li<=14 else 'calm')
        if li<18 or li==18: 
            if li!=18 or True: RD.place(im,rp(Pr,t),rx,gy+(0),1.0,face=-1,rot=rrot) if li<19 else None
        RD.place(im,sb(Ps,t),sx,gy+sdy,sscale,face=1,rot=srot)
        if li==12: pass
    if li in (6,8,9,12,13,16):
        z0=z1=punch(lt0,hs,0.14); fx,fy=0.5,0.62
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    hitpos={6:(720,1100),8:(560,1600),9:(880,1000),12:(620,1250),13:(560,1180),16:(600,1180)}
    for h in hs:
        frm=hit(frm,lt0,h,*hitpos[li],seed=li+int(h*10),big=1.6 if li in(8,13) else 1.0)
    if li==6:
        for j,h in enumerate(hs): combo(frm,j+1,lt0-h) if j<2 else combo(frm,3,lt0-h)
    if li==12: combo(frm,3,lt0-1.3)
    if li==7: frm=chroma(frm,int(6*clamp(lt0/2.4)))
    return frm
def overlay(li,lt,ld,t,frm):
    if 5<=li<=17:
        hl,hr,dl,dr=hp_from(HP,li,lt,ld); hpbar(frm,hr,hl,"EL SILBON","GRIM REAPER",dr,dl)
    pills={5:("ROUND 1",(170,40,40)),6:("SILBON: BONE BARRAGE",(60,140,70)),7:("REAPER: CHARGING...",(80,60,110)),8:("REAPER: SOUL SPLITTER",(80,60,110)),10:("ROUND 2: SKELETON ARMY",(60,140,70)),
           12:("REAPER: SCYTHE SPIN",(80,60,110)),13:("FINAL ROUND: CLASH",(140,70,170)),16:("PAGE TORN",(60,140,70))}
    if li in pills: movepill(frm,pills[li][0],pills[li][1],lt,y=380)
ST=Story(cfg,LINES,scene,SFX,seed=171,Y=['SILBON','KID','FOOTBALL','BONES','PAGE','SAFE.','BOOK.','WHISTLES.'],R=['REAPER','SCYTHE.','SCYTHE','SLASH.','DARK','WILTS','COLD.','BOOK'],title='Grim Reaper vs El Silbon',overlay=overlay)
ST.cap_y=660
ST.D=[max(d,MIN.get(i,0)) for i,d in enumerate(ST.D)]; ST.L=[]; _c=INTRO_END
for _d in ST.D: ST.L.append(_c); _c+=_d
ST.END=_c+1.4
if __name__=='__main__':
    ts=[ST.L[i]+ST.D[i]*0.55 for i in range(len(LINES))]+[ST.L[6]+0.95,ST.L[8]+0.62,ST.L[13]+1.25]
    sheet(ST,ts,'qP.jpg',cols=12); print(round(ST.END,1))
