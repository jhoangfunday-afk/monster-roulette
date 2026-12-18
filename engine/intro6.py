import math, random
from engine import *
from chars2 import *
from chars3 import mum
from art import hut as hutS, shuck as shuckS
CAPS_ON=False
CFG={}
CW,CH,PITCH=470,640,720; CX=540
RAR={'UNRANKED':((18,10,24),(90,20,50),(255,255,255)),'GODLY':((40,10,60),(120,60,160),(255,150,255)),'MYTHIC':((50,8,16),(130,24,40),(255,70,70)),'LEGENDARY':((60,40,8),(140,100,20),(255,214,60)),
     'EPIC':((36,12,60),(90,40,150),(190,120,255)),'RARE':((10,26,60),(30,70,140),(110,190,255)),'COMMON':((30,30,36),(80,80,92),(190,190,200))}
ART={}
def art_of(k):
    if k not in _art: _art[k]=ART[k]()
    return _art[k]
_art={}
CARD={'mum':("MUM",'UNRANKED',"POWER ???"),'reaper':("#1  GRIM REAPER",'GODLY',"POWER 100"),'silbon':("#2  EL SILBON",'MYTHIC',"POWER 97"),'krampus':("#3  KRAMPUS",'LEGENDARY',"POWER 90"),
 'shuck':("BLACK SHUCK",'EPIC',"POWER 72"),'hut':("BABA YAGA'S HUT",'EPIC',"POWER 75"),'keys':("THE KEYS",'RARE',"JUPITER 2011"),'static':("STATIC MAN",'RARE',"POWER 40"),
 'roomba':("HAUNTED ROOMBA",'COMMON',"POWER 12"),'sock':("SOCK GREMLIN",'COMMON',"POWER 5")}
