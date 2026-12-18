"""Rarity reveal effects: stronger the rarer. rarity_fx(frm, rarity, u) where u = seconds since the card landed."""
import math, random, numpy as np
from PIL import Image, ImageDraw
from engine import W,H,font,flash,chroma,glitch,cam,clamp,sm,rays_fx,impact_frame,sparks
LEVEL={'COMMON':0,'RARE':1,'EPIC':2,'LEGENDARY':3,'MYTHIC':4,'GODLY':5,'UNRANKED':-1}
COL={'COMMON':(170,170,180),'RARE':(80,160,255),'EPIC':(180,90,255),'LEGENDARY':(255,200,40),'MYTHIC':(255,40,60),'GODLY':(255,255,255)}
DUR=[0.6,1.0,1.4,1.8,2.0,2.4]
GUESS=["GODLY?","COMMON?","MYTHIC??","SHINY?","404","LEGENDARY?","???"]
def _rings(d,cx,cy,u,col,n,maxr,w):
    for q in range(n):
        e=u*1.6-q*0.18
        if 0<e<1: d.ellipse([cx-maxr*e,cy-maxr*e,cx+maxr*e,cy+maxr*e],outline=col+(int(230*(1-e)),),width=w)
def _bolt(d,x0,y0,x1,y1,seed,col,w):
    r=random.Random(seed); pts=[(x0,y0)]
    for i in range(1,8): f=i/8; pts.append((x0+(x1-x0)*f+r.uniform(-50,50),y0+(y1-y0)*f+r.uniform(-50,50)))
    pts.append((x1,y1)); d.line(pts,fill=col+(255,),width=w); d.line(pts,fill=(255,255,255,255),width=max(2,w//3))
def label(frm,rar,u,cy,lab_y=None):
    L=LEVEL[rar]; d=ImageDraw.Draw(frm); sz=[44,54,66,80,92,110][L]; s=1.0+0.5*max(0,1-u/0.2); col=COL[rar]
    if rar=='GODLY': col=tuple(int(127+127*math.sin(u*8+k*2)) for k in range(3))
    txt=rar+("!" * max(0,L-1))
    d.text((W/2,lab_y if lab_y is not None else cy+420),txt,font=font(int(sz*s)),fill=col,anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
def unranked_fx(frm,u,cx,cy):
    frm=frm.convert('RGBA'); frm=frm.rotate(4*math.sin(u*3),resample=Image.BICUBIC,fillcolor=(10,8,24)); d=ImageDraw.Draw(frm,'RGBA'); r=random.Random(3)
    for i in range(24):
        x=(r.uniform(0,W)+math.sin(u*2+i)*40)%W; y=(r.uniform(-200,H)+u*(200+i*12))%H; s=int(r.uniform(40,100)); c=[(255,214,60),(120,220,255),(255,140,220),(160,255,140)][i%4]
        d.text((x,y),"?",font=font(s),fill=c+(230,),anchor='mm',stroke_width=5,stroke_fill=(0,0,0))
    lab=GUESS[int(u*7)%len(GUESS)] if u<1.4 else "UNRANKED"; col=(255,255,255) if u<1.4 else (255,90,160)
    d.rounded_rectangle([W/2-280,cy+370,W/2+280,cy+470],30,fill=(140,70,200,240),outline=col,width=6); d.text((W/2,cy+420),lab,font=font(60),fill=col,anchor='mm',stroke_width=6,stroke_fill=(0,0,0))
    frm=frm.convert('RGB')
    if 1.4<=u<1.5: frm=flash(frm,0.5,(255,180,230))
    return frm
def rarity_fx(frm,rar,u,cx=W/2,cy=980,seed=1,lab_y=None):
    if u<0: return frm
    if rar=='UNRANKED': return unranked_fx(frm,u,cx,cy) if u<2.4 else frm
    L=LEVEL[rar]; col=COL[rar]
    if u>DUR[L]+0.6: label(frm,rar,9,cy,lab_y); return frm
    frm=frm.convert('RGBA')
    # light rays (epic+)
    if L>=2:
        a=int([0,0,30,55,70,90][L]*max(0,1-u/(DUR[L]+0.6)))
        rc=col if rar!='GODLY' else tuple(int(127+127*math.sin(u*6+k*2)) for k in range(3))
        rays_fx(frm,cx,cy,a=a,n=[0,0,12,16,20,28][L],seed=int(u*(8 if L==5 else 2))+seed,col=rc)
    d=ImageDraw.Draw(frm,'RGBA')
    _rings(d,cx,cy,u,col if rar!='GODLY' else (255,255,255),[1,2,3,4,5,7][L],[260,380,520,700,850,1100][L],[5,6,8,10,12,14][L])
    if L>=4:
        for k in range(L*2):
            if int(u*14+k)%3==0:
                a=k*6.283/(L*2)+u; _bolt(d,cx,cy,cx+math.cos(a)*700,cy+math.sin(a)*900,int(u*20)+k,col if L==4 else (180,220,255),8+L)
    if L==5:
        r=random.Random(7)
        for k in range(10):
            a=r.uniform(0,6.28); x=cx; y=cy; pts=[(x,y)]
            for s in range(5): x+=math.cos(a+r.uniform(-.5,.5))*r.uniform(60,140); y+=math.sin(a+r.uniform(-.5,.5))*r.uniform(60,140); pts.append((x,y))
            d.line(pts,fill=(255,255,255,int(255*min(1,u*3))),width=6)
    frm=frm.convert('RGB')
    if L>=1: frm=sparks(frm,cx,cy,clamp(u/DUR[L]),seed=seed,col=col if L<5 else (255,240,200),n=[0,14,26,40,55,80][L])
    fl=[0.15,0.2,0.3,0.55,0.7,0.95][L]*max(0,1-u/[0.15,0.2,0.25,0.35,0.4,0.6][L])
    if fl>0: frm=flash(frm,fl,(255,255,255) if L<4 else (255,220,220) if L==4 else (255,255,255))
    if L>=4 and u<0.07: frm=impact_frame(frm,int(cx),int(cy),seed)
    if L>=3: frm=chroma(frm,int([0,0,0,6,12,20][L]*max(0,1-u/1.0)))
    if L==5 and int(u*12)%3==0 and u<1.6: frm=glitch(frm,40,int(u*50))
    if L==5: frm=Image.blend(frm,Image.new('RGB',(W,H),tuple(int(127+127*math.sin(u*5+k*2)) for k in range(3))),0.12*max(0,1-u/2.4))
    sh=[0,0,14,30,45,70][L]*max(0,1-u/0.8)
    if sh>1: frm=cam(Image.fromarray(np.asarray(frm)).convert('RGBA'),0,1,1.0,1.0,0.5,0.5,shake=sh,sd=int(u*60)+seed)
    label(frm,rar,u,cy,lab_y)
    return frm
RSFX={'COMMON':[('pop',0,.5)],'RARE':[('pop',0,.6),('shimmer',0.05,.5)],'EPIC':[('boomS',0,.8),('shimmer',0.05,.7)],
 'LEGENDARY':[('boom',0,1.0),('shimmer',0.05,.9),('bell',0.2,.6)],'MYTHIC':[('riser',-1.0,.6),('crack',0,1.0),('boom',0,1.2),('shimmer',0.1,.9)],
 'GODLY':[('riser',-1.4,.8),('crack',0,1.2),('boom',0,1.4),('boom',0.3,1.0),('shimmer',0.05,1.0),('bell',0.3,.8),('ring',0.2,.5)],
 'UNRANKED':[('womp',-0.6,.8),('pop',0,1.0),('beep',0.18,.5),('pop',0.36,.5),('beep',0.54,.5),('pop',0.72,.5),('shimmer',1.4,.8),('bell',1.4,.5)]}
