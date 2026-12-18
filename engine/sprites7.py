import math
from art import *
INK=OL
def werewolf(w=480,h=780,mouth=True):
    s=SS(w,h); cx=w/2; fur=(110,96,90); dk=(70,60,58); bel=(170,150,140)
    for sg in(-1,1):
        s.poly_o([(cx+sg*30,520),(cx+sg*100,520),(cx+sg*110,700),(cx+sg*40,700)],fur); s.poly_o([(cx+sg*30,690),(cx+sg*120,690),(cx+sg*130,740),(cx+sg*20,740)],dk)
        for k in range(3): s.poly_o([(cx+sg*(40+k*30),738),(cx+sg*(50+k*30),770),(cx+sg*(60+k*30),738)],(240,236,220),None)
    s.rr([cx-120,500,cx+120,600],30,(60,70,110))
    for k in range(5): s.poly_o([(cx-120+k*48,590),(cx-96+k*48,625),(cx-72+k*48,590)],(60,70,110),None)
    s.poly_o([(cx-150,250),(cx+150,250),(cx+120,520),(cx-120,520)],fur); s.ell([cx-80,300,cx+80,500],bel,None)
    for sg in(-1,1):
        s.poly_o([(cx+sg*140,260),(cx+sg*200,300),(cx+sg*190,500),(cx+sg*140,500)],fur); s.ell([cx+sg*165-40,470,cx+sg*165+40,540],dk)
        for k in range(3): s.poly_o([(cx+sg*165-28+k*22,530),(cx+sg*165-20+k*22,580),(cx+sg*165-12+k*22,530)],(250,246,230),None)
    # head
    for sg in(-1,1): s.poly_o([(cx+sg*40,90),(cx+sg*110,0),(cx+sg*120,120)],fur)
    s.ell([cx-110,60,cx+110,270],fur); s.poly_o([(cx-60,170),(cx+60,170),(cx+50,300),(cx-50,300)],dk)
    s.ell([cx-24,276,cx+24,306],(20,16,16),None)
    for sg in(-1,1):
        s.ell([cx+sg*48-26,120,cx+sg*48+26,170],(255,214,60)); s.ell([cx+sg*48-7,128,cx+sg*48+7,162],(20,10,10),None); s.line([(cx+sg*48-34,110),(cx+sg*48+30,124-(14 if sg>0 else -14))],INK,9)
    if mouth:
        s.rr([cx-46,230,cx+46,270],12,(60,10,20),None)
        for k in range(4): s.poly_o([(cx-40+k*24,232),(cx-32+k*24,254),(cx-24+k*24,232)],(250,246,230),None)
    return s.out()
def pumpkin(w=200,h=190,lit=True):
    s=SS(w,h); s.rr([92,0,108,40],6,(70,110,50))
    for dx in (-50,0,50): s.ell([w/2+dx-60,30,w/2+dx+60,185],(240,130,30))
    s.ell([w/2-60,30,w/2+60,185],(250,150,40))
    eye=(255,240,120) if lit else (30,16,10)
    for sg in(-1,1): s.poly_o([(w/2+sg*30-22,100),(w/2+sg*30+22,100),(w/2+sg*30,66)],eye,None)
    s.poly_o([(w/2-50,130),(w/2+50,130),(w/2+36,160),(w/2+18,145),(w/2,162),(w/2-18,145),(w/2-36,160)],eye,None)
    return s.out()
