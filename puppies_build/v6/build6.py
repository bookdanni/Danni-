import subprocess, json, math, os, sys, wave
import numpy as np

B = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
segs = sorted(f for f in os.listdir(f'{B}/seg') if f.startswith('v'))
durs = [float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{B}/seg/{f}'],
                             capture_output=True, text=True).stdout) for f in segs]
T = [0.0]
for d in durs: T.append(T[-1] + d)
TOTAL = T[-1]
print('cuts', [round(t, 2) for t in T])

# ---------------- ASS ----------------
WHITE, PINK, YEL, DPINK, BROWN = '&H00FFFFFF&', '&H009A5CFF&', '&H004DD8FF&', '&H007A2FE0&', '&H00304A6B&'

def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h}:{m:02d}:{s:05.2f}'

def ell(cx, cy, rx, ry):
    k = 0.5523
    return (f'm {cx} {cy-ry} b {cx+rx*k:.1f} {cy-ry} {cx+rx} {cy-ry*k:.1f} {cx+rx} {cy} '
            f'b {cx+rx} {cy+ry*k:.1f} {cx+rx*k:.1f} {cy+ry} {cx} {cy+ry} '
            f'b {cx-rx*k:.1f} {cy+ry} {cx-rx} {cy+ry*k:.1f} {cx-rx} {cy} '
            f'b {cx-rx} {cy-ry*k:.1f} {cx-rx*k:.1f} {cy-ry} {cx} {cy-ry} ')

def rrect(w, h, r):
    k = 0.5523 * r
    x0, y0, x1, y1 = -w/2, -h/2, w/2, h/2
    return (f'm {x0+r} {y0} l {x1-r} {y0} b {x1-r+k} {y0} {x1} {y0+r-k} {x1} {y0+r} l {x1} {y1-r} '
            f'b {x1} {y1-r+k} {x1-r+k} {y1} {x1-r} {y1} l {x0+r} {y1} b {x0+r-k} {y1} {x0} {y1-r+k} {x0} {y1-r} '
            f'l {x0} {y0+r} b {x0} {y0+r-k} {x0+r-k} {y0} {x0+r} {y0} ')

import re
def norm(shape):
    toks=shape.split(); nums=[]; out=[]
    xs=[float(t) for i,t in enumerate([t for t in toks if t not in 'mlb']) if i%2==0]
    ys=[float(t) for i,t in enumerate([t for t in toks if t not in 'mlb']) if i%2==1]
    mx,my=min(xs),min(ys); k=0
    for t in toks:
        if t in ('m','l','b'): out.append(t); continue
        v=float(t)-(mx if k%2==0 else my); k+=1; out.append(f'{v:.1f}')
    return ' '.join(out)+' '
HEART = 'm 0 40 b -45 10 -70 -20 -45 -45 b -25 -62 -5 -50 0 -32 b 5 -50 25 -62 45 -45 b 70 -20 45 10 0 40 '
PAW = ell(0, 22, 30, 24) + ell(-34, -16, 12, 15) + ell(-12, -38, 12, 15) + ell(12, -38, 12, 15) + ell(34, -16, 12, 15)
STAR = 'm 0 -40 b 6 -6 6 -6 40 0 b 6 6 6 6 0 40 b -6 6 -6 6 -40 0 b -6 -6 -6 -6 0 -40 '
PIN = 'm 0 34 b -10 18 -26 4 -26 -12 b -26 -28 -14 -40 0 -40 b 14 -40 26 -28 26 -12 b 26 4 10 18 0 34 ' + \
      'm 0 -22 b -6 -22 -10 -18 -10 -12 b -10 -6 -6 -2 0 -2 b 6 -2 10 -6 10 -12 b 10 -18 6 -22 0 -22 '
# tag: rounded rect with notch circle hole on the left
TAG = rrect(470, 210, 46)

POP = r'\fscx0\fscy0\t(0,130,\fscx118\fscy118)\t(130,230,\fscx100\fscy100)'
ev = []
sfx = []  # (time, kind)

def text(t0, t1, x, y, s, size=110, col=WHITE, out=PINK, bord=9, rot=0, anim=POP, extra='', layer=5, fade=(0, 120)):
    ev.append(f'Dialogue: {layer},{ts(t0)},{ts(t1)},Main,,0,0,0,,{{\\an5\\pos({x},{y})\\fs{size}\\1c{col}\\3c{out}'
              f'\\bord{bord}\\frz{rot}\\fad({fade[0]},{fade[1]}){anim}{extra}}}{s}')

