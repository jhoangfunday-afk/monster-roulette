import math
from art import *
INK=OL
def elsilbon(w=420,h=900,mouth=False,bag=True):
    s=SS(w,h); cx=w/2
    # legs long thin
    for sg in(-1,1):
        s.rr([cx+sg*34-18,520,cx+sg*34+18,840],14,(66,52,48)); s.rr([cx+sg*34-30,826,cx+sg*34+34,880],16,(40,30,26))
    # torso tall poncho
    s.poly_o([(cx-100,250),(cx+100,250),(cx+130,580),(cx-130,580)],(120,88,64))
    for k in range(5): s.line([(cx-90+k*45,250),(cx-110+k*55,575)],(92,66,48),6)
    s.poly_o([(cx-130,560),(cx-110,610),(cx-70,570),(cx-40,620),(cx,570),(cx+40,620),(cx+80,570),(cx+110,610),(cx+130,560)],(120,88,64))
    # arms long
    for sg in(-1,1):
        s.rr([cx+sg*112-(0 if sg>0 else 28),260,cx+sg*112+(28 if sg>0 else 0),620],14,(214,206,190)); s.ell([cx+sg*112-26+(0 if sg<0 else 6),600,cx+sg*112+38-(0 if sg>0 else 6),664],(226,218,200))
    if bag:
        s.ell([cx-190,300,cx-40,520],(150,120,80)); s.line([(cx-120,300),(cx-100,250)],INK,6)
        for (bx,by,ro) in((-160,300,-40),(-120,285,20),(-80,310,60),(-175,340,-70)):
            s.line([(cx+bx,by),(cx+bx+ro*0.5,by-70)],(244,240,226),12); s.ell([cx+bx-12,by-8,cx+bx+12,by+12],(244,240,226),None)
    # head: skull-ish long
    s.ell([cx-70,70,cx+70,260],(230,226,208))
    s.rr([cx-48,220,cx+48,276],18,(230,226,208))
    for sg in(-1,1): s.ell([cx+sg*30-22,130,cx+sg*30+22,186],(18,14,26),None); s.ell([cx+sg*30-6,150,cx+sg*30+6,164],(255,90,60),None)
    s.poly_o([(cx-8,196),(cx+8,196),(cx+2,214),(cx-2,214)],(40,30,36),None)
    if mouth: s.ell([cx-18,232,cx+18,268],(30,14,20)); 
    else:
        s.line([(cx-34,244),(cx+34,244)],INK,6)
        for k in range(7): s.line([(cx-30+k*10,236),(cx-30+k*10,254)],INK,4)
    # hat (wide straw)
    s.ell([cx-170,60,cx+170,120],(214,176,98)); s.poly_o([(cx-70,76),(cx-56,0),(cx+56,0),(cx+70,76)],(214,176,98)); s.rr([cx-66,50,cx+66,76],6,(110,30,30),None)
    return s.out()
def reaper(w=420,h=800):
    s=SS(w,h); cx=w/2
    s.line([(cx+150,60),(cx+150,780)],(110,80,56),14); s.poly_o([(cx+150,70),(cx+150,10),(cx+60,0),(cx-10,40),(cx+60,36),(cx+120,60)],(200,210,230),INK,5)
    s.poly_o([(cx-70,220),(cx+70,220),(cx+190,780),(cx-190,780)],(26,22,44))
    s.poly_o([(cx-190,780),(cx-170,740),(cx-120,790),(cx-70,740),(cx,790),(cx+70,740),(cx+120,790),(cx+170,740),(cx+190,780)],(26,22,44),INK,4)
    s.ell([cx-110,40,cx+110,260],(26,22,44)); s.ell([cx-70,90,cx+70,240],(8,6,16),None)
    for sg in(-1,1): s.ell([cx+sg*28-14,150,cx+sg*28+14,186],(255,60,60),None); 
    s.ell([cx-30,95,cx+30,140],(240,236,224),None); s.rr([cx-34,200,cx+34,238],12,(240,236,224),None)
    for k in range(5): s.line([(cx-24+k*12,206),(cx-24+k*12,232)],(20,14,26),3)
    s.rr([cx+128,330,cx+172,380],12,(240,236,224)); s.rr([cx+128,300,cx+172,340],10,(26,22,44))
    for sg in(-1,1): s.rr([cx+sg*70-24,330,cx+sg*70+24,520],20,(36,30,60),None)
    return s.out()
