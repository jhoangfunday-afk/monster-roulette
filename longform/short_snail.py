import os; os.environ['LF_OUT']='/home/claude/sh1'
from vert import *
import vert
V='am_fenrir'; SPEED=1.16; TITLE='Short 1 - Deadly Snail'
STOPS=[('snail','x','x','2ea89a',1)]*10; NUM=[('fourteen thousand','14,000'),('number five','number 5'),('forty','40')]; SAY=[]
def sn(c,t=0,**k): bugs.snail(c,t)
def a1(G,t,d):
    G.place('v_pond',v_pond,0); G.shake(t-cue('put',d),16); F(G,sn,-10,190,lerp(1.35,1.5,t/d)); b=cue('put',d)
    for i,(w,f,s) in enumerate((('sharks',shark,.36),('lions',lion,.72),('bears',bear,.78))):
        e=t-cue(w,d)+.1
        if e>0: k=back(e/.28); c=G.c; c.save(); c.translate(-340+i*340,-440); c.scale(k,k); rrect(c,-160,-160,320,320,28); fs(c,h(['3a9ad0','f0a040','8ac46a'][i]),12); c.save(); rrect(c,-160,-160,320,320,28); c.clip(); c.scale(s,s); f(c,t); c.restore(); c.restore()
    G.pop('ALL OF THEM',0,-690,t-b,150,h('ff3b3b'))
def a2(G,t,d): G.place('v_pond',v_pond,0); F(G,sn,0,190,1.45); G.cross('BITES',-0,-560,t-cue('bite',d)); G.cross('CHASES',0,-370,t-cue('chase',d))
def a3(G,t,d):
    G.burst('1f6a8a'); F(G,sn,-60,-330,1.2); r=random.Random(8); a=cue('full',d); L=__import__('deadliest').larva
    for i in range(50):
        q=t-a+.2-i*.02
        if q>0: L(G.c,lerp(60,r.uniform(-480,560),eo(q/1.)),lerp(-300,r.uniform(-120,380),eo(q/1.))+16*math.sin(t*3+i),t,.95)
def a4(G,t,d):
    G.burst('2ea89a'); c=G.c; c.rectangle(60,-1000,900,2000); fs(c,h('f1c39b'),14); c.rectangle(170,-1000,900,2000); fs(c,h('ffb0a8'),0); a=cue('skin',d); L=__import__('deadliest').larva
    for i in range(9): y=-640+i*118; u=cl((t-i*.05)/max(.5,a)); L(c,lerp(-640,20+330*ss((t-a+.35)/.8),ss(u))+i%3*50,y,t,1.5)
    G.pop('NO THANKS',0,-780,t-a+.1,170,YEL)
def a5(G,t,d):
    G.paper(); c=G.c; a=cue('fourteen',d); b=cue('six',d); u=ss((t-a+.2)/.7); rrect(c,-420,330-760*u,340,max(1,760*u),16); fs(c,h('2ea89a'),12); F(G,sn,-250,280,.55); G.pop('14,000',-250,330-760*u-90,t-a,180,h('2ea89a')); e=t-b
    if e>0: rrect(c,90,326,340,5,2); fs(c,h('ff3b3b'),8); F(G,shark,250,200,.34); G.pop('ABOUT 6',260,20,e,160,h('ff3b3b'))
def a6(G,t,d): G.burst('ffb43d'); F(G,sn,0,160,1.4); G.pop('#5?!',0,-450,t-cue('number',d),330,(1,1,1))
def a7(G,t,d): G.place('v_dark',v_dark,0); G.cam(lerp(1,1.12,t/d)); c=G.c; glow(c,0,-160,620,(1,.25,.35),.4+.2*math.sin(t*6)); ell(c,0,-160,340,f=h('0d0b18'),lw=16,ol=YEL); txt(c,'#1',0,-160,340,(1,1,1),'a','m',16); q=t*3; line(c,[(360*math.cos(q),-160+360*math.sin(q)),(300*math.cos(q),-160+300*math.sin(q))],h('ff3b3b'),26); G.pop('TICK TOCK',0,-660,t-cue('forty',d),170,YEL)
SCRIPT=[
("This snail kills more people than sharks, lions, and bears, put together.",a1,'chaos',{'sfx':[(None,.05,'whoosh2',.7),('sharks',0,'pop',.8),('lions',0,'pop',.8),('bears',0,'pop',.8),('put',0,'boom',1)]}),
("It doesn't bite. It doesn't even chase you.",a2,'warm',{'sfx':[('bite',0,'pop',.7),('chase',0,'pop',.7)]}),
("But some of them are full of baby worms.",a3,'ominous',{'sfx':[('full',0,'riser',.8)]}),
("And if you stand in the water, they swim straight through your skin.",a4,'chaos',{'sfx':[('skin',0,'boom',.9)]}),
("That kills around fourteen thousand people a year. Sharks? About six.",a5,'tense',{'sfx':[('fourteen',0,'riser',.6),('six',0,'womp',.9)]}),
("And this snail is only number five.",a6,'fight',{'sfx':[('number',0,'boom',.9)]}),
("Number one kills somebody, about every forty seconds.",a7,'ominous',{'sfx':[('forty',0,'heart',.9)]}),
("See what it is in the full video.",cta('123a6a','/home/claude/monster-roulette/thumbnails/deadliest-A.jpg','full'),'fight',{'gap':.9,'sfx':[('full',0,'bell',.7)]}),
]
if __name__=='__main__': main(globals())
