"""python3 folkrender.py stills | audio | video T0 T1 OUT | final"""
import sys, subprocess, numpy as np, cv2, os
import folkplan as FP
W,H,FPS=1920,1080,30
OUT='/home/claude/folk'
SPEED=FP.SPEED
VOICE_END=629.6/SPEED
END=VOICE_END+2.0
XF=0.45
def plan():
    TL=FP.timeline(); rows=[]
    for i,r in enumerate(TL):
        st=r[0]; en=TL[i+1][0] if i+1<len(TL) else END
        rows.append((st,en,r[1],r[4],r[5],r[6],r[3]))
    return rows
_cache={}
def img(name):
    if name not in _cache:
        if len(_cache)>4: _cache.pop(next(iter(_cache)))
        _cache[name]=cv2.imread(f'{OUT}/stills/{name}.png')
    return _cache[name]
def view(name,u,z,f0,f1):
    e=u*u*(3-2*u); zz=z[0]+(z[1]-z[0])*e; fx=f0[0]+(f1[0]-f0[0])*e; fy=f0[1]+(f1[1]-f0[1])*e
    cx=min(max(fx*W,W/(2*zz)),W-W/(2*zz)); cy=min(max(fy*H,H/(2*zz)),H-H/(2*zz))
    M=np.array([[zz,0,W/2-zz*cx],[0,zz,H/2-zz*cy]],dtype=np.float32)
    return cv2.warpAffine(img(name),M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
_lab={}
def lab(ch):
    if ch not in _lab: _lab[ch]=cv2.imread(f'{OUT}/stills/label_{ch}.png',cv2.IMREAD_UNCHANGED)
    return _lab[ch]
def frame(t,rows):
    for i,(st,en,name,z,f0,f1,ch) in enumerate(rows):
        if st<=t<en:
            u=(t-st)/max(0.1,en-st); f=view(name,u,z,f0,f1)
            if i>0 and t-st<XF:
                p=rows[i-1]; g=view(p[2],min(1,(t-p[0])/max(0.1,p[1]-p[0])),p[3],p[4],p[5]); a=(t-st)/XF
                f=cv2.addWeighted(f,a,g,1-a,0)
            if ch:
                L=lab(ch); a=L[...,3:4].astype(np.float32)/255; f=(f*(1-a)+L[...,:3]*a).astype(np.uint8)
            if t>END-1.2: f=(f*max(0,(END-t)/1.2)).astype(np.uint8)
            return f
    return np.zeros((H,W,3),np.uint8)
if __name__=='__main__':
    cmd=sys.argv[1]
    if cmd=='video':
        t0,t1,out=float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; rows=plan()
        p=subprocess.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        n0=int(round(t0*FPS)); n1=int(round(min(t1,END)*FPS))
        for n in range(n0,n1): p.stdin.write(frame(n/FPS,rows).tobytes())
        p.stdin.close(); p.wait(); print('done',out,n1-n0)
    elif cmd=='audio':
        import music_engine as ME, soundfile as sf
        subprocess.run(f'ffmpeg -nostdin -y -loglevel error -i {OUT}/take2.mp3 -af "atempo={SPEED},loudnorm=I=-15:TP=-2:LRA=7" -ar 44100 -ac 1 {OUT}/voice.wav',shell=True)
        moods=[(0,'ominous')]; rows=plan()
        M={'sil_a':'tense','ban_a':'calm','shk_a':'ominous','kr_a':'whimsical','ka_a':'warm','ga_a':'ominous','mo_a':'tense','ch_a':'whimsical','by_a':'ominous','hh_a':'tense','out_a':'warm'}
        for st,en,name,*_ in rows:
            if name in M: moods.append((st,M[name]))
        mus=ME.gen(moods,END,seed=9); mus=mus/ (np.abs(mus).max()+1e-9)*0.12
        v,sr=sf.read(f'{OUT}/voice.wav'); v=v.astype(np.float32)
        n=int(END*44100); mix=np.zeros(n,np.float32); mix[:min(n,len(v))]+=v[:n]
        # duck music under voice
        env=np.abs(np.pad(v,(0,max(0,n-len(v))))[:n]); k=4410; env=np.convolve(env,np.ones(k)/k,'same'); duck=1-0.55*np.clip(env/0.05,0,1)
        mix+=mus[:n]*duck
        sf.write(f'{OUT}/mix_raw.wav',mix,44100)
        subprocess.run(f'ffmpeg -nostdin -y -loglevel error -i {OUT}/mix_raw.wav -af "alimiter=limit=0.7:level=false,loudnorm=I=-14:TP=-1.5:LRA=9" -ar 44100 -ac 2 {OUT}/mix.wav',shell=True)
        print('audio ok',END)