def krampus(w=440,h=760):
    s=SS(w,h); cx=w/2; fur=(86,56,40); dk=(56,34,26)
    for sg in(-1,1):
        s.poly_o([(cx+sg*50-30,520),(cx+sg*50+30,520),(cx+sg*70+36,700),(cx+sg*70-30,700)],fur); s.poly_o([(cx+sg*70-40,690),(cx+sg*70+50,690),(cx+sg*70+60,740),(cx+sg*70-50,740)],(30,20,20))
    s.ell([cx-150,240,cx+150,560],fur)
    for k in range(10): s.poly_o([(cx-130+k*28,520),(cx-120+k*28,574),(cx-104+k*28,520)],fur,None)
    for sg in(-1,1):
        s.rr([cx+sg*150-(0 if sg>0 else 46),260,cx+sg*150+(46 if sg>0 else 0),520],22,fur); s.ell([cx+sg*150-30+(0 if sg>0 else 0)+(8 if sg>0 else 0),500,cx+sg*150+34-(8 if sg<0 else 0),570],dk)
        for k in range(3): s.poly_o([(cx+sg*150-24+k*18,560),(cx+sg*150-16+k*18,604),(cx+sg*150-8+k*18,560)],(230,226,210),None)
    # chains
    for k in range(8): s.ell([cx-120+k*30,350+8*math.sin(k),cx-92+k*30,374+8*math.sin(k)],(150,150,170),INK,4)
    # horns
    for sg in(-1,1): s.poly_o([(cx+sg*56,120),(cx+sg*150,60),(cx+sg*190,-6+14),(cx+sg*176,90),(cx+sg*100,170)],(236,226,196)); 
    s.ell([cx-110,90,cx+110,300],dk)
    for sg in(-1,1): s.poly_o([(cx+sg*84,176),(cx+sg*20,196),(cx+sg*30,214),(cx+sg*90,196)],(255,90,60),None) ;s.ell([cx+sg*50-8,190,cx+sg*50+8,204],(30,10,10),None)
    s.rr([cx-56,230,cx+56,286],20,(20,8,12),None)
    for k in range(5): s.poly_o([(cx-46+k*22,232),(cx-40+k*22,258),(cx-34+k*22,232)],(240,236,220),None)
    s.poly_o([(cx-20,270),(cx+20,270),(cx+30,380),(cx,420),(cx-30,380)],(230,60,80),INK,4)
    return s.out()
def keys(w=420,h=420):
    s=SS(w,h)
    for (x,y,r,sz) in((140,150,-30,1.0),(280,130,25,1.0),(200,260,-8,1.1),(90,300,40,0.8),(320,290,-35,0.85),(205,100,10,0.7)):
        k=SS(200,200); k.ell([20,20,100,100],(250,206,70)); k.ell([44,44,76,76],(0,0,0,0),None); k.rr([86,50,190,72],8,(250,206,70)); k.rr([150,70,166,110],4,(250,206,70)); k.rr([120,70,136,98],4,(250,206,70))
        ky=k.out().rotate(r,expand=True,resample=Image.BICUBIC); ky=ky.resize((int(ky.width*sz),int(ky.height*sz))); s.im.alpha_composite(ky.resize((ky.width*2,ky.height*2)),(int((x-ky.width/2)*2),int((y-ky.height/2)*2)))
    # eyes
    for (ex,ey) in((120,150),(260,130),(190,260),(84,296),(310,290)):
        s.ell([ex-18,ey-20,ex+18,ey+20],(255,255,255)); s.ell([ex-6,ey-8,ex+8,ey+10],(20,10,20),None); s.line([(ex-22,ey-28),(ex+18,ey-18)],INK,5)
    return s.out()
