import math, random, re, sys, json, subprocess, wave, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from engine import *
from chars2 import *
from art import hut as hutS, shuck as shuckS, kid as kidA, grandma as granA
import sprites6 as SP, intro6 as I6, music_engine as ME, sfx as SX
from bg6 import *
INTRO_END=14.0
SHIFT=260; SAFE_CX=470; SAFE_W=740
def safe_shift(frm):
    # move the whole scene up so feet/action sit above TikTok's bottom caption area
    out=Image.new('RGB',(W,H)); out.paste(frm.crop((0,SHIFT,W,H)),(0,0)); out.paste(frm.crop((0,H-40,W,H)).resize((W,SHIFT)),(0,H-SHIFT)); return out
# ---- registries
I6.ART.update({'reaper':reaper,'silbon':elsilbon,'krampus':krampus,'shuck':lambda:shuckS(0).transpose(Image.FLIP_LEFT_RIGHT),'keys':keys,'static':statictv,'roomba':roomba,'sock':sockg,'hut':lambda:hutS(0),
 'mum':lambda:__import__('chars3').mum(),'chupa':SP.chupacabra,'grandad':lambda:SP.grandad(False),'kappa':SP.kappa,'dad':lambda:SP.dad('cuc'),'collie':lambda:SP.collie().transpose(Image.FLIP_LEFT_RIGHT)})
I6.CARD.update({'chupa':("CHUPACABRA",'EPIC',"POWER 70"),'grandad':("GRANDAD",'UNRANKED',"POWER ???"),'kappa':("KAPPA",'EPIC',"POWER 66"),'dad':("DAD",'UNRANKED',"POWER ???"),'collie':("BORDER COLLIE",'RARE',"POWER 55")})
# ---- sprite drawing
_sc={}
def S_(key,fn,*a):
    k=(key,)+a
    if k not in _sc: _sc[k]=fn(*a)
    return _sc[k]
def put(im,sp,x,gy,s=1.0,rot=0,flip=False,a=1.0,dy=0,sx=1.0,sy=1.0,shadow=True,key=None):
    w=max(2,int(sp.width*s*sx)); h=max(2,int(sp.height*s*sy))
    p=sp.transpose(Image.FLIP_LEFT_RIGHT) if flip else sp
    p=p.resize((w,h),Image.BILINEAR if w*h>500000 else Image.LANCZOS)
    if a<1: p=p.copy(); p.putalpha(p.getchannel('A').point(lambda v:int(v*a)))
    if shadow:
        g=Image.new('RGBA',(int(w*0.9),60),(0,0,0,0)); ImageDraw.Draw(g).ellipse([0,10,int(w*0.9),50],fill=(0,0,0,90)); g=g.filter(ImageFilter.GaussianBlur(8)); im.alpha_composite(g,(int(x-g.width/2),int(gy-30)))
    if rot:
        th=math.radians(rot); p=p.rotate(rot,expand=True,resample=Image.BICUBIC); cx=x-(h/2)*math.sin(th); cy=gy+dy-(h/2)*math.cos(th)
        im.alpha_composite(p,(int(cx-p.width/2),int(cy-p.height/2)))
    else: im.alpha_composite(p,(int(x-p.width/2),int(gy+dy-p.height)))
    return p
def clip_above(im,fn,y):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); fn(lay); lay=lay.crop((0,0,W,int(y))); im.alpha_composite(lay,(0,0))
def eyeglow(im,x,y,s=1.0,col=(255,40,30)):
    g=S_('eg',glow_img,300,col,22,255); k=int(300*s); im.alpha_composite(g.resize((k,k)),(int(x-k/2),int(y-k/2)))
def bubble_sweat(im,x,y,t,n=3):
    d=ImageDraw.Draw(im,'RGBA')
    for i in range(n):
        p=((t*1.4+i*0.33)%1); px=x+(i-1)*50; py=y+p*110; d.ellipse([px-8,py-12,px+8,py+12],fill=(150,210,255,int(230*(1-p))))
