from gen6 import *
from dualwheel import card, frame as dwframe
import intro6 as I6, sprites7 as M7
I6.ART.update({'wolf':M7.werewolf,'horse':M7.horseman,'ban':M7.banshee,'gasha':M7.gashadokuro,'moth':M7.mothman,'wen':M7.wendigo})
reds=[('wolf','WEREWOLF'),('silbon','EL SILBON'),('ban','BANSHEE'),('krampus','KRAMPUS'),('gasha','GASHADOKURO'),('wen','WENDIGO'),('moth','MOTHMAN'),('chupa','CHUPACABRA'),('reaper','GRIM REAPER'),('kappa','KAPPA')]
blues=[('mum','MUM'),('roomba','ROOMBA'),('reaper','GRIM REAPER'),('hut',"BABA YAGA'S HUT"),('krampus','KRAMPUS'),('silbon','EL SILBON'),('shuck','BLACK SHUCK'),('static','STATIC MAN')]
rc=[card(I6.ART[k](),n,i+1,(255,80,80),(255,80,80)) for i,(k,n) in enumerate(reds)]
bc=[card(I6.ART[k](),n,i+11,(90,150,255),(90,150,255)) for i,(k,n) in enumerate(blues)]
ts=[0.5,2.0,3.6,4.5,6.2,7.5]
sh=Image.new('RGB',(270*6,480))
for i,t in enumerate(ts): sh.paste(dwframe(t,bc,rc,5,4,(4.3,7.0),(0.4,3.4),"16 - EL SILBON","05 - GASHADOKURO").resize((270,480)),(i*270,0))
sh.save('p1.jpg')
