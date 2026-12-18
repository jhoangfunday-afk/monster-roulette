import sys, importlib, subprocess, os
from gen6 import *
name=sys.argv[1]; mod=importlib.import_module('story'+name); st=mod.ST
mode=sys.argv[2]
N=int(st.END*30)
if mode=='audio': st.audio('aud'+name)
elif mode=='r1': render(st,0,N//2,'p'+name)
elif mode=='r2': render(st,N//2,N,'p'+name)
if mode=='rng': render(st,int(sys.argv[3]),min(N,int(sys.argv[4])),'p'+name)
