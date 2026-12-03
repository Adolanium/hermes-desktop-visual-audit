import sys, json, os
from PIL import Image, ImageDraw, ImageFont
A=os.path.expanduser('~/Desktop/Hermes-Desktop-Visual-Audit/evidence/screenshots')
def font(sz):
    for p in ['/System/Library/Fonts/SFNS.ttf','/System/Library/Fonts/Helvetica.ttc','/Library/Fonts/Arial.ttf']:
        try: return ImageFont.truetype(p,sz)
        except: pass
    return ImageFont.load_default()
RED=(255,40,40)
def annotate(src,out,marks,pad=0,title=None):
    """marks: list of {box:[x,y,w,h], label:str, n:int, arrow:[x1,y1,x2,y2], color}"""
    im=Image.open(src).convert('RGB'); W,H=im.size
    top=60 if title else 0
    canvas=Image.new('RGB',(W+2*pad,H+2*pad+top),(255,255,255)); canvas.paste(im,(pad,pad+top))
    d=ImageDraw.Draw(canvas); f=font(15); fb=font(20)
    if title: d.rectangle([0,0,canvas.width,top],fill=(25,25,25)); d.text((14,18),title,fill=(255,255,255),font=fb)
    for i,m in enumerate(marks):
        c=tuple(m.get('color',RED)); x,y,w,h=m['box']; x+=pad; y+=pad+top
        for k in range(3): d.rectangle([x-k-2,y-k-2,x+w+k+2,y+h+k+2],outline=c)
        n=m.get('n',i+1); r=13
        cx,cy=(x-2-r if x-2-r>r else x+w+r+4), (y-2-r if y-2-r>top+r else y+h+r+4)
        if 'npos' in m: cx,cy=m['npos'][0]+pad,m['npos'][1]+pad+top
        d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=c); d.text((cx,cy),str(n),fill=(255,255,255),font=f,anchor='mm')
        if m.get('label'):
            lx,ly=m.get('lpos',[x,y+h+8]); lx+=0 if 'lpos' not in m else pad; ly+=0 if 'lpos' not in m else pad+top
            txt=f"{n}. {m['label']}"; bb=d.textbbox((lx,ly),txt,font=f)
            if bb[2]>canvas.width-4: lx-= bb[2]-canvas.width+8; bb=d.textbbox((lx,ly),txt,font=f)
            if bb[3]>canvas.height-4: ly=y-30; bb=d.textbbox((lx,ly),txt,font=f)
            d.rectangle([bb[0]-5,bb[1]-4,bb[2]+5,bb[3]+4],fill=c); d.text((lx,ly),txt,fill=(255,255,255),font=f)
        if m.get('arrow'):
            x1,y1,x2,y2=m['arrow']; x1+=pad;x2+=pad;y1+=pad+top;y2+=pad+top
            d.line([x1,y1,x2,y2],fill=c,width=3)
            import math; a=math.atan2(y2-y1,x2-x1)
            for s in (2.6,-2.6): d.line([x2,y2,x2-14*math.cos(a+s/6*math.pi/1.0* -1 if False else a+ (0.45 if s>0 else -0.45)),y2-14*math.sin(a+(0.45 if s>0 else -0.45))],fill=c,width=3)
        if m.get('measure'):
            x1,y1,x2,y2,t=m['measure']; x1+=pad;x2+=pad;y1+=pad+top;y2+=pad+top
            d.line([x1,y1,x2,y2],fill=(0,170,255),width=2)
            for (px,py) in ((x1,y1),(x2,y2)):
                if y1==y2: d.line([px,py-6,px,py+6],fill=(0,170,255),width=2)
                else: d.line([px-6,py,px+6,py],fill=(0,170,255),width=2)
            bb=d.textbbox(((x1+x2)/2+6,(y1+y2)/2-9),t,font=f); d.rectangle([bb[0]-3,bb[1]-2,bb[2]+3,bb[3]+2],fill=(0,120,200)); d.text(((x1+x2)/2+6,(y1+y2)/2-9),t,fill=(255,255,255),font=f)
    canvas.save(out); return out
def crop(src,out,box,scale=2):
    im=Image.open(src).convert('RGB'); x,y,w,h=box; c=im.crop((x,y,x+w,y+h)); c=c.resize((int(w*scale),int(h*scale)),Image.NEAREST if scale>=2 else Image.LANCZOS); c.save(out); return out
if __name__=='__main__':
    spec=json.load(open(sys.argv[1]))
    for job in spec:
        if job['op']=='annotate': print(annotate(job['src'],job['out'],job['marks'],job.get('pad',40),job.get('title')))
        elif job['op']=='crop': print(crop(job['src'],job['out'],job['box'],job.get('scale',2)))
