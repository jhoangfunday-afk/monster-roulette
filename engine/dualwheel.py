"""Dual wheel intro: blue SAVIOUR wheel on top, red NIGHTMARE wheel below, VS divider (learned from the reference videos)."""
import math, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from engine import W,H,clamp,sm,lerp,flash,chroma,glitch
from art import vgrad, glow as glow_img
ANTON=__import__('os').path.join(__import__('os').path.dirname(__file__),'..','fonts','Anton-Regular.ttf')
from PIL import ImageFont
_f={}
def A(sz):
    if sz not in _f: _f[sz]=ImageFont.truetype(ANTON,int(sz))
    return _f[sz]
CW,CH=184,265
MID=835; BCY=590; RCY=1160; BLAB=470; RLAB=1115
def card(art,name,num,tint,rar_col):
    c=Image.new('RGBA',(CW,CH),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle([0,0,CW-1,CH-1],22,fill=(18,16,28,255),outline=tint+(255,),width=4)
    g=vgrad(CW-16,CH-70,(40,36,60),(14,12,22)); m=Image.new('L',(CW-16,CH-70),0); ImageDraw.Draw(m).rounded_rectangle([0,0,CW-17,CH-71],16,fill=255); c.paste(g,(8,8),m)
    gl=glow_img(220,rar_col,30,90).resize((CW,CW)); c.alpha_composite(gl,(0,20))
    k=min((CW-30)/art.width,(CH-90)/art.height); p=art.resize((max(1,int(art.width*k)),max(1,int(art.height*k))),Image.LANCZOS)
    c.alpha_composite(p,(int(CW/2-p.width/2),int(CH-66-p.height)))
    d.rectangle([8,CH-60,CW-8,CH-10],fill=(10,8,16,255)); d.text((CW/2,CH-35),name,font=A(19 if len(name)<12 else 15),fill=(235,235,245),anchor='mm')
    d.text((CW/2,22),f"{num:02d}",font=A(18),fill=(200,200,215),anchor='mm')
    return c
def strip_frame(im,cards,pos,cy,tint,sel=None,dim=0.0):
    """horizontal arched row; pos = float index at the centre"""
    n=len(cards)
    for off in sorted(range(-4,5),key=lambda o:-abs(o)):
        i=int(math.floor(pos))+off; frac=pos-math.floor(pos); dx=(off-frac)
        if abs(dx)>4.2: continue
        c=cards[i%n]; s=1.0-0.12*abs(dx); x=W/2+dx*200*(1-0.05*abs(dx)); y=cy+20*abs(dx)**1.3
        p=c.resize((int(CW*s),int(CH*s)),Image.BILINEAR)
        a=1.0-0.18*abs(dx)
        if sel is not None and (i%n)!=sel: a*=(1-0.75*dim)
        if a<1: p.putalpha(p.getchannel('A').point(lambda v,a=a:int(v*a)))
        if abs(dx)>0.6: p=p.filter(ImageFilter.GaussianBlur(0.8*abs(dx)))
        im.alpha_composite(p,(int(x-p.width/2),int(y-p.height/2)))
def bracket(d,cx,cy,col,pulse=0):
    w,h=CW*0.62+6+pulse,CH*0.62+6+pulse
    d.rectangle([cx-w,cy-h*0.82,cx+w,cy+h*0.82],outline=col+(255,),width=5)
    d.polygon([(cx-14,cy-h*0.82-26),(cx+14,cy-h*0.82-26),(cx,cy-h*0.82-6)],fill=col+(255,))
    d.polygon([(cx-14,cy+h*0.82+26),(cx+14,cy+h*0.82+26),(cx,cy+h*0.82+6)],fill=col+(255,))
def header(d,cx,y,small,big,col):
    d.text((cx,y),small,font=A(30),fill=(225,225,235),anchor='mm')
    d.text((cx,y+56),big,font=A(74),fill=col,anchor='mm',stroke_width=3,stroke_fill=(255,255,255))
    for sg in(-1,1):
        x=cx+sg*(len(big)*25+40); d.polygon([(x-18,y+40),(x+18,y+40),(x+18,y+70),(x,y+86),(x-18,y+70)],outline=(225,225,235),width=4)
def spin_pos(t,t0,t1,start,target,turns=14):
    """ease-out spin from start to target index over [t0,t1]"""
    if t<=t0: return start
    u=clamp((t-t0)/(t1-t0)); e=1-(1-u)**3; total=(target-start)+turns
    return start+total*e
def spin_pos_n(t,t0,t1,target,n,laps=2):
    if t<=t0: return 0.0
    u=clamp((t-t0)/(t1-t0)); e=1-(1-u)**3; return (target+n*laps)*e
def stars(im,seed,n=90):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for _ in range(n): x=r.uniform(0,W); y=r.uniform(0,H); s=r.uniform(1,2.5); d.ellipse([x-s,y-s,x+s,y+s],fill=(255,255,255,int(r.uniform(60,180))))
_bg={}
def background():
    if 'b' not in _bg:
        top=vgrad(W,MID,(6,16,52),(20,50,120)); bot=vgrad(W,H-MID,(110,10,24),(30,4,8))
        im=Image.new('RGBA',(W,H)); im.paste(top,(0,0)); im.paste(bot,(0,MID)); stars(im,3)
        d=ImageDraw.Draw(im,'RGBA')
        for cy,col in ((BCY,(120,170,255)),(RCY,(255,90,90))):
            for r in (300,420,560): d.ellipse([W/2-r,cy-r*0.6,W/2+r,cy+r*0.6],outline=col+(40,),width=2)
        _bg['b']=im
    return _bg['b'].copy()
def frame(t,blue_cards,red_cards,blue_t,red_t,blue_land,red_land,blue_name,red_name,cap=None,event=None):
    """blue_land/red_land: (t0,t1) spin windows; blue_t/red_t: target indices"""
    im=background()
    rp=spin_pos_n(t,red_land[0],red_land[1],red_t,len(red_cards)); bp=spin_pos_n(t,blue_land[0],blue_land[1],blue_t,len(blue_cards))
    rd=clamp((t-red_land[1])/0.4); bd=clamp((t-blue_land[1])/0.4)
    strip_frame(im,blue_cards,bp,BCY,(90,150,255),sel=blue_t%len(blue_cards),dim=bd)
    strip_frame(im,red_cards,rp,RCY,(255,80,80),sel=red_t%len(red_cards),dim=rd)
    d=ImageDraw.Draw(im,'RGBA')
    header(d,W/2,300,"THE BLUE WHEEL","SAVIOUR",(120,190,255)); header(d,W/2,MID+85,"THE RED WHEEL","NIGHTMARE",(255,70,70))
    pb=6*math.sin(t*10)*bd; pr=6*math.sin(t*10)*rd
    bracket(d,W/2,BCY,(90,150,255),pb); bracket(d,W/2,RCY,(255,80,80),pr)
    d.line([(0,MID),(W,MID)],fill=(255,255,255,200),width=4); d.line([(0,MID),(W/2,MID)],fill=(120,170,255,255),width=4); d.line([(W/2,MID),(W,MID)],fill=(255,90,90,255),width=4)
    d.ellipse([W/2-62,MID-62,W/2+62,MID+62],fill=(10,10,24,255),outline=(255,255,255,255),width=6); d.text((W/2,MID+2),"VS",font=A(62),fill=(255,255,255),anchor='mm')
    if t>red_land[1]: d.text((W/2,RCY+170),red_name,font=A(56),fill=(255,90,90),anchor='mm',stroke_width=2,stroke_fill=(60,0,0))
    if t>blue_land[1]: d.text((W/2,MID-76),blue_name,font=A(56),fill=(130,200,255),anchor='mm',stroke_width=2,stroke_fill=(0,20,60))
    frm=im.convert('RGB')
    for tl in (red_land[1],blue_land[1]):
        e=t-tl
        if 0<=e<0.12: frm=flash(frm,0.6*(1-e/0.12))
    return frm