def horseman(w=520,h=840,head=True):
    s=SS(w,h); cx=w/2; coat=(36,30,46); cape=(120,20,30)
    s.poly_o([(cx-190,150),(cx+190,150),(cx+230,780),(cx-230,780)],cape)
    for sg in(-1,1): s.rr([cx+sg*55-30,560,cx+sg*55+30,790],14,(30,26,30)); s.rr([cx+sg*55-44,760,cx+sg*55+46,820],18,(60,40,30))
    s.poly_o([(cx-130,140),(cx+130,140),(cx+150,600),(cx-150,600)],coat)
    for k in range(5): s.ell([cx-8,190+k*80,cx+8,206+k*80],(210,180,80),None)
    s.rr([cx-150,440,cx+150,470],8,(90,60,40),None)
    s.poly_o([(cx-70,100),(cx+70,100),(cx+50,150),(cx-50,150)],(230,226,220)); s.ell([cx-36,84,cx+36,112],(120,20,20))
    for sg in(-1,1): s.rr([cx+sg*140-(0 if sg>0 else 50),160,cx+sg*140+(50 if sg>0 else 0),500],24,coat); s.ell([cx+sg*165-32,480,cx+sg*165+32,540],(200,200,210))
    out=s.out()
    if head:
        p=pumpkin().resize((150,142)); out.alpha_composite(p,(int(w/2+165-75),int(400)))
    return out
def banshee(w=460,h=860,scream=True):
    s=SS(w,h); cx=w/2; dr=(200,220,240); hair=(240,244,250)
    s.poly_o([(cx-130,300),(cx+130,300),(cx+200,700),(cx+120,780),(cx+60,700),(cx,840),(cx-60,700),(cx-120,780),(cx-200,700)],dr)
    for sg in(-1,1): s.poly_o([(cx+sg*110,320),(cx+sg*220,420),(cx+sg*200,460),(cx+sg*100,400)],dr); s.ell([cx+sg*215-26,410,cx+sg*215+26,470],(230,236,245))
    s.poly_o([(cx-120,80),(cx+120,80),(cx+150,520),(cx+90,420),(cx-90,420),(cx-150,520)],hair)
    s.ell([cx-90,70,cx+90,290],(214,226,236))
    for sg in(-1,1): s.ell([cx+sg*38-24,140,cx+sg*38+24,200],(20,20,40))
    if scream: s.ell([cx-34,210,cx+34,290],(20,20,40))
    else: s.line([(cx-24,250),(cx+24,250)],INK,6)
    return s.out()
def wendigo(w=480,h=940):
    s=SS(w,h); cx=w/2; sk=(150,150,160); dk=(100,100,112); bone=(236,230,214)
    for sg in(-1,1):
        s.line([(cx+sg*40,600),(cx+sg*60,900)],sk,36); s.poly_o([(cx+sg*60-30,890),(cx+sg*60+30,890),(cx+sg*60+46,930),(cx+sg*60-46,930)],dk)
    s.poly_o([(cx-90,330),(cx+90,330),(cx+70,620),(cx-70,620)],sk)
    for k in range(5): s.arc([cx-70,360+k*40,cx+70,420+k*40],200,340,dk,5)
    for sg in(-1,1):
        s.line([(cx+sg*80,350),(cx+sg*170,560),(cx+sg*190,760)],sk,30)
        for k in range(4): s.line([(cx+sg*190,760),(cx+sg*(170+k*14),830)],bone,8)
    # antlers
    for sg in(-1,1):
        s.line([(cx+sg*50,140),(cx+sg*120,60),(cx+sg*200,10)],bone,14); s.line([(cx+sg*120,60),(cx+sg*110,0)],bone,12); s.line([(cx+sg*160,34),(cx+sg*200,70)],bone,10)
    s.poly_o([(cx-70,120),(cx+70,120),(cx+50,300),(cx,340),(cx-50,300)],bone)
    for sg in(-1,1): s.ell([cx+sg*30-22,170,cx+sg*30+22,226],(20,16,24)); s.ell([cx+sg*30-6,192,cx+sg*30+6,204],(255,255,255),None)
    for k in range(4): s.line([(cx-24+k*16,290),(cx-24+k*16,310)],(20,16,24),5)
    return s.out()
