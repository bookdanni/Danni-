import subprocess,concurrent.futures as cf
RAW='/home/user/Danni-/raw_new/IMG_%s.MOV'
G=open('../grade/G.txt').read().strip()
segs=[l.split() for l in open('segs3.txt') if l.strip()]
SHAKE={1,9,10}  # zoomies shots get camera shake
def aidx(c):
    o=subprocess.run(['ffprobe','-v','error','-show_entries','stream=index,codec_name','-of','csv=p=0',RAW%c],capture_output=True,text=True).stdout
    return [l.split(',')[0] for l in o.split() if l.endswith(',aac')][0]
def job(i,c,s,d,sp):
    n='%02d'%i; d=float(d); sp=float(sp); src=d*sp
    z=f"(1+0.04*t/{d}+if(lt(t,0.16),0.14*pow(1-t/0.16,2),0))"
    sh=("+14*sin(t*47)","+14*cos(t*39)") if i in SHAKE else ("","")
    vf=(f"setpts=(PTS-STARTPTS)/{sp},scale=1080:1920:flags=lanczos,{G},split[a][b];[b]bilateral=sigmaS=6:sigmaR=0.06[s];[a][s]blend=all_mode=normal:all_opacity=0.35,"
        f"cas=strength=0.45,scale=w='2*trunc(1080*{z}*1.03/2)':h=-2:eval=frame:flags=bicubic,"
        f"crop=1080:1920:x='(iw-1080)/2{sh[0]}':y='(ih-1920)/2{sh[1]}',setsar=1,fps=30,trim=duration={d},format=yuv420p")
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',s,'-t',str(src+0.1),'-i',RAW%c,'-map','0:v:0','-an','-vf',vf,'-c:v','libx264','-crf','10','-preset','fast',f'seg3/v{n}.mp4'],check=True)
    af=f"atempo={sp}," if sp!=1 else ""
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',s,'-t',str(src),'-i',RAW%c,'-map','0:'+aidx(c),'-af',f'{af}atrim=duration={d},apad=whole_dur={d}','-ac','2','-ar','48000','-c:a','pcm_s16le',f'seg3/a{n}.wav'],check=True)
    return n
with cf.ThreadPoolExecutor(4) as ex:
    for r in ex.map(lambda a:job(*a),[(i+1,*x) for i,x in enumerate(segs)]): print('done',r,flush=True)
