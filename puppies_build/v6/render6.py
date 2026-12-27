import subprocess, math, os, sys, concurrent.futures as cf
RAW='/home/user/Danni-/raw_new/IMG_%s.MOV'
G=open('../grade/G.txt').read().strip()
WARM="colorbalance=rm=0.015:gm=0.004:bm=-0.015:rh=0.01:bh=-0.012,vibrance=intensity=0.08"
SK="split[a][b];[b]bilateral=sigmaS=6:sigmaR=0.06[s];[a][s]blend=all_mode=normal:all_opacity=0.35,cas=strength=0.45"
TARGET=142.0
segs=[l.split() for l in open('segs6.txt') if l.strip()]
os.makedirs('seg',exist_ok=True)
def yavg(c,s,d):
    o=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',s,'-t',str(d),'-i',RAW%c,'-vf',f'scale=270:480,{G},fps=4,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-','-f','null','-'],capture_output=True,text=True).stdout
    v=[float(l.split('=')[1]) for l in o.split() if 'YAVG=' in l]; return sum(v)/len(v)
def aidx(c):
    o=subprocess.run(['ffprobe','-v','error','-show_entries','stream=index,codec_name','-of','csv=p=0',RAW%c],capture_output=True,text=True).stdout
    return [l.split(',')[0] for l in o.split() if l.endswith(',aac')][0]
def job(i,c,s,d,sp):
    n='%02d'%i; src=float(d)*float(sp)
    y=yavg(c,s,src); g=max(0.9,min(1.35,(math.log(y/255)/math.log(TARGET/255))**0.6))
    z=f"(1.02+0.045*t/{d})"
    pre="crop=1440:2560:380:300," if c=="7522" else ""
    vf=(f"setpts=(PTS-STARTPTS)/{sp},{pre}scale=1080:1920:flags=lanczos,{G},eq=gamma={g:.3f},{WARM},{SK},"
        f"scale=w='2*trunc(1080*{z}/2)':h=-2:eval=frame:flags=bicubic,crop=1080:1920,setsar=1,fps=30,trim=duration={d},format=yuv420p")
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',s,'-t',str(src+0.1),'-i',RAW%c,'-map','0:v:0','-an','-vf',vf,'-c:v','libx264','-crf','10','-preset','fast','-r','30',f'seg/v{n}.mp4'],check=True)
    af=f"atempo={sp}," if float(sp)!=1 else ""
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',s,'-t',str(src),'-i',RAW%c,'-map','0:'+aidx(c),'-af',f'{af}atrim=duration={d},apad=whole_dur={d}','-ac','2','-ar','48000','-c:a','pcm_s16le',f'seg/a{n}.wav'],check=True)
    return f'{n} {c} y{y:.0f} g{g:.2f}'
ONLY=set(sys.argv[1:])
with cf.ThreadPoolExecutor(4) as ex:
    for r in ex.map(lambda a:job(*a),[(i+1,*x) for i,x in enumerate(segs) if not ONLY or str(i+1) in ONLY]): print(r,flush=True)
