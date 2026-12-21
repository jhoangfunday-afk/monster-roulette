"""Folklore long-form v2: moving characters, white explainers, flying comic panels, montage intro, SFX.
python3 folk2.py build | video T0 T1 OUT | audio"""
import sys, os, math, subprocess, random
import numpy as np, cv2
from PIL import Image, ImageDraw
import folkplan as FP, folkart as F
W,H,FPS=1920,1080,30
D='/home/claude/folk/v2'; os.makedirs(D,exist_ok=True)
SP=FP.SPEED
import json as _j
_W=[w for seg in _j.load(open('/home/claude/folk/take2.json')) for w in seg['words']]
MAXGAP=0.75
CUTS=[]
for _x,_y in zip(_W,_W[1:]):
    g=_y[0]-_x[1]
    if g>MAXGAP: CUTS.append((_x[1]+MAXGAP/2,_y[0]-MAXGAP/2))
def tmap(t):
    r=t
    for a,b in CUTS:
        if t>=b: r-=(b-a)
        elif t>a: r-=(t-a)
    return r
END=tmap(629.6)/SP+2.0
def T(ph): return tmap(FP.find(ph))/SP
FACTS={'silbon':["Impossibly tall","Wide hat","A sack of bones"],'ban':["A pale young woman","Or an old woman","Long silver hair"],'shuck':["Huge and shaggy","Glowing eyes","Norfolk and Suffolk"],
 'krampus':["Horns","A long tongue","Chains and birch sticks"],'kappa':["Child-sized","A turtle shell","A water dish on its head"],'gasha':["A giant skeleton","Bones of the unburied","Rattles: gasha gasha"],
 'moth':["Shaped like a man","Wings","Glowing red eyes"],'chupa':["3 to 4 feet tall","Spikes down its back","Hops like a kangaroo"],'hut':["Giant chicken legs","Turns to face you","Baba Yaga's home"],'horse':["No head","A black horse","Searching for his head"]}
