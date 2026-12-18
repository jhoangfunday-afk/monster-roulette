import math, random
from art import *
INK=OL
def chupacabra(w=460,h=660,limp=False,mouth=True):
    s=SS(w,h); cx=w/2; sk=(104,128,96); dk=(66,84,62); bel=(176,186,140)
    for sg in(-1,1):
        s.rr([cx+sg*60-30,470,cx+sg*60+30,620],16,sk); s.ell([cx+sg*60-44,600,cx+sg*60+46,650],dk)
        for k in range(3): s.poly_o([(cx+sg*60-34+k*26,640),(cx+sg*60-26+k*26,662),(cx+sg*60-18+k*26,640)],(236,230,210),None)
    # spikes along back/shoulders
    for k in range(7):
        x=cx-150+k*50; hh=(26 if limp else 70)+(k%2)*10; ang=0 if not limp else 14
        s.poly_o([(x-20,230+abs(k-3)*8),(x+ang,230+abs(k-3)*8-hh),(x+20,230+abs(k-3)*8)],(230,60,60) if not limp else (170,90,90),INK,4)
    s.ell([cx-150,220,cx+150,520],sk); s.ell([cx-96,300,cx+96,500],bel,None)
    for sg in(-1,1):
        s.rr([cx+sg*150-(0 if sg>0 else 44),270,cx+sg*150+(44 if sg>0 else 0),470],20,sk)
        s.ell([cx+sg*150-32+(8 if sg>0 else -8),450,cx+sg*150+32+(8 if sg>0 else -8),520],dk)
        for k in range(3): s.poly_o([(cx+sg*150-24+k*17+(8 if sg>0 else -8),510),(cx+sg*150-16+k*17+(8 if sg>0 else -8),556),(cx+sg*150-8+k*17+(8 if sg>0 else -8),510)],(240,236,220),None)
    # head: wide snout
    s.ell([cx-110,60,cx+110,260],sk)
    for sg in(-1,1): s.poly_o([(cx+sg*70,90),(cx+sg*150,30),(cx+sg*118,130)],sk)
    s.ell([cx-70,150,cx+70,260],(128,150,112))
    for sg in(-1,1):
        s.ell([cx+sg*48-28,100,cx+sg*48+28,160],(255,250,230)); s.ell([cx+sg*48-13,114,cx+sg*48+13,146],(255,30,30),None); s.ell([cx+sg*48-5,122,cx+sg*48+5,138],(20,0,0),None)
        s.line([(cx+sg*48-34,92+(0 if limp else 0)),(cx+sg*48+34,(78 if not limp else 100)+(10 if sg<0 else 0))],INK,9)
    if mouth:
        s.rr([cx-54,196,cx+54,250],16,(30,8,14),None)
        for k in range(5): s.poly_o([(cx-48+k*24,198),(cx-40+k*24,226),(cx-32+k*24,198)],(250,246,230),None)
    else: s.arc([cx-40,200,cx+40,250],200,340,INK,8)
    s.ell([cx-10,170,cx+10,184],(40,30,30),None)
    return s.out()
def grandad(sit=False,w=560,h=800):
    s=SS(w,h); cx=w/2; skin=(240,200,170); card=(84,130,90); trou=(96,90,100)
    if sit:
        # folding chair
        s.poly_o([(cx-190,430),(cx+190,430),(cx+170,470),(cx-170,470)],(220,60,60)); 
        for k in range(8): s.line([(cx-176+k*46,434),(cx-172+k*46,466)],(255,255,255),8)
        s.line([(cx-160,470),(cx+140,740)],(110,110,120),12); s.line([(cx+160,470),(cx-140,740)],(110,110,120),12); s.line([(cx-190,430),(cx-210,250)],(110,110,120),10)
        s.rr([cx-120,300,cx+120,450],30,card); 
        s.rr([cx-150,430,cx+10,500],26,trou); s.rr([cx-10,430,cx+150,500],26,trou)
        s.rr([cx+60,470,cx+110,700],20,trou); s.rr([cx-110,470,cx-60,700],20,trou)
        s.rr([cx+40,690,cx+150,740],20,(150,90,60)); s.rr([cx-150,690,cx-40,740],20,(150,90,60))
        s.rr([cx-170,320,cx-110,470],26,card); s.ell([cx-170,450,cx-106,505],skin); s.rr([cx+110,320,cx+170,470],26,card); s.ell([cx+106,450,cx+170,505],skin)
        top=140
    else:
        for sg in(-1,1): s.rr([cx+sg*50-28,520,cx+sg*50+28,740],16,trou); s.rr([cx+sg*50-44,720,cx+sg*50+44,776],22,(150,90,60))
        s.rr([cx-130,290,cx+130,560],40,card); 
        for sg in(-1,1): s.rr([cx+sg*130-(0 if sg>0 else 46),300,cx+sg*130+(46 if sg>0 else 0),540],22,card); s.ell([cx+sg*130-30+(0 if sg>0 else 0),520,cx+sg*130+30,580],skin)
        top=120
    for k in range(4): s.ell([cx-6,top+210+k*46-(0 if not sit else -10),cx+6,top+222+k*46-(0 if not sit else -10)],(250,240,210),None) if not sit else None
    s.ell([cx-92,top-30,cx+92,top+170],skin)
    s.rr([cx-130,top-14,cx+120,top+34],18,(70,86,110)); s.poly_o([(cx-100,top-10),(cx-70,top-76),(cx+80,top-76),(cx+102,top-10)],(70,86,110))
    for sg in(-1,1):
        s.ell([cx+sg*40-26,top+54,cx+sg*40+26,top+100],(255,255,255),INK,4); s.ell([cx+sg*40-6,top+68,cx+sg*40+6,top+88],(30,30,40),None)
        s.line([(cx+sg*40-30,top+42),(cx+sg*40+30,top+46-10*sg*(-1))],(120,120,130),6)
    s.line([(cx-14,top+76),(cx+14,top+76)],(60,60,70),5)
    s.poly_o([(cx-60,top+112),(cx+60,top+112),(cx+44,top+140),(cx,top+128),(cx-44,top+140)],(220,220,226),INK,3)
    s.arc([cx-18,top+132,cx+18,top+152],200,340,INK,5)
    return s.out()
