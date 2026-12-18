"""Monster Roulette build helper.
python3 build.py storyX sheet          -> contact sheet qX.jpg + length
python3 build.py storyX render A B     -> render frames A..B in two parallel halves (keep each call under ~10 min: ~700 frames)
python3 build.py storyX audio          -> music + sfx track
python3 build.py storyX final "Title"  -> concat chunks, loudness, mux, check sheet -> ../videos/Title.mp4
"""
import sys, subprocess, importlib, glob, os
name=sys.argv[1]; cmd=sys.argv[2]
def sh(c): return subprocess.run(c,shell=True,capture_output=True,text=True)
if cmd=='sheet':
    m=importlib.import_module(name); ST=m.ST
    ts=[7.8]+[ST.L[i]+ST.D[i]*0.55 for i in range(len(m.LINES))]
    from eng7 import sheet; sheet(ST,ts,'q_'+name+'.jpg',cols=9); print('length',round(ST.END,1),'s; frames',int(ST.END*30))
elif cmd=='render':
    a,b=int(sys.argv[3]),int(sys.argv[4]); mid=(a+b)//2
    p=subprocess.Popen(['python3','run7.py',name,str(a),str(mid)]); subprocess.run(['python3','run7.py',name,str(mid),str(b)]); p.wait(); print('rendered',a,b)
elif cmd=='audio':
    subprocess.run(['python3','run7.py',name,'audio']); print('audio done')
elif cmd=='final':
    title=sys.argv[3]; ch=sorted(glob.glob(f'c_{name}_*.mp4'))
    open('l.txt','w').write(''.join(f"file '{c}'\n" for c in ch))
    sh('ffmpeg -nostdin -y -loglevel error -f concat -safe 0 -i l.txt -c copy v_tmp.mp4')
    sh(f'ffmpeg -nostdin -y -loglevel error -i aud_{name}.wav -af "alimiter=limit=0.5:attack=1:release=60:level=false,loudnorm=I=-16:TP=-3:LRA=9" -ar 44100 a_tmp.wav')
    os.makedirs('../videos',exist_ok=True); out=f'../videos/{title}.mp4'
    sh(f'ffmpeg -nostdin -y -loglevel error -i v_tmp.mp4 -i a_tmp.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 23 -maxrate 6M -bufsize 12M -c:a aac -b:a 192k -movflags +faststart -shortest "{out}"')
    print('size MB',round(os.path.getsize(out)/1e6,1),'(must be under 95)')
    print('duration',sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{out}"').stdout.strip())
    r=sh(f'ffmpeg -nostdin -i "{out}" -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2'); print(r.stdout)
    from PIL import Image
    d=float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{out}"').stdout); ts=[1,4,8.5]+[10+k*(d-12)/23 for k in range(24)]
    S=Image.new('RGB',(180*9,320*3))
    for k,t in enumerate(ts):
        sh(f'ffmpeg -nostdin -y -loglevel error -ss {t} -i "{out}" -frames:v 1 -vf scale=180:320 t.png'); S.paste(Image.open('t.png'),((k%9)*180,(k//9)*320))
    S.save(f'check_{name}.jpg'); print('check sheet',f'check_{name}.jpg', 'chunks',len(ch))