def draw(t0, t1, x, y, shape, col, out=WHITE, bord=6, scale=100, rot=0, anim=POP, extra='', layer=3, fade=(0, 120), shad=0):
    ev.append(f'Dialogue: {layer},{ts(t0)},{ts(t1)},Main,,0,0,0,,{{\\an5\\pos({x},{y})\\1c{col}\\3c{out}\\bord{bord}\\shad{shad}'
              f'\\frz{rot}\\fad({fade[0]},{fade[1]}){anim.replace("118", str(int(scale*1.18))).replace("100", str(scale)) if anim==POP else anim}'
              f'\\fscx{scale}\\fscy{scale}{extra}\\p1}}{norm(shape)}{{\\p0}}' if anim != POP else
              f'Dialogue: {layer},{ts(t0)},{ts(t1)},Main,,0,0,0,,{{\\an5\\pos({x},{y})\\1c{col}\\3c{out}\\bord{bord}\\shad{shad}'
              f'\\frz{rot}\\fad({fade[0]},{fade[1]})\\fscx0\\fscy0\\t(0,130,\\fscx{int(scale*1.18)}\\fscy{int(scale*1.18)})'
              f'\\t(130,230,\\fscx{scale}\\fscy{scale}){extra}\\p1}}{norm(shape)}{{\\p0}}')

def float_heart(t0, x, y, scale=100, col=PINK, dur=1.1, dx=0):
    ev.append(f'Dialogue: 3,{ts(t0)},{ts(t0+dur)},Main,,0,0,0,,{{\\an5\\move({x},{y},{x+dx},{y-260})\\1c{col}\\3c{WHITE}\\bord5\\shad0'
              f'\\fad(80,300)\\fscx0\\fscy0\\t(0,160,\\fscx{int(scale*1.2)}\\fscy{int(scale*1.2)})\\t(160,260,\\fscx{scale}\\fscy{scale})'
              f'\\t(260,{int(dur*1000)},\\frz{-12 if dx<0 else 12})\\p1}}{norm(HEART)}{{\\p0}}')

def sparkle(t0, x, y, scale=60, dur=0.7):
    ev.append(f'Dialogue: 4,{ts(t0)},{ts(t0+dur)},Main,,0,0,0,,{{\\an5\\pos({x},{y})\\1c{YEL}\\3c{WHITE}\\bord3\\shad0\\fad(0,150)'
              f'\\fscx0\\fscy0\\t(0,200,\\fscx{scale}\\fscy{scale}\\frz45)\\t(200,{int(dur*1000)},\\fscx{int(scale*0.4)}\\fscy{int(scale*0.4)}\\frz90)\\p1}}{norm(STAR)}{{\\p0}}')

def paw_trail(t0, pts, step=0.14, life=0.9, col=WHITE, out=PINK, scale=70):
    for i, (x, y, r) in enumerate(pts):
        a = t0 + i * step
        ev.append(f'Dialogue: 2,{ts(a)},{ts(a+life)},Main,,0,0,0,,{{\\an5\\pos({x},{y})\\1c{col}\\3c{out}\\bord5\\shad0\\frz{r}'
                  f'\\fad(0,250)\\fscx0\\fscy0\\t(0,110,\\fscx{int(scale*1.25)}\\fscy{int(scale*1.25)})\\t(110,200,\\fscx{scale}\\fscy{scale})\\p1}}{norm(PAW)}{{\\p0}}')
        sfx.append((a, 'tap'))

# ---------- v6: "found this cool spot" discovery reel ----------
def anim(kind, x, y):
    if kind == 'pop':
        return f'\\pos({x},{y})\\fscx0\\fscy0\\t(0,120,\\fscx112\\fscy112)\\t(120,200,\\fscx100\\fscy100)'
    if kind == 'bounce':
        return f'\\move({x},{y-220},{x},{y},0,160)\\t(160,220,\\fscx108\\fscy90)\\t(220,300,\\fscx97\\fscy104)\\t(300,360,\\fscx100\\fscy100)'
    if kind in ('slideL', 'slideR'):
        sx = x - 1100 if kind == 'slideL' else x + 1100
        return f'\\move({sx},{y},{x},{y},0,200)\\t(200,260,\\fscx104)\\t(260,320,\\fscx100)'