def kappa(w=420,h=640,water=True,sad=False):
    s=SS(w,h); cx=w/2; g=(88,170,96); dk=(52,120,70); shell=(150,100,50)
    for sg in(-1,1): s.rr([cx+sg*50-28,470,cx+sg*50+28,590],16,g); s.ell([cx+sg*50-48,570,cx+sg*50+48,620],g)
    s.ell([cx-130,230,cx+130,520],shell); 
    for k in range(3): s.line([(cx-70+k*70,250),(cx-70+k*70,500)],(110,70,30),6)
    s.ell([cx-100,250,cx+100,510],g); s.ell([cx-64,310,cx+64,500],(236,220,150),None)
    for sg in(-1,1):
        s.rr([cx+sg*112-(0 if sg>0 else 38),280,cx+sg*112+(38 if sg>0 else 0),470],18,g); s.ell([cx+sg*112-34,450,cx+sg*112+36,520],dk)
        for k in range(3): s.ell([cx+sg*112-26+k*20,505,cx+sg*112-8+k*20,530],g,INK,3)
    s.ell([cx-100,60,cx+100,260],g)
    s.ell([cx-70,10,cx+70,100],(150,200,230) if water else (180,150,110)); 
    if water: s.ell([cx-56,24,cx+56,80],(90,160,240),None)
    s.rr([cx-100,92,cx+100,112],10,(120,80,40),INK,4)
    for sg in(-1,1):
        s.ell([cx+sg*42-26,126,cx+sg*42+26,186],(255,255,255)); s.ell([cx+sg*42-9,144,cx+sg*42+9,170],(20,20,30),None)
    s.poly_o([(cx-30,196),(cx+30,196),(cx+22,228),(cx-22,228)],(250,200,60),INK,4)
    if sad: s.line([(cx-60,118),(cx-20,132)],INK,7); s.line([(cx+60,118),(cx+20,132)],INK,7)
    return s.out()
def dad(item=None,w=460,h=800):
    s=SS(w,h); cx=w/2; skin=(236,190,150)
    for sg in(-1,1): s.rr([cx+sg*44-24,520,cx+sg*44+24,720],14,skin); s.rr([cx+sg*44-36,710,cx+sg*44+40,760],16,(180,120,60))
    s.rr([cx-100,470,cx+100,560],22,(60,120,200))
    s.rr([cx-120,250,cx+120,500],38,(250,120,60))
    for k in range(6):
        s.ell([cx-90+k*30,290+(k%3)*50,cx-70+k*30,310+(k%3)*50],(255,230,60),None)
    for sg in(-1,1): s.rr([cx+sg*120-(0 if sg>0 else 44),260,cx+sg*120+(44 if sg>0 else 0),470],20,skin); s.ell([cx+sg*120-26,450,cx+sg*120+28,505],skin)
    s.ell([cx-84,40,cx+84,230],skin)
    s.ell([cx-90,26,cx+90,110],(70,50,40)); 
    s.arc([cx-74,150,cx+74,260],10,170,(90,66,52),24)
    for sg in(-1,1): s.ell([cx+sg*34-26,96,cx+sg*34+26,134],(30,30,40)); 
    s.line([(cx-8,112),(cx+8,112)],(30,30,40),6); s.arc([cx-30,150,cx+30,196],20,160,INK,6)
    if item=='cuc': s.rr([cx+120,300,cx+150,470],14,(60,150,60)); s.ell([cx+116,290,cx+154,318],(110,190,90))
    return s.out()
