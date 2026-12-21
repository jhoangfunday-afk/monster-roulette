import json, re
import folkart as F
SPEED=1.08
def words(path='/home/claude/folk/take2.json'):
    S=json.load(open(path)); out=[]
    for s in S:
        for a,b,w in s['words']: out.append((a,b,re.sub(r"[^a-z0-9']","",w.lower())))
    return out
WD=words()
def find(phrase,after=0.0):
    p=[re.sub(r"[^a-z0-9']","",x) for x in phrase.lower().split()]
    for i in range(len(WD)-len(p)+1):
        if WD[i][0]<after: continue
        if all(WD[i+k][2]==p[k] for k in range(len(p))): return WD[i][0]
    raise KeyError(phrase)
CH={'silbon':('EL SILBÓN','Venezuela & Colombia'),'ban':('THE BANSHEE','Ireland'),'shuck':('BLACK SHUCK','England'),'krampus':('KRAMPUS','The Alps'),'kappa':('KAPPA','Japan'),
    'gasha':('GASHADOKURO','Japan'),'moth':('MOTHMAN','USA'),'chupa':('CHUPACABRA','Puerto Rico'),'hut':('BABA YAGA','Eastern Europe'),'horse':('HEADLESS HORSEMAN','Ireland & USA')}
# (trigger, name, builder, chapter key or None, zoom (z0,z1), focus0, focus1)
PLAN=[("every culture on earth",'map',lambda:F.gridmap(),None,(1.0,1.08),(0.5,0.5),(0.5,0.5)),
 ("some appeared in newspapers",'news',F.news,None,(1.0,1.1),(0.5,0.5),(0.5,0.45)),
 ("today we're travelling",'map2',lambda:F.gridmap(),None,(1.0,1.7),(0.5,0.5),(F.CELLS['silbon'][0]/1920,F.CELLS['silbon'][1]/1080)),
 ("let's start in south america",'plain0',lambda:F.plains(silbon_x=1500,sil_h=260),None,(1.0,1.1),(0.5,0.5),(0.7,0.6)),
 ("on the vast grasslands",'sil_a',lambda:F.plains(),'silbon',(1.0,1.12),(0.5,0.5),(0.62,0.5)),
 ("and here's the part",'sil_b',F.sil_closefar,'silbon',(1.0,1.05),(0.5,0.5),(0.5,0.5)),
 ("the stories say only",'sil_c',F.sil_repel,'silbon',(1.0,1.06),(0.5,0.5),(0.5,0.55)),
 ("in ireland death",'ban_a',lambda:F.irish(),'ban',(1.0,1.1),(0.5,0.5),(0.6,0.5)),
 ("she's sometimes seen",'ban_b',lambda:F.irish(close=True),'ban',(1.0,1.12),(0.55,0.45),(0.58,0.4)),
 ("but here's what most",'ban_c',lambda:F.card("A MESSENGER",["She doesn't cause the death.","She mourns it."],bgc=((30,40,60),(10,12,20)),icon='ban',iconh=760),'ban',(1.0,1.06),(0.5,0.5),(0.5,0.5)),
 ("cross the sea",'shk_a',F.shuck_lane,'shuck',(1.0,1.12),(0.5,0.5),(0.5,0.62)),
 ("on the 4th of august",'shk_b',lambda:F.church(True,"4 AUGUST 1577"),'shuck',(1.0,1.1),(0.5,0.5),(0.45,0.5)),
 ("and if you visit",'shk_c',F.door,'shuck',(1.0,1.15),(0.5,0.5),(0.48,0.48)),
 ("every child knows",'kr_a',lambda:F.alpine(),'krampus',(1.0,1.1),(0.5,0.5),(0.5,0.55)),
 ("on the 5th of december",'kr_b',lambda:F.card("KRAMPUSNACHT",["The night before Saint Nicholas Day."],big="5 DECEMBER",bgc=((60,14,14),(16,6,6)),icon='krampus',iconh=760),'krampus',(1.0,1.06),(0.5,0.5),(0.5,0.5)),
 ("today the tradition",'kr_c',lambda:F.alpine(crowd=True),'krampus',(1.0,1.12),(0.5,0.6),(0.5,0.65)),
 ("in the rivers and ponds",'ka_a',lambda:F.river_jp(),'kappa',(1.0,1.12),(0.5,0.5),(0.45,0.6)),
 ("but the most important",'ka_b',lambda:F.river_jp(close=True),'kappa',(1.0,1.1),(0.47,0.4),(0.47,0.35)),
 ("but they're also famously",'ka_c',F.kappa_bow,'kappa',(1.0,1.08),(0.5,0.5),(0.5,0.55)),
 ("oh and if you want",'ka_d',F.kappamaki,'kappa',(1.0,1.06),(0.5,0.5),(0.5,0.5)),
 ("staying in japan",'ga_a',lambda:F.gasha_vil(),'gasha',(1.0,1.12),(0.5,0.5),(0.52,0.35)),
 ("its name comes from",'ga_b',F.gasha_sound,'gasha',(1.0,1.06),(0.5,0.5),(0.55,0.5)),
 ("the gashadokuro is often linked",'ga_c',lambda:F.gasha_vil(True),'gasha',(1.0,1.08),(0.5,0.5),(0.5,0.45)),
 ("now let's jump forward",'mo_a',F.moth_road,'moth',(1.0,1.14),(0.5,0.5),(0.68,0.4)),
 ("over the following year",'mo_b',lambda:F.paper("POINT PLEASANT REGISTER","\"MOTHMAN\"","Winged figure with glowing red eyes","NOVEMBER 1966"),'moth',(1.0,1.1),(0.5,0.5),(0.5,0.42)),
 ("then on the 15th",'mo_c',lambda:F.bridge(True),'moth',(1.0,1.08),(0.5,0.5),(0.5,0.45)),
 ("today point pleasant",'mo_d',F.statue,'moth',(1.0,1.1),(0.5,0.5),(0.5,0.45)),
 ("in 1995 farmers",'ch_a',lambda:F.farm(),'chupa',(1.0,1.1),(0.5,0.5),(0.35,0.6)),
 ("people blamed a brand",'ch_b',lambda:F.farm(chupa=True),'chupa',(1.0,1.15),(0.5,0.5),(0.57,0.6)),
 ("in texas and mexico",'ch_c',F.coyote,'chupa',(1.0,1.1),(0.5,0.5),(0.55,0.55)),
 ("deep in the forests",'by_a',lambda:F.forest(),'hut',(1.0,1.12),(0.5,0.5),(0.65,0.55)),
 ("she sits inside",'by_b',lambda:F.forest(hut=False,mortar=True),'hut',(1.0,1.1),(0.5,0.4),(0.55,0.35)),
 ("her home is even stranger",'by_c',lambda:F.forest(),'hut',(1.1,1.3),(0.66,0.55),(0.68,0.6)),
 ("but what makes baba",'by_d',F.baba_two,'hut',(1.0,1.05),(0.5,0.5),(0.5,0.5)),
 ("and finally the rider",'hh_a',lambda:F.sleepy(),'horse',(1.0,1.12),(0.5,0.5),(0.68,0.55)),
 ("most people know the headless",'hh_b',F.book,'horse',(1.0,1.08),(0.5,0.5),(0.5,0.45)),
 ("but the idea is much older",'hh_c',lambda:F.sleepy(True),'horse',(1.0,1.15),(0.5,0.5),(0.58,0.6)),
 ("there's only one thing",'hh_d',F.goldpin,'horse',(1.0,1.06),(0.5,0.5),(0.5,0.5)),
 ("so which of these",'out_a',lambda:F.gridmap(),None,(1.15,1.0),(0.5,0.5),(0.5,0.5)),
 ("and if you want to see",'out_b',F.banner_card,None,(1.0,1.06),(0.5,0.5),(0.5,0.5)),
 ("thanks for watching",'out_c',lambda:F.plains(silbon_x=1600,sil_h=300),None,(1.0,1.2),(0.5,0.5),(0.78,0.7)),
]
def timeline():
    t=0.0; out=[]
    for trig,name,fn,ch,z,f0,f1 in PLAN:
        st=0.0 if not out else find(trig,after=t)
        out.append([st/SPEED,name,fn,ch,z,f0,f1]); t=st
    return out
