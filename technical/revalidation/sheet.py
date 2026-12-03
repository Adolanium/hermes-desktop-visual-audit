from pathlib import Path
from PIL import Image, ImageDraw
import sys
p=Path(__file__).resolve().parents[2]
names=sys.argv[2:]
out=Image.new('RGB',(1000,((len(names)+1)//2)*305),'#303239');d=ImageDraw.Draw(out)
for j,name in enumerate(names):
 f=p/'evidence/screenshots/original'/('R3-'+name+'.png')
 if not f.exists(): continue
 with Image.open(f) as image:
  image.thumbnail((497,280))
  x=j%2*500;y=j//2*305;out.paste(image,(x,y+20));d.text((x+6,y+3),name,fill='white')
out.save(p/'technical/revalidation'/('sheet-'+sys.argv[1]+'.jpg'),quality=92)
