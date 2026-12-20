"""UGC ad for ORIMI Jewelry (INÁ butterfly necklace). Family only: Dad, Mum, the kid."""
from tribe import room, bg_dark
from padel import *
from shots import sticker
import rig as RG, family
GOLD=(232,190,90); GOLD2=(190,140,50)
def butterfly(im,cx,cy,s,t,chain=True,glint=True):
    L=Image.new('RGBA',(int(600*s)+4,int(600*s)+4),(0,0,0,0)); d=ImageDraw.Draw(L); c=300*s
    if chain:
        d.arc([c-260*s,c-520*s,c+260*s,c+20*s],20,160,fill=GOLD2+(255,),width=max(2,int(6*s)))
    flap=1+0.04*math.sin(t*3)
    for sg in(-1,1):
        for (dx,dy,rx,ry,a) in ((95,-50,105,80,-25),(70,60,70,62,25)):
            x=c+sg*dx*s*flap; y=c+dy*s; poly=[]
            for k in range(36):
                th=k/36*2*math.pi; px=rx*s*math.cos(th); py=ry*s*math.sin(th); ar=math.radians(a*sg)
                poly.append((x+px*math.cos(ar)-py*math.sin(ar),y+px*math.sin(ar)+py*math.cos(ar)))
            d.polygon(poly,fill=GOLD+(255,),outline=GOLD2+(255,)); d.line(poly+[poly[0]],fill=GOLD2+(255,),width=max(2,int(8*s)))
            for k in range(0,36,4): px,py=poly[k]; d.ellipse([px-7*s,py-7*s,px+7*s,py+7*s],fill=(250,250,255,255),outline=(200,210,230,255))
    d.rounded_rectangle([c-14*s,c-90*s,c+14*s,c+110*s],int(14*s),fill=GOLD2+(255,))
    d.line([(c-6*s,c-90*s),(c-40*s,c-150*s)],fill=GOLD2+(255,),width=max(2,int(6*s))); d.line([(c+6*s,c-90*s),(c+40*s,c-150*s)],fill=GOLD2+(255,),width=max(2,int(6*s)))
    im.alpha_composite(L,(int(cx-c),int(cy-c)))
    if glint:
        dd=ImageDraw.Draw(im,'RGBA')
        for q in range(4):
            p=(t*0.9+q/4)%1; gx=cx+math.cos(q*1.9)*150*s; gy_=cy+math.sin(q*2.3)*110*s; r=(1-abs(p-0.5)*2)*30*s
            dd.line([(gx-r,gy_),(gx+r,gy_)],fill=(255,255,255,230),width=3); dd.line([(gx,gy_-r),(gx,gy_+r)],fill=(255,255,255,230),width=3)
def tree(im):
    d=ImageDraw.Draw(im,'RGBA')
    for k in range(4): w=170-k*36; y=1360-k*130; d.polygon([(560-w,y),(560+w,y),(560,y-200)],fill=(30,110,60,255))
    d.rectangle([545,1360,575,1400],fill=(110,70,40,255)); r=random.Random(3)
    for k in range(22): y=r.uniform(880,1340); x=560+r.uniform(-1,1)*(y-820)*0.3; d.ellipse([x-8,y-8,x+8,y+8],fill=r.choice([(255,80,80),(255,220,90),(120,200,255),(255,255,255)])+(255,))
def giftbox(im,cx,cy,w,openk=0.0):
    d=ImageDraw.Draw(im,'RGBA'); h=w*0.62
    d.rounded_rectangle([cx-w/2,cy-h/2,cx+w/2,cy+h/2],16,fill=(244,238,226,255),outline=(60,50,40,255),width=5)
    for k in range(6): d.rectangle([cx-w/2+4,cy+h*0.1+k*10,cx+w/2-4,cy+h*0.1+k*10+5],fill=[(200,60,50),(240,180,60),(40,90,60)][k%3]+(255,))
    d.text((cx,cy-h*0.18),"ORIMI",font=FONT(int(w*0.16)),fill=GOLD2,anchor='mm')
    if openk>0:
        ly=cy-h/2-openk*h*0.9; d.rounded_rectangle([cx-w/2-6,ly-h*0.25,cx+w/2+6,ly],12,fill=(244,238,226,255),outline=(60,50,40,255),width=5)
        halo(im,cx,cy-h/2,int(w*0.7*openk),(255,220,140),int(160*openk))
