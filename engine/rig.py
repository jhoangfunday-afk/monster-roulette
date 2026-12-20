"""Jointed 2D rigs: shoulders/elbows/hips/knees with FK poses, heads cut from the existing sprites."""
import math, random
from PIL import Image, ImageDraw
from art import SS, OL
from chars2 import elsilbon, reaper
from chars3 import mum as mumS
import sprites7 as M7, sprites6 as SP
from art import kid as kidS
INK=OL
_heads={}
def head(key,fn,box):
    if key not in _heads: _heads[key]=fn().crop(box)
    return _heads[key]
def cap(s,p0,p1,w,col):
    s.line([p0,p1],INK,w+10); 
    for p in (p0,p1): s.ell([p[0]-(w+10)/2,p[1]-(w+10)/2,p[0]+(w+10)/2,p[1]+(w+10)/2],INK,None)
    s.line([p0,p1],col,w)
    for p in (p0,p1): s.ell([p[0]-w/2,p[1]-w/2,p[0]+w/2,p[1]+w/2],col,None)
def fk(p,a,L): r=math.radians(a); return (p[0]+math.sin(r)*L,p[1]+math.cos(r)*L)
CH={
 'silbon':dict(W=520,H=920,sh_y=330,sh_dx=95,hip_y=600,hip_dx=34,ua=165,la=160,aw=20,th=150,sn=150,lw=30,arm=(232,226,210),hand=(240,236,222),hr=26,leg=(64,48,40),foot=(40,30,26),
    head=('silbon',lambda:elsilbon(420,900,False,False),(0,0,420,282)),neck=(210,276),neck_y=300,torso='poncho',col=(126,88,58)),
 'reaper':dict(W=560,H=840,sh_y=280,sh_dx=95,hip_y=800,hip_dx=0,ua=150,la=140,aw=44,th=0,sn=0,lw=0,arm=(40,34,56),hand=(232,226,210),hr=22,leg=None,foot=None,
    head=('reaper',lambda:reaper(),(86,0,318,262)),neck=(116,250),neck_y=272,torso='robe',col=(30,26,44)),
 'mum':dict(W=520,H=840,sh_y=318,sh_dx=118,hip_y=690,hip_dx=40,ua=140,la=120,aw=48,th=58,sn=58,lw=32,arm=(214,60,90),hand=(244,214,196),hr=28,leg=(240,204,184),foot=(214,50,92),
    head=('mum',lambda:mumS(),(100,18,334,312)),neck=(117,292),neck_y=316,torso='gown',col=(214,60,90)),
 'wolf':dict(W=560,H=800,sh_y=268,sh_dx=140,hip_y=590,hip_dx=56,ua=125,la=115,aw=58,th=82,sn=82,lw=62,arm=(110,96,90),hand=(70,60,58),hr=36,leg=(110,96,90),foot=(70,60,58),claws=True,
    head=('wolf',lambda:M7.werewolf(),(70,0,410,302)),neck=(170,285),neck_y=300,torso='wolf',col=(110,96,90)),
 'kid':dict(W=400,H=570,sh_y=285,sh_dx=72,hip_y=420,hip_dx=28,ua=72,la=62,aw=30,th=58,sn=58,lw=34,arm=(70,100,190),hand=(244,214,190),hr=18,leg=(34,44,86),foot=(240,240,246),
    head=('kid',lambda:kidS('calm'),(0,0,380,264)),neck=(190,255),neck_y=270,torso='kid',col=(70,100,190)),
 'dad':dict(W=500,H=810,sh_y=272,sh_dx=118,hip_y=560,hip_dx=44,ua=110,la=100,aw=46,th=95,sn=95,lw=40,arm=(236,190,150),hand=(236,190,150),hr=28,leg=(236,190,150),foot=(180,120,60),
    head=('dad',lambda:SP.dad(None),(60,0,400,262)),neck=(170,250),neck_y=262,torso='dad',col=(250,120,60)),
 'wendigo':dict(W=640,H=960,sh_y=350,sh_dx=85,hip_y=610,hip_dx=40,ua=230,la=210,aw=30,th=150,sn=150,lw=40,arm=(150,150,160),hand=(236,230,214),hr=20,leg=(150,150,160),foot=(100,100,112),bonyclaw=True,
    head=('wendigo',lambda:M7.wendigo(),(0,0,480,334)),neck=(240,322),neck_y=340,torso='wendigo',col=(150,150,160)),
}
def torso(s,c,cx,P,t):
    k=c['torso']; top=c['neck_y']-10; hy=c['hip_y']; col=c['col']; L=P.get('lean',0)*2
    if k=='poncho':
        s.poly_o([(cx-110+L,top),(cx+110+L,top),(cx+140,hy+20),(cx-140,hy+20)],col)
        for j in range(7): x=cx-140+j*40; s.poly_o([(x,hy+18),(x+40,hy+18),(x+20,hy+60)],col)
        for j in range(4): s.line([(cx-70+j*45+L/2,top+20),(cx-90+j*55,hy+10)],(100,68,44),5)
    elif k=='robe':
        sw=P.get('sway',0)
        s.poly_o([(cx-95+L,top),(cx+95+L,top),(cx+170+sw,hy-10),(cx+120+sw,hy+10),(cx+60+sw,hy-10),(cx+sw,hy+10),(cx-60+sw,hy-10),(cx-120+sw,hy+10),(cx-170+sw,hy-10)],col)
    elif k=='gown':
        s.poly_o([(cx-125+L,top),(cx+125+L,top),(cx+150,hy),(cx-150,hy)],col)
        for j in range(5): s.line([(cx-80+j*40+L/2,top+20),(cx-110+j*55,hy-6)],(170,40,70),4)
        s.rr([cx-140,top+160,cx+140,top+190],10,(120,30,50),None)
    elif k=='wolf':
        s.rr([cx-120,hy-90,cx+120,hy+10],30,(60,70,110))
        for j in range(5): s.poly_o([(cx-120+j*48,hy),(cx-96+j*48,hy+36),(cx-72+j*48,hy)],(60,70,110),None)
        s.poly_o([(cx-150+L,top),(cx+150+L,top),(cx+120,hy-80),(cx-120,hy-80)],col); s.ell([cx-80+L/2,top+50,cx+80+L/2,hy-110],(170,150,140),None)
    elif k=='kid':
        s.rr([cx-80+L,top,cx+80+L,hy+10],30,col)
    elif k=='dad':
        s.rr([cx-100,hy-40,cx+100,hy+40],20,(60,120,200))
        s.rr([cx-120+L,top,cx+120+L,hy-20],38,col)
        for j in range(6): s.ell([cx-80+j*30+L,top+40+(j%3)*50,cx-60+j*30+L,top+60+(j%3)*50],(255,230,60),None)
    elif k=='wendigo':
        s.poly_o([(cx-90+L,top),(cx+90+L,top),(cx+70,hy+10),(cx-70,hy+10)],col)
        for j in range(5): s.arc([cx-70+L/2,top+30+j*45,cx+70+L/2,top+90+j*45],200,340,(100,100,112),5)