def collie(w=560,h=420,crouch=False):
    s=SS(w,h); k=(24,24,32); wh=(246,246,246); y0=30 if crouch else 0
    # tail
    s.poly_o([(60,180+y0),(0,230+y0),(24,270+y0),(110,230+y0)],k)
    s.ell([60,150+y0,400,330+y0],k); s.ell([120,230+y0,330,330+y0],wh,None)
    for x in (110,160,300,350): s.rr([x,290+y0,x+36,400],14,k if x<200 else k); s.rr([x-2,372,x+40,404],14,wh)
    # neck/head
    s.poly_o([(340,200+y0),(420,150+y0),(470,230+y0),(390,300+y0)],k)
    s.ell([380,100+y0,520,230+y0],k); s.poly_o([(440,170+y0),(556,200+y0),(540,236+y0),(440,236+y0)],k); s.ell([524,190+y0,556,214+y0],(10,10,14),None)
    s.poly_o([(470,100+y0),(500,150+y0),(520,130+y0)],wh,None)
    s.poly_o([(392,96+y0),(404,30+y0),(432,92+y0)],k); s.poly_o([(440,92+y0),(470,34+y0),(486,100+y0)],k)
    s.ell([448,132+y0,476,160+y0],(255,255,255),INK,3); s.ell([458,140+y0,470,154+y0],(40,20,10),None)
    return s.out()
def farmer(w=420,h=800):
    s=SS(w,h); cx=w/2; skin=(236,196,160); rob=(120,70,160)
    for sg in(-1,1): s.rr([cx+sg*44-26,540,cx+sg*44+26,720],14,(180,120,100)); s.rr([cx+sg*44-34,690,cx+sg*44+36,780],18,(40,110,60))
    s.poly_o([(cx-110,260),(cx+110,260),(cx+140,640),(cx-140,640)],rob); s.line([(cx,270),(cx,640)],(80,40,110),8)
    s.rr([cx-120,440,cx+120,470],10,(220,200,70),None)
    for sg in(-1,1): s.rr([cx+sg*120-(0 if sg>0 else 44),270,cx+sg*120+(44 if sg>0 else 0),480],22,rob); s.ell([cx+sg*120-26,462,cx+sg*120+28,516],skin)
    s.ell([cx-84,50,cx+84,250],skin)
    for k in range(7): s.poly_o([(cx-80+k*26,60),(cx-70+k*26,-4-(k%3)*8),(cx-52+k*26,64)],(96,70,50),None)
    for sg in(-1,1): s.ell([cx+sg*36-22,128,cx+sg*36+22,174],(255,255,255),INK,4); s.ell([cx+sg*36-6,140,cx+sg*36+6,162],(30,30,40),None); s.line([(cx+sg*36-26,112),(cx+sg*36+26,106+8*(-sg))],INK,6)
    s.arc([cx-36,188,cx+36,240],20,160,INK,6)
    return s.out()
def sheep(w=300,h=240):
    s=SS(w,h); k=(30,30,36)
    for x in (80,130,170,215): s.rr([x,150,x+14,225],6,k,None)
    for (x,y,r) in [(70,90,50),(120,70,56),(180,76,56),(220,100,48),(150,110,60),(100,110,50),(200,120,44)]: s.ell([x-r,y-r+10,x+r,y+r+10],(250,250,248))
    s.ell([208,66,282,150],k); s.poly_o([(212,70),(190,100),(224,100)],k,None); s.ell([236,96,250,110],(255,255,255),None); s.ell([240,100,246,108],(10,10,10),None)
    return s.out()
def onion(w=70,h=84):
    s=SS(w,h); s.poly_o([(35,0),(44,24),(26,24)],(110,150,60),INK,3); s.ell([6,20,64,80],(230,170,70)); s.arc([14,30,56,76],200,320,(255,220,140),4); return s.out()
def cucumber(w=170,h=60):
    s=SS(w,h); s.rr([4,10,166,50],22,(60,150,60)); s.line([(30,22),(60,26)],(120,200,110),5); s.line([(90,32),(130,28)],(120,200,110),5); return s.out()
def fish(w=160,h=90):
    s=SS(w,h); s.poly_o([(20,45),(0,10),(0,80)],(70,150,230),INK,4); s.ell([14,14,140,76],(110,180,250)); s.ell([108,34,120,46],(255,255,255),INK,3); s.arc([120,36,140,56],200,340,INK,3); return s.out()
def sandwich(w=120,h=90):
    s=SS(w,h); s.rr([4,40,116,80],14,(220,170,90)); s.rr([10,28,110,48],8,(90,180,70),None); s.rr([4,10,116,36],14,(230,180,100)); return s.out()
def coolbox(w=260,h=200):
    s=SS(w,h); s.rr([4,40,256,196],22,(70,130,220)); s.rr([0,10,260,56],18,(240,240,250)); s.rr([100,0,160,24],10,(60,60,80),INK,4); return s.out()
def bottle(w=40,h=110):
    s=SS(w,h); s.rr([8,30,32,106],10,(150,90,30)); s.rr([14,0,26,36],4,(150,90,30)); s.rr([10,58,30,86],3,(250,240,210),None); return s.out()
