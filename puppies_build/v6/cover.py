from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
base=Image.open('cover_base.png').convert('RGBA')
F=os.path.expanduser('~/.fonts/GloriaHallelujah.ttf')
PINK=(248,192,230,255)
# (text, size, center_x, center_y, rotation)
lines=[('philly',250,540,600,-3),('puppy',250,545,1060,2),('yoga',250,530,1330,-2),('<3',190,470,1560,0)]
txt=Image.new('RGBA',base.size,(0,0,0,0))
for s,size,cx,cy,rot in lines:
    f=ImageFont.truetype(F,size)
    l=Image.new('RGBA',(1400,600),(0,0,0,0)); d=ImageDraw.Draw(l)
    bb=d.textbbox((0,0),s,font=f,stroke_width=3)
    w,h=bb[2]-bb[0],bb[3]-bb[1]
    d.text((700-w/2-bb[0],300-h/2-bb[1]),s,font=f,fill=PINK,stroke_width=3,stroke_fill=PINK)
    l=l.rotate(rot,resample=Image.BICUBIC)
    txt.alpha_composite(l,(int(cx-700),int(cy-300)))
sh=Image.new('RGBA',base.size,(90,20,60,0)); sh.putalpha(txt.getchannel('A').filter(ImageFilter.GaussianBlur(7)).point(lambda v:int(v*0.30)))
out=base.copy(); out.alpha_composite(sh,(3,5)); out.alpha_composite(txt)
out.convert('RGB').save('/home/user/Danni-/puppies_yoga_cover.jpg',quality=95)
out.convert('RGB').resize((540,960)).save('cover_prev.jpg')
