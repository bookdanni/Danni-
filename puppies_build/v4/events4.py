# ---------- v4: build-sheet edit (beat = 0.5s @120 BPM) ----------
def anim(kind, x, y):
    if kind == 'pop':
        return f'\\pos({x},{y})\\fscx0\\fscy0\\t(0,110,\\fscx116\\fscy116)\\t(110,190,\\fscx100\\fscy100)'
    if kind == 'bounce':
        return (f'\\move({x},{y-260},{x},{y},0,150)\\t(150,210,\\fscx114\\fscy84)\\t(210,290,\\fscx94\\fscy108)\\t(290,350,\\fscx100\\fscy100)')
    if kind in ('slideL', 'slideR'):
        sx = x - 1100 if kind == 'slideL' else x + 1100
        return (f'\\move({sx},{y},{x},{y},0,170)\\t(170,240,\\fscx106)\\t(240,300,\\fscx100)')
def say(i, kind, y, s, x=540, size=104, rot=0, end=None):
    t0 = T[i-1]; t1 = T[end] if end else T[i]
    ev.append(f'Dialogue: 5,{ts(t0)},{ts(t1)},Main,,0,0,0,,{{\\an5{anim(kind, x, y)}\\fs{size}\\frz{rot}\\1c{WHITE}\\3c{PINK}\\bord9\\shad5\\fsp-2}}{s}')
def EM(w, size=150):  # stressed word: bigger, yellow
    return f'{{\\fs{size}\\1c{YEL}\\3c{DPINK}\\bord11}}{w}{{\\fs104\\1c{WHITE}\\3c{PINK}\\bord9}}'

# 1 hero PUPPIES (video inside letters is baked into seg 1); outline rings synced to the mask animation
hero = r'\an5\pos(540,1400)\fnArchivo Black\fs340\fsp-6\fscx0\fscy0\t(0,110,\fscx84\fscy140)\t(110,190,\fscx78\fscy116)\t(190,260,\fscx77\fscy128)\1a&HFF&\shad0'
ev.append(f'Dialogue: 3,{ts(0)},{ts(T[1])},Main,,0,0,0,,{{{hero}\\3c{DPINK}\\bord17}}PUPPIES')
ev.append(f'Dialogue: 4,{ts(0)},{ts(T[1])},Main,,0,0,0,,{{{hero}\\3c{WHITE}\\bord8}}PUPPIES')

say(2,  'pop',    1250, 'we came for\\N' + EM('YOGA', 170))
say(3,  'bounce', 1300, 'the ' + EM('PUPPIES', 160) + '\\Nhad other plans')
say(4,  'slideL', 1400, EM('SNIFF', 160) + ' patrol')
say(5,  'pop',     620, EM('ZOOMIES:', 160) + '\\Nunlocked', rot=-3)
say(6,  'bounce', 1450, 'wrestling > ' + EM('YOGA', 160))
# 7 = CHAOS candy PNG (baked into seg 7)
say(8,  'slideR', 1000, 'tug of war\\N' + EM('CHAMPS', 150), x=300, rot=-6)
say(9,  'pop',    1450, EM('MIRROR', 160) + ' check')
say(10, 'bounce', 1500, 'coming to say ' + EM('HI', 170))
say(11, 'slideL',  480, 'pets ' + EM('REQUIRED', 150))
say(12, 'pop',    1460, 'puppy ' + EM('KISSES', 160))
say(13, 'bounce', 1350, EM('ZERO', 170) + ' poses\\Ncompleted')
say(14, 'slideR',  620, 'distraction level:\\N' + EM('EXPERT', 150), size=96)
say(15, 'pop',     720, 'wellness shot\\N' + EM('BREAK', 160))
say(16, 'bounce', 1500, 'new ' + EM('BEST', 170) + ' friend')
say(17, 'slideL', 1380, '10/10 would\\N' + EM('DOWNWARD DOG', 140) + '\\Nagain')
