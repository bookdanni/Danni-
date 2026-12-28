from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, math
S=4; W,H=1080*S,1920*S
F=ImageFont.truetype(os.path.expanduser('~/.fonts/ArchivoBlack-Regular.ttf'),300*S)
word='PUPPIES'; track=-8*S
# measure
x=0; boxes=[]
for ch in word:
    bb=F.getbbox(ch); boxes.append((x,ch)); x+=F.getlength(ch)+track
tw=x-track
sx=0.80; sy=1.25  # condensed + tall like the v4 hero
base=Image.new('L',(int(tw)+40*S,int(F.size*1.4)),0); d=ImageDraw.Draw(base)
for (bx,ch) in boxes: d.text((bx+20*S,0),ch,font=F,fill=255)
bbx=base.getbbox(); base=base.crop(bbx)
base=base.resize((int(base.width*sx),int(base.height*sy)),Image.LANCZOS)
# fit width to 1000px*S
k=(1000*S)/base.width; base=base.resize((int(base.width*k),int(base.height*k)),Image.LANCZOS)
mask=Image.new('L',(W,H),0); ox=(W-base.width)//2; oy=int(1050*S-base.height/2); mask.paste(base,(ox,oy))
# locate the I stem: 6th letter
I_x0=(boxes[5][0]+20*S-bbx[0])*sx*k+ox; I_w=F.getlength('I')*sx*k
icx=I_x0+I_w/2; icy=oy+base.height/2
ring=mask.filter(ImageFilter.MaxFilter(2*7*S+1)); ring=Image.eval(ring,lambda v:v)
edge=Image.composite(Image.new('L',(W,H),255),Image.new('L',(W,H),0),ring)
edge=Image.eval(Image.merge('L',[edge]),lambda v:v)
print('I center', icx/S, icy/S, 'I width px', I_w/S)
fps=30; N=105
def zoom(t):
    if t<0.45: return None
    if t<0.65:  # pop in
        u=(t-0.45)/0.2; return 0.6+0.48*math.sin(u*math.pi/2) if u<0.7 else 1.08-0.08*(u-0.7)/0.3
    if t<1.25: return 1.0+0.06*(t-0.65)/0.6
    if t<1.95: return 1.06*math.exp(math.log(45/1.06)*((t-1.25)/0.7)**1.6)
    return 'full'
os.makedirs('k3/m',exist_ok=True); os.makedirs('k3/e',exist_ok=True)
for i in range(N):
    t=i/fps; z=zoom(t)
    if z is None:
        m=Image.new('L',(1080,1920),0); e=Image.new('L',(1080,1920),0)
    elif z=='full':
        m=Image.new('L',(1080,1920),255); e=Image.new('L',(1080,1920),0)
    else:
        # zoom about the I centre once zooming starts, about the word centre before
        cx,cy=(icx,icy) if t>=1.25 else (W/2,icy)
        if t>=1.25:  # blend centre from word centre to I centre quickly
            u=min(1,(t-1.25)/0.25); cx=W/2+(icx-W/2)*u
        cw,ch=W/z,H/z
        box=(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2)
        m=mask.transform((1080,1920),Image.EXTENT,box,Image.BILINEAR)
        e=ring.transform((1080,1920),Image.EXTENT,box,Image.BILINEAR)
        e=Image.composite(e,Image.new('L',(1080,1920),0),Image.eval(m,lambda v:255-v))
    m.save(f'k3/m/{i:03d}.png'); e.save(f'k3/e/{i:03d}.png')
