"""Mo Knows Weird long-form engine: voice (Kokoro), camera, backgrounds, pop-ups, dives, subtitles, sound.
python3 deep.py voice | sheet [from to] | render P OF | audio | final   (deep.py = the episode file)"""
import sys,os,json,math,random,subprocess,wave,cv2,numpy as np,cairocffi as C
from vec import *
from sea import *
W,H,FPS=1920,1080,30
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.environ.get('LF_OUT','/home/claude/deep'); os.makedirs(OUT,exist_ok=True)
CUR={'t':''}; EP={}
def lab(st): return EP['LAB'](st) if 'LAB' in EP else f'{st[2]:,} m'
def cast(): return EP.get('CASTS',CAST)
def cue(w,d):
    """estimated time a word is spoken inside the current line"""
    s=CUR['t']; i=s.lower().find(w.lower()); 
    if i<0: raise KeyError(w+' | '+s)
    wt=lambda q: sum(3.2 if ch in '.?!' else 2.4 if ch==',' else 1 for ch in q)
    est=CUR['v']*wt(s[:i])/max(1,wt(s)); k=norm(w.split()[0]); c=[b for a,b in CUR.get('w',[]) if norm(a)==k]
    if c:
        b=min(c,key=lambda q:abs(q-est))
        if abs(b-est)<1.3: return b
    return est
def norm(w): return ''.join(ch for ch in w.lower() if ch.isalnum())
DC=[(0,(74,182,222)),(100,(40,140,200)),(332,(20,90,150)),(600,(16,66,116)),(1000,(13,46,86)),(2000,(14,36,74)),(3000,(17,29,68)),(5000,(20,20,56)),(7000,(16,22,50)),(8336,(22,16,44)),(11000,(8,6,20))]
def dcol(d):
    for (a,x),(b,y) in zip(DC,DC[1:]):
        if d<=b: return tuple(lerp(p,q,cl((d-a)/(b-a)))/255 for p,q in zip(x,y))
    return tuple(p/255 for p in DC[-1][1])
