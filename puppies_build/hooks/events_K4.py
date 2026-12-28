exec(open(f'{B}/common.py').read())
MM = r'\fnArimo Pin\b1\fsp-1\1c&HFFFFFF&\3c&H000000&\bord7\shad0'
YELC = r'\1c&H4DD8FF&'
def flash(t, dur=0.10, a='60'):
    ev.append(f'Dialogue: 9,{ts(t)},{ts(t+dur)},Main,,0,0,0,,{{\\an7\\pos(0,0)\\1c&HFFFFFF&\\1a&H{a}&\\bord0\\shad0\\fad(0,{int(dur*1000)})\\p1}}m 0 0 l 1080 0 l 1080 1920 l 0 1920{{\\p0}}')
# frame 1: striking close-up + PHILLY slams in immediately (city in the first second)
line(T[0], T[2], 'slam', 540, 300, MM+r'\fs190'+YELC, 'PHILLY,')
sfx += [(0.0, 'boom'), (0.02, 'pop2')]; SHAKE.append((0.0, 0.3, 18))
# cliffhanger, seasonal
line(T[0]+0.3, T[2], 'pop', 540, 470, MM+r'\fs96', 'all i want for\\Nchristmas is...')
sfx.append((T[0]+0.3, 'pop'))
flash(T[1]); sfx.append((T[1], 'twinkle'))
sfx.append((T[1]+0.05, 'riser'))
# payoff by ~1.7s
flash(T[2], 0.14, '40'); sfx += [(T[2], 'boom'), (T[2]+0.02, 'pop2')]; SHAKE.append((T[2], T[2]+0.45, 26))
line(T[2], T[3], 'slam', 540, 330, MM+r'\fs130'+YELC, 'A ROOM FULL\\NOF PUPPIES')
line(T[2]+0.5, T[3], 'bounce', 540, 1620, MM+r'\fs84', 'in an art museum')
pin(T[2]+0.8, T[3], 1760, 'Paradigm Gallery, Old City', size=64)
for k,(x,y,s,dx) in enumerate([(150,700,100,-50),(930,650,90,50),(880,950,70,40)]):
    float_heart(T[2]+0.15+k*0.12, x, y, s, col=PINK if k%2==0 else DPINK, dx=dx, dur=0.9)