def stars_burst(im,x,y,e,n=8,col=(255,230,80)):
    d=ImageDraw.Draw(im,'RGBA')
    for i in range(n):
        a=i*6.283/n+0.4; r=40+260*e; px=x+math.cos(a)*r; py=y+math.sin(a)*r; s=26*(1-e*0.6)
        d.polygon([(px,py-s),(px+s*.3,py-s*.3),(px+s,py),(px+s*.3,py+s*.3),(px,py+s),(px-s*.3,py+s*.3),(px-s,py),(px-s*.3,py-s*.3)],fill=col+(int(255*(1-e)),))
def bunting(im,y=260,t=0):
    d=ImageDraw.Draw(im,'RGBA'); cols=[(255,80,120),(255,220,60),(80,200,255),(150,255,120)]
    pts=[(x,y+60*math.sin(x/W*3.14)+8*math.sin(t*3+x/90)) for x in range(-20,W+60,40)]; d.line(pts,fill=(40,30,40,255),width=5)
    for i,(x,yy) in enumerate(pts[::2]): d.polygon([(x-26,yy),(x+26,yy),(x,yy+60)],fill=cols[i%4]+(255,),outline=(30,20,30,255))
def confetti(im,t,n=70,seed=7):
    d=ImageDraw.Draw(im,'RGBA'); r=random.Random(seed)
    for i in range(n):
        x=(r.uniform(0,W)+math.sin(t*2+i)*30)%W; y=((r.uniform(0,H)+t*(160+i*3))%H); c=[(255,80,80),(255,220,60),(80,200,255),(150,255,120),(255,120,220)][i%5]; d.rectangle([x,y,x+14,y+8],fill=c+(255,))
def kf(t,pts):
    if t<=pts[0][0]: return pts[0][1]
    for (a,va),(b,vb) in zip(pts,pts[1:]):
        if t<=b: return lerp(va,vb,sm(clamp((t-a)/(b-a))))
    return pts[-1][1]
# ---- captions
CEN=[(r'fucking','F***ING'),(r'fuck','F***'),(r'shit','SH*T'),(r'bastard','BA$TARD'),(r'\bass\b','A$$')]
def censor(t):
    for a,b in CEN: t=re.sub(a,b,t,flags=re.I)
    return t
def words(t): return len(re.findall(r"[A-Za-z0-9'$*]+",t))
def dur_of(t): return clamp(0.30*words(t)+1.0,2.2,5.6)
def mark(text,Y,R):
    out=[]
    for w in censor(text).upper().split(' '):
        core=re.sub(r"[^A-Z0-9'$*]","",w)
        out.append(('*' if core in Y else '^' if core in R else '')+w)
    return ' '.join(out)
