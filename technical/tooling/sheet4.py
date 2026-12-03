import json,sys,os
from PIL import Image,ImageDraw,ImageFont
d=os.path.expanduser('~/Desktop/Hermes-Desktop-Visual-Audit/evidence/videos/frames-'+sys.argv[1]); out=sys.argv[2]; ts=[float(x) for x in sys.argv[3].split(',')]
crop=tuple(int(x) for x in sys.argv[4].split(',')) if len(sys.argv)>4 else None
fr=json.load(open(d+'/timeline.json'))['frames']; ims=[]
for t in ts:
    m=min(fr,key=lambda m:abs(m['t']-t)); im=Image.open(d+'/'+m['f']).convert('RGB')
    if crop: im=im.crop(crop)
    im=im.resize((im.width//2,im.height//2)); dr=ImageDraw.Draw(im); dr.rectangle([0,0,140,24],fill=(0,0,0)); dr.text((6,4),f"t={m['t']}s",fill=(255,255,0),font=ImageFont.truetype('/System/Library/Fonts/SFNS.ttf',16)); ims.append(im)
W=ims[0].width; H=ims[0].height; S=Image.new('RGB',(W*2,H*((len(ims)+1)//2)))
for i,im in enumerate(ims): S.paste(im,((i%2)*W,(i//2)*H))
S.save(out)
