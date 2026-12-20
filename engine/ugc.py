"""UGC ads for Mystery Shirt in a Box, starring the Monster Roulette kid. Variants A/B/C."""
from gen6 import *
from fx6 import *
from eng7 import S7, sheet
from shots import shade, sticker
from dualwheel import A
from bg6 import bedroom
import intro6 as I6
FONT=A
def BG(xmas=False):
    def mk():
        im=bedroom().convert('RGBA')
        if xmas:
            d=ImageDraw.Draw(im,'RGBA')
            for k in range(4): w=200-k*42; y=1640-k*150; d.polygon([(560-w,y),(560+w,y),(560,y-230)],fill=(30,110,60,255))
            d.rectangle([540,1640,580,1700],fill=(110,70,40,255)); d.polygon([(560,1010),(575,1045),(612,1047),(583,1068),(593,1104),(560,1083),(527,1104),(537,1068),(508,1047),(545,1045)],fill=(255,215,60,255))
            r=random.Random(3)
            for k in range(26): y=r.uniform(1100,1620); x=560+r.uniform(-1,1)*(y-1020)*0.33; d.ellipse([x-9,y-9,x+9,y+9],fill=r.choice([(255,80,80),(255,220,90),(120,200,255),(255,255,255)])+(255,))
            for k,(x,c) in enumerate([(430,(200,40,60)),(690,(40,90,200))]): d.rectangle([x-60,1600,x+60,1700],fill=c+(255,)); d.rectangle([x-8,1600,x+8,1700],fill=(255,220,90,255))
        return safe_shift(im).convert('RGBA')
    return S_('ugcbg'+str(xmas),mk).copy()
def KID(e='calm'): return S_('ukid'+e,lambda:shade(kidA(e)))
def REAP(): return S_('ureap',lambda:shade(I6.ART['reaper']()))
def kid(im,x,gy,s,t,e='calm',bob=True,rot=0,shake=0):
    put(im,KID(e),x+shake*math.sin(t*55),gy-(abs(math.sin(t*3))*8 if bob else 0),s,rot=rot,shadow=False)
def reaper(im,x,gy,s,t,rot=0,flip=False):
    put(im,REAP(),x,gy-abs(math.sin(t*2.5))*8,s,rot=rot,flip=flip,shadow=False)
CARD=(203,160,104); CARD2=(170,128,78)
def box(im,cx,cy,w,t,openk=0.0,shake=0.0,bow=False,rot=0):
    """cardboard mystery box, centre cx,cy, width w; openk 0..1 opens the flaps"""
    lay=Image.new('RGBA',(int(w*1.6),int(w*1.7)),(0,0,0,0)); d=ImageDraw.Draw(lay); W0,H0=lay.size; x0=(W0-w)/2; h=w*0.72; y0=H0-h-10; top=w*0.22
    if openk<=0.01:
        d.polygon([(x0,y0),(x0+w,y0),(x0+w-top*0.6,y0-top),(x0+top*0.6,y0-top)],fill=CARD2+(255,),outline=(90,60,30,255))
        d.line([(x0+w/2,y0),(x0+w/2,y0-top)],fill=(120,85,45,255),width=4)
    else:
        d.polygon([(x0+top*0.6,y0-top),(x0+w-top*0.6,y0-top),(x0+w,y0),(x0,y0)],fill=(60,40,22,255))
        a=openk
        d.polygon([(x0,y0),(x0+w/2,y0),(x0+w/2-w*0.18*a,y0-top-w*0.30*a),(x0-w*0.22*a,y0-w*0.30*a)],fill=CARD2+(255,),outline=(90,60,30,255))
        d.polygon([(x0+w,y0),(x0+w/2,y0),(x0+w/2+w*0.18*a,y0-top-w*0.30*a),(x0+w+w*0.22*a,y0-w*0.30*a)],fill=CARD2+(255,),outline=(90,60,30,255))
    d.rectangle([x0,y0,x0+w,y0+h],fill=CARD+(255,),outline=(90,60,30,255),width=4)
    cx0=x0+w/2; f=lambda s:FONT(int(w*s))
    d.text((cx0,y0+h*0.14),"MYSTERY",font=f(0.075),fill=(20,20,20),anchor='mm')
    d.text((cx0,y0+h*0.36),"SHIRT",font=f(0.25),fill=(20,20,20),anchor='mm')
    d.text((cx0,y0+h*0.57),"IN A",font=f(0.07),fill=(20,20,20),anchor='mm')
    d.text((cx0-w*0.08,y0+h*0.79),"B  X",font=f(0.25),fill=(20,20,20),anchor='mm')
    bx,by,br=cx0+w*0.005,y0+h*0.80,w*0.075; d.ellipse([bx-br,by-br,bx+br,by+br],fill=(255,255,255),outline=(20,20,20),width=max(3,int(w*0.012)))
    for k in range(5): a=k*2*math.pi/5-math.pi/2; d.ellipse([bx+math.cos(a)*br*0.62-br*0.2,by+math.sin(a)*br*0.62-br*0.2,bx+math.cos(a)*br*0.62+br*0.2,by+math.sin(a)*br*0.62+br*0.2],fill=(20,20,20))
    if bow:
        d.rectangle([x0,y0-6,x0+w,y0+10],fill=(210,30,50,255)); d.rectangle([x0+w*0.9,y0,x0+w*0.96,y0+h],fill=(210,30,50,255))
        bx2,by2=x0+w*0.93,y0-top*0.3
        for sg in(-1,1): d.ellipse([bx2+(sg*w*0.13 if sg<0 else 0)-4,by2-w*0.07,bx2+(sg*w*0.13 if sg>0 else 0)+4,by2+w*0.05],fill=(230,40,60,255),outline=(140,10,30,255),width=4)
        d.ellipse([bx2-w*0.03,by2-w*0.03,bx2+w*0.03,by2+w*0.03],fill=(190,20,40,255))
    if rot: lay=lay.rotate(rot,resample=Image.BICUBIC)
    sx=shake*math.sin(t*60); im.alpha_composite(lay,(int(cx-W0/2+sx),int(cy-(y0+h/2))))
