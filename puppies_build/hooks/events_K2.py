exec(open(f'{B}/common.py').read())
MM = r'\fnArimo Pin\b1\fsp-1\1c&HFFFFFF&\3c&H000000&\bord7\shad0'
def flash(t, dur=0.10, a='78'):
    ev.append(f'Dialogue: 9,{ts(t)},{ts(t+dur)},Main,,0,0,0,,{{\\an7\\pos(0,0)\\1c&HFFFFFF&\\1a&H{a}&\\bord0\\shad0\\fad(0,{int(dur*1000)})\\p1}}m 0 0 l 1080 0 l 1080 1920 l 0 1920{{\\p0}}')
counts = [1, 2, 3, 4, 5, 6, 8, 10, 12]
line(T[0], T[10], 'pop', 540, 170, MM+r'\fs100\1c&H4DD8FF&', 'PHILLY PUPPY YOGA')
line(T[0], T[9], 'pop', 540, 300, MM+r'\fs92', 'puppy count:')
for k, n in enumerate(counts):
    line(T[k], T[k+1], 'pop', 540, 450, MM+r'\fs170\1c&H4DD8FF&', str(n))
    sfx.append((T[k], 'tick'))
# explode into the swarm
flash(T[9], 0.14, '50'); sfx += [(T[9], 'boom'), (T[9]+0.02, 'pop2')]; SHAKE.append((T[9], T[9]+0.5, 26))
line(T[9], T[10], 'pop', 540, 300, MM+r'\fs92', 'puppy count:')
line(T[9], T[10], 'slam', 540, 470, MM+r'\fs190\1c&H4DD8FF&', 'TOO MANY')
line(T[9]+0.45, T[10], 'bounce', 540, 1600, MM+r'\fs84', 'i found an art museum\\Nfull of puppies')
