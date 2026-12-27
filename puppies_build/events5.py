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