def statictv(w=400,h=760):
    s=SS(w,h); cx=w/2
    for sg in(-1,1): s.rr([cx+sg*40-20,520,cx+sg*40+20,720],10,(30,30,44)); s.rr([cx+sg*40-30,710,cx+sg*40+30,750],12,(16,16,24))
    s.rr([cx-100,300,cx+100,540],24,(40,40,60)); s.poly_o([(cx-16,300),(cx+16,300),(cx,360)],(240,240,250),None); s.rr([cx-14,340,cx+14,430],4,(210,40,60),None)
    for sg in(-1,1): s.rr([cx+sg*100-(0 if sg>0 else 30),310,cx+sg*100+(30 if sg>0 else 0),520],14,(40,40,60),None)
    s.rr([cx-130,80,cx+130,310],30,(54,54,70)); s.rr([cx-104,104,cx+104,286],18,(20,20,28))
    import random; r=random.Random(3)
    for i in range(160): x=r.uniform(cx-100,cx+100); y=r.uniform(108,282); c=r.randint(60,250); s.rr([x,y,x+12,y+8],1,(c,c,c),None)
    s.line([(cx-20,80),(cx-80,10)],(180,180,190),6); s.line([(cx+20,80),(cx+80,10)],(180,180,190),6)
    for sg in(-1,1): s.ell([cx+sg*40-18,170,cx+sg*40+18,206],(255,60,60),None)
    s.line([(cx-40,246),(cx+40,246)],(255,60,60),6)
    return s.out()
def roomba(w=420,h=260):
    s=SS(w,h); s.ell([20,60,400,240],(60,64,84)); s.ell([40,40,380,200],(90,96,124)); s.ell([150,70,270,150],(20,20,30)); s.ell([190,90,230,130],(255,50,50),None)
    s.line([(150,60),(270,60)],INK,5); 
    for sx in(70,350): s.ell([sx-24,150,sx+24,200],(40,40,50)); 
    s.poly_o([(40,100),(10,70),(20,130)],(230,230,240),INK,4)
    s.rr([300,10,340,48],6,(255,200,60)); return s.out()
def sockg(w=340,h=520):
    s=SS(w,h); cx=w/2
    s.poly_o([(cx-70,40),(cx+70,40),(cx+60,330),(cx+160,420),(cx+120,500),(cx-120,500),(cx-90,380),(cx-60,330)],(120,200,120))
    for k in range(5): s.rr([cx-70,60+k*40,cx+70,76+k*40],4,(240,240,240),None)
    for sg in(-1,1): s.ell([cx+sg*34-26,160,cx+sg*34+26,230],(255,255,255)); s.ell([cx+sg*34-8,180,cx+sg*34+10,208],(10,10,10),None)
    s.arc([cx-40,240,cx+40,300],200,340,INK,8)
    for sg in(-1,1): s.line([(cx+sg*34-30,140),(cx+sg*34+30,130+sg*10)],INK,7)
    return s.out()
def skeleton(pose=0,w=200,h=380):
    s=SS(w,h); cx=w/2; b=(236,232,216)
    for sg in(-1,1): 
        o=(14 if (pose^(sg>0)) else -14); s.line([(cx+sg*18,230),(cx+sg*18+o,350)],b,14); s.ell([cx+sg*18+o-18,340,cx+sg*18+o+18,372],b)
    s.line([(cx,120),(cx,240)],b,14)
    for k in range(4): s.line([(cx-34,140+k*22),(cx+34,140+k*22)],b,9)
    s.line([(cx-34,130),(cx-60,230+pose*10)],b,10); s.line([(cx+34,130),(cx+60,230+(1-pose)*10)],b,10)
    s.ell([cx-44,10,cx+44,110],b); 
    for sg in(-1,1): s.ell([cx+sg*18-12,44,cx+sg*18+12,76],(20,16,26),None); s.ell([cx+sg*18-4,54,cx+sg*18+4,66],(120,255,120),None)
    s.rr([cx-24,92,cx+24,116],6,b); 
    for k in range(4): s.line([(cx-14+k*9,96),(cx-14+k*9,112)],(40,30,40),2)
    return s.out()
def bone(w=140,h=40):
    s=SS(w,h); s.line([(20,20),(120,20)],(244,240,226),14); 
    for (x,y) in((16,10),(16,30),(124,10),(124,30)): s.ell([x-10,y-10,x+10,y+10],(244,240,226),None)
    return s.out()
if __name__=='__main__':
    L=[elsilbon(),reaper(),krampus(),keys(),statictv(),roomba(),sockg(),skeleton(0),skeleton(1),bone()]
    sh=Image.new('RGBA',(2400,700),(50,60,100,255)); x=0
    for im in L:
        k=min(640/im.height,1.0) if im.height>im.width*0.6 else 0.6; im=im.resize((int(im.width*k*0.7),int(im.height*k*0.7))); sh.alpha_composite(im,(x,20)); x+=im.width+10
    sh.convert('RGB').save('chars.jpg',quality=88)
