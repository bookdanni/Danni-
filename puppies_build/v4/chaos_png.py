from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import os
F=os.path.expanduser('~/.fonts/FredokaCute-Bold.ttf')
font=ImageFont.truetype(F,290)
W,H=1040,500
word='CHAOS'
# letter mask with tight tracking
def text_mask(stroke=0):
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
    x=0; y=60
    for ch in word:
        d.text((x,y),ch,font=font,fill=255,stroke_width=stroke,stroke_fill=255)
        x+=font.getlength(ch)-14
    return m
core=text_mask(0)
bbox=core.getbbox(); cx=(W-(bbox[2]-bbox[0]))//2-bbox[0]
core=ImageChops.offset(core,cx,0)
def grow(m,r): return m.filter(ImageFilter.MaxFilter(r*2+1))
white=grow(core,14); pink=grow(core,24)
# candy fill: vertical gradient pink->yellow + diagonal white stripes
fill=Image.new('RGBA',(W,H))
px=fill.load()
for yy in range(H):
    t=yy/H
    r=int(255); g=int(92+(216-92)*t); b=int(154+(77-154)*t)
    for xx in range(W):
        s=((xx+yy)//34)%2==0
        px[xx,yy]=(255,245,250,255) if s and ((xx+yy)%34)<12 else (r,g,b,255)
gloss=Image.new('L',(W,H),0); ImageDraw.Draw(gloss).ellipse((-200,-260,W+200,250),fill=95)
gloss=ImageChops.multiply(gloss,core)
out=Image.new('RGBA',(W,H),(0,0,0,0))
shadow=Image.new('RGBA',(W,H),(120,20,70,0)); shadow.putalpha(ImageChops.offset(pink,10,16).filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*0.55)))
out=Image.alpha_composite(out,shadow)
out=Image.alpha_composite(out,Image.merge('RGBA',(*Image.new('RGB',(W,H),(224,47,122)).split(),pink)))
out=Image.alpha_composite(out,Image.merge('RGBA',(*Image.new('RGB',(W,H),(255,255,255)).split(),white)))
f2=fill.copy(); f2.putalpha(core); out=Image.alpha_composite(out,f2)
g2=Image.new('RGBA',(W,H),(255,255,255,0)); g2.putalpha(gloss); out=Image.alpha_composite(out,g2)
# fluffy dots sprinkles around
d=ImageDraw.Draw(out)
for (x,y,r,c) in [(45,90,16,(255,216,77)),(985,110,13,(255,255,255)),(960,440,18,(255,92,154)),(55,420,12,(255,255,255)),(500,30,10,(255,216,77))]:
    d.ellipse((x-r,y-r,x+r,y+r),fill=c+(255,),outline=(255,255,255,255),width=4)
out.save('chaos.png'); print(out.getbbox())
