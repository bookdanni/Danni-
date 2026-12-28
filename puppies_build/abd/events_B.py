exec(open(f'{B}/common.py').read())
# B: pure puppy chaos, big bubbly words, hearts, boops
def BW(size=150, col=WHITE, out=PINK, rot=0):
    return f'\\fnFredoka Cute\\fs{size}\\fsp-2\\1c{col}\\3c{out}\\bord10\\shad5\\frz{rot}'
def b(t0, t1, kind, y, s, size=150, yel=False, rot=0, x=540):
    line(t0, t1, kind, x, y, BW(size, YEL if yel else WHITE, DPINK if yel else PINK, rot), s)
    sfx.append((t0, 'pop2' if yel else 'pop'))
def flash(t, dur=0.12):
    ev.append(f'Dialogue: 9,{ts(t)},{ts(t+dur)},Main,,0,0,0,,{{\\an7\\pos(0,0)\\1c&HFFFFFF&\\1a&H40&\\bord0\\shad0\\fad(0,{int(dur*1000)})\\p1}}m 0 0 l 1080 0 l 1080 1920 l 0 1920{{\\p0}}')
flash(T[0], 0.16)
b(T[0], T[1], 'slam', 1560, 'WHOA!', size=250, yel=True, rot=-5)
for k,(x,y,s,dx) in enumerate([(170,560,110,-50),(910,500,95,50),(860,880,75,40)]):
    float_heart(T[0]+0.12+k*0.12, x, y, s, col=PINK if k%2==0 else DPINK, dx=dx, dur=0.9)
b(T[1], T[3], 'pop', 1450, "that's a LOT", size=130)
b(T[2], T[3], 'slam', 1610, 'of puppies', size=150, yel=True, rot=-3)
flash(T[3])
b(T[3], T[5], 'slam', 330, 'ZOOMIES', size=200, yel=True, rot=-4)
b(T[5], T[6], 'bounce', 330, 'WRESTLEMANIA', size=140, rot=3)
b(T[6], T[7], 'slam', 360, 'PILE UP!', size=170, yel=True, rot=-3); flash(T[6])
b(T[7], T[8], 'bounce', 1660, 'into the bag!!', size=130)
b(T[8], T[9], 'slideL', 1000, 'tug of\\NWAR', size=140, yel=True, rot=-6, x=300)
b(T[9], T[10], 'pop', 1450, 'sniff sniff', size=130)
b(T[12], T[13], 'pop', 1450, 'snack patrol', size=130)
b(T[13], T[14], 'bounce', 1500, 'nap break', size=140, yel=True, rot=2)
# end card
draw(T[14]+0.02, T[15], 540, 330, rrect(900, 330, 80), WHITE, out=PINK, bord=9, fade=(0,0))
text(T[14]+0.05, T[15], 540, 260, 'puppy yoga', size=112, col=DPINK, out=WHITE, bord=0, layer=6, fade=(0,0))
text(T[14]+0.2, T[15], 540, 380, '$69 a person', size=84, col=PINK, out=WHITE, bord=0, layer=6, fade=(0,0))
pin(T[14]+0.4, T[15], 580, 'Paradigm Gallery, Old City', size=64)
sfx += [(T[14]+0.05,'pop2'),(T[14]+0.2,'chime')]
float_heart(T[14]+0.5, 120, 700, 80, dx=-30); float_heart(T[14]+0.7, 960, 720, 90, col=DPINK, dx=30)
