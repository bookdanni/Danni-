# ---------- v2 dynamic timeline (beat = 0.5s, 120 BPM) ----------
def flash(t, dur=0.12, a='40'):
    ev.append(f'Dialogue: 9,{ts(t)},{ts(t+dur)},Main,,0,0,0,,{{\\an7\\pos(0,0)\\1c&HFFFFFF&\\1a&H{a}&\\bord0\\shad0\\fad(0,{int(dur*1000)})\\p1}}m 0 0 l 1080 0 l 1080 1920 l 0 1920{{\\p0}}')
BIG = r'\fscx0\fscy0\t(0,90,\fscx125\fscy125)\t(90,170,\fscx100\fscy100)'
SLAM = r'\fscx220\fscy220\alpha&HFF&\t(0,110,\fscx92\fscy92\alpha&H00&)\t(110,190,\fscx100\fscy100)'
def word(t0, t1, x, y, s, size=120, col=WHITE, out=PINK, bord=10, rot=0, anim=BIG, layer=5):
    text(t0, t1, x, y, s, size=size, col=col, out=out, bord=bord, rot=rot, anim=anim, layer=layer, fade=(0, 80))
for c in T[1:-1]:
    sfx.append((c - 0.06, 'swish'))
for c in [T[1], T[3], T[6], T[9], T[14], T[17]]:
    flash(c)

# 1-2 hook: puppy face -> Paradigm exterior
t = T[0]
word(t+0.00, T[2], 540, 1180, 'POV:', size=96); sfx.append((t+0.0, 'pop'))
word(t+0.25, T[2], 540, 1300, 'you found', size=96); sfx.append((t+0.25, 'pop'))
word(t+0.50, T[2], 540, 1450, 'PUPPY YOGA', size=170, col=YEL, out=DPINK, bord=12, rot=-3, anim=SLAM); sfx.append((t+0.5, 'pop2'))
draw(T[1]+0.05, T[2], 540, 1640, rrect(470, 108, 54), WHITE, out=PINK, bord=6)
draw(T[1]+0.05, T[2], 365, 1638, PIN, PINK, out=WHITE, bord=0, layer=6)
text(T[1]+0.05, T[2], 575, 1640, 'Philadelphia', size=74, col=DPINK, out=WHITE, bord=0, layer=6)
sfx.append((T[1]+0.05, 'boop'))
sparkle(t+0.6, 150, 1350, 55); sparkle(t+0.8, 940, 1380, 50)

# 3 sign
t0, t1 = T[2], T[3]
draw(t0+0.02, t1, 540, 330, rrect(860, 250, 70), PINK, out=WHITE, bord=8)
text(t0+0.02, t1, 540, 290, 'Puppies & Yoga', size=112, col=WHITE, out=DPINK, bord=0, layer=6, anim=BIG)
text(t0+0.25, t1, 540, 400, 'at Paradigm', size=78, col=YEL, out=DPINK, bord=5, layer=6, anim=BIG)
sfx += [(t0+0.02, 'pop2'), (t0+0.25, 'chime')]
sparkle(t0+0.3, 130, 210, 60); sparkle(t0+0.5, 955, 450, 50)

# 4-6 "a room / FULL of / puppies"  (one beat-word per shot, stacking)
word(T[3]+0.02, T[6], 540, 1430, 'a room', size=100); sfx.append((T[3]+0.02, 'pop'))
word(T[4]+0.02, T[6], 540, 1560, 'FULL of', size=150, col=YEL, out=DPINK, bord=11, rot=-3, anim=SLAM); sfx.append((T[4]+0.02, 'pop2'))
word(T[5]+0.02, T[6], 540, 1710, 'puppies', size=130, rot=2); sfx.append((T[5]+0.02, 'squeak'))
paw_trail(T[5]+0.2, [(140, 1830, -20), (300, 1780, -10), (460, 1840, -20)], step=0.12, life=0.6, scale=50)

# 7-8 ZOOMIES (sped up, shake)
word(T[6]+0.02, T[8], 540, 300, 'ZOOMIES', size=200, col=YEL, out=DPINK, bord=13, rot=-4, anim=SLAM); sfx.append((T[6]+0.02, 'whoosh'))
ev.append(f'Dialogue: 6,{ts(T[7])},{ts(T[8])},Main,,0,0,0,,{{\\an5\\pos(540,300)\\fs200\\1c{YEL}\\3c{DPINK}\\bord13\\frz-4'
          r'\t(0,250,\frz4\fscx108\fscy108)\t(250,500,\frz-4\fscx100\fscy100)\t(500,750,\frz4\fscx108\fscy108)\t(750,1000,\frz-4\fscx100\fscy100)}ZOOMIES')
ev[-2] = ev[-2].replace(ts(T[8]), ts(T[7]), 1)  # first ZOOMIES ends where wobbling one starts
word(T[7]+0.05, T[8], 540, 450, "o'clock", size=96, rot=-4); sfx.append((T[7]+0.05, 'pop'))

