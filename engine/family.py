"""Dad and Mum drawn in the same clean style as the kid, as jointed rigs (rig.CH['dad2'], rig.CH['mum2'])."""
import math
from art import SS, OL
import rig as RG
SKIN=(242,214,190); EYE=(26,26,40)
def _eyes(s,cx,cy,gap,r):
    for sg in(-1,1):
        x=cx+sg*gap; s.ell([x-r,cy-r*1.15,x+r,cy+r*1.15],(255,255,255)); s.ell([x-r*0.62,cy-r*0.62,x+r*0.62,cy+r*0.72],EYE,None); s.ell([x-r*0.36,cy-r*0.5,x-r*0.06,cy-r*0.18],(255,255,255),None)
def dad_head():
    s=SS(340,330); cx,cy=170,165
    s.ell([cx-128,cy-138,cx+128,cy+128],SKIN)
    s.poly_o([(cx-130,cy-40),(cx-128,cy-100),(cx-80,cy-140),(cx,cy-152),(cx+80,cy-142),(cx+128,cy-100),(cx+130,cy-40),(cx+100,cy-78),(cx+40,cy-92),(cx-40,cy-90),(cx-100,cy-74)],(70,48,36))
    s.ell([cx-120,cy+30,cx+120,cy+130],(120,92,72),None); s.ell([cx-100,cy+20,cx+100,cy+100],SKIN,None)
    _eyes(s,cx,cy-6,52,30)
    for sg in(-1,1): s.line([(cx+sg*30,cy-56),(cx+sg*80,cy-60)],(60,40,30),8)
    s.d.arc([(cx-38)*2,(cy+30)*2,(cx+38)*2,(cy+80)*2],20,160,fill=OL,width=10)
    return s.out()
def mum_head():
    s=SS(380,420); cx,cy=190,160
    s.rr([cx-146,cy-146,cx+146,cy+96],110,(150,86,50))
    s.ell([cx-122,cy-130,cx+122,cy+124],SKIN)
    s.poly_o([(cx-136,cy+10),(cx-130,cy-90),(cx-70,cy-148),(cx+10,cy-156),(cx+90,cy-140),(cx+136,cy-80),(cx+138,cy+10),(cx+110,cy-60),(cx+40,cy-96),(cx-30,cy-70),(cx-110,cy-50)],(150,86,50))
    s.ell([cx+100,cy-170,cx+170,cy-100],(150,86,50))
    _eyes(s,cx,cy+2,50,30)
    for sg in(-1,1): s.ell([cx+sg*80-16,cy+48,cx+sg*80+16,cy+66],(250,170,170),None)
    s.d.arc([(cx-36)*2,(cy+40)*2,(cx+36)*2,(cy+86)*2],20,160,fill=(170,40,60),width=10)
    for sg in(-1,1): s.ell([cx+sg*124-9,cy+40,cx+sg*124+9,cy+58],(250,210,80),None)
    return s.out()
RG.CH['dad2']=dict(W=460,H=860,sh_y=330,sh_dx=112,hip_y=600,hip_dx=44,ua=125,la=115,aw=40,th=118,sn=118,lw=44,arm=(60,150,110),hand=SKIN,hr=26,leg=(40,52,96),foot=(240,240,246),
    head=('dad2',dad_head,(0,0,340,330)),neck=(170,300),neck_y=322,torso='adult',col=(60,150,110),tw=118)
RG.CH['mum2']=dict(W=440,H=820,sh_y=316,sh_dx=100,hip_y=570,hip_dx=40,ua=115,la=105,aw=34,th=112,sn=112,lw=38,arm=(240,110,110),hand=SKIN,hr=22,leg=(40,40,56),foot=(240,240,246),
    head=('mum2',mum_head,(0,0,380,420)),neck=(190,290),neck_y=308,torso='adult',col=(240,110,110),tw=96)
_prev=RG.torso
def _torso(s,c,cx,P,t):
    if c['torso']=='adult':
        top=c['neck_y']-12; hy=c['hip_y']; L=P.get('lean',0)*2; w=c['tw']
        s.rr([cx-w*0.82,hy-30,cx+w*0.82,hy+34],20,c['leg'])
        s.rr([cx-w+L,top,cx+w+L,hy+10],int(w*0.38),c['col'])
        s.poly_o([(cx-26+L,top),(cx+26+L,top),(cx+L,top+34)],(255,255,255),None)
        return
    return _prev(s,c,cx,P,t)
RG.torso=_torso
