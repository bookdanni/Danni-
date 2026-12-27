import subprocess, json, math, os, sys, wave
import numpy as np

B = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
segs = sorted(f for f in os.listdir(f'{B}/seg3') if f.startswith('v'))
durs = [float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{B}/seg3/{f}'],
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

# ---------- v2 dynamic timeline (beat = 0.5s, 120 BPM) ----------
def flash(t, dur=0.12, a='40'):
    ev.append(f'Dialogue: 9,{ts(t)},{ts(t+dur)},Main,,0,0,0,,{{\\an7\\pos(0,0)\\1c&HFFFFFF&\\1a&H{a}&\\bord0\\shad0\\fad(0,{int(dur*1000)})\\p1}}m 0 0 l 1080 0 l 1080 1920 l 0 1920{{\\p0}}')
BIG = r'\fscx0\fscy0\t(0,90,\fscx125\fscy125)\t(90,170,\fscx100\fscy100)'
SLAM = r'\fscx220\fscy220\alpha&HFF&\t(0,110,\fscx92\fscy92\alpha&H00&)\t(110,190,\fscx100\fscy100)'
def word(t0, t1, x, y, s, size=120, col=WHITE, out=PINK, bord=10, rot=0, anim=BIG, layer=5):
    text(t0, t1, x, y, s, size=size, col=col, out=out, bord=bord, rot=rot, anim=anim, layer=layer, fade=(0, 80))
for c in T[1:-1]:
    sfx.append((c - 0.06, 'swish'))
for c in [T[3], T[5], T[8], T[11], T[14], T[17]]:
    flash(c)

# 1-3 hook: WHOA! (white pup) -> cuteness -> OVERLOAD
SHK = r'\fscx260\fscy260\alpha&HFF&\t(0,90,\fscx95\fscy95\alpha&H00&)\t(90,150,\fscx104\fscy104\frz-8)\t(150,210,\fscx100\fscy100\frz6)\t(210,270,\frz-4)\t(270,330,\frz0)'
word(T[0]+0.00, T[1], 540, 1560, 'WHOA!', size=260, col=YEL, out=DPINK, bord=16, rot=-5, anim=SHK); sfx += [(T[0], 'pop2'), (T[0]+0.02, 'boop')]
flash(T[0], dur=0.16, a='20')
for k,(x,y,s,dx) in enumerate([(170,560,120,-50),(910,500,100,50),(860,880,80,40),(220,950,80,-40)]):
    float_heart(T[0]+0.12+k*0.12, x, y, s, col=PINK if k%2==0 else DPINK, dx=dx, dur=0.95)
sfx += [(T[0]+0.12, 'bloop'), (T[0]+0.36, 'bloop')]
for k,(x,y) in enumerate([(120,300),(960,330),(140,1300),(950,1250)]):
    sparkle(T[0]+0.05+k*0.08, x, y, 70, dur=0.6)
sfx.append((T[0]+0.1, 'twinkle'))
word(T[1]+0.00, T[3], 540, 1500, 'PHILLY...', size=160, rot=-3); sfx.append((T[1], 'pop'))
word(T[2]+0.00, T[3], 540, 1660, 'PUPPY YOGA?!', size=165, col=YEL, out=DPINK, bord=13, rot=-3, anim=SHK); sfx.append((T[2], 'pop2'))
flash(T[2], dur=0.12)
float_heart(T[2]+0.3, 880, 500, 100, dx=40); float_heart(T[2]+0.45, 200, 560, 80, col=DPINK, dx=-40)
# 4 exterior: POV
t = T[3]
word(t+0.00, T[4], 540, 1020, 'things to do in', size=96); sfx.append((t, 'pop'))
word(t+0.20, T[4], 540, 1160, 'PHILLY', size=210, col=YEL, out=DPINK, bord=13, rot=-3, anim=SLAM); sfx.append((t+0.2, 'pop2'))
draw(t+0.45, T[4], 540, 1380, rrect(470, 108, 54), WHITE, out=PINK, bord=6)
draw(t+0.45, T[4], 365, 1378, PIN, PINK, out=WHITE, bord=0, layer=6)
text(t+0.45, T[4], 575, 1380, 'Paradigm, Philly', size=64, col=DPINK, out=WHITE, bord=0, layer=6)
sfx.append((t+0.45, 'boop'))
# 3 sign
t0, t1 = T[4], T[5]
draw(t0+0.02, t1, 540, 330, rrect(860, 250, 70), PINK, out=WHITE, bord=8)
text(t0+0.02, t1, 540, 290, 'Puppies & Yoga', size=112, col=WHITE, out=DPINK, bord=0, layer=6, anim=BIG)
text(t0+0.25, t1, 540, 400, 'at Paradigm', size=78, col=YEL, out=DPINK, bord=5, layer=6, anim=BIG)
sfx += [(t0+0.02, 'pop2'), (t0+0.25, 'chime')]
sparkle(t0+0.3, 130, 210, 60); sparkle(t0+0.5, 955, 450, 50)

# 4-6 "a room / FULL of / puppies"  (one beat-word per shot, stacking)
word(T[5]+0.02, T[8], 540, 1430, 'a room', size=100); sfx.append((T[5]+0.02, 'pop'))
word(T[6]+0.02, T[8], 540, 1560, 'FULL of', size=150, col=YEL, out=DPINK, bord=11, rot=-3, anim=SLAM); sfx.append((T[6]+0.02, 'pop2'))
word(T[7]+0.02, T[8], 540, 1710, 'puppies', size=130, rot=2); sfx.append((T[7]+0.02, 'squeak'))
paw_trail(T[7]+0.2, [(140, 1830, -20), (300, 1780, -10), (460, 1840, -20)], step=0.12, life=0.6, scale=50)

# 7-8 ZOOMIES (sped up, shake)
word(T[8]+0.02, T[10], 540, 300, 'ZOOMIES', size=200, col=YEL, out=DPINK, bord=13, rot=-4, anim=SLAM); sfx.append((T[8]+0.02, 'whoosh'))
ev.append(f'Dialogue: 6,{ts(T[9])},{ts(T[10])},Main,,0,0,0,,{{\\an5\\pos(540,300)\\fs200\\1c{YEL}\\3c{DPINK}\\bord13\\frz-4'
          r'\t(0,250,\frz4\fscx108\fscy108)\t(250,500,\frz-4\fscx100\fscy100)\t(500,750,\frz4\fscx108\fscy108)\t(750,1000,\frz-4\fscx100\fscy100)}ZOOMIES')
ev[-2] = ev[-2].replace(ts(T[10]), ts(T[9]), 1)  # first ZOOMIES ends where wobbling one starts
word(T[9]+0.05, T[10], 540, 450, "o'clock", size=96, rot=-4); sfx.append((T[9]+0.05, 'pop'))

# 9 wrestle
word(T[10]+0.02, T[11], 540, 300, 'puppy', size=110, rot=3); sfx.append((T[10]+0.02, 'pop'))
word(T[10]+0.5, T[11], 540, 440, 'WRESTLING', size=150, col=YEL, out=DPINK, bord=11, rot=3, anim=SLAM); sfx.append((T[10]+0.5, 'pop2'))

# 10 tug of war
word(T[11]+0.05, T[12], 290, 1000, 'tug of war', size=92, rot=-6); sfx.append((T[11]+0.05, 'pop'))
word(T[11]+0.5, T[12], 290, 1115, 'CHAMPS', size=140, col=YEL, out=DPINK, bord=11, rot=-6, anim=SLAM); sfx += [(T[11]+0.5, 'squeak'), (T[11]+1.0, 'squeak')]
sparkle(T[11]+0.7, 120, 900, 50)

# 13 ears
word(T[12]+0.02, T[13], 330, 180, 'the', size=100, rot=-4); sfx.append((T[12]+0.02, 'pop'))
word(T[12]+0.5, T[13], 600, 330, 'EARS', size=210, col=YEL, out=DPINK, bord=13, rot=-4, anim=SLAM); sfx.append((T[12]+0.5, 'pop2'))
float_heart(T[12]+0.9, 900, 450, 80, dx=30)

# 14 kisses
word(T[13]+0.02, T[14], 540, 1600, 'the cutest', size=110, rot=2); sfx.append((T[13]+0.02, 'pop'))
word(T[13]+0.5, T[14], 540, 1730, 'JAWN in Philly', size=140, col=YEL, out=DPINK, bord=12, rot=2, anim=SLAM); sfx.append((T[13]+0.5, 'pop2'))
for k, (x, y, s, dx) in enumerate([(180, 800, 90, -40), (900, 640, 110, 40), (820, 1000, 70, 30), (250, 1120, 70, -30)]):
    float_heart(T[13]+0.2+k*0.2, x, y, s, col=PINK if k % 2 == 0 else DPINK, dx=dx)
sfx += [(T[13]+0.2, 'bloop'), (T[13]+0.6, 'bloop')]

# 15 price tag
t0, t1 = T[14], T[15]
swing = r'\fscx0\fscy0\frz-25\t(0,150,\fscx140\fscy140\frz10)\t(150,320,\fscx130\fscy130\frz-6)\t(320,480,\frz3)\t(480,600,\frz-1)\t(600,700,\frz0)'
org = r'\org(540,1650)'
ev.append(f'Dialogue: 4,{ts(t0+0.1)},{ts(t1)},Main,,0,0,0,,{{\\an5\\pos(540,1650)\\1c{YEL}\\3c{WHITE}\\bord9\\shad0\\fad(0,80){swing}{org}\\p1}}{norm(TAG)}{{\\p0}}')
ev.append(f'Dialogue: 5,{ts(t0+0.1)},{ts(t1)},Main,,0,0,0,,{{\\an5\\pos(300,1650)\\1c{WHITE}\\3c{DPINK}\\bord4\\shad0\\fad(0,80){swing}{org}\\p1}}{norm(ell(0,0,20,20))}{{\\p0}}')
ev.append(f'Dialogue: 6,{ts(t0+0.1)},{ts(t1)},Main,,0,0,0,,{{\\an5\\pos(586,1614)\\fs150\\1c{DPINK}\\3c{WHITE}\\bord0\\fad(0,80){swing}{org}}}$69')
ev.append(f'Dialogue: 6,{ts(t0+0.1)},{ts(t1)},Main,,0,0,0,,{{\\an5\\pos(586,1731)\\fs58\\1c{DPINK}\\3c{WHITE}\\bord0\\fad(0,80){swing}{org}}}per person')
sfx += [(t0+0.1, 'whoosh'), (t0+0.27, 'ding')]
sparkle(t0+0.4, 900, 1450, 60); sparkle(t0+0.6, 170, 1480, 50); sparkle(t0+0.8, 920, 1840, 45)

# 16 wellness
t0, t1 = T[15], T[16]
draw(t0+0.03, t1, 540, 1690, rrect(820, 140, 70), WHITE, out=PINK, bord=7)
text(t0+0.03, t1, 540, 1690, '+ wellness shots', size=92, col=DPINK, out=WHITE, bord=0, layer=6, anim=BIG)
sfx.append((t0+0.03, 'pop2')); sparkle(t0+0.3, 130, 1580, 55)

# 17 happy place
word(T[16]+0.02, T[17], 540, 1640, 'send this to your', size=96); sfx.append((T[16]+0.02, 'pop'))
word(T[16]+0.4, T[17], 540, 1770, 'PHILLY BESTIE', size=140, col=YEL, out=DPINK, bord=11, rot=-3, anim=SLAM); sfx.append((T[16]+0.4, 'pop2'))

# 18 end card
t0, t1 = T[17], T[18]
draw(t0+0.03, t1, 540, 880, rrect(900, 420, 90), WHITE, out=PINK, bord=10, fade=(0, 0))
text(t0+0.08, t1, 540, 790, 'Puppies & Yoga', size=118, col=DPINK, out=WHITE, bord=0, layer=6, fade=(0, 0), anim=BIG)
text(t0+0.22, t1, 540, 905, 'at Paradigm', size=84, col=PINK, out=WHITE, bord=0, layer=6, fade=(0, 0), anim=BIG)
draw(t0+0.38, t1, 540, 1015, rrect(640, 100, 50), YEL, out=WHITE, bord=0, layer=6, fade=(0, 0))
text(t0+0.38, t1, 540, 1015, '$69 per person', size=66, col=BROWN, out=WHITE, bord=0, layer=7, fade=(0, 0), anim=BIG)
text(t0+1.3, t1, 540, 1345, 'save this for your next Philly day', size=58, col=WHITE, out=DPINK, bord=6, fade=(0, 0)); sfx.append((t0+1.3, 'pop'))
text(t0+0.6, t1, 540, 1230, 'link in bio for locations', size=88, col=WHITE, out=PINK, bord=9, fade=(0, 0),
     anim=BIG + r'\t(500,750,\fscx106\fscy106)\t(750,1000,\fscx100\fscy100)\t(1000,1250,\fscx106\fscy106)\t(1250,1500,\fscx100\fscy100)\t(1500,1750,\fscx106\fscy106)\t(1750,2000,\fscx100\fscy100)')
sfx += [(t0+0.03, 'pop'), (t0+0.22, 'chime'), (t0+0.38, 'pop2'), (t0+0.6, 'boop')]
paw_trail(t0+0.8, [(120, 1500, 20), (250, 1430, 30), (360, 1520, 20), (490, 1440, 30), (600, 1530, 20), (730, 1450, 30), (840, 1540, 20), (960, 1460, 30)],
          step=0.1, life=TOTAL-(t0+0.8), scale=60)
float_heart(t0+0.5, 160, 640, 80, dx=-30); float_heart(t0+0.7, 930, 620, 90, col=DPINK, dx=30)

hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Main,Fredoka Cute,110,&H00FFFFFF,&H00FFFFFF,&H009A5CFF,&H55301060,0,0,0,0,100,100,-1.5,0,1,9,5,5,40,40,40,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
open(f'{B}/overlay5.ass', 'w').write(hdr + '\n'.join(ev) + '\n')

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
    if kind == 'swish':
        n = int(0.12 * SR); t = np.arange(n) / SR
        x = np.diff(rng.standard_normal(n + 1)) * 0.5
        return 0.12 * x * np.sin(np.pi * t / 0.12) ** 2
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
w = wave.open(f'{B}/sfx5.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(mix, -1, 1) * 32767 * 0.9).astype('<i2').tobytes()); w.close()

# ---------------- assemble ----------------
with open(f'{B}/vlist.txt', 'w') as f:
    for s in segs: f.write(f"file '{B}/seg3/{s}'\n")
with open(f'{B}/alist.txt', 'w') as f:
    for s in segs: f.write(f"file '{B}/seg3/{s.replace('v', 'a').replace('.mp4', '.wav')}'\n")
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/alist.txt', '-t', str(TOTAL), '-c:a', 'pcm_s16le', f'{B}/amb5.wav'], check=True)
# room tone: gentle presence EQ, low level so in-app music sits on top; tiny fades at each cut to avoid clicks handled by acrossfade-less concat -> use afade start/end
amb = 'highpass=f=90,equalizer=f=300:t=q:w=1:g=-3,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-24dB:ratio=3:attack=10:release=150,volume=-9dB'
fc = (f"[1:a]{amb}[amb];[2:a]aformat=channel_layouts=stereo,volume=0dB[fx];"
      f"[amb][fx]amix=inputs=2:normalize=0,volume=GAIN,alimiter=limit=0.89:level=false,afade=t=out:st={TOTAL-0.35:.2f}:d=0.35[aout];"
      f"[0:v]subtitles={B}/overlay5.ass:fontsdir={os.path.expanduser('~/.fonts')},format=yuv420p[vout]")
def run(gain, out, measure=False):
    cmd = ['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/vlist.txt', '-i', f'{B}/amb5.wav', '-i', f'{B}/sfx5.wav',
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
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', f'{B}/amb5.wav', '-i', f'{B}/sfx5.wav', '-filter_complex',
                f"[0:a]{amb}[amb];[1:a]aformat=channel_layouts=stereo[fx];[amb][fx]amix=inputs=2:normalize=0", tmp], check=True)
r = subprocess.run(['ffmpeg', '-nostdin', '-i', tmp, '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = float(json.loads(r[r.rindex('{'):r.rindex('}') + 1])['input_i'])
gain = round(-14 - I, 2)
print('measured', I, 'gain', gain)
run(gain, OUT)
print('wrote', OUT, TOTAL)