def limb_arm(s,c,sh,a,e,hold=None):
    el=fk(sh,a,c['ua']); hd=fk(el,a+e,c['la'])
    cap(s,sh,el,c['aw'],c['arm']); cap(s,el,hd,c['aw']*0.9,c['arm'])
    if c.get('claws'):
        for k in (-1,0,1): r=math.radians(a+e+k*18); s.poly_o([(hd[0]-8,hd[1]),(hd[0]+8,hd[1]),(hd[0]+math.sin(r)*60,hd[1]+math.cos(r)*60)],(250,246,230),None)
    if c.get('bonyclaw'):
        for k in (-2,-1,0,1,2): r=math.radians(a+e+k*12); s.line([hd,(hd[0]+math.sin(r)*70,hd[1]+math.cos(r)*70)],(236,230,214),7)
    s.ell([hd[0]-c['hr'],hd[1]-c['hr'],hd[0]+c['hr'],hd[1]+c['hr']],c['hand'])
    return hd,a+e
def limb_leg(s,c,hp,a,e):
    if not c['leg']: return
    kn=fk(hp,a,c['th']); ft=fk(kn,a+e,c['sn'])
    cap(s,hp,kn,c['lw'],c['leg']); cap(s,kn,ft,c['lw']*0.95,c['leg'])
    s.rr([ft[0]-c['lw']*0.9,ft[1]-c['lw']*0.4,ft[0]+c['lw']*1.4,ft[1]+c['lw']*0.7],12,c['foot'])
    if c.get('claws'):
        for k in range(3): s.poly_o([(ft[0]-14+k*22,ft[1]+c['lw']*0.6),(ft[0]-6+k*22,ft[1]+c['lw']*0.6+26),(ft[0]+2+k*22,ft[1]+c['lw']*0.6)],(250,246,230),None)
