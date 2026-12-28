exec(open(f'{B}/common.py').read())
MM = r'\fnArimo Pin\b1\fsp-1\1c&HFFFFFF&\3c&H000000&\bord7\shad0'
def flash(t, dur=0.12, a='30'):
    ev.append(f'Dialogue: 9,{ts(t)},{ts(t+dur)},Main,,0,0,0,,{{\\an7\\pos(0,0)\\1c&HFFFFFF&\\1a&H{a}&\\bord0\\shad0\\fad(0,{int(dur*1000)})\\p1}}m 0 0 l 1080 0 l 1080 1920 l 0 1920{{\\p0}}')
# "PHILLY HAS" pops in on black, then flies off as the camera dives into the letters
ev.append(f'Dialogue: 6,{ts(0.0)},{ts(1.25)},Main,,0,0,0,,{{\\an5\\pos(540,560){MM}\\fs190\\1c&H4DD8FF&\\fscx40\\fscy40\\t(0,110,\\fscx112\\fscy112)\\t(110,190,\\fscx100\\fscy100)}}PHILLY')
ev.append(f'Dialogue: 6,{ts(0.25)},{ts(1.25)},Main,,0,0,0,,{{\\an5\\pos(540,730){MM}\\fs110\\fscx0\\fscy0\\t(0,110,\\fscx112\\fscy112)\\t(110,190,\\fscx100\\fscy100)}}HAS')
ev.append(f'Dialogue: 6,{ts(1.25)},{ts(1.6)},Main,,0,0,0,,{{\\an5\\move(540,560,540,-400,0,350){MM}\\fs190\\1c&H4DD8FF&\\t(0,350,\\fscx220\\fscy220)}}PHILLY')
ev.append(f'Dialogue: 6,{ts(1.25)},{ts(1.6)},Main,,0,0,0,,{{\\an5\\move(540,730,540,-200,0,350){MM}\\fs110\\t(0,350,\\fscx220\\fscy220)}}HAS')
sfx += [(0.0, 'pop2'), (0.25, 'pop'), (0.45, 'boom'), (0.47, 'pop2'), (1.15, 'riser'), (1.95, 'boom')]
flash(1.95, 0.14, '40'); SHAKE.append((1.95, 2.45, 26))
line(2.0, 3.5, 'slam', 540, 330, MM+r'\fs130', '...IN AN ART\\NMUSEUM?!')
sfx.append((2.0, 'pop2'))
pin(2.5, 3.5, 560, 'Paradigm Gallery, Old City', size=64)
