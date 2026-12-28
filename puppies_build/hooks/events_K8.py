exec(open(f'{B}/common.py').read())
MM = r'\fnArimo Pin\b1\fsp-1\1c&HFFFFFF&\3c&H000000&\bord7\shad0'
YELC = r'\1c&H4DD8FF&'
def flash(t, dur=0.10, a='60'):
    ev.append(f'Dialogue: 9,{ts(t)},{ts(t+dur)},Main,,0,0,0,,{{\\an7\\pos(0,0)\\1c&HFFFFFF&\\1a&H{a}&\\bord0\\shad0\\fad(0,{int(dur*1000)})\\p1}}m 0 0 l 1080 0 l 1080 1920 l 0 1920{{\\p0}}')

# split screen: top = expected, bottom = reality (revealed at 1.0s)
ev.append(f'Dialogue: 8,{ts(0)},{ts(3.2)},Main,,0,0,0,,{{\\an5\\pos(540,960)\\1c&HFFFFFF&\\bord0\\shad0\\p1}}{norm(rrect(560,120,60))}{{\\p0}}')
ev.append(f'Dialogue: 9,{ts(0)},{ts(3.2)},Main,,0,0,0,,{{\\an5\\pos(540,960)\\fnArimo Pin\\b1\\fs64\\fsp-1\\1c&H000000&\\bord0\\shad0}}PHILLY PUPPY YOGA')
line(0.15, 3.2, 'pop', 540, 150, MM+r'\fs88', 'what i expected:')
line(1.0, 3.2, 'slam', 540, 1110, MM+r'\fs100'+YELC, 'what i got:')
line(0.4, 1.0, 'pop', 540, 1440, MM+r'\fs220', '?')
sfx += [(0.0,'pop2'),(0.15,'pop'),(0.4,'tick'),(0.6,'riser'),(1.0,'boom'),(1.02,'pop2')]
flash(1.0,0.14,'40'); SHAKE.append((1.0,1.45,24))
for k,(x,y,s,dx) in enumerate([(150,1500,100,-50),(930,1450,90,50),(880,1750,70,40)]):
    float_heart(1.15+k*0.12, x, y, s, col=PINK if k%2==0 else DPINK, dx=dx, dur=0.9)
pin(1.6, 3.2, 1820, 'Paradigm Gallery, Old City', size=60)
