import sys,importlib; m=importlib.import_module(sys.argv[1]); import explain as X
F=X.Film(vars(m)); n=0
for i in range(len(F.S)):
    for q in (.02,.3,.6,.97):
        try: F.raw(i,F.L[i]+F.D[i]*q)
        except Exception as e: n+=1; print(i,q,F.S[i][0][:50],'->',type(e).__name__,e); break
    for w,*_ in F.S[i][3].get('sfx',[]):
        X.CUR.update(t=F.S[i][0],v=F.V[i],w=F.WT[i])
        if w:
            try: X.cue(w,0)
            except KeyError as e: print('sfx',i,e)
print('errors',n)
