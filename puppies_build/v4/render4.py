import subprocess, math, os, concurrent.futures as cf
RAW='/home/user/Danni-/raw_new/IMG_%s.MOV'
G=open('../grade/G.txt').read().strip()
SK="split[a][b];[b]bilateral=sigmaS=6:sigmaR=0.06[s];[a][s]blend=all_mode=normal:all_opacity=0.35,cas=strength=0.45"
TARGET=140.0
segs=[l.split() for l in open('segs4.txt') if l.strip() and not l.startswith('#')]
os.makedirs('seg',exist_ok=True)
def yavg(c,s,d):
    o=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',s,'-t',str(d),'-i',RAW%c,'-vf',f'scale=270:480,{G},fps=4,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-','-f','null','-'],capture_output=True,text=True).stdout
    v=[float(l.split('=')[1]) for l in o.split() if 'YAVG=' in l]
    return sum(v)/len(v)
def aidx(c):
    o=subprocess.run(['ffprobe','-v','error','-show_entries','stream=index,codec_name','-of','csv=p=0',RAW%c],capture_output=True,text=True).stdout
    return [l.split(',')[0] for l in o.split() if l.endswith(',aac')][0]
def base_vf(c,s,d,sp,step,i):
    y=yavg(c,s,float(d)*float(sp))
    g=max(0.9,min(1.35,(math.log(y/255)/math.log(TARGET/255))**0.6))
    jit=("+7*sin(floor(t*12)*12.9898)","+7*sin(floor(t*12)*78.233)") if step else ("","")
    st="fps=12,fps=30," if step else "fps=30,"
    return y,g,(f"setpts=(PTS-STARTPTS)/{sp},scale=1080:1920:flags=lanczos,{G},eq=gamma={g:.3f},{SK},"
             f"scale=1112:1978:flags=bicubic,{st}crop=1080:1920:x='16{jit[0]}':y='29{jit[1]}',setsar=1,trim=duration={d},format=yuv420p")
def job(i,c,s,d,sp,step):
    n='%02d'%i; step=int(step); src=float(d)*float(sp)
    y,g,vf=base_vf(c,s,d,sp,step,i)
    out=f'seg/v{n}.mp4'
    if i==1:   # hero: PUPPIES filled with puppy footage over white pup
        fy,fg,fvf=base_vf('7542','1.0',d,'1.0',0,i)
        fc=(f"[0:v]{vf}[bg];[1:v]{fvf}[fill];[2:v]format=gray,scale=1080:1920[m];[fill][m]alphamerge[fx];[bg][fx]overlay=0:0:format=auto,format=yuv420p")
        cmd=['ffmpeg','-nostdin','-v','error','-y','-ss',s,'-t',str(src+0.1),'-i',RAW%c,'-ss','1.0','-t',str(float(d)+0.1),'-i',RAW%'7542','-i','hero_mask.mov','-filter_complex',fc,'-t',d]
    elif c=='7568':  # CHAOS candy PNG, pop + bounce
        S="if(lt(t,0.12),0.05+1.1*t/0.12,if(lt(t,0.22),1.15-0.2*(t-0.12)/0.1,if(lt(t,0.3),0.95+0.05*(t-0.22)/0.08,1)))"
        fc=(f"[0:v]{vf}[bg];[1:v]format=rgba,scale=w='trunc(960*{S}/2)*2':h=-2:eval=frame[p];"
            f"[bg][p]overlay=x='(W-w)/2':y='560-h/2+10*sin(t*9)':eval=frame:format=auto,format=yuv420p")
        cmd=['ffmpeg','-nostdin','-v','error','-y','-ss',s,'-t',str(src+0.1),'-i',RAW%c,'-loop','1','-t',str(float(d)+0.1),'-i','chaos.png','-filter_complex',fc,'-t',d]
    else:
        cmd=['ffmpeg','-nostdin','-v','error','-y','-ss',s,'-t',str(src+0.1),'-i',RAW%c,'-map','0:v:0','-vf',vf]
    subprocess.run(cmd+['-an','-c:v','libx264','-crf','10','-preset','fast','-r','30',out],check=True)
    af=f"atempo={sp}," if float(sp)!=1 else ""
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',s,'-t',str(src),'-i',RAW%c,'-map','0:'+aidx(c),'-af',f'{af}atrim=duration={d},apad=whole_dur={d}','-ac','2','-ar','48000','-c:a','pcm_s16le',f'seg/a{n}.wav'],check=True)
    return f'{n} {c} luma {y:.0f} gamma {g:.2f}'
import sys
ONLY=set(sys.argv[1:])
segs_i=[(i+1,*x) for i,x in enumerate(segs) if not ONLY or str(i+1) in ONLY]
with cf.ThreadPoolExecutor(4) as ex:
    for r in ex.map(lambda a:job(*a),segs_i): print(r,flush=True)