def facecard(key,lt,e='',tears=False,shake=0):
    im=room(); tree(im); im=Image.blend(im,Image.new('RGBA',im.size,(0,0,0,255)),0.25)
    h=RG.head(*RG.CH[key]['head']); h=shade(h); s=(2.6 if key=='dad2' else 2.15)+0.08*lt; h=h.resize((int(h.width*s),int(h.height*s)))
    im.alpha_composite(h,(int(540-h.width/2+shake*math.sin(lt*50)),int(1060-h.height/2)))
    if tears:
        d=ImageDraw.Draw(im,'RGBA')
        for sg in(-1,1):
            for q in range(3): p=(lt*0.8+q/3)%1; x=540+sg*140; y=1060+p*260; d.ellipse([x-14,y-20,x+14,y+20],fill=(120,190,255,int(230*(1-p))))
    return im
def neck_xy(key,x,s,gy=GY):
    c=RG.CH[key]; S=s*1.3; return x,gy-(c['hip_y']+c['th']+c['sn']+c['lw']*0.7-c['neck_y'])*S+38*S
def pricecard(im,lt):
    if lt<0: return
    s=1+0.2*max(0,1-lt/0.2); L=Image.new('RGBA',(760,420),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle([0,0,760,420],40,fill=(250,246,236,255),outline=GOLD2+(255,),width=8)
    d.text((380,70),"INÁ Necklace & Pendant",font=FONT(52),fill=(40,34,30),anchor='mm')
    d.text((380,180),"$2,940",font=FONT(150),fill=GOLD2,anchor='mm')
    d.text((380,290),"Yellow, white or rose gold",font=FONT(44),fill=(60,56,50),anchor='mm')
    d.text((380,360),"Lifetime craftsmanship warranty",font=FONT(40),fill=(60,56,50),anchor='mm')
    L=L.resize((int(760*s),int(420*s))); im.alpha_composite(L,(int(540-L.width/2),int(1180-L.height/2)))
def endcard(lt):
    im=bg_dark(); butterfly(im,540,900,1.0,lt+3); d=ImageDraw.Draw(im,'RGBA')
    d.text((540,700),"ORIMI",font=FONT(130),fill=GOLD,anchor='mm')
    d.rounded_rectangle([140,1230,940,1420],30,fill=(0,0,0,170)); d.text((540,1290),"orimijewelry.com",font=FONT(78),fill=(255,226,150),anchor='mm'); d.text((540,1375),"A Promise Kept in Gold",font=SCRIPT(54),fill=(240,236,226),anchor='mm')
    return im
LINES=[('whimsical',"Dad and the kid had one mission: Mum's Christmas present."),('whimsical',"Not socks. Not another candle. Something that lasts."),
 ('warm',"Then they found this."),('warm',"Solid 18k gold. Natural diamonds. Never plated."),
 ('warm',"Made by hand, to order, in New York."),('tense',"Then Dad saw the price."),
 ('whimsical',"So the kid emptied his piggy bank to help."),('tense',"Christmas morning. Mum opens the box..."),
 ('warm',"...and doesn't say a word for a whole minute."),('warm',"Some gifts aren't just worn. They're kept."),
 ('warm',"And the price?"),('warm',"Made to be passed on.")]
DX,MX,KX=560,820,250
def scene(li,lt,ld,t):
    n=len(LINES); z0,z1,fx,fy=1.0,1.05,0.5,0.62; stick=None
    if li==n-1: im=endcard(lt); adpill(im); return im,'mid'
    if li==n-2: im=bg_dark(); butterfly(im,540,780,0.8,lt); pricecard(im,lt-0.2); adpill(im); return im,'mid'
    if li in (2,3,4):
        im=bg_dark(); e=clamp(lt/0.6) if li==2 else 1.0; butterfly(im,540,lerp(1300,1000,sm(e)),lerp(0.6,1.25,sm(e)),t)
        if li==3:
            dd=ImageDraw.Draw(im,'RGBA')
            for q in range(3):
                u=lt-0.3-q*0.5
                if u>0: x=[380,700,540][q]; y=[920,920,1130][q]; r=30+60*((u*1.2)%1); dd.ellipse([x-r,y-r,x+r,y+r],outline=(255,230,150,int(255*(1-((u*1.2)%1)))),width=5)
        if li==4:
            dd=ImageDraw.Draw(im,'RGBA')
            for q in range(14): p=(lt*0.5+q/14)%1; dd.ellipse([540+math.cos(q)*380*p-6,1000+math.sin(q*1.7)*380*p-6,540+math.cos(q)*380*p+6,1000+math.sin(q*1.7)*380*p+6],fill=(255,220,140,int(200*(1-p))))
        adpill(im); return cam(im,lt,ld,1.0,1.08,0.5,0.52),'mid'
    if li==5: im=facecard('dad2',lt,shake=4); adpill(im); return im,'mid'
    if li==8: im=facecard('mum2',lt,tears=True); butterfly(im,540,1430,0.45,t,chain=False); adpill(im); return im,'mid'
    im=room(); tree(im)
    if li==0:
        person(im,'dad',DX+180,dict(RG.idle(t),head=-6,rsh=40,rel=-80),0.72,t); person(im,'kid',KX+60,dict(RG.idle(t),head=8,lsh=-40,lel=80),0.7,t); z0,z1=1.1,1.0
        d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle([590,980,700,1060],8,fill=(250,250,240,255));
        for k in range(3): d.line([(605,1000+k*20),(685,1000+k*20)],fill=(120,120,130,255),width=4)
    elif li==1:
        person(im,'dad',DX+180,dict(RG.idle(t),rsh=90,rel=0,head=6*math.sin(t*4)),0.72,t); person(im,'kid',KX+60,dict(RG.idle(t),lsh=-90,lel=0),0.7,t)
        stick=("*NOPE*",540,880,lt-0.2)
    elif li==6:
        person(im,'kid',KX+120,dict(RG.idle(t),lsh=-60,rsh=60,lel=-40,rel=40),0.74,t); d=ImageDraw.Draw(im,'RGBA')
        px,py=KX+120,1150; d.ellipse([px-90,py-60,px+90,py+70],fill=(250,160,190,255),outline=(60,40,50,255),width=5); d.ellipse([px+60,py-20,px+120,py+30],fill=(250,160,190,255),outline=(60,40,50,255),width=5)
        for q in range(8):
            p=((lt*1.2+q/8)%1); cx=px+40+p*260; cy=py+40+p*p*200; d.ellipse([cx-16,cy-16,cx+16,cy+16],fill=(240,200,80,255),outline=(150,110,30,255),width=3)
        person(im,'dad',MX,dict(RG.idle(t),head=-8,lsh=-20,rsh=20,lel=-60,rel=60),0.72,t); stick=("*CLINK*",700,880,lt-0.4)
    elif li==7:
        person(im,'mum',MX-40,dict(RG.idle(t),lsh=-40,rsh=40,lel=-70,rel=70),0.72,t); giftbox(im,MX-40,1180,240,openk=clamp((lt-1.0)/0.6))
        person(im,'kid',KX,dict(RG.idle(t),head=8),0.68,t); z0,z1,fx=1.0,1.25,0.7
    elif li==9:
        person(im,'mum',MX-60,dict(RG.idle(t),lsh=-50,lel=-60),0.72,t); x,y=neck_xy('mum2',MX-60,0.72); butterfly(im,x,y,0.16,t,chain=False,glint=False)
        person(im,'kid',MX-260,dict(RG.idle(t),rsh=50,rel=-60),0.68,t); person(im,'dad',KX,dict(RG.idle(t),head=6),0.72,t)
        z0,z1,fx=1.0,1.2,0.62
    adpill(im)
    frm=cam(im,lt,ld,z0,z1,fx,fy)
    if li==5: pass
    if stick: frm=sticker(frm,stick[0],stick[1],stick[2],stick[3],seed=li,col=(255,220,90),size=0.8)
    return frm,'mid'
def scene2(li,lt,ld,t):
    frm,full=scene(li,lt,ld,t)
    if li==5: frm=sticker(frm.convert('RGBA') if frm.mode!='RGBA' else frm,"*GULP*",820,800,lt-0.5,seed=5,col=(255,220,90),size=0.9)
    return frm,full
sfx=[(i,0.0,'whoosh',.25) for i in range(len(LINES))]+[(1,0.2,'womp',.4),(2,0.1,'shimmer',1.0),(3,0.3,'pop',.5),(3,0.8,'pop',.5),(3,1.3,'pop',.5),(4,0.2,'shimmer',.5),(5,0.0,'heart',.9),(5,0.5,'womp',.7),(6,0.4,'clink',.8),(6,0.8,'clink',.8),(6,1.2,'clink',.8),(7,0.3,'riser',.6),(7,1.0,'shimmer',1.0),(8,0.2,'heart',.5),(9,0.2,'shimmer',.5),(10,0.2,'bell',.6),(10,0.25,'pop',.8),(11,0.1,'shimmer',.6)]
ST=S7(LINES,['wide']*len(LINES),scene2,None,sfx,lambda t:Image.new('RGB',(W,H)),0.0,seed=801,
      Y={'GOLD.','18K','DIAMONDS.','PLATED.','THIS.','KEPT.','PRESENT.','LASTS.','PRICE?','PASSED'},R={'PRICE.','DAD'},B={'MUM','BOX...','HAND,','YORK.'},minD={11:3.4,10:3.2,8:2.8},fade=0.8)
INTRO_MOODS=[]
def intro_events(): return []