def render(key,P,t=0):
    """P: dict lsh,lel,rsh,rel (arm angles, 0 = down, +ve = toward screen-right), lhip,lkn,rhip,rkn, head, lean, bob, sway. Returns RGBA sprite; feet at bottom."""
    c=CH[key]; PX=c.get('pad',220); PY=c.get('pady',260); s=SS(c['W']+2*PX,c['H']+60+PY); cx=c['W']/2+PX; bob=P.get('bob',0)
    def Y(y): return y+bob+30+PY
    L=P.get('lean',0)*2
    shl=(cx-c['sh_dx']+L,Y(c['sh_y'])); shr=(cx+c['sh_dx']+L,Y(c['sh_y'])); hpl=(cx-c['hip_dx'],Y(c['hip_y'])); hpr=(cx+c['hip_dx'],Y(c['hip_y']))
    # extra items behind
    if key=='silbon' and P.get('bag',True):
        bx=cx-150+6*math.sin(t*4); by=Y(360)
        for k in range(3): s.line([(bx-30+k*30,by-40),(bx-50+k*40,by-120)],(240,236,222),10)
        s.ell([bx-90,by-60,bx+70,by+190],(150,120,80))
    # far limbs (left side drawn first)
    limb_leg(s,c,hpl,P.get('lhip',0),P.get('lkn',0))
    limb_arm(s,c,shl,P.get('lsh',-8),P.get('lel',0))
    # torso (shift by bob)
    sub=SS(c['W']+2*PX,c['H']+60+PY); torso(sub,c,cx,P,t); ti=sub.out()
    s.im.alpha_composite(ti.resize((ti.width*2,ti.height*2)),(0,int((bob+30+PY)*2)))
    limb_leg(s,c,hpr,P.get('rhip',0),P.get('rkn',0))
    hand,ang=limb_arm(s,c,shr,P.get('rsh',8),P.get('rel',0))
    it=P.get('item')
    if it:
        r=math.radians(ang); dx,dy=math.sin(r),math.cos(r)
        if it=='scythe':
            a0=(hand[0]+dx*120,hand[1]+dy*120); a1=(hand[0]-dx*300,hand[1]-dy*300); s.line([a0,a1],INK,22); s.line([a0,a1],(120,84,50),12)
            nx,ny=-dy,dx; tip=(a1[0]+nx*200+dx*60,a1[1]+ny*200+dy*60); s.poly_o([a1,(a1[0]+nx*40-dx*30,a1[1]+ny*40-dy*30),tip,(a1[0]+nx*60+dx*40,a1[1]+ny*60+dy*40)],(210,214,226))
        elif it=='slipper':
            s.rr([hand[0]-50,hand[1]-30,hand[0]+50,hand[1]+30],26,(240,200,220)); s.rr([hand[0]-50,hand[1]-10,hand[0]+10,hand[1]+30],20,(200,60,100),None)
        elif it=='birch':
            for k in range(7):
                a2=r+math.radians((k-3)*4); s.line([(hand[0]-dx*30,hand[1]-dy*30),(hand[0]+math.sin(a2)*300,hand[1]+math.cos(a2)*300)],(110,76,46),6)
            s.rr([hand[0]-22,hand[1]-14,hand[0]+22,hand[1]+14],6,(200,40,40))
        elif it=='bells':
            for k in range(3): bx=hand[0]+(k-1)*34; by=hand[1]+40+abs(k-1)*14; s.line([hand,(bx,by-20)],(60,50,40),4); s.ell([bx-22,by-24,bx+22,by+20],(230,190,60)); s.line([(bx-8,by+6),(bx+8,by+6)],(80,60,20),5)
        elif it=='list':
            s.rr([hand[0]-10,hand[1]-90,hand[0]+130,hand[1]+150],6,(244,236,214)); 
            for k in range(7): s.line([(hand[0]+10,hand[1]-60+k*28),(hand[0]+110,hand[1]-60+k*28)],(120,110,100),4)
        elif it=='racket':
            rs=P.get('rs',1.0); col=P.get('rcol',(20,27,77)); a0=(hand[0]-dx*25*rs,hand[1]-dy*25*rs); a1=(hand[0]+dx*70*rs,hand[1]+dy*70*rs)
            s.line([a0,a1],INK,int(26*rs)); s.line([a0,a1],(120,80,50),int(18*rs))
            hc=(hand[0]+dx*175*rs,hand[1]+dy*175*rs); nx,ny=-dy,dx; pts=[]
            for k in range(40):
                th=k/40*2*math.pi; u=math.cos(th); v=math.sin(th); wv=62*rs*(1-0.18*max(0,-u))
                pts.append((hc[0]+dx*u*112*rs+nx*v*wv,hc[1]+dy*u*112*rs+ny*v*wv))
            s.poly_o([a1,(hc[0]-dx*90*rs+nx*30*rs,hc[1]-dy*90*rs+ny*30*rs),(hc[0]-dx*90*rs-nx*30*rs,hc[1]-dy*90*rs-ny*30*rs)],col)
            s.poly_o(pts,col)
            for i in range(-2,3):
                for j in range(-1,2):
                    px=hc[0]+dx*i*30*rs+nx*j*30*rs; py=hc[1]+dy*i*30*rs+ny*j*30*rs; s.ell([px-6*rs,py-6*rs,px+6*rs,py+6*rs],(0,0,0),None)
            s.ell([hand[0]-12*rs,hand[1]-12*rs,hand[0]+12*rs,hand[1]+12*rs],(250,250,250),None)
        elif it=='phone': P['_phone']=hand
        elif it=='basket':
            s.rr([hand[0]-90,hand[1]-20,hand[0]+90,hand[1]+110],18,(230,210,160))
            for k in range(4): s.line([(hand[0]-80,hand[1]+10+k*26),(hand[0]+80,hand[1]+10+k*26)],(180,150,100),5)
            s.ell([hand[0]-60,hand[1]-50,hand[0]-10,hand[1]],(255,140,160)); s.ell([hand[0]+10,hand[1]-46,hand[0]+66,hand[1]+2],(120,190,255))
        elif it=='bone':
            s.line([(hand[0]-40,hand[1]-10),(hand[0]+40,hand[1]+10)],(236,232,216),14)
            for e in (-1,1): s.ell([hand[0]+e*40-14,hand[1]+e*10-14,hand[0]+e*40+14,hand[1]+e*10+14],(236,232,216))
    out=s.out()
    # head
    hk,hf,box=c['head']; h=head(hk,hf,box); hr=h.rotate(P.get('head',0),expand=True,resample=Image.BICUBIC)
    nx,ny=c['neck']; hx=int(cx+L*1.2-nx-(hr.width-h.width)/2); hy=int(Y(c['neck_y'])-ny-(hr.height-h.height)/2)
    out.alpha_composite(hr,(max(0,hx),max(0,hy)))
    if P.get('_phone'):
        px,py=P.pop('_phone'); dd=ImageDraw.Draw(out); dd.rounded_rectangle([px-22,py-70,px+22,py+14],9,fill=(40,44,60),outline=(20,16,30),width=4); dd.rounded_rectangle([px-14,py-60,px+14,py+4],5,fill=(120,200,255))
    out.info['foot']=(int(cx),int(c['H']+60+PY))
    return out
