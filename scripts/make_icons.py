# Genera los iconos de la app (torii sobre sol claro, fondo índigo). Uso: python3 scripts/make_icons.py
import os
from PIL import Image, ImageDraw, ImageFilter
INDIGO=(43,58,140,255); INK=(15,16,32,255); SUN=(238,240,251,235)
def bez(p0,p1,p2,n=24):
    return [((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1]) for t in [i/n for i in range(n+1)]]
def torii(size, box_frac, with_bg=None):
    k=4; S=size*k
    img=Image.new('RGBA',(S,S),(0,0,0,0))
    d=ImageDraw.Draw(img)
    if with_bg=='square': d.rounded_rectangle([0,0,S-1,S-1],radius=S*0.22,fill=INDIGO)
    if with_bg=='round': d.ellipse([0,0,S-1,S-1],fill=INDIGO)
    b=S*box_frac; ox=oy=(S-b)/2; u=b/100
    P=lambda x,y:(ox+x*u,oy+y*u)
    d.ellipse([ox+13*u,oy+17*u,ox+87*u,oy+91*u],fill=SUN)
    m=Image.new('L',(S,S),0); md=ImageDraw.Draw(m)
    kasagi=[P(*p) for p in bez((3,19),(50,27),(97,19))]+[P(*p) for p in bez((94,28),(50,35),(6,28))]
    md.polygon(kasagi,fill=255)
    for x,y,w,h in [(12,31,76,4),(47,35,6,9),(21,44,58,5),(25,31,7,55),(68,31,7,55)]:
        md.rectangle([*P(x,y),*P(x+w,y+h)],fill=255)
    halo=m.filter(ImageFilter.MaxFilter(2*int(u*1.2)+1))
    img.paste(Image.new('RGBA',(S,S),(255,255,255,110)),(0,0),halo)
    img.paste(Image.new('RGBA',(S,S),INK),(0,0),m)
    return img.resize((size,size),Image.LANCZOS)
dens={'mdpi':1,'hdpi':1.5,'xhdpi':2,'xxhdpi':3,'xxxhdpi':4}
for n,f in dens.items():
    d=f'icons/mipmap-{n}'; os.makedirs(d,exist_ok=True)
    torii(round(108*f),0.62).save(f'{d}/ic_launcher_foreground.png')
    torii(round(48*f),0.82,'square').save(f'{d}/ic_launcher.png')
    torii(round(48*f),0.82,'round').save(f'{d}/ic_launcher_round.png')
os.makedirs('icons/values',exist_ok=True)
open('icons/values/ic_launcher_background.xml','w').write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#2B3A8C</color>\n</resources>\n')
