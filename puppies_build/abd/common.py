def anim(kind, x, y):
    if kind == 'pop':
        return f'\\pos({x},{y})\\fscx0\\fscy0\\t(0,120,\\fscx114\\fscy114)\\t(120,200,\\fscx100\\fscy100)'
    if kind == 'bounce':
        return f'\\move({x},{y-220},{x},{y},0,160)\\t(160,220,\\fscx110\\fscy88)\\t(220,300,\\fscx96\\fscy105)\\t(300,360,\\fscx100\\fscy100)'
    if kind in ('slideL', 'slideR'):
        sx = x - 1100 if kind == 'slideL' else x + 1100
        return f'\\move({sx},{y},{x},{y},0,200)\\t(200,260,\\fscx104)\\t(260,320,\\fscx100)'
    if kind == 'slam':
        return f'\\pos({x},{y})\\fscx230\\fscy230\\alpha&HFF&\\t(0,110,\\fscx92\\fscy92\\alpha&H00&)\\t(110,190,\\fscx100\\fscy100)'
def line(t0, t1, kind, x, y, style, s, layer=5):
    ev.append(f'Dialogue: {layer},{ts(t0)},{ts(t1)},Main,,0,0,0,,{{\\an5{anim(kind, x, y)}{style}}}{s}')
SOFT = r'\1c&HFFFFFF&\3c&H000000&\3a&H90&\bord2.5\blur2\4c&H000000&\4a&H70&\shad3'
def pin(t0, t1, y, label, size=72, kind='pop'):
    pa = anim(kind, 540, y)
    ev.append(f'Dialogue: 6,{ts(t0)},{ts(t1)},Main,,0,0,0,,{{\\an5{pa}\\fnArimo Pin\\b1\\fs{size}\\fsp-1{SOFT}}}'
              f'{{\\1c&H3A3AE8&\\3c&HFFFFFF&\\3a&H00&\\blur0\\bord3\\p2}}{norm(PIN)}{{\\p0{SOFT}}} {label}')
