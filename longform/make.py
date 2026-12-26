"""Short commands, short output (saves usage). EP = episode module name.
python3 make.py prep EP        voice + smoke test + pacing check + one contact sheet (/tmp/sheet.jpg)
python3 make.py render EP 1|2  half of the film each (about 4-5 min a call)
python3 make.py finish EP      sound, join, loudness, transcript differences only, chapters, check sheet (/tmp/final.jpg)
python3 make.py curve EP FILE  retention curve saved from Windsor (_save_result_to_file) matched to the script"""
import sys,os,subprocess,json,re,importlib
cmd,ep=sys.argv[1:3]; rest=sys.argv[3:]; sys.argv=['x']; sys.path.insert(0,'.')
run=lambda *a:subprocess.run([sys.executable,*a],capture_output=True,text=True)
def film(): M=importlib.import_module(ep); import explain as X; return M,X.Film(vars(M))
mm=lambda t:f'{int(t//60)}:{int(t%60):02d}'
def stops(F): return [(F.L[i],s[3]['n']) for i,s in enumerate(F.S) if s[1]=='dive']
def show(r,n=6): o=[l for l in (r.stdout+r.stderr).splitlines() if l.strip() and 'Warn' not in l]; print('\n'.join(o[-n:]))
if cmd=='prep':
    M,F0=None,None; sys.path.insert(0,'.'); S0=importlib.import_module(ep).SCRIPT; BAD=[]
    for i,x in enumerate(S0):
        for w in re.finditer(r"(\w+), (that|when|is|are|means|get|gets|to|every|might|has|have|can)\b",x[0]): BAD.append(f'{i}: "...{w[0]}..."')
        if re.search(r'\b(Put together|Every single day|Every year)\b',x[0]): BAD.append(f'{i}: chopped-off sentence: {x[0][-50:]}')
    print('odd breaks to fix in the script:',BAD or 'none')
    show(run(f'{ep}.py','voice'),8); show(run('smoke.py',ep),4); M,F=film(); S=stops(F); E=[a for a,_ in S[1:]]+[F.END]
    print('first item at',round(S[0][0],1),'s','OK' if S[0][0]<=10 else 'TOO SLOW, must be 10 or less'); print('item lengths',[round(b-a) for (a,_),b in zip(S,E)],'(aim 20-25)'); show(run(f'{ep}.py','sheet','0',str(len(F.S)),'.75'),2)
if cmd=='render':
    P=[subprocess.Popen([sys.executable,f'{ep}.py','render',str(k),'4']) for k in ((0,1) if rest[0]=='1' else (2,3))]; assert not any(p.wait() for p in P)
if cmd=='finish':
    show(run(f'{ep}.py','audio'),1); show(run(f'{ep}.py','final','4'),4); M,F=film()
    import soundfile as sf,numpy as np,cv2,difflib; from faster_whisper import WhisperModel
    x,sr=sf.read(M.OUT+'/mix.wav'); x=x.mean(1) if x.ndim>1 else x; y=np.interp(np.arange(0,len(x),sr/16000),np.arange(len(x)),x).astype(np.float32)
    nz=lambda s:re.sub(r"[^a-z0-9' ]",' ',s.lower()).split(); a=nz(' '.join(s[0] for s in F.S)); b=nz(' '.join(s.text for s in WhisperModel('base.en',compute_type='int8').transcribe(y)[0])); m=difflib.SequenceMatcher(None,a,b,False)
    print('transcript match',round(100*m.ratio()),'% (numbers written as digits count as differences)'); print(' | '.join(f"{' '.join(a[i:j])} -> {' '.join(b[k:l])}" for t,i,j,k,l in m.get_opcodes() if t!='equal')[:1500])
    print('chapters:',', '.join(f'{mm(t)} #{n+1}' for t,n in stops(F)),'end',mm(F.END)); v=cv2.VideoCapture(f'{M.OUT}/{M.TITLE}.mp4'); N=int(v.get(7)); im=[]
    for k in range(40): v.set(1,int(k*.5*30) if k<16 else int(240+(k-16)*(N-300)/24)); im.append(cv2.resize(v.read()[1],(240,135),interpolation=cv2.INTER_AREA))
    cv2.imwrite('/tmp/final.jpg',np.vstack([np.hstack(im[j:j+8]) for j in range(0,40,8)]))
if cmd=='curve':
    M,F=film(); R=json.loads(re.search(r'\{.*\}',open(rest[0]).read(),re.S)[0])['data']; C=[(r['elapsed_video_time_ratio']*F.END,r['audience_watch_ratio'],r['relative_retention_performance']) for r in R]
    at=lambda t:min(C,key=lambda q:abs(q[0]-t))[1]; print('still watching:',', '.join(f'{t}s {at(t):.0%}' for t in (8,15,30,60,120,180,240) if t<F.END),'| hook leak',f'{1-at(30):.0%}'); print('first item at',round(stops(F)[0][0],1),'s')
    D=sorted(((p[1]-q[1],q[0]) for p,q in zip(C[1:],C[2:])),reverse=True)[:6]
    for d,t in D: i=F.idx(t); print(f'-{d:.0%} at {mm(t)}: {F.S[i][0][:80]}')