def chunks(t):
    ws=t.split(' ')
    if len(ws)<=7: return [t]
    sents=re.split(r'(?<=[.!?:])\s+',t)
    if len(sents)>1:
        best=min(range(1,len(sents)),key=lambda i:abs(len(' '.join(sents[:i]).split())-len(ws)/2)); return [' '.join(sents[:best]),' '.join(sents[best:])]
    PRE={'with','and','out','into','behind','but','then','to','for','who','where','because','which','in','on'}
    lo,hi=max(2,len(ws)//3),min(len(ws)-2,(2*len(ws))//3+1); cand=[i for i in range(lo,hi+1)]
    def sc(i): return (0 if ws[i-1].endswith(',') else 1 if ws[i].lower() in PRE else 2, abs(i-len(ws)/2))
    h=min(cand,key=sc); return [' '.join(ws[:h]),' '.join(ws[h:])]
class Story:
    def __init__(s,cfg,lines,scene,sfx,seed,Y,R,title,overlay=None):
        s.overlay=overlay; s.cap_y=1190; s.cfg=cfg; s.lines=lines; s.scene=scene; s.sfx=sfx; s.seed=seed; s.Y=set(Y); s.R=set(R); s.title=title
        s.mood=[m for m,_ in lines]; s.text=[t for _,t in lines]
        s.D=[dur_of(t) for t in s.text]; s.L=[]; c=INTRO_END
        for d in s.D: s.L.append(c); c+=d
        s.END=c+1.4
        I6.set_cfg(cfg)
    def line_at(s,t):
        for i in range(len(s.L)-1,-1,-1):
            if t>=s.L[i]: return i
        return 0
    def frame(s,i):
        t=i/30.0
        if I6.CFG is not s.cfg: I6.set_cfg(s.cfg)
        if t<INTRO_END:
            frm=I6.intro_frame(t)
            if not s.cfg.get('no_rfx'):
                import rar as RR
                if 5.2<=t<7.9: frm=RR.rarity_fx(frm,I6.CARD[s.cfg['hk']][1],t-5.2,seed=3)
                elif 10.2<=t<12.0: frm=RR.rarity_fx(frm,I6.CARD[s.cfg['sk']][1],t-10.2,seed=5)
        else:
            li=s.line_at(t); lt=t-s.L[li]; frm=s.scene(li,lt,s.D[li],t,s)
            if t<s.END-1.4:
                ch=chunks(s.text[li]); ci=min(len(ch)-1,int(lt/(s.D[li]/len(ch)))); st=ci*s.D[li]/len(ch)
                pass
            frm=safe_shift(frm)
            if s.overlay: s.overlay(li,lt,s.D[li],t,frm)
            if t<s.END-1.4: caption(frm,mark(ch[ci],s.Y,s.R),lt-st,y=s.cap_y,size=64,cx=SAFE_CX,maxw=SAFE_W)
        if 13.6<=t<INTRO_END+0.0 and False: pass
        if INTRO_END<=t<INTRO_END+0.2: frm=flash(frm,1-(t-INTRO_END)/0.2)
        elif INTRO_END-0.2<=t<INTRO_END: frm=flash(frm,(t-(INTRO_END-0.2))/0.2)
        out=grain(vignette(frm,0.5),5,i)
        if t>=s.END-1.2: out=Image.blend(out.convert('RGB'),Image.new('RGB',out.size,(0,0,0)),min(1,(t-(s.END-1.2))/1.2))
        return out
    # ---- audio
    def music(s):
        tl=[(0.0,'whimsical')];
        # intro moods
        tl+= [(1.8,'tense'),(5.2,'fight'),(8.1,'tense'),(10.2,'whimsical'),(12.0,'fight'),(INTRO_END-0.3,s.mood[0])]
        last=s.mood[0]
        for i in range(1,len(s.mood)):
            if s.mood[i]!=last: tl.append((s.L[i]-0.2,s.mood[i])); last=s.mood[i]
        return ME.gen(tl,s.END+1,seed=s.seed)
    def audio(s,name):
        sr=44100; N=int(s.END*sr); S=np.zeros(N+sr)
        def P(snd,t0,g=1.0): SX.place(S,np.asarray(snd,dtype=float),t0,g)
        # intro sfx
        P(SX.whoosh(0.9,1),0.0,0.8); P(SX.riser(1.8,2),0.2,0.6); P(SX.boom(1.4,3),1.8,0.9); P(SX.whoosh(0.8,4),1.8,0.6)
        P(SX.boom(1.4,5),5.2,1.1); P(SX.shimmer(1.4,3),5.3,0.7); P(SX.whoosh(0.8,6),8.1,0.7)
        P(SX.boom(1.4,7),10.2,1.0); P(SX.shimmer(1.4,4),10.3,0.7); P(SX.riser(1.6,8),11.0,0.7); P(SX.boom(1.8,9),12.0,1.1); P(SX.crack(3),12.0,0.7); P(SX.whoosh(0.5,9),13.6,0.8)
        if not s.cfg.get('no_rfx'):
            import rar as RR
            for land,key in ((5.2,'hk'),(10.2,'sk')):
                for nm,off,gg in RR.RSFX[I6.CARD[s.cfg[key]][1]]: P(SFXMAP[nm],land+off,gg)
        for li,off,nm,g in s.sfx:
            t0=s.L[li]+off; f=SFXMAP[nm]; P(f,t0,g)
        mus=s.music(); mus=np.tanh(mus*0.9); n=min(len(mus),len(S)); 
        ro=float(np.sqrt((mus**2).mean())); 
        bed=np.zeros(N+sr); bed[:n]+=mus[:n]*0.30/max(ro,1e-6)*0.17; bed+=S[:len(bed)]*0.8
        bed=bed[:N]; bed=bed/np.abs(bed).max()*0.9; bed[-sr:]*=np.linspace(1,0,sr)
        w=wave.open(name+'_raw.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(bed,-1,1)*32767).astype(np.int16).tobytes()); w.close()
        subprocess.run(f'ffmpeg -nostdin -y -loglevel error -i {name}_raw.wav -af "acompressor=threshold=0.08:ratio=8:attack=3:release=100:makeup=4,alimiter=limit=0.7,loudnorm=I=-14:TP=-2:LRA=7,volume=0.85,volume=1.7,alimiter=limit=0.8:level=false" {name}.wav',shell=True)
def _bell(f=2400,d=1.4): t=np.arange(int(d*44100))/44100; return (np.sin(2*np.pi*f*t)*0.5+np.sin(2*np.pi*f*1.5*t)*0.25)*np.exp(-t*3.2)
def _womp(d=1.0):
    n=int(d*44100); t=np.arange(n)/44100; f=300-150*t/d+8*np.sin(2*np.pi*7*t); ph=2*np.pi*np.cumsum(f)/44100
    return (np.sign(np.sin(ph))*0.25+np.sin(ph)*0.4)*np.minimum(1,t/0.03)*np.exp(-t*1.6)
def _beep(f=1500,d=0.12): t=np.arange(int(d*44100))/44100; return np.sin(2*np.pi*f*t)*np.minimum(1,t/0.005)*np.minimum(1,(d-t)/0.02)*0.4
def _pop(): t=np.arange(int(0.12*44100))/44100; f=300+1500*t; return np.sin(2*np.pi*np.cumsum(f)/44100)*np.exp(-t*30)*0.6
def _splash(): 
    n=int(0.9*44100); t=np.arange(n)/44100; r=np.random.RandomState(1).randn(n); return np.convolve(r,np.ones(40)/40,'same')*np.exp(-t*5)*2.0
def _growl(d=1.4):
    n=int(d*44100); t=np.arange(n)/44100; f=70+10*np.sin(2*np.pi*9*t); ph=2*np.pi*np.cumsum(f)/44100; return (np.sign(np.sin(ph))*0.3+np.sin(ph)*0.5)*np.minimum(1,t/0.1)*np.minimum(1,(d-t)/0.2)
def _bark(): 
    n=int(0.2*44100); t=np.arange(n)/44100; f=420-500*t; ph=2*np.pi*np.cumsum(f)/44100; return (np.sin(ph)+0.4*np.sin(2*ph))*np.exp(-t*14)*0.7
def _clink(): t=np.arange(int(0.5*44100))/44100; return (np.sin(2*np.pi*3100*t)+0.6*np.sin(2*np.pi*4700*t))*np.exp(-t*14)*0.4
def _sizzle(d=1.8):
    n=int(d*44100); t=np.arange(n)/44100; r=np.diff(np.random.RandomState(3).randn(n),prepend=0); return r*np.minimum(1,t/0.2)*np.minimum(1,(d-t)/0.4)*0.25
def _ring(d=1.8): t=np.arange(int(d*44100))/44100; return np.sin(2*np.pi*3200*t)*np.minimum(1,t/0.3)*np.exp(-t*1.2)*0.25
def _siren(d=1.6):
    t=np.arange(int(d*44100))/44100; f=np.where((t*3)%1<0.5,760,1010); ph=2*np.pi*np.cumsum(f)/44100; return (np.sign(np.sin(ph))*0.18+np.sin(ph)*0.25)*np.minimum(1,t/0.05)*np.minimum(1,(d-t)/0.1)
def _glitchs(d=0.6):
    r=np.random.RandomState(5); n=int(d*44100); x=r.randn(n); x=np.repeat(x[::40],40)[:n]; return x*0.35*np.minimum(1,(d-np.arange(n)/44100)/0.05)
SFXMAP={'siren':_siren(),'glitchs':_glitchs(),'ring':_ring(),'whoosh':SX.whoosh(0.6,11),'whoosh2':SX.whoosh(1.0,12),'boom':SX.boom(1.4,13),'boomS':SX.boom(0.7,14),'crack':SX.crack(15),'riser':SX.riser(1.6,16),'shimmer':SX.shimmer(1.4,17),'rumble':SX.rumble(2.0,18),'heart':SX.heartbeat(19),'clap':SX.clap(20),
 'bell':_bell(),'womp':_womp(),'beep':_beep(),'pop':_pop(),'splash':_splash(),'growl':_growl(),'bark':_bark(),'clink':_clink(),'sizzle':_sizzle()}
def render(story,a,b,tag):
    p=subprocess.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',f'{tag}_{a:05d}.mp4'],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(story.frame(i).resize((720,1280),Image.LANCZOS).tobytes())
    p.stdin.close(); p.wait()
def sheet(story,ts,fn,cols=11):
    ims=[story.frame(int(t*30)).resize((270,480)) for t in ts]; rows=(len(ims)+cols-1)//cols; sh=Image.new('RGB',(270*cols,480*rows))
    for i,im in enumerate(ims): sh.paste(im,((i%cols)*270,(i//cols)*480))
    sh.save(fn,quality=85)
def TNT(im,col,a): return tint(im.convert('RGB'),col,a).convert('RGBA')
def you(im,x,gy,s,t,e='calm',dy=0,rot=0,label=False,a=1.0):
    p=put(im,S_('kid'+e,kidA,e),x,gy,s,dy=dy,rot=rot,a=a)
    if label:
        d=ImageDraw.Draw(im,'RGBA'); ty=gy+dy-p.height-70+8*math.sin(t*5)
        d.rounded_rectangle([x-70,ty-36,x+70,ty+30],18,fill=(255,214,60,255),outline=(0,0,0,255),width=6); d.text((x,ty-3),"YOU",font=font(44),fill=(20,10,30),anchor='mm')
        d.polygon([(x-18,ty+30),(x+18,ty+30),(x,ty+54)],fill=(255,214,60,255),outline=(0,0,0,255))
def window_kid(im,t,rect=(110,1110,210,1220)):
    x0,y0,x1,y1=rect; sp=S_('kidc',kidA,'calm'); k=(x1-x0)*1.1/sp.width; p=sp.resize((int(sp.width*k),int(sp.height*k)),Image.LANCZOS)
    lay=Image.new('RGBA',(x1-x0,y1-y0),(0,0,0,0)); lay.alpha_composite(p,(int((x1-x0-p.width)/2),int(18+3*math.sin(t*2)))); im.alpha_composite(lay,(x0,y0))
    ImageDraw.Draw(im).line([((x0+x1)//2,y0),((x0+x1)//2,y1)],fill=(20,14,20),width=4)
def kid_hook(table):
    def f(im,li,lt,t):
        v=table.get(li)
        if v is None: return
        if v=='win': window_kid(im,t); return
        x,gy,s,e=v; you(im,x,gy,s,t,e=e,dy=-abs(math.sin(t*14))*5 if e=='scared' else 0)
    return f
