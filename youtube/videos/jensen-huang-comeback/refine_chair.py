"""Repair underconstrained pedestal/seat cavities after the four-view carve."""
from pathlib import Path
from PIL import Image, ImageDraw
P=Path(__file__).resolve().parent
file=P/'assets/sprites/chair.png'
raw=P/'source/chair-carved.png'
if not raw.exists(): raw.write_bytes(file.read_bytes())
src=Image.open(raw).convert('RGBA'); w,h=src.width//56,src.height
out=src.copy()
for z in range(25):
    im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im)
    if z<3:
        for x,y in [(7,7),(32,7),(5,27),(34,27),(20,31)]:
            d.line((20,17,x,y),fill='#3B4350',width=3)
            d.rectangle((x-2,y-1,x+2,y+2),fill='#242B35')
            if z==2:d.line((x-1,y-1,x+1,y-1),fill='#89909C',width=1)
    elif z<18:
        d.ellipse((17,14,23,21),fill='#525D68' if z>12 else '#303B42')
        d.line((18,15,18,20),fill='#A2A9AE')
    else:
        d.rounded_rectangle((4,6,35,29),radius=4,fill='#2C3440')
        if z>=22:
            d.rounded_rectangle((5,7,34,28),radius=4,fill='#D18A2D')
            d.rounded_rectangle((7,8,32,26),radius=3,fill='#4F5664' if z==24 else '#363E4C')
            d.line((10,25,29,25),fill='#79818D',width=1)
    out.paste(im,(z*w,0))
out.save(file)
print('Repaired chair lower 25 layers; preserved carved upper layers')