# rows: (start, type, data)
def rows():
    R=[]
    A=lambda ph,typ,**k: R.append([T(ph),typ,k])
    A("every culture on earth",'montage',items=['sil_a','ban_a','shk_a','kr_a','ga_a','mo_a','ch_b','hh_a','ka_a'])
    A("a sound on the wind",'enter',scene='plain0')
    A("some of these creatures",'grid',panels=['ban_a','shk_b','kr_c','ga_a'])
    A("some appeared in newspapers",'still',scene='news',z=(1.0,1.12),f=((0.5,0.5),(0.5,0.42)))
    A("and a few people",'eyes')
    A("today we're travelling",'mapbuild')
    A("let's start in south america",'enter',scene='plain0b')
    plan=[("on the vast grasslands",'enter','sil_a','silbon'),("he's described as",'white',None,'silbon'),("in most versions",'grid',['sil_a','plain0b'],'silbon'),
     ("and here's the part",'still','sil_b','silbon'),("the stories say only",'still','sil_c','silbon'),
     ("in ireland death",'enter','ban_a','ban'),("she's sometimes seen",'white',None,'ban'),("traditionally she was tied",'still','ban_a','ban'),("she doesn't cause",'still','ban_c','ban'),
     ("cross the sea",'enter','shk_a','shuck'),("a huge shaggy black dog",'white',None,'shuck'),("on the 4th of august",'still','shk_b','shuck'),("according to a pamphlet",'grid',['shk_a','shk_b'],'shuck'),("and if you visit",'still','shk_c','shuck'),
     ("every child knows",'enter','kr_a','krampus'),("krampus is a horned",'white',None,'krampus'),("on the 5th of december",'still','kr_b','krampus'),("while st nicholas rewarded",'enter','kr_a','krampus'),("today the tradition",'enter','kr_c','krampus'),
     ("in the rivers and ponds",'enter','ka_a','kappa'),("it's about the size",'white',None,'kappa'),("that water is the source",'still','ka_b','kappa'),("kappa was said to drag",'grid',['ka_a','ka_c','ka_b'],'kappa'),("but they're also famously",'still','ka_c','kappa'),("oh and if you want",'still','ka_d','kappa'),
     ("staying in japan",'enter','ga_a','gasha'),("according to legend it forms",'white',None,'gasha'),("its name comes from",'still','ga_b','gasha'),("it grabs travelers",'enter','ga_a','gasha'),("the gashadokuro is often linked",'still','ga_c','gasha'),
     ("now let's jump forward",'enter','mo_a','moth'),("a huge figure shaped",'white',None,'moth'),("over the following year",'still','mo_b','moth'),("then on the 15th",'still','mo_c','moth'),("some locals began",'grid',['mo_a','mo_b','mo_c'],'moth'),("today point pleasant",'still','mo_d','moth'),
     ("in 1995 farmers",'still','ch_a','chupa'),("people blamed a brand",'enter','ch_b','chupa'),("early witnesses described",'white',None,'chupa'),("sightings spread quickly",'grid',['ch_a','ch_b'],'chupa'),("in texas and mexico",'still','ch_c','chupa'),("so is the chupacabra",'enter','ch_b','chupa'),
     ("deep in the forests",'enter','by_a','hut'),("she sits inside",'still','by_b','hut'),("her home is even stranger",'white',None,'hut'),("but what makes baba",'still','by_d','hut'),("meet her and you",'grid',['by_a','by_b','by_d'],'hut'),
     ("and finally the rider",'enter','hh_a','horse'),("most people know the headless",'still','hh_b','horse'),("a ghostly soldier who lost",'white',None,'horse'),("but the idea is much older",'enter','hh_c','horse'),("and when the dullahan",'still','hh_c','horse'),("there's only one thing",'still','hh_d','horse'),
     ("so which of these",'still','out_a',None),("every one of these monsters",'grid',['sil_a','shk_b','ga_a','mo_a'],None),("tell us in the comments",'still','out_a',None),("and if you want to see",'still','out_b',None),("thanks for watching",'enter','out_c',None)]
    for ph,typ,sc,ch in plan:
        k=dict(ch=ch)
        if typ=='grid': k['panels']=sc
        else: k['scene']=sc
        A(ph,typ,**k)
    R.sort(key=lambda r:r[0])
    seen=set(); extra=[]
    for r in R:
        ch=r[2].get('ch')
        if ch and ch not in seen:
            seen.add(ch); extra.append([r[0],'maptrans',dict(card=ch)]); r[0]+=1.25
    R+=extra; R.sort(key=lambda r:(r[0],0 if r[1]=='maptrans' else 1))
    for i,r in enumerate(R): r.append(R[i+1][0] if i+1<len(R) else END)
    return R
BUILD={r[1]:r[2] for r in FP.timeline()}
BUILD['plain0b']=lambda:F.plains(silbon_x=1500,sil_h=260)
def build():
    from PIL import Image
    meta={}
    for name,fn in BUILD.items():
        im=fn(); im.convert('RGB').save(f'{D}/{name}_full.png')
        F.CAP=[]; im2=fn(); cap=F.CAP; F.CAP=None
        im2.convert('RGB').save(f'{D}/{name}_bg.png'); meta[name]=cap
    for k in F.MONK:
        s=F.SP(k); s.save(f'{D}/spr_{k}.png')
    for ch,(t,s) in FP.CH.items():
        im=Image.new('RGBA',(W,H),(0,0,0,0)); F.label(im,ch,t,s); im.save(f'{D}/label_{ch}.png')
    # map cards
    g=F.gridmap(); g.save(f'{D}/map.png')
    import json; json.dump(meta,open(f'{D}/meta.json','w'))
    print('built',len(meta))
