import sys, subprocess, wave
from gen6 import *
import storyM as M
orig=M._orig_intro
GUESS=["GODLY?","COMMON?","MYTHIC??","SHINY?","SECRET?","404","LEGENDARY?","MUM?"]
def confused(t):
    if t<9.5: return orig(t)
    if t<10.2:
        u=t-9.5; tt=9.5-0.9*math.sin(u/0.7*math.pi)  # wheel rocks backwards then forwards
        frm=orig(min(tt,10.19)); frm=frm.rotate(6*math.sin(u*20),resample=Image.BICUBIC,fillcolor=(10,8,24)); return frm
    u=t-10.2; frm=orig(t).convert('RGBA')
    frm=frm.rotate(4*math.sin(u*3),resample=Image.BICUBIC,fillcolor=(10,8,24))
    d=ImageDraw.Draw(frm,'RGBA'); r=random.Random(3)
    for i in range(26):
        x=(r.uniform(0,W)+math.sin(t*2+i)*40)%W; y=(r.uniform(-200,H)+u*(200+i*12))%H; s=int(r.uniform(40,110)); c=[(255,214,60),(120,220,255),(255,140,220),(160,255,140)][i%4]
        d.text((x,y),"?",font=font(s),fill=c+(230,),anchor='mm',stroke_width=5,stroke_fill=(0,0,0))
    wob=6*math.sin(u*5)
    d.rounded_rectangle([90,1240+wob,W-90,1420+wob],40,fill=(140,70,200,240),outline=(255,255,255,255),width=8)
    d.text((W/2,1300+wob),"??? UNKNOWN RARITY ???",font=font(60),fill=(255,214,60),anchor='mm',stroke_width=6,stroke_fill=(0,0,0))
    d.text((W/2,1375+wob),"THE WHEEL HAS NO IDEA WHAT THIS IS",font=font(36),fill=(255,255,255),anchor='mm',stroke_width=5,stroke_fill=(0,0,0))
    lab=GUESS[int(u*7)%len(GUESS)] if u<1.4 else "UNRANKED"
    col=(255,255,255) if u<1.4 else (255,90,160)
    sc=1.0 if u<1.4 else 1.0+0.25*max(0,1-(u-1.4)/0.2)
    d.rounded_rectangle([W/2-260,1480,W/2+260,1580],30,fill=(30,20,50,240),outline=col,width=6)
    d.text((W/2,1530),lab,font=font(int(64*sc)),fill=col,anchor='mm',stroke_width=6,stroke_fill=(0,0,0))
    frm=frm.convert('RGB')
    if 1.4<=u<1.5: frm=flash(frm,0.5,(255,180,230))
    return frm
T0,T1=7.8,12.0
if __name__=='__main__':
    p=subprocess.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','unr_v.mp4'],stdin=subprocess.PIPE)
    for i in range(int(T0*30),int(T1*30)):
        p.stdin.write(grain(vignette(confused(i/30),0.5),5,i).resize((720,1280),Image.LANCZOS).tobytes())
    p.stdin.close(); p.wait()
    import music_engine as ME, sfx as SX
    sr=44100; D=T1-T0; N=int(D*sr); mus=ME.gen([(0,'tense'),(1.7,'whimsical')],D+1,seed=5)[:N]; mus=np.tanh(mus*0.9); mus=mus/np.abs(mus).max()*0.35
    S=np.zeros(N+sr)
    def P(s,t,g): SX.place(S,np.asarray(s,dtype=float),t,g)
    P(SFXMAP['whoosh'],0.2,.7); P(SFXMAP['glitchs'],9.5-T0,.6); P(SFXMAP['womp'],9.6-T0,.9); P(SFXMAP['pop'],10.2-T0,1.0); P(SFXMAP['boomS'],10.2-T0,.7)
    for k in range(8): P(SFXMAP['beep'] if k%2 else SFXMAP['pop'],10.2-T0+k*0.18,.5)
    P(SFXMAP['shimmer'],11.6-T0,.9); P(SFXMAP['bell'],11.6-T0,.6)
    m=mus+S[:N]; m=m/np.abs(m).max()*0.85; m[-int(0.3*sr):]*=np.linspace(1,0,int(0.3*sr))
    w=wave.open('unr_raw.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((m*32767).astype(np.int16).tobytes()); w.close()
    subprocess.run('ffmpeg -nostdin -y -loglevel error -i unr_v.mp4 -i unr_raw.wav -map 0:v -map 1:a -af "loudnorm=I=-16:TP=-3:LRA=9" -c:v copy -c:a aac -b:a 192k -shortest "Unranked Saviour Event.mp4"',shell=True)
