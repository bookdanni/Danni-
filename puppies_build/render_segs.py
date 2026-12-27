import subprocess,sys,concurrent.futures as cf
RAW='/home/user/Danni-/raw_new/IMG_%s.MOV'
G=open('../grade/G.txt').read().strip()
segs=[l.split() for l in open('segs.txt') if l.strip()]
def aidx(c):
    o=subprocess.run(['ffprobe','-v','error','-show_entries','stream=index,codec_name','-of','csv=p=0',RAW%c],capture_output=True,text=True).stdout
    return [l.split(',')[0] for l in o.split() if l.endswith(',aac')][0]
def job(i,c,s,d):
    n='%02d'%i
    vf=(f"scale=1080:1920:flags=lanczos,{G},split[a][b];[b]bilateral=sigmaS=6:sigmaR=0.06[s];[a][s]blend=all_mode=normal:all_opacity=0.35,"
        f"cas=strength=0.45,scale=w='1080*(1+0.05*t/{d})':h=-2:eval=frame:flags=bicubic,crop=1080:1920,setsar=1,fps=30,format=yuv420p")
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',s,'-t',d,'-i',RAW%c,'-map','0:v:0','-an','-vf',vf,'-c:v','libx264','-crf','10','-preset','fast',f'seg/v{n}.mp4'],check=True)
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',s,'-t',d,'-i',RAW%c,'-map','0:'+aidx(c),'-ac','2','-ar','48000','-c:a','pcm_s16le',f'seg/a{n}.wav'],check=True)
    return n
with cf.ThreadPoolExecutor(4) as ex:
    for r in ex.map(lambda a:job(*a),[(i+1,*x) for i,x in enumerate(segs)]): print('done',r,flush=True)