DESIGNS=[((120,40,170),(240,200,60),(240,200,60),"10"),((20,20,24),(230,180,40),(230,180,40),"7"),((240,240,240),(30,90,200),(30,90,200),"9"),((220,40,40),(255,255,255),(255,255,255),"4"),((30,140,80),(255,255,255),(250,250,250),"11"),((255,140,30),(20,20,30),(20,20,30),"23")]
def shirt(im,cx,cy,s,design=0,rot=0,a=1.0,sport='football',xmark=0.0):
    base,stripe,trim,num=DESIGNS[design%len(DESIGNS)]
    L=Image.new('RGBA',(520,520),(0,0,0,0)); d=ImageDraw.Draw(L)
    body=[(150,90),(205,70),(315,70),(370,90),(470,160),(430,240),(375,205),(375,470),(145,470),(145,205),(90,240),(50,160)]
    if sport=='basketball': body=[(170,70),(215,80),(305,80),(350,70),(360,120),(375,200),(375,470),(145,470),(145,200),(160,120)]
    d.polygon(body,fill=base+(255,),outline=(20,20,24,255))
    m=Image.new('L',(520,520),0); ImageDraw.Draw(m).polygon(body,fill=255); st=Image.new('RGBA',(520,520),(0,0,0,0)); sd=ImageDraw.Draw(st)
    if sport=='rugby':
        for y in range(150,470,70): sd.rectangle([0,y,520,y+32],fill=stripe+(255,))
    else:
        for x in range(170,370,56): sd.rectangle([x,0,x+22,520],fill=stripe+(255,))
    st.putalpha(ImageChops.multiply(st.getchannel('A'),m)); L.alpha_composite(st); d=ImageDraw.Draw(L)
    d.line(body+[body[0]],fill=(20,20,24,255),width=6)
    d.ellipse([222,58,298,108],fill=trim+(255,),outline=(20,20,24,255),width=5)
    d.text((260,300),num,font=FONT(150),fill=(255,255,255),anchor='mm',stroke_width=6,stroke_fill=(20,20,24))
    d.regular_polygon((200,165,18),5,fill=trim+(255,))
    if xmark>0:
        k=clamp(xmark); w=int(30*k)+1
        d.line([(110,110),(110+(300*k),110+(300*k))],fill=(230,30,30,255),width=36); d.line([(410,110),(410-300*clamp(k*1.4-0.4),110+300*clamp(k*1.4-0.4))],fill=(230,30,30,255),width=36)
    if rot: L=L.rotate(rot,resample=Image.BICUBIC)
    L=L.resize((int(520*s),int(520*s)))
    if a<1: L.putalpha(L.getchannel('A').point(lambda v:int(v*a)))
    im.alpha_composite(L,(int(cx-260*s),int(cy-260*s)))