def make_card(k,side):
    lab,rar,pw=CARD[k]; c0,c1,bc=RAR[rar]
    if side=='red': c0=tuple(int(a*0.6+b*0.4) for a,b in zip(c0,(60,8,16))); 
    else: c0=tuple(int(a*0.6+b*0.4) for a,b in zip(c0,(8,20,60)))
    c=Image.new('RGBA',(CW,CH),(0,0,0,0)); d=ImageDraw.Draw(c); d.rounded_rectangle([0,0,CW-1,CH-1],34,fill=c0+(255,))
    g=vgrad(CW-30,CH-30,c1,c0); m=Image.new('L',(CW-30,CH-30),0); ImageDraw.Draw(m).rounded_rectangle([0,0,CW-31,CH-31],26,fill=255); c.paste(g,(15,15),m)
    if rar in('GODLY','UNRANKED'):
        for i in range(14):
            a=i/14; col=(int(255*(0.5+0.5*math.sin(a*6.28))),int(255*(0.5+0.5*math.sin(a*6.28+2))),int(255*(0.5+0.5*math.sin(a*6.28+4))))
            d.rounded_rectangle([i*2,i*2,CW-1-i*2,CH-1-i*2],34,outline=col+(255,),width=3)
    d.rounded_rectangle([0,0,CW-1,CH-1],34,outline=bc+(255,),width=12)
    sp=art_of(k); kk=min((CW-70)/sp.width,(CH-250)/sp.height); sp=sp.resize((int(sp.width*kk),int(sp.height*kk)),Image.LANCZOS)
    gl=glow_img(500,bc,60,120); c.alpha_composite(gl.resize((CW,CW)),(0,40))
    c.alpha_composite(sp,((CW-sp.width)//2,36+(CH-250-sp.height)//2+ (CH-250-sp.height)//4))
    d.rounded_rectangle([24,CH-170,CW-24,CH-24],20,fill=(0,0,0,185))
    pill_col=bc; d.text((CW/2,CH-138),rar,font=font(28),fill=bc,anchor='mm'); d.text((CW/2,CH-92),lab,font=font(30 if len(lab)<15 else 24),fill=(255,255,255),anchor='mm'); d.text((CW/2,CH-52),pw,font=font(22),fill=(200,200,215),anchor='mm')
    return c
ORD={}
def set_cfg(cfg):
    global CFG; CFG=cfg; _S.clear(); ORD.clear()
    fill=['roomba','keys','sock','static','reaper','silbon','krampus','hut','mum','shuck']
    fr=[k for k in fill if k not in (cfg['hk'],cfg['sk'])]
    ORD['red']=fr[0:6]+[cfg['hk']]+fr[6:8]; ORD['blue']=fr[1:8][::-1]+[cfg['sk']]+fr[0:1]
_S={}
RARC={'UNRANKED':(150,30,70),'GODLY':(140,70,170),'MYTHIC':(170,30,40),'LEGENDARY':(190,140,20),'EPIC':(110,50,170),'RARE':(40,100,170),'COMMON':(90,90,100)}
def get_strip(side):
    if side not in _S:
        n=9; st=Image.new('RGBA',(CW,n*PITCH+300),(0,0,0,0))
        for i,k in enumerate(ORD[side]): st.alpha_composite(make_card(k,side),(0,i*PITCH))
        _S[side]=st
    return _S[side]
def reticle(im,cx,cy,r,t,col,lock=0):
    d=ImageDraw.Draw(im,'RGBA')
    for k in range(4):
        a=t*90*(1-lock)+k*90; d.arc([cx-r,cy-r,cx+r,cy+r],a,a+55,fill=col+(255,),width=10)
    for k in range(4):
        a=math.radians(k*90+45); d.line([(cx+math.cos(a)*(r+10),cy+math.sin(a)*(r+10)),(cx+math.cos(a)*(r+44),cy+math.sin(a)*(r+44))],fill=col+(255,),width=8)
def carousel(base,side,u,T,tgt):
    st=get_strip(side); travel=tgt*PITCH; e=1-(1-clamp(u/T))**4; pos=travel*e; v=4*(1-clamp(u/T))**3*travel/T
    y0=int(pos-(1000-CH/2)); layer=Image.new('RGBA',(CW+200,H),(0,0,0,0))
    layer.alpha_composite(st.crop((0,max(0,y0),CW,max(0,y0)+H-max(0,-y0))),(100,max(0,-y0)))
    if v>600:
        b=min(40,v/90); sm_=layer.resize((layer.width,layer.height//6),Image.BILINEAR).filter(ImageFilter.GaussianBlur(b/6)); layer=sm_.resize((layer.width,layer.height),Image.BICUBIC)
    base.alpha_composite(layer,(CX-CW//2-100,0))
def lightning(im,x_top,x_bot,col=(255,255,255),seed=0,w=10):
    d=ImageDraw.Draw(im); r=random.Random(seed); pts=[]; n=14
    for i in range(n+1):
        y=i*H/n; x=lerp(x_top,x_bot,i/n)+(r.uniform(-45,45) if 0<i<n else 0); pts.append((x,y))
    d.line(pts,fill=col,width=w,joint='curve')
def ticker(frm,t,text,y=215):
    d=ImageDraw.Draw(frm,'RGBA'); d.rectangle([0,y-34,W,y+34],fill=(190,20,30,235)); d.rectangle([0,y-34,260,y+34],fill=(255,255,255,255)); d.text((130,y),"BREAKING",font=font(30),fill=(190,20,30),anchor='mm')
    tw=d.textlength(text+"      ",font=font(32)); x=W-((t*220)%(tw+W))+0
    d.text((x+270,y),text+"      "+text,font=font(32),fill=(255,255,255),anchor='lm')
    d.rectangle([0,y-34,260,y+34],fill=(255,255,255,255)); d.text((130,y),"BREAKING",font=font(30),fill=(190,20,30),anchor='mm')
def intro_frame(t):
    im=vgrad(W,H,(8,6,20),(30,10,40)).convert('RGBA'); red=t<8.1
    particles(im,t,40,2,(255,120,120) if red else (120,180,255),(2,6),(10,50),alpha=170)
    d=ImageDraw.Draw(im)
    def title(a,b,col):
        d.rectangle([0,150,W,300],fill=(8,6,20,255)); d.text((W/2,230),a+" "+b,font=font(70),fill=(255,255,255),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
    shk=0
    if t<1.8:
        sc_=0.8+0.2*sm(clamp(t/0.3)); d.text((W/2,360),"YOUR HUNTER",font=font(int(120*sc_)),fill=(255,255,255),anchor='mm',stroke_width=10,stroke_fill=(0,0,0)); d.text((W/2,500),"IS...",font=font(int(150*sc_)),fill=(255,70,70),anchor='mm',stroke_width=10,stroke_fill=(0,0,0))
        reticle(im,W/2,1000,300,t,(255,70,70)); d.text((W/2,1000),"?",font=font(260),fill=(255,255,255) if int(t*6)%2 else (255,70,70),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
    elif t<8.1:
        u=t-1.8; carousel(im,'red',u,3.4,6); title("YOUR","HUNTER IS...",None); lock=clamp((u-3.4)/0.3); reticle(im,W/2,1000,360,t,(255,70,70),lock)
        if u>3.4:
            pill(im,W/2,665,CARD[CFG["hk"]][1],RARC[CARD[CFG["hk"]][1]],46)
    elif t<12.0:
        u=t-8.1
        if u<0.4: d.text((W/2,360),"YOUR SAVIOUR",font=font(120),fill=(255,255,255),anchor='mm',stroke_width=10,stroke_fill=(0,0,0)); d.text((W/2,500),"IS...",font=font(150),fill=(110,190,255),anchor='mm',stroke_width=10,stroke_fill=(0,0,0))
        else:
            uu=u-0.4; carousel(im,'blue',uu,2.1,7); title("YOUR","SAVIOUR IS...",None); lock=clamp((uu-2.1)/0.3); reticle(im,W/2,1000,360,t,(110,190,255),lock)
            if uu>2.1: pill(im,W/2,665,CARD[CFG["sk"]][1],RARC[CARD[CFG["sk"]][1]],46)
    else:
        u=t-12.0; sl=sm(clamp(u/0.35))
        R=vgrad(W,H,(20,50,120),(50,120,220)); Lg=vgrad(W,H,(90,10,24),(190,36,56))
        out=Lg.copy().convert('RGBA'); m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([(0,0),(W/2+120,0),(W/2-120,H),(0,H)],fill=255)
        out.paste(R,(int(lerp(W,0,sl)),0)); out.paste(Lg,(int(lerp(-W,0,sl)),0),m)
        def fit(sp,mh,mw): k=min(mh/sp.height,mw/sp.width); return sp.resize((int(sp.width*k),int(sp.height*k)),Image.LANCZOS)
        es=fit(ART[CFG['hk']](),950,440); out.alpha_composite(es,(int(lerp(-500,20+(470-es.width)//2,sl)),H-es.height-340))
        hs=fit(ART[CFG['sk']](),900,440); out.alpha_composite(hs,(int(lerp(1500,590+(470-hs.width)//2,sl)),H-hs.height-340))
        im=out; lightning(im,W/2+120,W/2-120,seed=int(t*12)%3); lightning(im,W/2+130,W/2-110,col=(150,200,255),seed=int(t*12)%3+7,w=4); d=ImageDraw.Draw(im)
        r_=80; d.ellipse([W/2-r_,H/2-r_,W/2+r_,H/2+r_],fill=(255,255,255),outline=(0,0,0),width=8); d.text((W/2,H/2+4),"VS",font=font(84),fill=(10,10,30),anchor='mm')
        d.text((300,300),"THE HUNTER",font=font(44),fill=(255,255,255),anchor='mm',stroke_width=8,stroke_fill=(0,0,0)); d.text((300,380),CFG["hname"],font=font(90 if len(CFG["hname"])<=7 else 66 if len(CFG["hname"])<=9 else 50),fill=(255,214,60),anchor='mm',stroke_width=10,stroke_fill=(0,0,0))
        d.text((790,300),"THE SAVIOUR",font=font(44),fill=(255,255,255),anchor='mm',stroke_width=8,stroke_fill=(0,0,0)); d.text((790,390),CFG["sname"],font=font(120 if len(CFG["sname"])<6 else 84 if len(CFG["sname"])<=7 else 46),fill=(110,190,255),anchor='mm',stroke_width=10,stroke_fill=(0,0,0))
    frm=im.convert('RGB')
    # landed-card hero beats
    if 5.2<=t<8.1:
        u=t-5.2
        if u<0.35: frm=cam(frm.convert('RGBA'),0,1,1.0,1.0,0.5,0.5,shake=30*(1-u/0.35),sd=int(u*60))
        ticker(frm,t,CFG['ticker'],y=350)
        if CAPS_ON and u>0.6: caption(frm,"OH F*** WE'RE ^SO COOKED",u-0.6,y=1510,size=76)
    if 10.2<=t<12.0:
        u=t-10.2
        pass
    if 10.5<=t<13.0: caption(frm,CFG['joke'],t-10.5,y=1420,size=60,cx=470,maxw=740)
    if t>=13.0: caption(frm,CFG['vs'],t-13.0,y=1420,size=62,cx=470,maxw=740)
    for gt in (1.8,8.1):
        if 0<=t-gt<0.25: frm=glitch(frm,60*(1-(t-gt)/0.25),int(t*30))
    for ft in (5.2,10.2):
        if 0<=t-ft<0.3: frm=flash(frm,0.6*(1-(t-ft)/0.3))
    pass
    return frm
if __name__=='__main__':
    import sys
    ts=[float(x) for x in sys.argv[1:]]
    ims=[intro_frame(t).resize((360,640)) for t in ts]; sh=Image.new('RGB',(360*len(ims),640))
    for i,im in enumerate(ims): sh.paste(im,(i*360,0))
    sh.save('i1.jpg',quality=88)