# ---------- frame helpers ----------
_C={}
def L(path,flags=cv2.IMREAD_COLOR):
    if path not in _C:
        if len(_C)>40: _C.pop(next(iter(_C)))
        _C[path]=cv2.imread(path,flags)
    return _C[path]
def ease(u): u=min(1,max(0,u)); return 1-(1-u)**3
def back(u): u=min(1,max(0,u)); c=1.7; return 1+(c+1)*(u-1)**3+c*(u-1)**2
def kb(img,u,z=(1.0,1.06),f0=(0.5,0.5),f1=(0.5,0.5)):
    e=u*u*(3-2*u); zz=z[0]+(z[1]-z[0])*e; fx=f0[0]+(f1[0]-f0[0])*e; fy=f0[1]+(f1[1]-f0[1])*e
    cx=min(max(fx*W,W/(2*zz)),W-W/(2*zz)); cy=min(max(fy*H,H/(2*zz)),H-H/(2*zz))
    M=np.array([[zz,0,W/2-zz*cx],[0,zz,H/2-zz*cy]],dtype=np.float32)
    return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def over(f,spr,x,y):
    h,w=spr.shape[:2]; x=int(x); y=int(y); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return f
    s=spr[y0-y:y1-y,x0-x:x1-x]; a=s[...,3:4].astype(np.float32)/255
    f[y0:y1,x0:x1]=(f[y0:y1,x0:x1]*(1-a)+s[...,:3]*a).astype(np.uint8); return f
_S={}
def sprite(k,h,flip=False):
    key=(k,int(h),flip)
    if key not in _S:
        if len(_S)>30: _S.pop(next(iter(_S)))
        s=L(f'{D}/spr_{k}.png',cv2.IMREAD_UNCHANGED); r=h/s.shape[0]; s=cv2.resize(s,(max(1,int(s.shape[1]*r)),int(h)),interpolation=cv2.INTER_AREA)
        if flip: s=s[:,::-1].copy()
        _S[key]=s
    return _S[key]
def white_bg():
    f=np.full((H,W,3),250,np.uint8)
    for y in range(0,H,60): f[y:y+2,:]=238
    for x in range(0,W,60): f[:,x:x+2]=238
    return f
def text(f,s,xy,size,col=(30,26,20),anchor='mm',font='anton',stroke=0):
    im=Image.fromarray(cv2.cvtColor(f,cv2.COLOR_BGR2RGB)); d=ImageDraw.Draw(im)
    fn=F.ANTON(size) if font=='anton' else F.P(size)
    d.text(xy,s,font=fn,fill=col,anchor=anchor,stroke_width=stroke,stroke_fill=(0,0,0))
    return cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR)
def pill(f,s,x,y,u):
    if u<=0: return f
    sc=back(u/0.35)
    im=Image.new('RGBA',(700,110),(0,0,0,0)); d=ImageDraw.Draw(im); w=d.textlength(s,font=F.P(44))+80
    d.rounded_rectangle([0,0,w,100],50,fill=(30,26,20,255)); d.text((w/2,50),s,font=F.P(44),fill=(255,214,120),anchor='mm')
    a=np.array(im.crop((0,0,int(w)+2,102))); a=cv2.cvtColor(a,cv2.COLOR_RGBA2BGRA)
    a=cv2.resize(a,(max(2,int(a.shape[1]*sc)),max(2,int(a.shape[0]*sc))))
    return over(f,a,x-a.shape[1]/2,y-a.shape[0]/2)
def panel_warp(img,u,dst_rect,side=1):
    x,y,w,h=dst_rect; e=ease(u); ang=(1-e)*70*side; off=(1-e)*900*side
    ca=math.cos(math.radians(ang)); sa=math.sin(math.radians(ang)); f=1400
    pts=[]
    for px,py in ((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)):
        X=px*ca; Z=px*sa; s=f/(f+Z); pts.append((x+w/2+off+X*s,y+h/2+py*s))
    src=np.float32([[0,0],[img.shape[1],0],[img.shape[1],img.shape[0]],[0,img.shape[0]]])
    return cv2.getPerspectiveTransform(src,np.float32(pts))