from PIL import ImageChops
def ball(im,cx,cy,r,kind):
    d=ImageDraw.Draw(im,'RGBA')
    if kind=='football':
        d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(255,255,255,255),outline=(20,20,20,255),width=6)
        d.regular_polygon((cx,cy,r*0.32),5,fill=(20,20,20,255))
        for k in range(5): a=k*2*math.pi/5-math.pi/2; d.line([(cx+math.cos(a)*r*0.32,cy+math.sin(a)*r*0.32),(cx+math.cos(a)*r*0.95,cy+math.sin(a)*r*0.95)],fill=(20,20,20,255),width=5)
    elif kind=='rugby':
        d.ellipse([cx-r*1.25,cy-r*0.8,cx+r*1.25,cy+r*0.8],fill=(150,85,40,255),outline=(60,30,10,255),width=6)
        d.line([(cx-r*0.5,cy),(cx+r*0.5,cy)],fill=(255,255,255,255),width=6)
        for k in range(5): x=cx-r*0.4+k*r*0.2; d.line([(x,cy-r*0.15),(x,cy+r*0.15)],fill=(255,255,255,255),width=5)
    elif kind=='gaelic':
        d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(250,250,240,255),outline=(20,20,20,255),width=6)
        for k in (-1,0,1): d.arc([cx-r*1.6+k*r*0.9,cy-r,cx+r*0.4+k*r*0.9,cy+r],-60,60,fill=(30,30,30,255),width=5)
    else:
        d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(240,120,30,255),outline=(40,20,10,255),width=6)
        d.line([(cx-r,cy),(cx+r,cy)],fill=(40,20,10,255),width=6); d.line([(cx,cy-r),(cx,cy+r)],fill=(40,20,10,255),width=6)
        d.arc([cx-r*1.6,cy-r,cx-r*0.2,cy+r],-60,60,fill=(40,20,10,255),width=6); d.arc([cx+r*0.2,cy-r,cx+r*1.6,cy+r],120,240,fill=(40,20,10,255),width=6)
