exec(open(f'{B}/common.py').read())
MM = r'\fnArimo Pin\b1\fsp-1\1c&HFFFFFF&\3c&H000000&\bord7\shad0'
def flash(t, dur=0.10, a='78'):
    ev.append(f'Dialogue: 9,{ts(t)},{ts(t+dur)},Main,,0,0,0,,{{\\an7\\pos(0,0)\\1c&HFFFFFF&\\1a&H{a}&\\bord0\\shad0\\fad(0,{int(dur*1000)})\\p1}}m 0 0 l 1080 0 l 1080 1920 l 0 1920{{\\p0}}')
# calm, classy setup
line(T[0], T[1], 'bounce', 540, 1150, r'\fnTinos\b1\fs96\fsp-1'+SOFT, 'a quiet night at a\\Nphilly art museum...')
# record scratch + freeze glitch
sfx.append((T[1]-0.02, 'scratch')); SHAKE.append((T[1], T[2], 22))
line(T[1], T[2], 'slam', 540, 1150, MM+r'\fs120', '...or so i thought')
# smash cut into chaos
sfx.append((T[2], 'boom'))
for k in range(2, 6):
    flash(T[k]); sfx.append((T[k], 'pop2' if k % 2 else 'pop'))
SHAKE.append((T[2], T[6], 9))
line(T[2], T[6], 'pop', 540, 330, MM+r'\fs150\1c&H4DD8FF&', 'WAIT')
# landing
flash(T[6], 0.14, '50'); sfx.append((T[6], 'boom')); SHAKE.append((T[6], T[6]+0.45, 26))
line(T[6], T[7], 'slam', 540, 330, MM+r'\fs170', 'PUPPY YOGA??')
line(T[6]+0.35, T[7], 'pop', 540, 500, MM+r'\fs96\1c&H4DD8FF&', 'in philly')