def grid_layout(n):
    if n==2: return [(60,230,880,495),(980,230,880,495)]
    if n==3: return [(60,90,880,495),(980,90,880,495),(520,600,880,470)]
    return [(80,40,860,484),(980,40,860,484),(80,556,860,484),(980,556,860,484)]
def frame(t,R,meta):
    i=max(j for j,r in enumerate(R) if r[0]<=t) if t>=R[0][0] else 0
    st,typ,k,en=R[i]; lt=t-st; dur=max(0.1,en-st); u=lt/dur
    ch=k.get('ch')
    if typ=='montage':
        items=k['items']; seg=dur/len(items); j=min(len(items)-1,int(lt/seg)); v=(lt-j*seg)/seg
        f=kb(L(f'{D}/{items[j]}_full.png'),v,(1.25,1.08))
        if v<0.12: f=cv2.addWeighted(f,1,np.full_like(f,255),0.6*(1-v/0.12),0)
        f=text(f,"FOLKLORE MONSTERS" if j==len(items)-1 else "",(W//2,H//2),140,(255,255,255),stroke=8) if j==len(items)-1 else f
    elif typ=='enter':
        name=k['scene']; f=kb(L(f'{D}/{name}_bg.png'),u,(1.0,1.07))
        for (kk,cx,base,h,flip) in meta.get(name,[]):
            s=sprite(kk,h,flip); e=ease(lt/0.9)
            if h>900: x=cx-s.shape[1]/2; y=base-s.shape[0]+(1-e)*700
            else:
                side=-1 if cx<W/2 else 1; x=cx-s.shape[1]/2+side*(1-e)*(W/2+s.shape[1]); y=base-s.shape[0]-abs(math.sin(lt*5))*10*(1 if e<1 else 0.3)
            f=over(f,s,x,y+3*math.sin(lt*2))
    elif typ=='white':
        f=white_bg(); kk=ch; s=sprite(kk,640); sc=back(lt/0.5)
        s2=cv2.resize(s,(max(2,int(s.shape[1]*sc)),max(2,int(s.shape[0]*sc)))); f=over(f,s2,W/2-s2.shape[1]/2,950-s2.shape[0]+6*math.sin(lt*3))
        f=text(f,FP.CH[kk][0],(W//2,95),90)
        for q,fact in enumerate(FACTS[kk]): f=pill(f,fact,[420,1500,420][q] if q!=1 else 1500,[380,560,740][q],lt-0.6-q*0.9)
    elif typ=='grid':
        f=white_bg(); P=k['panels']; lay=grid_layout(len(P))
        for q,name in enumerate(P):
            v=(lt-0.1-q*0.7)/0.6
            if v<=0: continue
            im=L(f'{D}/{name}_full.png'); x,y,w,h=lay[q]
            bord=cv2.copyMakeBorder(cv2.resize(im,(w-16,h-16)),8,8,8,8,cv2.BORDER_CONSTANT,value=(255,255,255))
            M=panel_warp(bord,v,(x,y,w,h),side=1 if q%2 else -1)
            wrp=cv2.warpPerspective(bord,M,(W,H)); m=cv2.warpPerspective(np.full(bord.shape[:2],255,np.uint8),M,(W,H))
            sh=cv2.GaussianBlur(cv2.warpPerspective(np.full(bord.shape[:2],120,np.uint8),M,(W,H)),(0,0),12); shm=np.roll(np.roll(sh,14,0),14,1)
            f=(f*(1-shm[...,None]/255*0.5)).astype(np.uint8); a=m[...,None]/255.0; f=(f*(1-a)+wrp*a).astype(np.uint8)
        f=kb(f,u,(1.0,1.03))
    elif typ=='still':
        name=k['scene']
        if meta.get(name):
            f=kb(L(f'{D}/{name}_bg.png'),u,(1.0,1.06))
            for (kk,cx,base,h,flip) in meta[name]:
                s_=sprite(kk,h,flip); br=1+0.012*math.sin(lt*2.2); s2=cv2.resize(s_,(s_.shape[1],max(2,int(s_.shape[0]*br))))
                f=over(f,s2,cx-s2.shape[1]/2+8*math.sin(lt*1.3),base-s2.shape[0])
        else: f=kb(L(f'{D}/{name}_full.png'),u,k.get('z',(1.0,1.08)),*k.get('f',((0.5,0.5),(0.5,0.5))))
    elif typ=='eyes':
        f=kb(L(f'{D}/mo_a_full.png'),u,(1.6,2.6),(0.78,0.38),(0.78,0.38))
        if lt<0.15: f=cv2.addWeighted(f,1,np.full_like(f,255),0.7,0)
    elif typ=='maptrans':
        base=L(f'{D}/map.png',cv2.IMREAD_UNCHANGED)[...,:3]; kk=k['card']; cx,cy=F.CELLS[kk]
        v=min(1,lt/1.25); e=v**1.7; zz=math.exp(math.log(3.4)*e)
        tx,ty=cx,cy+15; m=min(1,e*1.8); fcx=W/2+(tx-W/2)*m; fcy=H/2+(ty-H/2)*m
        ccx=min(max(fcx,W/(2*zz)),W-W/(2*zz)); ccy=min(max(fcy,H/(2*zz)),H-H/(2*zz))
        M=np.array([[zz,0,W/2-zz*ccx],[0,zz,H/2-zz*ccy]],dtype=np.float32)
        f=cv2.warpAffine(base,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        if v>0.55:
            kb_=int((v-0.55)*40)*2+1; f=cv2.GaussianBlur(f,(kb_,kb_),0) if kb_>1 else f
        if v>0.93: f=cv2.addWeighted(f,1,np.full_like(f,255),min(1,(v-0.93)/0.07),0)
    elif typ=='mapbuild':
        base=L(f'{D}/map.png',cv2.IMREAD_UNCHANGED)[...,:3]; f=np.full((H,W,3),255,np.uint8)
        for q,(kk,n,c) in enumerate(F.MON):
            v=(lt-0.2-q*0.35)/0.35
            if v<=0: continue
            cx,cy=F.CELLS[kk]; crop=base[cy-176:cy+215,cx-176:cx+176]; sc=back(v)
            c2=cv2.resize(crop,(max(2,int(352*sc)),max(2,int(391*sc)))); a=np.dstack([c2,np.full(c2.shape[:2],255,np.uint8)]); f=over(f,a,cx-c2.shape[1]/2,cy+20-c2.shape[0]/2)
        zoom=ease((lt-(dur-1.6))/1.6) if lt>dur-1.6 else 0
        if zoom>0: f=kb(f,1,(1.0,1.0+1.4*zoom),(0.5,0.5),(0.5+(F.CELLS['silbon'][0]/W-0.5)*zoom,0.5+(F.CELLS['silbon'][1]/H-0.5)*zoom))
    sc=k.get('scene') or ''
    if typ in ('enter','still'): f=particles(f,sc,t)
    if sc in ('shk_b','mo_c') or typ=='eyes' or (sc=='ga_a' and typ=='enter'):
        a=max(0,1-lt/0.9)*14
        if a>0.5: f=np.roll(np.roll(f,int(a*math.sin(lt*70)),1),int(a*math.cos(lt*53)),0)
    if typ in ('enter','still','white','grid') and lt<0.22 and i>0 and R[i-1][1] not in ('maptrans','montage','mapbuild') and not getattr(frame,'_inner',False):
        frame._inner=True
        try: p=frame(st-1/FPS,R,meta)
        finally: frame._inner=False
        q=ease(lt/0.22); dirn=1 if i%2 else -1; sh=int(q*W)
        comp=np.zeros_like(f)
        if dirn>0: comp[:,:W-sh]=p[:,sh:]; comp[:,W-sh:]=f[:,:sh]
        else: comp[:,sh:]=p[:,:W-sh]; comp[:,:sh]=f[:,W-sh:]
        bl=int(60*math.sin(math.pi*q))*2+1
        f=cv2.blur(comp,(bl,1)) if bl>1 else comp
    if ch and typ!='white': f=over(f,L(f'{D}/label_{ch}.png',cv2.IMREAD_UNCHANGED),0,0)
    if t>END-1.2: f=(f*max(0,(END-t)/1.2)).astype(np.uint8)
    return f
def particles(f,sc,t):
    r=random.Random(hash(sc)%999); kind='snow' if sc.startswith('kr') else 'rain' if sc=='shk_b' else 'spark' if sc.startswith('ka') else 'none' if sc in ('news','sil_b','sil_c','ban_c','kr_b','ka_d','ga_b','ga_c','mo_b','mo_d','ch_c','by_d','hh_b','hh_d','out_a','out_b') else 'motes'
    if kind=='none': return f
    ov=f.copy()
    for q in range(120 if kind!='motes' else 45):
        x0=r.uniform(0,W); y0=r.uniform(0,H); sp=r.uniform(0.5,1.5)
        if kind=='snow':
            x=(x0+40*math.sin(t*0.8+q))%W; y=(y0+t*90*sp)%H; cv2.circle(ov,(int(x),int(y)),int(2+2*sp),(255,255,255),-1,cv2.LINE_AA)
        elif kind=='rain':
            x=(x0-t*300*sp)%W; y=(y0+t*1400*sp)%H; cv2.line(ov,(int(x),int(y)),(int(x-8),int(y+34)),(220,210,200),2,cv2.LINE_AA)
        elif kind=='spark':
            if q%3: continue
            a=0.5+0.5*math.sin(t*4+q); x,y=int(x0),int(H*0.62+r.uniform(0,H*0.38))
            if a>0.8: cv2.line(ov,(x-10,y),(x+10,y),(255,255,255),2); cv2.line(ov,(x,y-10),(x,y+10),(255,255,255),2)
        else:
            x=(x0+20*math.sin(t*0.5+q))%W; y=(y0-t*25*sp)%H; a=0.5+0.5*math.sin(t*2+q*1.7)
            cv2.circle(ov,(int(x),int(y)),int(2+2*a),(170,230,255),-1,cv2.LINE_AA)
    return cv2.addWeighted(ov,0.75,f,0.25,0)
def sfx_events(R):
    ev=[]
    for st,typ,k,en in R:
        if typ=='montage':
            n=len(k['items']); seg=(en-st)/n; ev+=[('boomS',st+j*seg,0.5) for j in range(n)]+[('riser',max(0,en-1.6),0.5)]
        elif typ=='enter': ev+=[('whoosh',st,0.45)]
        elif typ=='white': ev+=[('pop',st+0.05,0.6)]+[('pop',st+0.6+q*0.9,0.4) for q in range(3)]
        elif typ=='grid': ev+=[('whoosh',st+0.1+q*0.7,0.35) for q in range(len(k['panels']))]
        elif typ=='eyes': ev+=[('heart',st,0.8),('boomS',st,0.4)]
        elif typ=='maptrans': ev+=[('whoosh2',st+0.1,0.6),('pop',st+1.2,0.35)]
        elif typ=='mapbuild': ev+=[('pop',st+0.2+q*0.35,0.35) for q in range(10)]+[('whoosh2',en-1.6,0.4)]
        elif typ=='still': ev+=[('whoosh',st,0.4)]
        sc=k.get('scene')
        if sc=='shk_b': ev+=[('boom',st+0.3,0.7),('rumble',st+0.5,0.5)]
        if sc=='kr_c': ev+=[('bell',st+0.3,0.5),('bell',st+1.1,0.5)]
        if sc=='mo_c': ev+=[('crack',st+0.2,0.6),('boomS',st+0.3,0.5)]
        if sc=='hh_d': ev+=[('shimmer',st+0.2,0.5)]
        if sc=='ka_d': ev+=[('pop',st+0.3,0.5)]
    return ev
if __name__=='__main__':
    c=sys.argv[1]
    if c=='build': build()
    elif c=='video':
        import json; meta=json.load(open(f'{D}/meta.json')); R=rows()
        t0,t1,out=float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for n in range(int(round(t0*FPS)),int(round(min(t1,END)*FPS))): p.stdin.write(np.ascontiguousarray(frame(n/FPS,R,meta)).tobytes())
        p.stdin.close(); p.wait(); print('done',out)
    elif c=='audio':
        import soundfile as sf, gen6, sfx as SX, music_engine as ME
        subprocess.run('ffmpeg -nostdin -y -loglevel error -i /home/claude/folk/take2.mp3 -ac 1 -ar 44100 /home/claude/folk/take2.wav',shell=True)
        v,sr=sf.read('/home/claude/folk/take2.wav'); keep=[]; last=0
        for a,b in CUTS: keep.append(v[int(last*sr):int(a*sr)]); last=b
        keep.append(v[int(last*sr):]); vt=np.concatenate(keep); sf.write(f'{D}/voice_tight.wav',vt,sr)
        subprocess.run(f'ffmpeg -nostdin -y -loglevel error -i {D}/voice_tight.wav -af "atempo={SP},loudnorm=I=-15:TP=-2:LRA=7" -ar 44100 -ac 1 {D}/voice.wav',shell=True)
        R=rows(); n=int(END*44100)
        v,_=sf.read(f'{D}/voice.wav'); voice=np.zeros(n); voice[:min(n,len(v))]=v[:n]
        M={'silbon':'tense','ban':'calm','shuck':'ominous','krampus':'whimsical','kappa':'warm','gasha':'ominous','moth':'tense','chupa':'whimsical','hut':'ominous','horse':'tense'}
        moods=[(0,'ominous')]
        for r in R:
            if r[1]=='maptrans': moods.append((r[0],M[r[2]['card']]))
        moods.append((T("so which of these"),'warm'))
        mus=ME.gen(moods,END,seed=9); mus=mus/(np.abs(mus).max()+1e-9)*0.12
        env=np.convolve(np.abs(voice),np.ones(4410)/4410,'same'); duck=1-0.55*np.clip(env/0.05,0,1)
        fx=np.zeros(n)
        for nm,t0,g in sfx_events(R): SX.place(fx,np.asarray(gen6.SFXMAP[nm],dtype=float),t0,g)
        out=voice+mus[:n]*duck+fx*0.35; sf.write(f'{D}/mix3_raw.wav',out.astype(np.float32),44100)
        subprocess.run(f'ffmpeg -nostdin -y -loglevel error -i {D}/mix3_raw.wav -af "alimiter=limit=0.7:level=false,loudnorm=I=-14:TP=-1.5:LRA=9,volume=0.8dB" -ar 44100 -ac 2 {D}/mix3.wav',shell=True); print('audio ok',END,len(CUTS))
    elif c=='sheet':
        import json; meta=json.load(open(f'{D}/meta.json')); R=rows()
        ts=[float(x) for x in sys.argv[2].split(',')]
        S=Image.new('RGB',(480*5,270*((len(ts)+4)//5)))
        for q,t in enumerate(ts): S.paste(Image.fromarray(cv2.cvtColor(frame(t,R,meta),cv2.COLOR_BGR2RGB)).resize((480,270)),((q%5)*480,(q//5)*270))
        S.save(f'{D}/sheet.jpg')
