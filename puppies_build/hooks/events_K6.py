exec(open(f'{B}/common.py').read())
MM = r'\fnArimo Pin\b1\fsp-1\1c&HFFFFFF&\3c&H000000&\bord7\shad0'
YELC = r'\1c&H4DD8FF&'
def flash(t, dur=0.10, a='60'):
    ev.append(f'Dialogue: 9,{ts(t)},{ts(t+dur)},Main,,0,0,0,,{{\\an7\\pos(0,0)\\1c&HFFFFFF&\\1a&H{a}&\\bord0\\shad0\\fad(0,{int(dur*1000)})\\p1}}m 0 0 l 1080 0 l 1080 1920 l 0 1920{{\\p0}}')

line(T[0], T[6], 'slam', 540, 300, MM+r'\fs150'+YELC, 'PHILLY,')
line(T[0]+0.25, T[6], 'pop', 540, 450, MM+r'\fs104', 'rate this date idea')
line(T[0]+0.55, T[5], 'pop', 540, 580, MM+r'\fs120', '1-10?')
sfx += [(0.0,'boom'),(0.02,'pop2'),(0.25,'pop'),(0.55,'tick')]; SHAKE.append((0.0,0.3,18))
for k in range(1,5): flash(T[k]); sfx.append((T[k],'pop' if k%2 else 'pop2'))
flash(T[5],0.14,'40'); sfx += [(T[5],'boom'),(T[5]+0.02,'chime')]; SHAKE.append((T[5],T[5]+0.4,22))
line(T[5], T[6], 'slam', 540, 600, MM+r'\fs96', 'puppy yoga in an art museum')
pin(T[5]+0.4, T[6], 730, 'Paradigm Gallery, Old City', size=64)
line(T[5]+0.6, T[6], 'bounce', 540, 1650, MM+r'\fs84'+YELC, 'comment your rating')