def mothman(w=760,h=820,eyes=True):
    s=SS(w,h); cx=w/2; body=(40,36,46); wing=(56,48,60); vein=(80,70,86)
    for sg in(-1,1):
        s.poly_o([(cx+sg*60,260),(cx+sg*360,120),(cx+sg*370,420),(cx+sg*260,600),(cx+sg*80,520)],wing)
        for k in range(3): s.line([(cx+sg*70,300+k*60),(cx+sg*(330-k*40),160+k*140)],vein,6)
    for sg in(-1,1): s.rr([cx+sg*40-22,560,cx+sg*40+22,780],10,body); s.poly_o([(cx+sg*40-40,770),(cx+sg*40+40,770),(cx+sg*40,810)],(20,16,24))
    s.ell([cx-90,220,cx+90,600],body)
    s.ell([cx-90,90,cx+90,270],body)
    for sg in(-1,1): s.line([(cx+sg*40,100),(cx+sg*110,10)],body,8); s.ell([cx+sg*110-14,0,cx+sg*110+14,24],body,None)
    if eyes:
        for sg in(-1,1): s.ell([cx+sg*44-38,140,cx+sg*44+38,210],(255,40,40)); s.ell([cx+sg*44-14,158,cx+sg*44+10,180],(255,200,200),None)
    return s.out()
def binlid(w=200,h=200):
    s=SS(w,h); s.ell([6,6,194,194],(170,176,186)); s.ell([30,30,170,170],(150,156,166),None); s.rr([80,90,120,110],8,(80,80,90)); return s.out()
def hoover(w=260,h=420):
    s=SS(w,h); s.rr([110,0,130,300],8,(120,120,130)); s.rr([60,0,180,30],12,(40,40,50)); s.rr([40,260,220,370],30,(220,60,60)); s.ell([50,350,100,400],(40,40,50)); s.ell([160,350,210,400],(40,40,50)); return s.out()
def hairdryer(w=220,h=180):
    s=SS(w,h); s.rr([10,20,170,90],30,(255,120,180)); s.rr([150,30,210,80],10,(80,80,90)); s.rr([60,80,100,170],14,(255,120,180)); return s.out()
def gashadokuro(w=1000,h=1300):
    s=SS(w,h); cx=w/2; b=(236,228,206); dk=(30,22,30)
    # spine + ribs
    for k in range(9): s.rr([cx-22,520+k*80,cx+22,580+k*80],10,b)
    for k in range(6):
        y=560+k*70
        for sg in(-1,1): s.arc([cx+sg*20-(230-k*20 if sg>0 else 0)- (0 if sg>0 else 230-k*20),y-40,cx+sg*20+(230-k*20 if sg>0 else 0)+(0 if sg>0 else 0),y+80],180+(0 if sg>0 else 0),360,b,18) if False else None
        s.arc([cx-240+k*18,y-30,cx+240-k*18,y+110],200,340,b,20)
    # shoulders + arms
    s.line([(cx-260,500),(cx+260,500)],b,34)
    for sg in(-1,1):
        s.line([(cx+sg*260,500),(cx+sg*400,820)],b,40); s.line([(cx+sg*400,820),(cx+sg*330,1080)],b,34); s.ell([cx+sg*400-34,786,cx+sg*400+34,854],b)
        for k in range(4): s.line([(cx+sg*330,1080),(cx+sg*(300+k*30),1180+abs(k-1.5)*14)],b,16)
    # skull
    s.ell([cx-230,40,cx+230,440],b); s.rr([cx-150,330,cx+150,500],40,b)
    for sg in(-1,1): s.ell([cx+sg*95-70,180,cx+sg*95+70,320],dk); s.ell([cx+sg*95-18,232,cx+sg*95+18,268],(255,50,40),None)
    s.poly_o([(cx-30,330),(cx+30,330),(cx,380)],dk)
    for k in range(7): s.rr([cx-140+k*40,420,cx-110+k*40,480],6,(250,246,232))
    s.line([(cx-200,130),(cx-120,190)],(200,190,170),6); s.line([(cx+150,90),(cx+190,160)],(200,190,170),6)
    return s.out()
