from gen6 import *
from shots import *
import sprites7 as M7, rig as R, rigdemo as RD
from chars2 import elsilbon
bg=house_front()
sil=elsilbon(420,900,False,True)
face=shade(sil.crop((0,0,420,520)))
kidface=shade(kidA('scared').crop((0,0,380,300)))
fr=[]
fr.append(bg.convert('RGB'))
b2=bg.copy(); RD.place(b2,shade(R.render('silbon',R.idle(0),0)),540,1760,1.0); fr.append(b2.convert('RGB'))
b3=bg.copy(); RD.place(b3,R.render('silbon',R.idle(0),0),540,1760,1.0); fr.append(b3.convert('RGB'))
fr.append(closeup(bg,face,"EL SILBON",0.5))
fr.append(reaction(bg,kidface,0.3))
fr.append(sticker(b2.convert('RGB'),"BONK!",700,900,0.2,seed=3))
sh=Image.new('RGB',(270*6,480))
for i,f in enumerate(fr): sh.paste(f.resize((270,480)),(i*270,0))
sh.save('p2.jpg')