# 9 wrestle
word(T[8]+0.02, T[9], 540, 300, 'puppy', size=110, rot=3); sfx.append((T[8]+0.02, 'pop'))
word(T[8]+0.5, T[9], 540, 440, 'WRESTLING', size=150, col=YEL, out=DPINK, bord=11, rot=3, anim=SLAM); sfx.append((T[8]+0.5, 'pop2'))

# 10 tug of war
word(T[9]+0.05, T[10], 290, 1000, 'tug of war', size=92, rot=-6); sfx.append((T[9]+0.05, 'pop'))
word(T[9]+0.5, T[10], 290, 1115, 'CHAMPS', size=140, col=YEL, out=DPINK, bord=11, rot=-6, anim=SLAM); sfx += [(T[9]+0.5, 'squeak'), (T[9]+1.0, 'squeak')]
sparkle(T[9]+0.7, 120, 900, 50)

# 11-12 white pup: "hi" / "bestie!"
word(T[10]+0.02, T[12], 540, 1600, 'hi', size=150, rot=-4); sfx.append((T[10]+0.02, 'boop'))
word(T[11]+0.02, T[12], 540, 1740, 'bestie!', size=150, col=YEL, out=DPINK, bord=11, rot=-4, anim=SLAM); sfx.append((T[11]+0.02, 'pop2'))
float_heart(T[11]+0.1, 200, 520, 110, dx=-40); float_heart(T[11]+0.3, 890, 430, 90, col=DPINK, dx=40)
sfx += [(T[11]+0.1, 'bloop'), (T[11]+0.3, 'bloop')]

# 13 ears
word(T[12]+0.02, T[13], 330, 180, 'the', size=100, rot=-4); sfx.append((T[12]+0.02, 'pop'))
word(T[12]+0.5, T[13], 600, 330, 'EARS', size=210, col=YEL, out=DPINK, bord=13, rot=-4, anim=SLAM); sfx.append((T[12]+0.5, 'pop2'))
float_heart(T[12]+0.9, 900, 450, 80, dx=30)

# 14 kisses
word(T[13]+0.02, T[14], 540, 1600, 'puppy', size=110, rot=2); sfx.append((T[13]+0.02, 'pop'))
word(T[13]+0.5, T[14], 540, 1730, 'KISSES', size=160, col=YEL, out=DPINK, bord=12, rot=2, anim=SLAM); sfx.append((T[13]+0.5, 'pop2'))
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
word(T[16]+0.02, T[17], 540, 1640, 'your new', size=96); sfx.append((T[16]+0.02, 'pop'))
word(T[16]+0.4, T[17], 540, 1770, 'happy place', size=132, col=YEL, out=DPINK, bord=11, rot=-3, anim=SLAM); sfx.append((T[16]+0.4, 'pop2'))

# 18 end card
t0, t1 = T[17], T[18]
draw(t0+0.03, t1, 540, 880, rrect(900, 420, 90), WHITE, out=PINK, bord=10, fade=(0, 0))
text(t0+0.08, t1, 540, 790, 'Puppies & Yoga', size=118, col=DPINK, out=WHITE, bord=0, layer=6, fade=(0, 0), anim=BIG)
text(t0+0.22, t1, 540, 905, 'at Paradigm', size=84, col=PINK, out=WHITE, bord=0, layer=6, fade=(0, 0), anim=BIG)
draw(t0+0.38, t1, 540, 1015, rrect(640, 100, 50), YEL, out=WHITE, bord=0, layer=6, fade=(0, 0))
text(t0+0.38, t1, 540, 1015, '$69 per person', size=66, col=BROWN, out=WHITE, bord=0, layer=7, fade=(0, 0), anim=BIG)
text(t0+0.6, t1, 540, 1230, 'link in bio for locations', size=88, col=WHITE, out=PINK, bord=9, fade=(0, 0),
     anim=BIG + r'\t(500,750,\fscx106\fscy106)\t(750,1000,\fscx100\fscy100)\t(1000,1250,\fscx106\fscy106)\t(1250,1500,\fscx100\fscy100)\t(1500,1750,\fscx106\fscy106)\t(1750,2000,\fscx100\fscy100)')
sfx += [(t0+0.03, 'pop'), (t0+0.22, 'chime'), (t0+0.38, 'pop2'), (t0+0.6, 'boop')]
paw_trail(t0+0.8, [(120, 1500, 20), (250, 1430, 30), (360, 1520, 20), (490, 1440, 30), (600, 1530, 20), (730, 1450, 30), (840, 1540, 20), (960, 1460, 30)],
          step=0.1, life=TOTAL-(t0+0.8), scale=60)
float_heart(t0+0.5, 160, 640, 80, dx=-30); float_heart(t0+0.7, 930, 620, 90, col=DPINK, dx=30)