# ---------- motions
def walk(t,speed=1.0,amp=1.0):
    w=t*6.0*speed; a=26*amp
    return dict(lhip=a*math.sin(w),rhip=-a*math.sin(w),lkn=-30*amp*max(0,math.sin(w+1.2)),rkn=-30*amp*max(0,-math.sin(w+1.2)),
                lsh=-a*0.8*math.sin(w)-6,rsh=a*0.8*math.sin(w)+6,lel=18,rel=-18,bob=-abs(math.sin(w))*10*amp,head=2*math.sin(w))
def run(t,speed=1.0):
    P=walk(t,speed*1.9,1.6); P['lean']=8; P['lel']=60; P['rel']=-60; P['bob']*=1.6; return P
def idle(t):
    b=math.sin(t*2.2); return dict(lsh=-6+2*b,rsh=6-2*b,lel=8,rel=-8,bob=2*b,head=1.5*b)
def creep(t):
    w=t*2.4; return dict(lhip=14*math.sin(w),rhip=-14*math.sin(w),lkn=-20*max(0,math.sin(w+1)),rkn=-20*max(0,-math.sin(w+1)),lsh=-4+10*math.sin(w*0.7),rsh=4+10*math.sin(w*0.7+1),lel=10*math.sin(w),rel=-10*math.sin(w),head=6*math.sin(w*0.5),bob=-abs(math.sin(w))*6,lean=6)
def overhead(u,base=None):
    """right-arm overhead swing: u 0..1 wind-up, 1..1.4 strike, then recover"""
    P=dict(base or idle(0))
    if u<1: k=u; P['rsh']=8+(170-8)*k; P['rel']=-30*k; P['lean']=-6*k; P['head']=-4*k
    elif u<1.25: k=(u-1)/0.25; P['rsh']=170-(170+20)*k; P['rel']=-30+30*k; P['lean']=-6+16*k
    else: k=min(1,(u-1.25)/0.5); P['rsh']=-20+28*k; P['rel']=0; P['lean']=10-10*k
    return P
