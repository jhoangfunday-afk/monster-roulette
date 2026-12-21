"""Chance wheel: 25% fair / 25% strong loss / 25% strong win / 25% unknown saviour."""
import random, sys
TIER={'COMMON':0,'RARE':1,'EPIC':2,'LEGENDARY':3,'MYTHIC':4,'GODLY':5}
MON={'sock':('Sock Gremlin','COMMON'),'roomba':('Haunted Roomba','COMMON'),'static':('Static Man','RARE'),'keys':('The Keys','RARE'),'collie':('Border Collie','RARE'),
     'kappa':('Kappa','EPIC'),'chupa':('Chupacabra','EPIC'),'shuck':('Black Shuck','EPIC'),'hut':("Baba Yaga's Hut",'EPIC'),
     'krampus':('Krampus','LEGENDARY'),'silbon':('El Silbon','MYTHIC'),'reaper':('Grim Reaper','GODLY'),'gasha':('Gashadokuro','LEGENDARY'),'wolf':('Werewolf','EPIC'),'horse':('Headless Horseman','EPIC'),'ban':('Banshee','RARE'),'wen':('Wendigo','EPIC'),'moth':('Mothman','EPIC')}
HUNTERS=['static','kappa','chupa','shuck','hut','krampus','silbon','reaper','sock','gasha','wolf','horse','ban','wen','moth']
FAMILY={'mum':'Mum','dad':'Dad','grandad':'Grandad','cat':'Timmy the Cat'}
PLACES=['allotment','river','coast','bedroom']
def spin(rng=random.SystemRandom(),avoid=(),avoid_s=()):
    CATS=['FAIR 1V1','STRONG LOSS','STRONG WIN','UNKNOWN SAVIOUR']; cat=rng.choice(CATS); tries=0
    while True:
        tries+=1
        if tries>300: cat=rng.choice(CATS); tries=0  # no pairing possible in this category with these avoids
        h=rng.choice([x for x in HUNTERS if x not in avoid]); th=TIER[MON[h][1]]
        if cat=='UNKNOWN SAVIOUR': s=rng.choice([k for k in FAMILY if k not in avoid_s] or list(FAMILY)); out=rng.choice(['win','loss','fair']); break
        pool=[k for k in MON if k!=h and ((cat=='FAIR 1V1' and abs(TIER[MON[k][1]]-th)<=1) or (cat=='STRONG WIN' and TIER[MON[k][1]]>=th+2) or (cat=='STRONG LOSS' and TIER[MON[k][1]]<=th-2))]
        pool=[k for k in pool if k not in avoid_s]
        if pool: s=rng.choice(pool); out={'FAIR 1V1':'fair','STRONG WIN':'win','STRONG LOSS':'loss'}[cat]; break
    return dict(category=cat,hunter=MON[h][0],saviour=FAMILY.get(s) or MON[s][0],outcome=out,place=rng.choice(PLACES),hk=h,sk=s)
if __name__=='__main__':
    avoid=set(sys.argv[2].split(',')) if len(sys.argv)>2 else set()
    avoid_s=set(sys.argv[3].split(',')) if len(sys.argv)>3 else set()
    for _ in range(int(sys.argv[1]) if len(sys.argv)>1 else 1):
        r=spin(avoid=avoid,avoid_s=avoid_s); avoid.add(r['hk']); print(r)