SOFT = r'\1c&HFFFFFF&\3c&H000000&\3a&H90&\bord2.5\blur2\4c&H000000&\4a&H70&\shad3'
def cap(t0, t1, kind, y, s, size=104, x=540):
    ev.append(f'Dialogue: 5,{ts(t0)},{ts(t1)},Main,,0,0,0,,{{\\an5{anim(kind, x, y)}\\fnTinos\\b1\\fs{size}\\fsp-1{SOFT}}}{s}')
def pin(t0, t1, y, label):
    pa = '\\fscx0\\fscy0\\t(0,120,\\fscx112\\fscy112)\\t(120,200,\\fscx100\\fscy100)'
    ev.append(f'Dialogue: 6,{ts(t0)},{ts(t1)},Main,,0,0,0,,{{\\an5\\pos(540,{y}){pa}\\fnArimo Pin\\b1\\fs92\\fsp-1{SOFT}}}'
              f'{{\\1c&H3A3AE8&\\3c&HFFFFFF&\\3a&H00&\\blur0\\bord3\\p2}}{norm(PIN)}{{\\p0{SOFT}}} {label}')

# 1. hook line, across exterior -> lobby -> sign -> puppy pen
cap(T[0], T[3], 'bounce', 1060, 'found this cool\\Nart museum\\Nfull of puppies', size=108)
ev.append(f'Dialogue: 5,{ts(T[3])},{ts(T[4])},Main,,0,0,0,,{{\\an5\\pos(540,1580)\\fnTinos\\b1\\fs108\\fsp-1{SOFT}}}found this cool\\Nart museum\\Nfull of puppies')
pin(T[0]+0.5, T[3], 330, 'Paradigm Gallery, Old City')
# 2. what it costs / what you get, across her + class + playing
cap(T[4], T[6], 'slideL', 1260, 'for $69 a person\\Nyou can do yoga', size=104)
cap(T[6], T[7], 'pop', 300, 'and play with puppies', size=104)
# 3. montage labels, only where a moment needs one
cap(T[7], T[8], 'pop', 1060, 'zoomies', size=116)
cap(T[11], T[12], 'bounce', 1660, 'into the bag they go', size=110)
cap(T[14], T[15], 'slideR', 1060, 'they roam free\\Nthe whole class', size=108)
# 4. end on the best close up, clean

hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Main,Fredoka Cute,104,&H00FFFFFF,&H00FFFFFF,&H009A5CFF,&H66301060,0,0,0,0,100,100,-2,0,1,9,5,5,40,40,40,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
open(f'{B}/overlay6.ass', 'w').write(hdr + '\n'.join(ev) + '\n')

# ---------------- SFX ----------------
SR = 48000
mix = np.zeros(int((TOTAL + 1) * SR))

def env(n, a=0.003, d=0.1):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)

def tone(f0, f1, dur, d=0.08, a=0.002, harm=()):
    n = int(dur * SR); t = np.arange(n) / SR
    f = np.geomspace(f0, f1, n); ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + sum(h[1] * np.sin(ph * h[0]) for h in harm)
    return s * env(n, a, d)

rng = np.random.default_rng(7)
def make(kind):
    if kind == 'pop':   return 0.55 * tone(900, 260, 0.09, d=0.03)
    if kind == 'pop2':  return 0.55 * tone(1300, 380, 0.11, d=0.035)
    if kind == 'boop':  return 0.45 * tone(520, 780, 0.16, d=0.06, harm=((2, 0.2),))
    if kind == 'bloop': return 0.35 * tone(700, 1500, 0.14, d=0.05)
    if kind == 'tap':   return 0.18 * tone(1800, 900, 0.04, d=0.012)
    if kind == 'squeak':
        n = int(0.22 * SR); t = np.arange(n) / SR
        f = 1700 + 500 * np.sin(2 * np.pi * 9 * t) + 1200 * t
        s = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
        return 0.28 * s * np.minimum(1, t / 0.01) * np.minimum(1, (0.22 - t) / 0.05)
    if kind == 'whoosh':
        n = int(0.35 * SR); t = np.arange(n) / SR
        x = rng.standard_normal(n)
        # moving band-pass via simple one-pole filters with rising cutoff
        out = np.zeros(n); lp = 0; hp = 0; prev = 0
        for i in range(n):
            fc = 400 + 5000 * (t[i] / 0.35)
            a = 1 - math.exp(-2 * math.pi * fc / SR)
            lp += a * (x[i] - lp)
            out[i] = lp - prev * 0.6; prev = lp
        return 0.35 * out * np.sin(np.pi * t / 0.35) ** 2
    if kind == 'twinkle':
        s = np.zeros(int(0.8 * SR))
        for k, f in enumerate([2093, 2637, 3136, 4186]):
            x = tone(f, f, 0.4, d=0.12, harm=((2.01, 0.15),)) * 0.16
            o = int(k * 0.09 * SR); s[o:o + len(x)] += x
        return s
    if kind == 'chime':
        s = np.zeros(int(1.0 * SR))
        for k, f in enumerate([1568, 1976, 2349]):
            x = tone(f, f, 0.8, d=0.25, harm=((2.0, 0.25), (3.01, 0.08))) * 0.2
            o = int(k * 0.07 * SR); s[o:o + len(x)] += x
        return s
    if kind == 'ding':  # bright register-style "ka-ching"
        s = np.zeros(int(1.2 * SR))
        clack = rng.standard_normal(int(0.03 * SR)) * env(int(0.03 * SR), 0.001, 0.008) * 0.3
        s[:len(clack)] += clack
        for o, f in [(0.06, 2637), (0.06, 3951), (0.14, 3520)]:
            x = tone(f, f, 1.0, d=0.3, harm=((2.76, 0.2), (5.4, 0.05))) * 0.22
            i = int(o * SR); s[i:i + len(x)] += x[:len(s) - i]
        return s
    raise ValueError(kind)

