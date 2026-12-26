"""Pocket TTS voice with natural pauses. Run with the venv python: voice5.py jobs.json  ([{"text","path","voice"}]).
Several takes per line; keeps the clearest one, then fixes the rhythm: pauses only where the text has punctuation."""
import sys,json,re,difflib,numpy as np,soundfile as sf,torch
from pocket_tts import TTSModel
from faster_whisper import WhisperModel
TAKES=5; COMMA,STOP=.16,.34
nz=lambda s:re.sub(r"[^a-z0-9']",'',s.lower())
def gaps(x,sr):
    n=int(sr*.01); e=np.sqrt(np.convolve(x**2,np.ones(n*2)/(n*2),'same'))[::n]; q=e<max(.006,e.max()*.03); o=[];i=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]: j+=1
        if j-i>=9: o.append((i*n,j*n))
        i=max(j,i+1)
    return o
def words(wm,x,sr):
    y=np.interp(np.arange(0,len(x),sr/16000),np.arange(len(x)),x).astype(np.float32); y=np.concatenate([np.zeros(3200,np.float32),y,np.zeros(4800,np.float32)])
    return [(w.word.strip(),w.start-.2,w.end-.2) for s in wm.transcribe(y,word_timestamps=True,beam_size=3)[0] for w in s.words]
def plan(T,ws,x,sr):
    """each inner silence -> (start,end,kind) ; kind: 0 not allowed, 1 comma, 2 sentence end"""
    a=[nz(t) for t in T]; b=[nz(w[0]) for w in ws]; M={}
    for i,j,n in difflib.SequenceMatcher(None,a,b,False).get_matching_blocks():
        for k in range(n): M[j+k]=i+k
    o=[]
    for s,e in gaps(x,sr):
        if s<sr*.05 or e>len(x)-sr*.05: continue
        mid=(s+e)/2/sr; j=min(range(len(ws)-1),key=lambda q:abs((ws[q][2]+ws[q+1][1])/2-mid)) if len(ws)>1 else 0
        i_=M[j] if j in M else M[j+1]-1 if j+1 in M else -1; t=T[i_] if i_>=0 else ''; unsure=i_<0; o.append((s,e,2 if re.search(r'[.?!]"?$',t) else 1 if unsure or t.endswith((',',':',';')) else 0))
    return o
def main():
    J=json.load(open(sys.argv[1])); m=TTSModel.load_model(); wm=WhisperModel('base.en',compute_type='int8'); sr=m.sample_rate; S={}
    for q in J:
        v=q.get('voice','george'); S.setdefault(v,None)
        if S[v] is None: S[v]=m.get_state_for_audio_prompt(v)
        T=q['text'].split(); best=None
        for k in range(TAKES):
            torch.manual_seed(100+k); x=m.generate_audio(S[v],q['text']).numpy().astype(np.float32); on=np.where(np.abs(x)>.012)[0]
            if not len(on): continue
            x=x[max(0,on[0]-600):on[-1]+1400]; ws=words(wm,x,sr); acc=difflib.SequenceMatcher(None,[nz(t) for t in T],[nz(w[0]) for w in ws]).ratio(); P=plan(T,ws,x,sr); bad=sum((e-s)/sr for s,e,c in P if c==0); sc=acc*4-bad*3
            if best is None or sc>best[0]: best=(sc,x,P,acc,bad)
            if acc>.97 and bad<.12: break
        _,x,P,acc,bad=best; o=[];p=0
        for s,e,c in P:
            keep=int(sr*{0:.05,1:COMMA,2:STOP}[c]); d=(e-s)-keep
            if c==0 and d<=0 or d<=0: continue
            h=keep//2; A,B=x[p:s+h].copy(),x[e-(keep-h):]; f=min(60,len(A)); A[-f:]*=np.linspace(1,0,f); o.append(A); p=e-(keep-h)
        o.append(x[p:]); sf.write(q['path'],np.concatenate(o),sr); print(round(acc,2),'odd pauses removed' if bad>.05 else 'ok',round(bad,2),q['text'][:60],flush=True)
main()
