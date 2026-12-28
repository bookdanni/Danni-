exec(open(f'{B}/common.py').read())
MM = r'\fnArimo Pin\b1\fsp-1\1c&HFFFFFF&\3c&H000000&\bord7\shad0'
YELC = r'\1c&H4DD8FF&'
def flash(t, dur=0.10, a='60'):
    ev.append(f'Dialogue: 9,{ts(t)},{ts(t+dur)},Main,,0,0,0,,{{\\an7\\pos(0,0)\\1c&HFFFFFF&\\1a&H{a}&\\bord0\\shad0\\fad(0,{int(dur*1000)})\\p1}}m 0 0 l 1080 0 l 1080 1920 l 0 1920{{\\p0}}')
# ---- hook (shots 1-3)
line(T[0], T[2], 'slam', 540, 300, MM+r'\fs190'+YELC, 'PHILLY,')
sfx += [(0.0, 'boom'), (0.02, 'pop2')]; SHAKE.append((0.0, 0.3, 18))
line(T[0]+0.3, T[2], 'pop', 540, 470, MM+r'\fs100', 'my 2027 resolution:')
sfx.append((T[0]+0.3, 'pop'))
flash(T[1]); line(T[1], T[2], 'bounce', 540, 1550, MM+r'\fs120', 'do more yoga')
sfx += [(T[1], 'pop'), (T[1]+0.05, 'riser')]
flash(T[2], 0.14, '40'); sfx += [(T[2], 'boom'), (T[2]+0.02, 'pop2')]; SHAKE.append((T[2], T[2]+0.45, 26))
line(T[2], T[3], 'slam', 540, 330, MM+r'\fs150'+YELC, '...WITH PUPPIES')
for k,(x,y,s,dx) in enumerate([(150,700,100,-50),(930,650,90,50),(880,950,70,40)]):
    float_heart(T[2]+0.15+k*0.12, x, y, s, col=PINK if k%2==0 else DPINK, dx=dx, dur=0.9)
# ---- the approved video (v7), minus the two shots the hook replaces
M2 = r'\fnArimo Pin\b1\fs74\fsp-1\1c&HFFFFFF&\3c&H000000&\bord6\shad0'
def m(t0, t1, kind, y, s, size=74): line(t0, t1, kind, 540, y, M2.replace('\\fs74', f'\\fs{int(size*1.3)}'), s)
m(T[3], T[6], 'bounce', 420, 'i found an art museum\\Nwith puppy yoga in philly')
pin(T[3]+0.6, T[6], 640, 'Paradigm Gallery, Old City', size=64)
m(T[7], T[8], 'bounce', 720, 'he came for the massage')
m(T[8], T[9], 'pop', 360, 'PILE UP!', size=120)
m(T[9], T[10], 'slideR', 1500, 'tug of war:\\Nsiblings edition', size=84)
m(T[10], T[11], 'slideL', 1560, 'everyone in class\\Nobsessed with this one')
m(T[11], T[12], 'pop', 420, 'him checking his\\Nangles in the mirror')
m(T[12], T[13], 'bounce', 1450, 'this one judging\\Nmy downward dog')
m(T[13], T[14], 'pop', 1560, 'group decision:\\Nwe\'re all getting in the bag')
m(T[14], T[15], 'slideL', 1600, 'she\'s not giving him back')
m(T[15], T[16], 'bounce', 330, 'my yoga instructor\\Nfor the night')
m(T[16], T[17], 'pop', 1450, 'nap break', size=100)
m(T[17], T[18], 'slideR', 1050, 'plus refreshments\\N& wellness shots', size=84)
m(T[18], T[19], 'slideL', 1330, '10/10 would go again', size=84)
m(T[18]+0.5, T[19], 'pop', 1440, 'yoga class + puppy time included', size=66)
m(T[18]+0.9, T[19], 'pop', 1540, '$69 a person', size=84)
pin(T[18]+1.2, T[19], 1645, 'Paradigm Gallery, Old City', size=64)
