exec(open(f'{B}/common.py').read())
MM = r'\fnArimo Pin\b1\fsp-1\1c&HFFFFFF&\3c&H000000&\bord7\shad0'
YELC = r'\1c&H4DD8FF&'
def flash(t, dur=0.10, a='60'):
    ev.append(f'Dialogue: 9,{ts(t)},{ts(t+dur)},Main,,0,0,0,,{{\\an7\\pos(0,0)\\1c&HFFFFFF&\\1a&H{a}&\\bord0\\shad0\\fad(0,{int(dur*1000)})\\p1}}m 0 0 l 1080 0 l 1080 1920 l 0 1920{{\\p0}}')

line(T[0], T[1], 'slam', 540, 900, MM+r'\fs170'+YELC, 'hot take:')
line(T[0]+0.3, T[1], 'bounce', 540, 1100, MM+r'\fs92', 'the best $69 you can\\Nspend in philly...')
sfx += [(0.0,'boom'),(0.02,'pop2'),(0.3,'pop'),(0.5,'riser')]; SHAKE.append((0.0,0.3,18))
flash(T[1],0.14,'40'); sfx += [(T[1],'boom')]; SHAKE.append((T[1],T[1]+0.35,22))
line(T[1], T[4], 'slam', 540, 330, MM+r'\fs140'+YELC, '...is PUPPY YOGA')
for k in (2,3): flash(T[k]); sfx.append((T[k],'pop'))
line(T[4], T[5], 'pop', 540, 1450, MM+r'\fs96', 'in an art museum')
pin(T[4]+0.3, T[5], 1580, 'Paradigm Gallery, Old City', size=64)
sfx.append((T[4],'chime'))