_B={}
def mkbg(dep,floor):
    k=(round(dep/60) if dep<9000 else round(dep/200)+999,floor)
    if k in _B: return _B[k]
    if len(_B)>24: _B.pop(next(iter(_B)))
    w=W+460; A,s=surf(w,H); c=C.Context(s); b=dcol(dep); src(c,lin(0,0,0,H,mix(b,(1,1,1),.10),b,mix(b,(0,0,0),.45))); c.paint()
    src(c,rad(w/2,H*.46,820,mix(b,(.35,.85,1),.42)+(.75,),b+(0.,))); c.paint(); r=random.Random(int(dep)//300)
    for lay in range(2):
        col=mix(b,(0,0,0),.34+.22*lay); y0=H*(.80+.09*lay)
        P=[(x,y0-r.uniform(0,150 if lay==0 else 90)*(1 if floor else .5)-(260 if (x<200 or x>w-260) else 0)*(1-lay*.4)) for x in range(-100,w+200,130)]; path(c,[(-200,H+60)]+P+[(w+200,H+60)]); src(c,col); c.fill()
    if floor:
        src(c,lin(0,H*.82,0,H,mix(b,(.75,.72,.68),.30),mix(b,(.2,.18,.2),.35))); path(c,[(-100,H+50)]+[(x,H*.845+16*math.sin(x*.006)) for x in range(-100,w+200,120)]+[(w+200,H+50)]); c.fill_preserve(); src(c,(0,0,0,.35)); c.set_line_width(7); c.stroke()
        for _ in range(26): x=r.uniform(0,w); y=r.uniform(H*.88,H); ell(c,x,y,r.uniform(10,40),r.uniform(5,14),f=(0,0,0,.18),lw=0)
        for _ in range(5): x=r.choice([r.uniform(60,420),r.uniform(w-420,w-60)]); [tent(c,x+q*16,H*.88,-math.pi/2+q*.2,r.uniform(80,170),14,5,0,q,0,.6,mix(b,(.9,.35,.45),.45),5) for q in (-1,0,1)]
    src(c,rad(w/2,H/2,1330,(0,0,0,0.),(0,0,0,0.),(0,0,0,.62))); c.paint(); s.finish(); _B[k]=A; return A
_P={}
def paper():
    if 'p' not in _P:
        A,s=surf(W,H); c=C.Context(s); src(c,rad(W/2,H/2,1200,h('fffdf6'),h('f3ead6'))); c.paint(); src(c,h('d8cdb4')+(.55,)); c.set_line_width(2)
        for x in range(0,W,60): c.move_to(x,0); c.line_to(x,H)
        for y in range(0,H,60): c.move_to(0,y); c.line_to(W,y)
        c.stroke(); s.finish(); _P['p']=A
    return _P['p']
def burstbg(col):
    if col not in _P:
        A,s=surf(W,H); c=C.Context(s); b=h(col); src(c,rad(W/2,H/2,1150,mix(b,(1,1,1),.28),b,mix(b,(0,0,0),.4))); c.paint()
        for i in range(22): q=2*math.pi*i/22; c.new_path(); c.move_to(W/2,H/2); c.arc(W/2,H/2,1300,q,q+math.pi/22); c.close_path(); src(c,(1,1,1,.09)); c.fill()
        s.finish(); _P[col]=A
    return _P[col]
class G_:
    def __init__(s): s.A,s.s=surf(W,H); s.c=C.Context(s.s); s.flash=0
    def begin(s,t): s.t=t; s.c.identity_matrix(); s.c.translate(W/2,H/2); s.flash=0; s.sx=s.sy=0; s.ispaper=False; s.D=None
    def load(s,a): s.s.flush(); s.A[...]=a; s.s.mark_dirty()
    def bg(s,dep,floor=0,pan=0,motes=True):
        a=mkbg(dep,floor); x=int(cl(230+pan-60,0,459)); s.load(a[:,x:x+W]); s.D=dep
        if motes:
            r=random.Random(7); c=s.c
            for i in range(54):
                sp=r.uniform(.4,1.4); x=(r.uniform(0,W)+s.t*14*sp)%W-W/2; y=(r.uniform(0,H)+s.t*22*sp)%H-H/2; q=r.uniform(1.5,5)*sp; c.new_path(); c.arc(x,y,q,0,6.3); src(c,(.8,.95,1,.10+.2*r.random())); c.fill()
    def cam(s,z,x=0,y=0): s.c.scale(z,z); s.c.translate(-x,-y)
    def shake(s,e,a):
        if 0<e<.5: k=a*(1-e/.5); s.c.translate(k*math.sin(e*90),k*math.cos(e*77))
    def put(s,f,x,y,sc,**k): s.c.save(); s.c.translate(x,y); s.c.scale(sc,sc); f(s.c,s.t,**k); s.c.restore()
    def shadow(s,f,x,y,sc,**k):
        c=s.c; c.push_group(); s.put(f,x,y,sc,**k); g=c.pop_group(); src(c,tuple(q*.33 for q in dcol(s.D or 5000))); c.mask(g)
    def streaks(s,t,sp):
        r=random.Random(5); c=s.c
        for i in range(70): x=r.uniform(-W/2,W/2); q=r.uniform(.5,1.5); y=(r.uniform(0,H+300)-t*640*sp*q)%(H+300)-H/2-150; c.move_to(x,y); c.line_to(x,y+46*abs(sp)*q); src(c,(.8,.95,1,.12+.22*r.random())); c.set_line_width(2+3*q*.8); c.stroke()
        for i in range(16): x=r.uniform(-W/2,W/2); q=r.uniform(.5,1.3); y=(r.uniform(0,H+300)-t*420*sp*q)%(H+300)-H/2-150; ell(c,x+12*math.sin(t*5+i),y,8+14*q,f=(.7,.92,1,.18),lw=3,ol=(.85,.97,1,.65))
    def snow(s,t,n):
        r=random.Random(9); c=s.c
        for i in range(n): sp=r.uniform(.4,1.2); x=(r.uniform(0,W)+30*math.sin(t+i))%W-W/2; y=(r.uniform(0,H)+t*70*sp)%H-H/2; ell(c,x,y,r.uniform(3,9)*sp,f=(.95,.97,1,.35+.4*r.random()),lw=0)
    def rays(s,t):
        c=s.c; c.save(); c.set_operator(C.OPERATOR_ADD)
        for i in range(6): x=-800+i*320+40*math.sin(t*.5+i); c.set_source(lin(0,-540,0,420,(1,1,.85,.17),(1,1,.85,0.))); poly(c,[(x,-560),(x+110,-560),(x-120,480),(x-420,480)]); c.fill()
        c.restore()
    def surface(s,t,deck=False,low=False):
        c=s.c; src(c,lin(0,-540,0,0,h('8fd8ff'),h('e8f8ff'))); c.paint(); ell(c,640,-400,80,f=h('ffe27a'),lw=0); y0=-380 if low else -60
        for x,y in ((-600,-420),(-120,-470),(330,-430)): [ell(c,x+q*52+t*8,y-(18 if q==0 else 0),60,34,f=(1,1,1,.9),lw=0) for q in (-1,0,1)]
        path(c,[(-1100,700)]+[(x,y0+12*math.sin(x*.012+t*3)) for x in range(-1100,1200,90)]+[(1100,700)]); fs(c,lin(0,y0,0,540,h('3fb4e0'),h('0f4a80')),7,(1,1,1,.8))
        if deck: c.rectangle(-1100,150,2200,500); fs(c,lin(0,150,0,540,h('c98f56'),h('8a5a30')),9); [line(c,[(-1100,150+k*78),(1100,150+k*78)],(.3,.17,.08,.5),5) for k in range(1,6)]
    def splash(s,x,y,e):
        if e<0 or e>1.2: return
        for i in range(18): a=-math.pi*(.12+.76*i/17); v=560+260*(i%3); px=x+math.cos(a)*v*e; py=y+math.sin(a)*v*e+900*e*e; ell(s.c,px,py,24*(1-e*.7),f=(.85,.96,1,.9),lw=4,ol=(.3,.6,.8,.7))
    def space(s,t):
        c=s.c; src(c,lin(0,-540,0,540,h('0b0a24'),h('2a1550'))); c.paint(); r=random.Random(2)
        for i in range(120): ell(c,r.uniform(-960,960),r.uniform(-540,540),r.uniform(1,4)*(.8+.3*math.sin(t*3+i)),f=(1,1,1,.8),lw=0)
        ell(c,0,960,900,620,f=lin(0,340,0,560,h('6fd0ff'),h('1f6fc0')),lw=9)
    def garden(s):
        c=s.c; src(c,lin(0,-540,0,300,h('9be08a'),h('4fa35a'))); c.paint(); c.rectangle(-960,150,1920,400); fs(c,lin(0,150,0,540,h('8a5b3a'),h('4a2d1e')),9)
        r=random.Random(4); [line(c,[(x,170),(x+r.uniform(-22,22),170-r.uniform(50,150))],h('2f7a3c'),11) for x in range(-950,960,34)]
    def tank(s):
        c=s.c; src(c,h('23283a')); c.paint(); rrect(c,-860,-430,1720,820,26); fs(c,lin(0,-430,0,390,h('4fb4d8'),h('1d5c8a')),20,h('11141f')); rrect(c,-846,300,1692,78,16); fs(c,h('cdb98a'),0); line(c,[(-760,-340),(-640,-400)],(1,1,1,.5),16); rrect(c,-190,-470,380,78,10); fs(c,h('ffd23e'),7); txt(c,'NUMBER ONE',0,-431,48,OL)
    def control(s):
        c=s.c; src(c,h('1c2030')); c.paint(); rrect(c,-700,-500,1400,660,24); fs(c,lin(0,-500,0,160,h('15305a'),h('0b1530')),18,h('5b6480')); ell(c,-620,-440,12,f=(1,.2,.2),lw=0); txt(c,'LIVE',-560,-440,36); c.rectangle(-960,250,1920,300); fs(c,h('39405a'),10)
    def camrig(s,x,y,k=1.): 
        c=s.c; c.save(); c.translate(x,y); c.scale(-k,k); c.set_operator(C.OPERATOR_OVER); [line(c,[(q*60,50),(q*110,200)],OL,24) or line(c,[(q*60,50),(q*110,200)],h('8c94a8'),12) for q in (-1,1)]; rrect(c,-100,-60,190,120,16); fs(c,h('ffc928'),8); ell(c,106,0,46,f=h('20263a'),lw=8); ell(c,112,0,26,f=h('7fd8ff'),lw=5); ell(c,-70,-34,9,f=(1,.2,.2,.5+.5*math.sin(s.t*7)),lw=0); glow(c,130,0,420,(.9,.95,1),.35); c.restore()
    def titanic(s,t,d):
        s.bg(3800,0,0); s.streaks(t,1.6); c=s.c; c.save(); c.translate(320,lerp(560,-620,t/d)); c.rotate(-.10); B=h('4b5a63')
        path(c,[(-520,-90),(560,-150),(470,120),(-420,130)],k=40); fs(c,lin(0,-150,0,130,h('7d8d8c'),h('2f3b45')),10); rrect(c,-330,-190,640,84,8); fs(c,h('8c9a94'),8)
        for x in (-230,-40,150): c.save(); c.translate(x,-190); c.rotate(.06 if x!=150 else .5); rrect(c,-34,-170,68,176,8); fs(c,h('8a5a3c'),8); c.restore()
        for x in range(-380,440,70): ell(c,x,10,13,f=h('10202c'),lw=4)
        for x in range(-420,480,60): tent(c,x,120,math.pi/2,70+40*((x//60)%3),12,3,t,x,0,.3,h('b5673c'),0)
        c.restore(); s.put(sub,-440,30*math.sin(t*2),.75,mood='wow')
        if .4<t<d*.75: s.pop('3,800 M',-440,-290,t-.4,120,h('ffd23e'))
    # --- typography
    def pop(s,x_,x=0,y=0,e=1,sz=100,col=(1,1,1)):
        if e<=0: return
        c=s.c; X,Y=c.user_to_device(x,y); m=abs(c.user_to_device_distance(1,0)[0]) or 1; hw=(tw(c,x_,sz)/2+sz*.1)*m; hh=sz*.55*m
        if 'LAB' in EP:
            X2=cl(X,hw+34,max(hw+34,W-hw-84)); Y2=max(Y,hh+16)
            if X2-hw<560 and Y2-hh<172: Y2=176+hh
            x,y=c.device_to_user(X2,Y2)
        k=back(e/.28); c.save(); c.translate(x,y); c.scale(k,k); c.rotate(.012*math.sin(s.t*3)); txt(c,x_,0,0,sz,col,'a','m',max(7,sz*.09)); c.restore()
    def count(s,x,y,v,lab,e,col,fmt='{:.0f}',sz=230,light=False):
        if e<=0: return
        c=s.c; k=back(e/.3); c.save(); c.translate(x,y); c.scale(k,k); txt(c,fmt.format(v),0,0,sz,col,'a','m',14); c.restore(); txt(c,lab,x,y+sz*.78,62 if len(lab)<20 else 54,(1,1,1) if light else OL,'a','m',6 if light else 0)
    def year(s,x,y,v,lab,e):
        if e<=0: return
        c=s.c; k=back(e/.3); c.save(); c.translate(x,y); c.scale(k,k); c.rotate(-.05); rrect(c,-190,-90,380,180,22); fs(c,h('ffd23e'),9); txt(c,v,0,-4 if not lab else -18,130 if not lab else 112,OL); 
        if lab: txt(c,lab,0,58,34,OL,'p')
        c.restore()
    def cross(s,w,x,y,e):
        if e<=0: return
        s.pop(w,x,y,e,120,(1,1,1)); u=eo((e-.25)/.25)
        if u>0: line(s.c,[(x-230,y+20),(x-230+460*u,y-20)],h('ff3b3b'),20)
    def arrow(s,x,y,_a,_b,e,lab,world):
        """label at screen (x,y) pointing at a point given in the shot's current drawing space"""
        if e<=0: return
        c=s.c; X,Y=c.user_to_device(*world) if not s.ispaper else (world[0]+W/2,world[1]+H/2); X-=W/2; Y-=H/2; c.save(); c.identity_matrix(); c.translate(W/2,H/2); u=eo(e/.3); a=math.atan2(Y-y,X-x); w=tw(c,lab,84)/2+30
        sx=x+math.cos(a)*min(w,abs(66/max(.01,abs(math.sin(a))))); sy=y+math.sin(a)*66; ex=lerp(sx,X-math.cos(a)*26,u); ey=lerp(sy,Y-math.sin(a)*26,u); m=((sx+ex)/2+30*math.sin(a),(sy+ey)/2-30*math.cos(a))
        for col,wd in ((OL,26),(h('ffd23e'),14)): line(c,[(sx,sy),m,(ex,ey)],col,wd); q=math.atan2(ey-m[1],ex-m[0]); [line(c,[(ex,ey),(ex-46*math.cos(q+z),ey-46*math.sin(q+z))],col,wd) for z in (.55,-.55)]
        s.pop(lab,x,y,e,84,h('ffd23e')); c.restore()
    def place(s,key,fn,pan=0):
        if key not in _P:
            A,sf_=surf(W+460,H); c=C.Context(sf_); c.translate((W+460)/2,H/2); fn(c); src(c,rad(0,0,1330,(0,0,0,0.),(0,0,0,0.),(0,0,0,.5))); c.paint(); sf_.finish(); _P[key]=A
        x=int(cl(230+pan,0,459)); s.load(_P[key][:,x:x+W])
    def paper(s): s.load(paper()); s.ispaper=True
    def burst(s,col): s.load(burstbg(col))
    def gauge_big(s,v,x,y): txt(s.c,f'{v:,.0f}',x,y,250,(1,1,1),'a','m',16); txt(s.c,'METRES DOWN',x,y+190,78,h('ffd23e'),'a','m',8)
    def tile(s,i,x,y,sz,dark=False,lab=True,big=False):
        n,nm,dep,col,k=s.STOPS[i]; c=s.c; c.save(); c.translate(x,y); r=sz/2; rrect(c,-r,-r,sz,sz,sz*.07); fs(c,h('26233a') if dark else h(col),sz*.035); 
        c.save(); rrect(c,-r,-r,sz,sz,sz*.07); c.clip(); q=sz/640*k
        if not dark: src(c,rad(0,0,r*1.2,(1,1,1,.4),(1,1,1,0.))); c.paint()
        kw=dict(gulper=dict(k=1),goblin=dict(jaw=.9),angler=dict(mouth=.8)).get(n,{}); kw=EP.get('TILEKW',{}).get(n,kw); off=dict(vampire=(0,20),angler=(-30,30),gulper=(-90,0),goblin=(20,0)).get(n,EP.get('TILEOFF',{}).get(n,(0,0)))
        if dark: c.push_group(); c.scale(q,q); c.translate(*off); cast()[n](c,s.t,**kw); g=c.pop_group(); src(c,h('0d0b18')); c.mask(g)
        else: c.scale(q,q); c.translate(*off); cast()[n](c,s.t,**kw)
        c.restore(); rrect(c,-r,-r,sz,sz,sz*.07); fs(c,None,sz*.035)
        if dark: txt(c,'?',0,0,sz*.5,(1,1,1,.85),'a','m',5)
        c.restore()
    def board(s,ST,t,dark):
        c=s.c; s.load(paper()); s.ispaper=True
        for i in range(10):
            v=back((t-.05-i*.08)/.3)
            if t<.05+i*.08: continue
            x=-744+(i%5)*372; y=-285+(i//5)*400; c.save(); c.translate(x,y); c.scale(v,v); s.tile(i,0,0,286,dark=(dark and i not in EP.get('OPEN',(0,4,7)))); txt(c,lab(ST[i]) if not (dark and i==9) else (lab(ST[i]) if 'LAB' not in EP else EP.get('MLAB','Victim: ???')),0,182,48 if 'LAB' not in EP else 34,OL,'c'); c.restore()
    def dive(s,ST,n,t,d,myst):
        if 'DIVE' in EP: return EP['DIVE'](s,ST,n,t,d,myst)
        a=ST[n-1][2] if n else 332; b=ST[n][2]; u=ss(t/(d*.62)); v=lerp(a,b,u); s.bg(v,0,0,motes=False); s.streaks(t,2.6*(1-ss((t-d*.45)/(d*.3)))+.25); c=s.c
        s.put(sub,-640,lerp(-120,90,u)+16*math.sin(t*3),.62,mood='wow' if u<.9 else 'happy',look=(.7,.3)); txt(c,f'{v:,.0f} m',-560,-360,150,(1,1,1),'a','m',12)
        e=t-d*.40
        if e>0:
            k=back(e/.35); c.save(); c.translate(330,-40); c.scale(k,k); s.tile(n,0,0,560,dark=myst); c.restore(); s.pop('THE LAST STOP' if myst else ST[n][1],330,320,e-.12,120,h('ffd23e')); s.pop(f'#{n+1}',40,-330,e-.05,130,(1,1,1))
def zoomto(f,v,X,Y):
    e=v**1.7; z=math.exp(math.log(3.4)*e); m=min(1,e*1.8); fx=W/2+(X-W/2)*m; fy=H/2+(Y-H/2)*m; fx=min(max(fx,W/(2*z)),W-W/(2*z)); fy=min(max(fy,H/(2*z)),H-H/(2*z))
    f=cv2.warpAffine(f,np.float32([[z,0,W/2-z*fx],[0,z,H/2-z*fy]]),(W,H))
    if v>.55: b=int((v-.55)*40)*2+1; f=cv2.blur(f,(b,b)) if b>1 else f
    if v>.8: f=cv2.addWeighted(f,1,np.full_like(f,255),(v-.8)/.2,0)
    return f
def chunks(s):
    o=[];cur=[]
    for w in s.split():
        cur.append(w)
        if w=='T.': continue
        if len(cur)>=6 or (w[-1] in '.?!' ) or (w[-1]==',' and len(cur)>=3): o.append(' '.join(cur)); cur=[]
    if cur: (o.append(' '.join(cur)) if len(cur)>1 or not o or o[-1][-1] in '.?!' else o.__setitem__(-1,o[-1]+' '+cur[0]))
    q=[]
    for z in o:
        if q and ' ' not in z and q[-1][-1] not in '.?!,': q[-1]+=' '+z
        else: q.append(z)
    return q
NUM0=[('six thousand, nine hundred and fifty-seven','6,957'),('Eight thousand, three hundred and thirty-six','8,336'),('three hundred and thirty-two','332'),('nineteen thirty-nine','1939'),('nineteen twenty-five','1925'),('twenty twenty-five','2025'),('twenty twenty-two','2022'),('twenty thirteen','2013'),('twenty eighteen','2018'),('twenty nineteen','2019'),('two thousand and nine','2009'),('nought point nought nought one percent,','0.001%'),
 ('Six hundred metres','600 metres'),('Nine hundred metres','900 metres'),('Twelve hundred','1,200'),('Thirteen hundred','1,300'),('One thousand metres','1,000 metres'),('Two thousand metres','2,000 metres'),('Three thousand metres','3,000 metres'),('Five thousand metres','5,000 metres'),('seven thousand metres','7,000 metres'),('eight thousand metres','8,000 metres'),('five hundred kilos','500 kilos'),('eight hundred times','800 times')]
def say(s):
    for a,b in EP.get('SAY',[('anglerfish','angler fish')]): s=s.replace(a,b)
    return s
def subtext(s):
    for a,b in EP.get('NUM',NUM0): s=s.replace(a,b)
    return s
class Film:
    def __init__(s,g):
        EP.update(g); s.g=g; s.S=g['SCRIPT']; s.ST=g['STOPS']; J=json.load(open(f'{OUT}/voice.json')); s.L=[]; t=.25; s.V=[]; p=f'{OUT}/words.json'; s.WT=json.load(open(p)) if os.path.exists(p) else [[]]*len(s.S)
        for i,(tx,fn,md,o) in enumerate(s.S):
            v=J[i]; n=v+o.get('gap',EP.get('GAP',.14))
            if fn=='dive': n=max(n,EP.get('DIVEMIN',3.3))+.5
            s.V.append(v); s.L.append(t); t+=n
        s.END=t; s.D=[b-a for a,b in zip(s.L,s.L[1:]+[t])]; s.N=int(t*FPS); s.G=G_(); s.G.STOPS=s.ST; s.last=None; s.subs=[[(subtext(q)) for q in chunks(subtext(x[0]))] for x in s.S]
    def idx(s,t):
        i=0
        for k,a in enumerate(s.L):
            if a<=t+1e-6: i=k
        return i
    def raw(s,i,t):
        lt=max(0,t-(s.L[i] if i else 0)); d=s.D[i]+(s.L[0] if i==0 else 0); tx,fn,md,o=s.S[i]; CUR.update(t=tx,v=s.V[i],w=s.WT[i]); G=s.G; G.begin(t)
        s.pap=False
        if fn=='dive': G.dive(s.ST,o['n'],lt,d,o.get('mystery',0)); G.s.flush(); f=G.A[...,:3].copy(); v=(lt-(d-.6))/.6; return zoomto(f,cl(v),W/2+330,H/2-40) if v>0 else f
        G.c.save(); fn(G,lt,d); G.c.restore(); G.s.flush(); s.pap=G.ispaper; f=G.A[...,:3].copy()
        if G.flash>0: f=cv2.addWeighted(f,1,np.full_like(f,255),G.flash,0)
        return f
    def frame(s,n):
        t=n/FPS; i=s.idx(t); lt=t-s.L[i]; f=s.raw(i,t); pap=s.pap; f=np.ascontiguousarray(f)
        prev=s.S[i-1][1] if i else None
        if i and 0<=lt<.2 and prev!='dive':
            if s.last is None or s.last[0]!=i: s.last=(i,s.raw(i-1,s.L[i]-1/FPS))
            q=eo((lt+.02)/.22); sh=int(q*W); p=s.last[1]; cmp_=np.empty_like(f)
            if i%2: cmp_[:,:W-sh]=p[:,sh:]; cmp_[:,W-sh:]=f[:,:sh]
            else: cmp_[:,sh:]=p[:,:W-sh]; cmp_[:,:sh]=f[:,W-sh:]
            b=int(70*math.sin(math.pi*q))*2+1; f=cv2.blur(cmp_,(b,1)) if b>1 else cmp_
        elif i and lt<.18 and prev=='dive': f=cv2.addWeighted(f,1,np.full_like(f,255),1-lt/.18,0)
        return s.hud(f,t,i,lt,pap)
    def hud(s,f,t,i,lt,pap=False):
        ink,edge=(OL,(1,1,1)) if pap else ((1,1,1),OL)
        A=np.dstack([f,np.full((H,W),255,np.uint8)]); A,sf=surf(W,H,np.ascontiguousarray(A)); c=C.Context(sf); o=s.S[i][3]
        k=-1
        for j in range(i+1):
            if 'n' in s.S[j][3]: k=s.S[j][3]['n']
        if EP.get('HUD0',7)<=i<len(s.S)-2:
            x=1868; y0,y1=190,850; line(c,[(x,y0),(x,y1)],(0,0,0,.45),14,False); yy=y0+(y1-y0)*max(0,k)/9; line(c,[(x,y0),(x,yy)],h('ffd23e'),8,False)
            for j in range(10): y=y0+(y1-y0)*j/9; ell(c,x,y,17 if j==k else 11,f=h(s.ST[j][3]) if j<=k else (.2,.2,.3),lw=5); 
            if k<9: txt(c,'?',x,y1+44,46,(1,1,1),'a','m',5)
        if k>=0 and s.S[i][1]!='dive' and i<len(s.S)-EP.get('CHIPEND',6):
            n,nm,dep,col,_=s.ST[k]; hid=(k==9 and i<EP.get('REVEAL',0)) or i in EP.get('HIDE',()); nm='???' if hid else nm; w=tw(c,nm,46)+60; rrect(c,40,36,w,70,18); fs(c,h(col),6); txt(c,nm,40+w/2,71,46,(1,1,1),'a','m',4); txt(c,EP.get('MLAB','???') if hid else lab(s.ST[k]),62,138,38,ink,'a','l',5,edge)
        S=s.subs[i]; v=s.V[i]; raw=s.S[i][0]; wt=[sum(3 if ch in '.?!' else 2 if ch==',' else 1 for ch in q) for q in S]; a=0
        for q,z in zip(S,wt):
            e=v*z/sum(wt)
            if a<=lt<a+e or (q is S[-1] and a<=lt<a+e+.35): 
                txt(c,q.rstrip(',.'),W/2,1000,62,ink,'p','m',9,edge); break
            a+=e
        sf.flush(); r=A[...,:3]
        if t>s.END-.8: r=(r*max(0,(s.END-t)/.8)).astype(np.uint8)
        return r
def main(g):
    cmd=sys.argv[1]; EP.update(g)
    if cmd=='voice':
        import soundfile as sf; from kokoro_onnx import Kokoro
        k=None if g.get('ENGINE')=='pocket' else Kokoro('/home/claude/kok/kokoro-v1.0.onnx','/home/claude/kok/voices-v1.0.bin'); D=[]; os.makedirs(f'{OUT}/v',exist_ok=True)
        import hashlib
        if g.get('ENGINE')=='pocket':
            q=[]
            for tx,*_ in g['SCRIPT']:
                p=f"{OUT}/v/{hashlib.md5((say(tx)+g['V']+str(g['SPEED'])).encode()).hexdigest()[:10]}.wav"
                if not os.path.exists(p) and p not in [z['path'] for z in q]: q.append(dict(text=say(tx),path=p,voice=g['V']))
            if q: json.dump(q,open(f'{OUT}/jobs.json','w')); subprocess.run([os.environ.get('POCKET_PY','/home/claude/tts/v1/bin/python'),os.path.join(os.path.dirname(os.path.abspath(__file__)),'voice5.py'),f'{OUT}/jobs.json'],check=True)
        for i,(tx,*_) in enumerate(g['SCRIPT']):
            hs=hashlib.md5((say(tx)+g['V']+str(g['SPEED'])).encode()).hexdigest()[:10]; p=f'{OUT}/v/{hs}.wav'
            if not os.path.exists(p):
                sp=g['SPEED']*(.9 if len(tx)<12 else 1); x,sr=k.create(say(tx),voice=g['V'],speed=sp,lang='en-us'); a=np.abs(x); e=np.where(a>.012)[0]; x=x[max(0,e[0]-600):e[-1]+1400]; sf.write(p,x,sr)
            x,sr=sf.read(p); D.append(len(x)/sr); g.setdefault('_vp',[]).append(p)
        
        from faster_whisper import WhisperModel
        wm=WhisperModel('base.en',compute_type='int8'); WL=[]
        for i,p in enumerate(g['_vp']):
            x,sr=sf.read(p); y=np.interp(np.arange(0,len(x),sr/16000),np.arange(len(x)),x).astype(np.float32); y=np.concatenate([np.zeros(3200,np.float32),y,np.zeros(4800,np.float32)])
            ws=[(w.word,max(0,w.start-.2)) for sg in wm.transcribe(y,word_timestamps=True,beam_size=3)[0] for w in sg.words]; WL.append(ws)
            a=[norm(q) for q in g['SCRIPT'][i][0].split()]; b=[norm(q[0]) for q in ws]; miss=[q for q in a if q and q not in b]
            if len(miss)>1: print(i,'heard:',''.join(q[0] for q in ws),'| missing',miss)
        json.dump(WL,open(f'{OUT}/words.json','w')); json.dump(D,open(f'{OUT}/voice.json','w')); json.dump(g['_vp'],open(f'{OUT}/vpaths.json','w')); print('spoken',round(sum(D),1),'s'); F_=Film(g); print('film',round(F_.END/60,2),'min',F_.N,'frames')
    F=Film(g)
    if cmd=='sheet':
        a,b=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,len(F.S)); fr=[.75] if len(sys.argv)<5 else [float(z) for z in sys.argv[4].split(',')]; im=[]
        for i in range(a,min(b,len(F.S))):
            for q in fr: x=cv2.resize(F.frame(int((F.L[i]+F.D[i]*q)*FPS)),(384,216),interpolation=cv2.INTER_AREA); cv2.putText(x,str(i),(6,206),0,.6,(0,255,255),2); im.append(x)
        while len(im)%8: im.append(np.zeros_like(im[0]))
        cv2.imwrite('/tmp/sheet.jpg',np.vstack([np.hstack(im[j:j+8]) for j in range(0,len(im),8)]),[1,88])
    if cmd=='render':
        p,of=int(sys.argv[2]),int(sys.argv[3]); ed=[0]+[int(math.ceil(F.L[min(range(len(F.L)),key=lambda j:abs(F.L[j]-F.END*k/of))]*FPS)) for k in range(1,of)]+[F.N]
        o=f'{OUT}/part{p}.mp4'; T=o.replace('.mp4','_t.mp4'); P=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 21 -maxrate 1450k -bufsize 4M -pix_fmt yuv420p -g 60 {T}',shell=True,stdin=subprocess.PIPE)
        for n in range(ed[p],ed[p+1]): P.stdin.write(F.frame(n).tobytes())
        P.stdin.close(); assert P.wait()==0; os.rename(T,o); print('part',p,ed[p],ed[p+1])
    if cmd=='audio': audio(F,g)
    if cmd=='final':
        n=int(sys.argv[2]); open(f'{OUT}/l.txt','w').write(''.join(f"file 'part{k}.mp4'\n" for k in range(n))); o=f"{OUT}/{g['TITLE']}.mp4"
        subprocess.check_call(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{OUT}/l.txt','-i',f'{OUT}/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',o])
        print(round(os.path.getsize(o)/1e6,1),'MB'); print(subprocess.run(f'ffmpeg -nostdin -i "{o}" -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|LRA:|Peak:"',shell=True,capture_output=True,text=True).stdout)
def audio(F,g):
    sys.path.insert(0,os.path.join(HERE,'..','engine')); cwd=os.getcwd(); os.chdir(os.path.join(HERE,'..','engine'))
    from gen6 import SFXMAP; import music_engine as ME; os.chdir(cwd); import soundfile as sf
    sr=44100; N=int(F.END*sr)+sr; V=np.zeros(N); X=np.zeros(N); VP=json.load(open(f'{OUT}/vpaths.json'))
    def add(B,x,t,k=1.):
        i=max(0,int(t*sr)); x=np.asarray(x,float); n=min(len(x),len(B)-i); 
        if n>0: B[i:i+n]+=x[:n]*k
    nz=lambda x:np.asarray(x,float)/max(1e-6,np.abs(x).max()); T=lambda d:np.arange(int(d*sr))/sr
    ping=sum(np.pad(np.sin(2*np.pi*930*T(1.2))*np.exp(-T(1.2)*5)*.5**k,(int(k*.33*sr),int((3-k)*.33*sr))) for k in range(4))
    r=np.random.default_rng(1); bub=np.zeros(int(1.6*sr))
    for k in range(16): d=.05+.05*r.random(); q=T(d); f0=300+500*r.random(); add(bub,np.sin(2*np.pi*(f0*q+f0*3*q*q))*np.sin(np.pi*q/d),r.random()*1.4,.5)
    d=2.2; q=T(d); n=np.cumsum(r.standard_normal(len(q))); n=nz(n-np.convolve(n,np.ones(1200)/1200,'same')); fall=n*np.sin(np.pi*q/d)*.8+np.sin(2*np.pi*(190*q-32*q*q))*np.sin(np.pi*q/d)*.35
    q=T(1.7); hyp=np.sin(2*np.pi*(220*q+90*q*q)+3*np.sin(2*np.pi*7*q))*np.sin(np.pi*q/1.7)*.6+np.sin(2*np.pi*(331*q+130*q*q)+2*np.sin(2*np.pi*5*q))*np.sin(np.pi*q/1.7)*.3
    for i,(tx,fn,md,o) in enumerate(F.S):
        x,s=sf.read(VP[i]); x=np.interp(np.arange(0,len(x),s/sr),np.arange(len(x)),x); add(V,x,F.L[i]); CUR.update(t=tx,v=F.V[i],w=F.WT[i])
        if fn=='dive' and 'DIVE' in EP: add(X,hyp,F.L[i],.5); add(X,nz(SFXMAP['boom']),F.L[i]+F.D[i]*.4,.42)
        elif fn=='dive': add(X,fall,F.L[i],.55); add(X,ping,F.L[i]+F.D[i]*.4,.32); add(X,bub,F.L[i]+.2,.35)
        if fn=='dive': add(X,nz(SFXMAP['whoosh']),F.L[i]+F.D[i]-.5,.4)
        elif i and i%3!=1: add(X,nz(SFXMAP['whoosh']),F.L[i]-.08,.13)
        for w,off,nm,k in o.get('sfx',[]): add(X,nz(SFXMAP[nm]),F.L[i]+off+(cue(w,0) if w else 0),.34*k)
    tl=[];last=None
    for i,x in enumerate(F.S):
        if x[2]!=last: tl.append((max(0,F.L[i]-.1),x[2])); last=x[2]
    M=np.tanh(np.asarray(ME.gen(tl,F.END+1,seed=77),float)*.9); M=np.pad(M,(0,max(0,N-len(M))))[:N]; rms=lambda x:np.sqrt((x[np.abs(x)>1e-4]**2).mean())
    V*=.12/rms(V); M*=.0135/rms(M); X*=.62
    env=np.convolve(np.abs(V[::441]),np.ones(30)/30,'same'); duck=np.interp(np.arange(N),np.arange(len(env))*441,1-.45*np.clip(env/.05,0,1)); m=V+M*(.75+duck)+X*(.55+.45*duck); m[-sr*2:]*=np.linspace(1,0,sr*2); m=m[:int(F.END*sr)]
    sf.write(f'{OUT}/raw.wav',m/np.abs(m).max()*.9,sr)
    subprocess.check_call(f'ffmpeg -y -loglevel error -i {OUT}/raw.wav -af "highpass=f=55,acompressor=threshold=0.1:ratio=3:attack=6:release=160:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=9,volume=1.2dB,alimiter=limit=0.8:attack=2:release=60:level=false" -ar 48000 {OUT}/mix.wav',shell=True); print('mix ok; voice/music dB',round(20*math.log10(.12/.0135),1))
