import os; os.environ['LF_OUT']='/home/claude/sh2'
from vert import *
from bugs import cricket,hairworm,frog,human
V='am_fenrir'; SPEED=1.16; TITLE='Short 2 - Mind Control Worm'
STOPS=[('cricket','x','x','2ec4b6',1)]*10; NUM=[('ten times','10 times'),('number four','number 4'),('ten parasites','10 parasites')]; SAY=[]
def b1(G,t,d): G.place('v_pond',v_pond,0); a=cue('jump',d); F(G,cricket,-60+10*math.sin(t*22),60,lerp(1.05,1.25,t/d),hyp=1,walk=.6); G.pop('UH OH',0,-520,t-cue("can't",d),230,h('ff3b3b'))
def b2(G,t,d): G.burst('6a3a9a'); F(G,cricket,-40,40,1.3,hyp=1,walk=0); G.pop('HELP',0,-480,t-cue('idea',d),230,YEL)
def b3(G,t,d):
    G.paper(); b=cue('ten',d); c=G.c; F(G,cricket,-30,-330,1.2,wormy=1,walk=0)
    if t>b-.1: u=eo((t-b+.1)/1.); P=[(lerp(-440,440,(lambda q:q if int(k/20)%2==0 else 1-q)((k%20)/19)),-60+int(k/20)*110+14*math.sin(k*.9+t*4)) for k in range(int(80*u)+1)]; line(c,P,OL,30); line(c,P,h('ffe0b8'),18); G.pop('10x LONGER',0,-690,t-b,170,YEL)
def b4(G,t,d):
    G.place('v_pond',v_pond,0); a=cue('jumps',d); e=(t-a)/.6
    if e<0: F(G,cricket,lerp(-420,-200,ss(t/a)),40,.95,hyp=1,walk=1.2)
    elif e<1: F(G,cricket,lerp(-200,120,e),40-420*math.sin(math.pi*e)+200*e*e,.95,rot=-.6+1.6*e,hyp=1,air=1)
    else: G.splash(120,240,t-a-.6); G.pop('SPLASH',0,-430,t-a-.6,210,h('9fe8ff'))
def b5(G,t,d):
    G.place('v_deep',v_deep,0); F(G,cricket,-130,-420+10*math.sin(t*2),.9,walk=.2); c=G.c; u=ss(t/(d*.9)); P=[(-300+0*k+(k*26 if k<26 else (52-k)*26)+0,-330+k*13+34*math.sin(k*.7-t*4)) for k in range(int(3+50*u))]; line(c,P,OL,32); line(c,P,h('ffe0b8'),20); x,y=P[-1]; ell(c,x,y,40,34,f=h('ffe0b8'),lw=8); eye(c,x-12,y-10,15,h('7fe04a'),lw=4); eye(c,x+16,y-10,13,h('7fe04a'),lw=4); G.pop('STILL GOING',0,-690,t-cue('out',d)-.6,150,YEL)
def b6(G,t,d):
    G.burst('2ec4b6'); a=cue('climbs',d); g=cue('eats',d); L=ss((t-a)/1.); F(G,frog,0,-60,1.75,open_=1 if g-.15<t<g+.25 else min(1,L*4),sick=1 if t>a-.2 else 0)
    if t<g+.05: F(G,cricket,lerp(380,120,ss(t/g)),lerp(-560,-120,ss(t/g)),.45,flip=1)
    G.pop('GULP',0,-600,(t-g-.1) if t<a else 0,220,YEL)
    if L>.02: F(G,hairworm,0,-110,1.0,rot=-1.1,L=L*.8); G.pop('NOPE',0,-600,t-a-.1,230,h('ff3b3b'))
def b7(G,t,d): G.place('v_dark',v_dark,0); G.cam(lerp(1,1.15,t/d)); glow(G.c,0,-150,620,(1,.3,.4),.4); ell(G.c,0,-150,330,f=h('0d0b18'),lw=16,ol=YEL); G.pop('?',0,-150,t-.2,430,(1,1,1))
SCRIPT=[
("This cricket is about to jump into a pond. He can't swim.",b1,'chaos',{'sfx':[(None,.05,'whoosh2',.8),("can't",0,'boom',.9)]}),
("But it isn't his idea.",b2,'ominous',{'sfx':[('idea',0,'womp',.7)]}),
("There's a worm inside him, about ten times longer than he is.",b3,'tense',{'gap':.35,'sfx':[('worm',0,'boom',.7),('ten',0,'riser',.6)]}),
("It needs to get to water. So he jumps.",b4,'fight',{'gap':1.0,'sfx':[('jumps',0,'whoosh2',.8),('jumps',.6,'splash',1)]}),
("And out it comes. And out. And out.",b5,'ominous',{}),
("And if a frog eats him first? The worm just climbs out of the frog.",b6,'chaos',{'gap':.7,'sfx':[('eats',0,'womp',.9),('climbs',0,'splash',.7)]}),
("This is one of ten parasites that control their victims. And the last victim, is closer than you think.",b7,'ominous',{'sfx':[('last',0,'heart',.9),('closer',0,'boom',.9)]}),
("See them all in the full video.",cta('5a2a7a','/home/claude/monster-roulette/thumbnails/parasites-v2.jpg','full'),'fight',{'gap':.9,'sfx':[('full',0,'bell',.7)]}),
]
if __name__=='__main__': main(globals())
