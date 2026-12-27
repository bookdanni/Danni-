# ---------- v6: "found this cool spot" discovery reel ----------
def anim(kind, x, y):
    if kind == 'pop':
        return f'\\pos({x},{y})\\fscx0\\fscy0\\t(0,120,\\fscx112\\fscy112)\\t(120,200,\\fscx100\\fscy100)'
    if kind == 'bounce':
        return f'\\move({x},{y-220},{x},{y},0,160)\\t(160,220,\\fscx108\\fscy90)\\t(220,300,\\fscx97\\fscy104)\\t(300,360,\\fscx100\\fscy100)'
    if kind in ('slideL', 'slideR'):
        sx = x - 1100 if kind == 'slideL' else x + 1100
        return f'\\move({sx},{y},{x},{y},0,200)\\t(200,260,\\fscx104)\\t(260,320,\\fscx100)'
SOFT = r'\1c&HFFFFFF&\3c&H000000&\3a&H90&\bord2.5\blur2\4c&H000000&\4a&H70&\shad3'
def cap(t0, t1, kind, y, s, size=104, x=540):
    ev.append(f'Dialogue: 5,{ts(t0)},{ts(t1)},Main,,0,0,0,,{{\\an5{anim(kind, x, y)}\\fnTinos\\b1\\fs{size}\\fsp-1{SOFT}}}{s}')
def pin(t0, t1, y, label):
    pa = '\\fscx0\\fscy0\\t(0,120,\\fscx112\\fscy112)\\t(120,200,\\fscx100\\fscy100)'
    ev.append(f'Dialogue: 6,{ts(t0)},{ts(t1)},Main,,0,0,0,,{{\\an5\\pos(540,{y}){pa}\\fnArimo Pin\\b1\\fs92\\fsp-1{SOFT}}}'
              f'{{\\1c&H3A3AE8&\\3c&HFFFFFF&\\3a&H00&\\blur0\\bord3\\p2}}{norm(PIN)}{{\\p0{SOFT}}} {label}')

# 1. hook line, across exterior -> lobby -> sign -> puppy pen
cap(T[0], T[3], 'bounce', 1060, 'found this cool\\Nart museum\\Nfull of puppies', size=108)
ev.append(f'Dialogue: 5,{ts(T[3])},{ts(T[4])},Main,,0,0,0,,{{\\an5\\pos(540,1580)\\fnTinos\\b1\\fs108\\fsp-1{SOFT}}}found this cool\\Nart museum\\Nfull of puppies')
pin(T[0]+0.5, T[3], 330, 'Paradigm Gallery, Old City')
# 2. what it costs / what you get, across her + class + playing
cap(T[4], T[6], 'slideL', 1260, 'for $69 a person\\Nyou can do yoga', size=104)
cap(T[6], T[7], 'pop', 300, 'and play with puppies', size=104)
# 3. montage labels, only where a moment needs one
cap(T[7], T[8], 'pop', 1060, 'zoomies', size=116)
cap(T[11], T[12], 'bounce', 1660, 'into the bag they go', size=110)
cap(T[14], T[15], 'slideR', 1060, 'they roam free\\Nthe whole class', size=108)
# 4. end on the best close up, clean