def throw(u,base=None):
    P=dict(base or idle(0))
    if u<1: k=u; P['rsh']=8-60*k; P['rel']=-70*k; P['lean']=-8*k
    elif u<1.2: k=(u-1)/0.2; P['rsh']=-52+190*k; P['rel']=-70+70*k; P['lean']=-8+18*k
    else: k=min(1,(u-1.2)/0.5); P['rsh']=138-130*k; P['rel']=0; P['lean']=10-10*k
    return P
def wave(t,base=None):
    P=dict(base or idle(t)); P['rsh']=150; P['rel']=-30+30*math.sin(t*12); return P
def gary_head(w=260,h=290):
    s=SS(w,h); cx=w/2; sk=(236,196,166)
    s.ell([cx-100,40,cx+100,280],sk)
    for k in range(7): s.poly_o([(cx-90+k*28,70),(cx-80+k*28,20+(k%2)*18),(cx-62+k*28,74)],(120,84,50),None)
    s.ell([cx-104,30,cx+104,100],(120,84,50),None)
    for sg in(-1,1):
        s.ell([cx+sg*42-24,140,cx+sg*42+24,176],(255,255,255)); s.ell([cx+sg*42-8,150,cx+sg*42+8,170],(30,30,40),None); s.arc([cx+sg*42-26,170,cx+sg*42+26,196],20,160,(170,120,110),4)
        s.ell([cx+sg*66-20,196,cx+sg*66+20,214],(255,150,150),None)
    for k in range(14): x=cx-50+(k*37)%100; y=222+(k*13)%30; s.ell([x-2,y-2,x+2,y+2],(120,100,90),None)
    s.ell([cx-16,212,cx+16,246],(110,40,50))
    return s.out()
CH['gary']=dict(W=500,H=810,sh_y=272,sh_dx=112,hip_y=560,hip_dx=44,ua=110,la=100,aw=46,th=95,sn=95,lw=42,arm=(110,150,220),hand=(236,196,166),hr=26,leg=(110,150,220),foot=(150,90,60),
    head=('gary',gary_head,(0,0,260,290)),neck=(130,272),neck_y=262,torso='pj',col=(110,150,220))
_ot=torso
def torso(s,c,cx,P,t):
    if c['torso']=='pj':
        top=c['neck_y']-10; hy=c['hip_y']; L=P.get('lean',0)*2
        s.rr([cx-115+L,top,cx+115+L,hy+30],38,(110,150,220))
        for j in range(5): s.line([(cx-80+j*40+L,top+10),(cx-80+j*40,hy+20)],(240,240,250),8)
        for k in range(4): s.ell([cx-6+L,top+50+k*60,cx+6+L,top+62+k*60],(250,240,210),None)
        return
    return _ot(s,c,cx,P,t)
def _kclean():
    im=__import__('chars2').krampus().copy(); d=ImageDraw.Draw(im); d.rectangle([0,235,78,320],fill=(0,0,0,0)); d.rectangle([362,235,440,320],fill=(0,0,0,0)); return im
CH['krampus']=dict(pad=360,pady=360,W=520,H=780,sh_y=365,sh_dx=138,hip_y=560,hip_dx=52,ua=125,la=112,aw=46,th=78,sn=78,lw=58,arm=(86,56,40),hand=(58,40,30),hr=36,leg=(86,56,40),foot=(36,26,24),claws=True,
    head=('krampus',lambda:_kclean(),(25,0,415,300)),neck=(195,288),neck_y=300,torso='krampus',col=(86,56,40))
_ot2=torso
def torso(s,c,cx,P,t):
    if c['torso']=='krampus':
        top=c['neck_y']-30; hy=c['hip_y']; L=P.get('lean',0)*2
        s.ell([cx-155+L,top,cx+155+L,hy+30],(86,56,40))
        for j in range(9): x=cx-140+j*35; s.poly_o([(x,hy+10),(x+30,hy+10),(x+15,hy+60)],(86,56,40),None)
        for j in range(7): x=cx-110+j*36+L; y=top+95+abs(j-3)*6; s.ell([x-15,y-12,x+15,y+12],(160,160,176))
        s.poly_o([(cx-30+L,top-10),(cx+30+L,top-10),(cx+28+L,top+110),(cx+L,top+150),(cx-28+L,top+110)],(226,60,80))
        return
    return _ot2(s,c,cx,P,t)
_or=render
def render(key,P,t=0):
    out=_or(key,P,t)
    return out
