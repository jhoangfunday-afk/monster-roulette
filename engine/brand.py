from gen6 import *
from fx6 import halo
from story import draw_shuck
from art import hut as hutS
def fit(sp,h): k=h/sp.height; return sp.resize((int(sp.width*k),int(h)),Image.LANCZOS)
def stars(im,n,seed):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for _ in range(n): x=r.uniform(0,im.width); y=r.uniform(0,im.height); s=r.uniform(1,3); d.ellipse([x-s,y-s,x+s,y+s],fill=(255,255,255,int(r.uniform(80,220))))
# ---------- banner 2560x1440, safe area 1546x423 centred
BW,BH=2560,1440
b=Image.new('RGBA',(BW,BH)); b.paste(vgrad(BW,BH,(14,8,30),(60,20,60)),(0,0)); stars(b,260,3)
m=Image.new('L',(BW,BH),0); ImageDraw.Draw(m).polygon([(0,0),(BW/2+90,0),(BW/2-90,BH),(0,BH)],fill=255)
red=Image.new('RGBA',(BW,BH),(150,20,40,110)); blue=Image.new('RGBA',(BW,BH),(30,70,170,110))
b.alpha_composite(blue); b.paste(Image.alpha_composite(b,red),(0,0),m)
halo(b,BW//2,BH//2,520,(255,200,120),70)
foot=935
# outer characters (seen on desktop/TV only)
for sp,h,x in [(krampus(),640,330),(SP.chupacabra(),480,150),(SP.kappa(),440,2420),(__import__('chars3').mum(),600,2220)]:
    p=fit(sp,h); b.alpha_composite(p,(int(x-p.width/2),int(foot+180-p.height)))
# inner characters inside the safe band (x 507..2053, y 508..931)
for sp,h,x in [(elsilbon(),420,720),(reaper(),400,580),(SP.grandad(False),390,1990),(SP.dad('cuc'),400,1840)]:
    p=fit(sp,h); b.alpha_composite(p,(int(x-p.width/2),int(foot-p.height)))
d=ImageDraw.Draw(b)
pts=[(BW/2+90,0)]; r=random.Random(5)
for i in range(1,12): f=i/12; pts.append((lerp(BW/2+90,BW/2-90,f)+r.uniform(-40,40),f*BH))
pts.append((BW/2-90,BH)); d.line(pts,fill=(255,255,255),width=12); d.line(pts,fill=(150,200,255),width=4)
d.rounded_rectangle([BW/2-500,560,BW/2+500,710],40,fill=(255,214,60),outline=(0,0,0),width=12)
d.text((BW/2,637),"MONSTER ROULETTE",font=font(88),fill=(20,10,30),anchor='mm')
d.text((BW/2,785),"SPIN THE WHEEL",font=font(74),fill=(255,255,255),anchor='mm',stroke_width=10,stroke_fill=(0,0,0))
d.text((BW/2,870),"WHO SAVES THE KID?",font=font(52),fill=(255,90,90),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
b.convert('RGB').save('Monster Roulette Banner.png')
# ---------- profile picture 800x800
P=800; p=Image.new('RGBA',(P,P)); p.paste(vgrad(P,P,(20,10,40),(110,20,50)),(0,0)); stars(p,60,7)
halo(p,P//2,P//2,330,(255,90,90),110)
dd=ImageDraw.Draw(p)
for k in range(24):
    a0=k*15; dd.pieslice([40,40,P-40,P-40],a0,a0+15,fill=[(200,30,40),(20,16,24)][k%2]+(255,))
    if k%6==0: dd.pieslice([40,40,P-40,P-40],a0,a0+15,fill=(255,214,60,255))
dd.ellipse([100,100,P-100,P-100],fill=(30,12,40,255)); halo(p,P//2,P//2,280,(255,90,90),110); stars(p,0,1)
rp=fit(reaper(),820); p.alpha_composite(rp,(int(P/2-rp.width/2),130))
for sg in(-1,1): halo(p,P//2+sg*0,0,1,(0,0,0),0)

mk=Image.new('L',(P,P),0); ImageDraw.Draw(mk).ellipse([0,0,P,P],fill=255)
p.convert('RGB').save('Monster Roulette Profile Picture.png')
pv=p.copy(); out=Image.new('RGBA',(P,P),(255,255,255,255)); out.paste(pv,(0,0),mk); out.convert('RGB').resize((300,300)).save('pfp_preview.png')
pv=b.convert('RGB').resize((1280,720)); ImageDraw.Draw(pv).rectangle([253,254,1027,466],outline=(0,255,0),width=2); pv.save('banner_preview.png')
