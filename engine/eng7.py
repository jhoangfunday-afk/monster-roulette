"""Engine v7: reference-style shots + Anton chunk captions + dual-wheel intro + shot-change whip cuts."""
import math, random, subprocess, wave, numpy as np
from PIL import Image, ImageDraw, ImageFilter
import gen6
from gen6 import W,H,clamp,sm,lerp,flash,chroma,grain,vignette,safe_shift,SFXMAP,dur_of
from shots import chunk_words, anton_caption
import music_engine as ME, sfx as SX
def _tick(): t=np.arange(int(0.03*44100))/44100; return np.sin(2*np.pi*2600*t)*np.exp(-t*160)*0.6
SFXMAP['tick']=_tick()
def whip(frm,k):
    """horizontal smear for a quick cut"""
    if k<=0: return frm
    sm_=frm.resize((max(8,int(W/(1+18*k))),H),Image.BILINEAR).resize((W,H),Image.BILINEAR)
    return Image.blend(frm,sm_,min(1,k*1.2))
class S7:
    def __init__(s,lines,shots,scene,overlay,sfx,intro,IL,seed,Y=(),R=(),B=(),minD={},capfn=None,intro_caps=(),fade=1.2):
        s.lines=lines; s.shots=shots; s.scene=scene; s.overlay=overlay; s.sfx=sfx; s.intro=intro; s.IL=IL; s.seed=seed
        s.Y=set(Y); s.R=set(R); s.B=set(B); s.intro_caps=intro_caps; s.fade=fade
        s.D=[max(dur_of(t),minD.get(i,0)) for i,(m,t) in enumerate(lines)]
        s.L=[]; c=IL
        for d in s.D: s.L.append(c); c+=d
        s.END=c+1.4
    def line_at(s,t):
        for i in range(len(s.L)-1,-1,-1):
            if t>=s.L[i]: return i
        return 0
    def frame(s,i):
        t=i/30.0
        if t<s.IL:
            frm=s.intro(t)
            for a,b,txt in s.intro_caps:
                if a<=t<b:
                    ch=chunk_words(txt,4); k=min(len(ch)-1,int((t-a)/((b-a)/len(ch)))); anton_caption(frm,ch[k],t-a-k*(b-a)/len(ch),s.Y,s.R,s.B,y=1420,size=74)
            if s.IL-0.15<=t: frm=flash(frm,(t-(s.IL-0.15))/0.15)
        else:
            li=s.line_at(t); lt=t-s.L[li]; ld=s.D[li]
            res=s.scene(li,lt,ld,t)
            full=False
            if isinstance(res,tuple): frm,full=res
            else: frm=res
            if not full: frm=safe_shift(frm)
            if s.overlay: s.overlay(li,lt,ld,t,frm,full)
            if t<s.END-1.4:
                ch=chunk_words(s.lines[li][1],4); k=min(len(ch)-1,int(lt/(ld/len(ch)))); st=k*ld/len(ch)
                y=540 if full=='mid' else 1420  # one fixed subtitle spot for every shot (owner request)
                anton_caption(frm,ch[k],lt-st,s.Y,s.R,s.B,y=y,size=88)
            if li==0 and lt<0.15: frm=flash(frm,1-lt/0.15)
            elif lt<0.1 and li>0 and s.shots[li]!=s.shots[li-1]: frm=whip(frm,1-lt/0.1)
        out=grain(vignette(frm,0.55),5,i)
        if t>=s.END-s.fade: out=Image.blend(out.convert('RGB'),Image.new('RGB',out.size,(0,0,0)),min(1,(t-(s.END-s.fade))/s.fade))
        return out
    def audio(s,name,intro_events,intro_moods):
        sr=44100; N=int(s.END*sr); S=np.zeros(N+sr)
        def P(nm,t0,g=1.0): SX.place(S,np.asarray(SFXMAP[nm],dtype=float),max(0,t0),g)
        for nm,t0,g in intro_events: P(nm,t0,g)
        for li,off,nm,g in s.sfx: P(nm,s.L[li]+off,g)
        tl=list(intro_moods); last=None
        for i,(m,_) in enumerate(s.lines):
            if m!=last: tl.append((s.L[i]-0.15,m)); last=m
        mus=ME.gen(tl,s.END+1,seed=s.seed); mus=np.tanh(mus*0.9); ro=float(np.sqrt((mus**2).mean()))
        bed=np.zeros(N+sr); n=min(len(mus),len(bed)); bed[:n]+=mus[:n]*0.05/max(ro,1e-6); bed+=S[:len(bed)]*0.8
        bed=bed[:N]; bed=bed/np.abs(bed).max()*0.9; bed[-sr:]*=np.linspace(1,0,sr)
        w=wave.open(name+'_raw.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(bed,-1,1)*32767).astype(np.int16).tobytes()); w.close()
        subprocess.run(f'ffmpeg -nostdin -y -loglevel error -i {name}_raw.wav -af "acompressor=threshold=0.08:ratio=6:attack=3:release=120:makeup=3,alimiter=limit=0.5:attack=1:release=60:level=false,loudnorm=I=-16:TP=-3:LRA=9" {name}.wav',shell=True)
def render(st,a,b,tag):
    p=subprocess.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',f'{tag}_{a:05d}.mp4'],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(st.frame(i).convert('RGB').resize((720,1280),Image.LANCZOS).tobytes())
    p.stdin.close(); p.wait()
def sheet(st,ts,fn,cols=10):
    ims=[st.frame(int(t*30)).convert('RGB').resize((216,384)) for t in ts]; rows=(len(ims)+cols-1)//cols; sh=Image.new('RGB',(216*cols,384*rows))
    for i,im in enumerate(ims): sh.paste(im,((i%cols)*216,(i//cols)*384))
    sh.save(fn,quality=85)
