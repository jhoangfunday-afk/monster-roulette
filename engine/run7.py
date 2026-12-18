import sys, importlib
from eng7 import render
m=importlib.import_module(sys.argv[1]); st=m.ST; N=int(st.END*30)
if sys.argv[2]=='audio': st.audio('aud_'+sys.argv[1],m.intro_events(),m.INTRO_MOODS)
else: render(st,int(sys.argv[2]),min(N,int(sys.argv[3])),'c_'+sys.argv[1])