for t, k in sfx:
    x = make(k); i = int(t * SR); mix[i:i + len(x)] += x[:len(mix) - i]
mix = mix[:int(TOTAL * SR)]
w = wave.open(f'{B}/sfx6.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(mix, -1, 1) * 32767 * 0.9).astype('<i2').tobytes()); w.close()

# ---------------- assemble ----------------
with open(f'{B}/vlist.txt', 'w') as f:
    for s in segs: f.write(f"file '{B}/seg/{s}'\n")
with open(f'{B}/alist.txt', 'w') as f:
    for s in segs: f.write(f"file '{B}/seg/{s.replace('v', 'a').replace('.mp4', '.wav')}'\n")
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/alist.txt', '-t', str(TOTAL), '-c:a', 'pcm_s16le', f'{B}/amb6.wav'], check=True)
# room tone: gentle presence EQ, low level so in-app music sits on top; tiny fades at each cut to avoid clicks handled by acrossfade-less concat -> use afade start/end
amb = 'highpass=f=90,equalizer=f=300:t=q:w=1:g=-3,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-24dB:ratio=3:attack=10:release=150,volume=-9dB'
fc = (f"[1:a]{amb}[amb];[2:a]aformat=channel_layouts=stereo,volume=0dB[fx];"
      f"[amb][fx]amix=inputs=2:normalize=0,volume=GAIN,alimiter=limit=0.89:level=false,afade=t=out:st={TOTAL-0.35:.2f}:d=0.35[aout];"
      f"[0:v]subtitles={B}/overlay6.ass:fontsdir={os.path.expanduser('~/.fonts')},format=yuv420p[vout]")
def run(gain, out, measure=False):
    cmd = ['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/vlist.txt', '-i', f'{B}/amb6.wav', '-i', f'{B}/sfx6.wav',
           '-filter_complex', fc.replace('GAIN', f'{gain}dB'), '-map', '[vout]', '-map', '[aout]']
    if measure:
        cmd = cmd[:]; cmd += ['-af', 'ebur128', '-f', 'null', '-']  # not used
    cmd += ['-c:v', 'libx264', '-preset', 'slow', '-crf', '15', '-profile:v', 'high', '-level', '4.2', '-pix_fmt', 'yuv420p',
            '-x264-params', 'keyint=60:min-keyint=30', '-maxrate', '30M', '-bufsize', '60M',
            '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-r', '30',
            '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', out]
    subprocess.run(cmd, check=True)
# measure loudness of audio-only mix then set fixed gain to hit -14 LUFS
tmp = f'{B}/mix_probe.wav'
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', f'{B}/amb6.wav', '-i', f'{B}/sfx6.wav', '-filter_complex',
                f"[0:a]{amb}[amb];[1:a]aformat=channel_layouts=stereo[fx];[amb][fx]amix=inputs=2:normalize=0", tmp], check=True)
r = subprocess.run(['ffmpeg', '-nostdin', '-i', tmp, '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = float(json.loads(r[r.rindex('{'):r.rindex('}') + 1])['input_i'])
gain = round(-20 - I, 2)  # natural room sound under in-app music
print('measured', I, 'gain', gain)
run(gain, OUT)
print('wrote', OUT, TOTAL)
