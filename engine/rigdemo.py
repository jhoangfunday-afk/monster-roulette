import subprocess, wave
from gen6 import *
from fx6 import *
import rig as R, music_engine as ME, sfx as SX
def place(im,spr,x,gy,s,face=1,rot=0):
    fx_,fy_=spr.info['foot']; w=max(2,int(spr.width*s*abs(face))); h=int(spr.height*s)
    p=spr.resize((w,h),Image.BILINEAR)
    if face<0: p=p.transpose(Image.FLIP_LEFT_RIGHT)
    if rot: p=p.rotate(rot,expand=True,resample=Image.BICUBIC)
    g=Image.new('RGBA',(int(220*s*2),50),(0,0,0,0)); ImageDraw.Draw(g).ellipse([0,8,g.width,42],fill=(0,0,0,90)); im.alpha_composite(g,(int(x-g.width/2),int(gy-25)))
    im.alpha_composite(p,(int(x-p.width/2),int(gy-p.height*(fy_/spr.height))))
def turn(u): return math.cos(math.pi*clamp(u/0.25))  # 1 -> -1 squash-flip
SEG=[(0,5.0),(5.0,10.4),(10.4,15.6),(15.6,21.0)]; D=21.0
def frame(t):
    im=street(); gy=1700
    if t<5.0:
        u=t; x=kf(u,[(0,-150),(2.2,420)]); 
        if u<2.2: P=R.walk(u)
        elif u<2.8: P=R.idle(u)
        else: P=R.throw((u-2.8)/0.9 if u<4.6 else 2.0)
        if 2.8<=u<3.88: P['item']='bone'
        place(im,R.render('silbon',P,t),x,gy,0.75)
        if u>3.88:
            p=clamp((u-3.88)/0.8); bx=lerp(540,1100,p); by=lerp(1050,1300,p)-300*math.sin(math.pi*p); d=ImageDraw.Draw(im)
            ang=p*12; d.line([(bx-40*math.cos(ang),by-40*math.sin(ang)),(bx+40*math.cos(ang),by+40*math.sin(ang))],fill=(236,232,216),width=14)
        lab="EL SILBON: WALK + THROW"
    elif t<10.4:
        u=t-5.0; mx=300
        if u<1.6: Pm=R.idle(u)
        else: Pm=R.overhead((u-1.6)/0.8 if u<3.4 else 2.5)
        Pm['item']='slipper'; place(im,R.render('mum',Pm,t),mx,gy,0.8)
        if u<2.6: wx=kf(u,[(0,1250),(2.6,560)]); Pw=R.run(u); place(im,R.render('wolf',Pw,t),wx,gy,0.75,face=-1)
        else:
            p=clamp((u-2.6)/0.9); wx=lerp(560,880,p); place(im,R.render('wolf',R.idle(u),t),wx,gy-260*math.sin(math.pi*p) if p<1 else gy,0.75,face=-1,rot=-30*p if p<1 else -90+0*p)
            if u>2.6: stars_burst(im,560,1150,clamp((u-2.6)/0.6),8)
        lab="MUM: OVERHEAD SLIPPER  /  WEREWOLF: RUN"
    elif t<15.6:
        u=t-10.4; rx=kf(u,[(0,1250),(2.0,760)]); Pr=R.idle(u); Pr['bob']=-20+14*math.sin(u*2)
        if u>2.2: Pr=R.overhead((u-2.2)/0.7 if u<4.2 else 2.5,Pr)
        Pr['item']='scythe'; place(im,R.render('reaper',Pr,t),rx,gy-40,0.8,face=-1)
        if u<1.6: kx=kf(u,[(0,120),(1.6,520)]); f=1; Pk=R.walk(u)
        elif u<1.9: kx=520; f=turn(u-1.6); Pk=R.idle(u)
        else: kx=kf(u,[(1.9,520),(4.0,-120)]); f=-1; Pk=R.run(u)
        place(im,R.render('kid',Pk,t),kx,gy,0.8,face=f)
        lab="KID: WALK + TURN + RUN  /  REAPER: SCYTHE"
    else:
        u=t-15.6; wx=kf(u,[(0,1300),(4.5,760)]); place(im,R.render('wendigo',R.creep(u),t),wx,gy,0.72,face=-1)
        if u<2.6: Pd=R.wave(u); dx=330; f=1
        elif u<2.9: Pd=R.idle(u); dx=330; f=turn(u-2.6)
        else: Pd=R.run(u); dx=kf(u,[(2.9,330),(5.2,-200)]); f=-1
        place(im,R.render('dad',Pd,t),dx,gy,0.78,face=f)
        lab="DAD: WAVE + TURN + RUN  /  WENDIGO: CREEP"
    halo(im,180,805,60,(255,190,80),60)
    frm=cam(im,0,1,1.3,1.3,0.5,0.8).convert('RGB')
    if 7.6<=t<7.62: frm=impact_frame(frm,560,1150,2)
    pill(frm,W/2,320,"NEW: JOINTS + TURNING",(120,60,170),40)
    d=ImageDraw.Draw(frm); d.text((W/2,440),lab,font=font(36),fill=(255,255,255),anchor='mm',stroke_width=6,stroke_fill=(0,0,0))
    return grain(vignette(frm,0.45),4,int(t*30))
if __name__=='__main__':
    import sys
    a,b=int(float(sys.argv[1])*30),int(float(sys.argv[2])*30)
    p=subprocess.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',f'rd_{a:05d}.mp4'],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i/30).resize((720,1280),Image.LANCZOS).tobytes())
    p.stdin.close(); p.wait()