def pop(u,d=0.25): return 0 if u<=0 else (1+0.25*math.sin(math.pi*clamp(u/d))) if u<d else 1.0
def tag(im,cx,cy,u,top,price,col,rot):
    s=pop(u)
    if s<=0: return
    L=Image.new('RGBA',(420,300),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.polygon([(60,20),(400,20),(400,280),(60,280),(10,150)],fill=col+(255,),outline=(20,20,24,255)); d.ellipse([40,135,70,165],fill=(255,255,255,255))
    d.text((235,85),top,font=FONT(54),fill=(255,255,255),anchor='mm',stroke_width=4,stroke_fill=(20,20,24))
    d.text((235,195),price,font=FONT(120),fill=(255,255,255),anchor='mm',stroke_width=6,stroke_fill=(20,20,24))
    L=L.rotate(rot,resample=Image.BICUBIC,expand=True); L=L.resize((int(L.width*s),int(L.height*s))); im.alpha_composite(L,(int(cx-L.width/2),int(cy-L.height/2)))
def shield(im,cx,cy,u):
    s=pop(u)
    if s<=0: return
    d=ImageDraw.Draw(im,'RGBA'); r=150*s
    d.polygon([(cx,cy-r),(cx+r*0.85,cy-r*0.6),(cx+r*0.7,cy+r*0.4),(cx,cy+r),(cx-r*0.7,cy+r*0.4),(cx-r*0.85,cy-r*0.6)],fill=(40,170,90,255),outline=(255,255,255,255))
    d.line([(cx-r*0.4,cy),(cx-r*0.08,cy+r*0.32),(cx+r*0.45,cy-r*0.35)],fill=(255,255,255,255),width=int(26*s),joint='curve')
def beams(im,cx,cy,t,k):
    if k<=0: return
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for q in range(14):
        a=q*2*math.pi/14+t*0.6; a2=a+0.12
        d.polygon([(cx,cy),(cx+math.cos(a)*1600,cy+math.sin(a)*1600),(cx+math.cos(a2)*1600,cy+math.sin(a2)*1600)],fill=(255,230,140,int(90*k)))
    im.alpha_composite(L); halo(im,cx,cy,int(260*k),(255,230,150),int(200*k))
def confetti(im,lt,seed=1,n=70):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for q in range(n):
        x=r.uniform(0,W)+40*math.sin(lt*3+q); y=-50+(lt*r.uniform(300,700)+r.uniform(0,600))
        if y>1450: continue
        c=r.choice([(255,80,80),(255,220,90),(120,200,255),(140,255,140),(255,140,220)]); d.rectangle([x-10,y-6,x+10,y+6],fill=c+(255,))
def qmarks(im,cx,cy,lt):
    d=ImageDraw.Draw(im,'RGBA')
    for q in range(4):
        e=(lt*0.8+q/4)%1; x=cx+[-340,-230,230,340][q]+20*math.sin(lt*3+q); y=cy-e*260
        d.text((x,y),"?",font=FONT(90),fill=(255,230,90,int(255*(1-e))),anchor='mm',stroke_width=5,stroke_fill=(30,30,40))
def adpill(im):
    d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle([40,280,150,335],14,fill=(0,0,0,150)); d.text((95,308),"#AD",font=FONT(34),fill=(255,255,255),anchor='mm')
def endcard(lt,xmas=False):
    im=Image.new('RGBA',(W,H),(14,14,22,255)); halo(im,540,920,520,(255,200,90),80)
    box(im,540,920,560,lt,openk=0.0,bow=xmas)
    d=ImageDraw.Draw(im)
    d.text((540,1240),"mysteryshirtinabox.com",font=FONT(64),fill=(255,220,90),anchor='mm')
    d.text((540,1325),"Kids from £39  ·  Adults from £45",font=FONT(48),fill=(240,240,245),anchor='mm')
    if xmas: d.text((540,1395),"UK Christmas cut-off: order by 12pm Mon 21 Dec",font=FONT(36),fill=(255,140,140),anchor='mm')
    return im
# ---------------- variants ----------------
V={}
V['A']=dict(xmas=False,seed=501,lines=[
 ('whimsical',"I have NO idea what's inside this box."),('whimsical',"It's a real sports shirt... but it's a total surprise."),
 ('warm',"Every shirt is 100% genuine and officially licensed."),('whimsical',"Pick your sport. There are four to choose from."),
 ('whimsical',"You can even rule out three teams you don't want."),('warm',"And the price?"),
 ('tense',"Okay. Moment of truth..."),('party',"NO WAY!"),('party',"I'm never taking this off."),
 ('whimsical',"Wait... is that the Grim Reaper?"),('warm',"Even he wants one. Who got the better shirt?"),('warm',"Grab yours on the website.")])
V['B']=dict(xmas=False,seed=502,lines=[
 ('whimsical',"Me vs the Grim Reaper. Who gets the better mystery shirt?"),('whimsical',"Each box has one real, officially licensed shirt inside."),
 ('tense',"Nobody knows the team. Not even us."),('whimsical',"Football, rugby, Gaelic or basketball."),
 ('tense',"My box first..."),('party',"YES! Look at that!"),('tense',"Now the Grim Reaper's turn..."),
 ('warm',"He's never had a present before. He's crying."),('warm',"And the price?"),('whimsical',"So... who got the better shirt? Comment below."),('warm',"Grab yours on the website.")])
V['C']=dict(xmas=True,seed=503,lines=[
 ('whimsical',"Stuck on a Christmas present for a sports fan?"),('warm',"This box has one real, officially licensed shirt inside."),
 ('whimsical',"They won't know the team until they open it."),('whimsical',"Football, rugby, Gaelic or basketball."),
 ('whimsical',"You can rule out three teams they don't like."),('warm',"And the price?"),
 ('tense',"Christmas morning..."),('party',"NO WAY!"),('party',"Best present this year."),('warm',"Order before the Christmas cut-off.")])
def make(key):
    cfg=V[key]; LINES=cfg['lines']; X=cfg['xmas']; n=len(LINES)
    def scene(li,lt,ld,t):
        txt=LINES[li][1]
        if li==n-1: return endcard(lt,X),'mid'
        im=BG(X); KX,KG,KS=540,1700,1.8; z0,z1=1.0,1.06
        def stdkid(e='calm',boxon=True,bx=540,by=1290,shake=0,openk=0,bow=X):
            kid(im,KX,KG,KS,t,e)
            if boxon: box(im,bx,by,430,t,openk=openk,shake=shake,bow=bow)
        if key=='A' or key=='C':
            if li==0:
                if X: kid(im,800,KG,1.45,t,'calm'); box(im,800,1320,330,t,bow=True,shake=6); qmarks(im,700,1150,lt)
                else: stdkid('shock',shake=10); qmarks(im,540,1150,lt)
                z0,z1=1.12,1.0
            elif li==1: stdkid('calm'); z0,z1=1.0,1.12
            elif li==2:
                stdkid('calm') if not X else stdkid('calm')
                if key=='A': shield(im,860,900,lt-0.2)
                else: shield(im,860,900,lt-0.2)
            elif li==3 if key=='A' else li==3:
                stdkid('calm',boxon=False)
                for q,(kd,x,y) in enumerate([('football',260,1000),('rugby',800,980),('gaelic',260,1220),('basketball',800,1210)]):
                    if lt>0.15+q*0.25: ball(im,x,y-20*abs(math.sin(t*5+q)),int(95*pop(lt-0.15-q*0.25)),kd)
            elif li==4 and (key in 'AC'):
                kid(im,540,KG,1.5,t,'determined')
                for q,x in enumerate((220,540,860)):
                    shirt(im,x,1250,0.55,design=q+2,xmark=(lt-0.4-q*0.45)/0.3)
            elif li==5:
                stdkid('shock',boxon=False); tag(im,290,1250,lt-0.2,"KIDS","£39",(40,150,230),8); tag(im,790,1330,lt-0.6,"ADULTS","£45",(230,60,90),-6)
            elif li==6:
                if X: kid(im,KX,KG,KS,t,'determined'); box(im,540,1290,430,t,bow=lt<1.0,shake=8*clamp(lt/1.0))
                else: stdkid('determined',shake=8*clamp(lt/1.2))
                z0,z1=1.0,1.2
            elif li==7:
                beams(im,540,1150,t,clamp(lt/0.3)); stdkid('shock',openk=clamp(lt/0.25),bow=False)
                e=clamp((lt-0.2)/0.6); shirt(im,540,lerp(1250,900,sm(e)),lerp(0.3,0.95,e),design=0,rot=8*math.sin(t*4)); confetti(im,lt)
                z0=z1=punch(lt,[0.2],0.15)
            elif li==8:
                kid(im,KX,KG,KS,t,'calm'); shirt(im,540,1290,0.8,design=0,rot=3*math.sin(t*3)); confetti(im,lt+3,seed=4,n=40)
            elif li==9 and key=='A':
                kid(im,660,KG,1.6,t,'shock'); shirt(im,660,1290,0.75,design=0)
                p=sm(clamp(lt/0.8)); reaper(im,lerp(-150,200,p),1700,1.15,t,rot=-6)
            elif li==10 and key=='A':
                kid(im,740,KG,1.5,t,'calm'); shirt(im,740,1300,0.7,design=0); reaper(im,250,1700,1.15,t)
                shirt(im,250,1250,0.7,design=1,rot=-6)
        else:  # B: kid vs Grim Reaper
            RX,KXb=270,790
            def both(ke='calm',kbox=True,rbox=True,ko=0,ro=0,ksh=None,rsh=None,rrot=0):
                reaper(im,RX,1700,1.2,t,rot=rrot); kid(im,KXb,KG,1.5,t,ke)
                if rbox: box(im,RX,1330,330,t,openk=ro)
                if kbox: box(im,KXb,1330,330,t,openk=ko)
                if rsh is not None: shirt(im,RX,1290,0.65,design=rsh)
                if ksh is not None: shirt(im,KXb,1300,0.65,design=ksh)
            if li==0: both('determined'); z0,z1=1.12,1.0
            elif li==1: both('calm'); shield(im,540,880,lt-0.3)
            elif li==2: both('shock')
            elif li==3:
                both('calm',kbox=False,rbox=False)
                for q,(kd,x,y) in enumerate([('football',470,1180),('rugby',620,1040),('gaelic',470,1380),('basketball',620,1300)]):
                    if lt>0.15+q*0.25: ball(im,x,y-20*abs(math.sin(t*5+q)),int(70*pop(lt-0.15-q*0.25)),kd)
            elif li==4: both('determined'); box(im,KXb,1330,330,t,shake=8); z0,z1=1.0,1.15
            elif li==5:
                beams(im,KXb,1200,t,clamp(lt/0.3)); both('shock',kbox=True,ko=1.0)
                e=clamp(lt/0.6); shirt(im,KXb,lerp(1250,950,sm(e)),lerp(0.3,0.75,e),design=0); confetti(im,lt); z0=z1=punch(lt,[0.15],0.12)
            elif li==6: both('calm',kbox=False,ksh=0); box(im,RX,1330,330,t,shake=8); z0,z1=1.0,1.15
            elif li==7:
                beams(im,RX,1200,t,clamp(lt/0.3)*0.7); both('calm',kbox=False,ksh=0,rbox=True,ro=1.0)
                e=clamp(lt/0.6); shirt(im,RX,lerp(1250,1290,e),lerp(0.3,0.65,e),design=1,rot=4*math.sin(t*3))
                d=ImageDraw.Draw(im,'RGBA')
                for q in range(6):
                    p=(lt*1.2+q/6)%1
                    for sg in(-1,1): d.ellipse([RX+sg*40-10,860+p*160-14,RX+sg*40+10,860+p*160+14],fill=(120,190,255,int(230*(1-p))))
            elif li==8: both('shock',kbox=False,rbox=False,ksh=0,rsh=1); tag(im,300,1330,lt-0.2,"KIDS","£39",(40,150,230),8); tag(im,780,1330,lt-0.6,"ADULTS","£45",(230,60,90),-6)
            elif li==9: both('calm',kbox=False,rbox=False,ksh=0,rsh=1)
        adpill(im)
        frm=cam(im,lt,ld,z0,z1,0.5,0.55)
        if key in 'AC' and li==7: frm=sticker(frm,"*GASP*",860,820,lt-0.1,seed=7,col=(255,220,90))
        if key=='A' and li==9: frm=sticker(frm,"*PEEK*",250,760,lt-0.5,seed=9,col=(200,200,255),size=0.8)
        if key=='B' and li==7: frm=sticker(frm,"*SNIFF*",300,760,lt-0.6,seed=8,col=(150,200,255),size=0.8)
        return frm,'mid'
    sfx=[]
    for i,(m,txt) in enumerate(LINES):
        sfx.append((i,0.0,'whoosh',.35))
        if 'price' in txt: sfx+=[(i,0.2,'pop',1.0),(i,0.6,'pop',1.0),(i,0.25,'bell',.5)]
        if txt.startswith(('NO WAY','YES')): sfx+=[(i,0.0,'boom',1.0),(i,0.05,'shimmer',1.0),(i,0.1,'clap',.7)]
        if 'Moment' in txt or 'first' in txt or "turn" in txt or 'morning' in txt: sfx+=[(i,0.1,'riser',.8),(i,0.3,'rumble',.4)]
        if 'Pick your sport' in txt or 'Football' in txt: sfx+=[(i,0.15+q*0.25,'pop',.7) for q in range(4)]
        if 'rule out' in txt: sfx+=[(i,0.4+q*0.45,'crack',.6) for q in range(3)]
        if 'genuine' in txt or 'licensed' in txt: sfx.append((i,0.2,'shimmer',.6))
        if 'Reaper?' in txt: sfx.append((i,0.3,'womp',.6))
        if i==0: sfx+=[(0,0.0,'boom',.8),(0,0.2,'pop',.6)]
    MIN={len(LINES)-1:3.2}
    return S7(LINES,['wide']*n,scene,None,sfx,lambda t:Image.new('RGB',(W,H)),0.0,seed=cfg['seed'],
              Y={'BOX.','SHIRT','SHIRT?','PRESENT','TEAM.','SURPRISE.','WAY!','YES!','PRICE?','GENUINE','LICENSED.','LICENSED','SHIRT.','WEBSITE.','CUT-OFF.'},
              R={'GRIM','REAPER.','REAPER?','REAPER',"REAPER'S",'NO','IDEA'},B={'FOUR','THREE','CHRISTMAS'},minD=MIN,fade=0.8)
