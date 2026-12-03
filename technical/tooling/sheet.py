import sys
from PIL import Image
out=sys.argv[1]; cols=int(sys.argv[2]); scale=float(sys.argv[3]); files=sys.argv[4:]
ims=[Image.open(f).convert('RGB') for f in files]; ims=[i.resize((int(i.width*scale),int(i.height*scale)),Image.LANCZOS) for i in ims]
w=max(i.width for i in ims); h=max(i.height for i in ims); rows=(len(ims)+cols-1)//cols
s=Image.new('RGB',(cols*w+(cols-1)*6,rows*h+(rows-1)*6),(255,0,255))
for k,i in enumerate(ims): s.paste(i,((k%cols)*(w+6),(k//cols)*(h+6)))
s.save(out)
