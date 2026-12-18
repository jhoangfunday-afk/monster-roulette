import subprocess, wave
from gen6 import *
import rar as RR, intro6 as I6, music_engine as ME, sfx as SX
import sprites7 as M7
I6.ART.update({'gasha':M7.gashadokuro,'ban':M7.banshee}); I6.CARD.update({'gasha':("GASHADOKURO",'LEGENDARY',"POWER 92"),'ban':("BANSHEE",'RARE',"POWER 55")})
ORDER=[('roomba','COMMON'),('ban','RARE'),('chupa','EPIC'),('gasha','LEGENDARY'),('silbon','MYTHIC'),('reaper','GODLY'),('mum','UNRANKED')]
SEG=2.6; cards={}
def frame(t):
    i=min(len(ORDER)-1,int(t/SEG)); u=t-i*SEG; k,r=ORDER[i]
    if k not in cards: cards[k]=I6.make_card(k,'blue')
    frm=vgrad(W,H,(8,6,20),(30,10,40)).convert('RGBA'); c=cards[k]; s=1.6-0.6*sm(clamp(u/0.25)); cc=c.resize((int(c.width*s),int(c.height*s)))
    frm.alpha_composite(cc,(int(W/2-cc.width/2),int(980-cc.height/2))); d=ImageDraw.Draw(frm)
    d.text((W/2,300),"RARITY EFFECTS",font=font(60),fill=(255,255,255),anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
    return RR.rarity_fx(frm.convert('RGB'),r,u-0.25,seed=i)
D=SEG*len(ORDER)
p=subprocess.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','rs_v.mp4'],stdin=subprocess.PIPE)
for i in range(int(D*30)): p.stdin.write(grain(vignette(frame(i/30),0.5),5,i).resize((720,1280),Image.LANCZOS).tobytes())
p.stdin.close(); p.wait()
sr=44100; N=int(D*sr); S=np.zeros(N+sr)
for i,(k,r) in enumerate(ORDER):
    for nm,off,g in RR.RSFX[r]: SX.place(S,np.asarray(SFXMAP[nm],dtype=float),max(0,i*SEG+0.25+off),g)
mus=ME.gen([(0,'tense'),(SEG*3,'fight'),(SEG*5,'chaos'),(SEG*6,'whimsical')],D+1,seed=8)[:N]; mus=np.tanh(mus*0.9); mus=mus/np.abs(mus).max()*0.3
m=mus+S[:N]; m=m/np.abs(m).max()*0.85
w=wave.open('rs.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((m*32767).astype(np.int16).tobytes()); w.close()
subprocess.run('ffmpeg -nostdin -y -loglevel error -i rs_v.mp4 -i rs.wav -map 0:v -map 1:a -af "loudnorm=I=-16:TP=-3:LRA=9" -c:v copy -c:a aac -b:a 192k -shortest "Rarity Effects Showcase.mp4"',shell=True)
