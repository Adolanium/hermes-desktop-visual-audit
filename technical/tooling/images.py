import os,sys,json,math,shutil
sys.path.insert(0,os.path.dirname(__file__))
from PIL import Image,ImageDraw,ImageFont
from issues import ISSUES
A=os.path.expanduser('~/Desktop/Hermes-Desktop-Visual-Audit')
O=A+'/evidence/screenshots/original/'; AN=A+'/evidence/screenshots/annotated/'; CL=A+'/evidence/screenshots/closeups/'; M=A+'/evidence/measurements/'
def font(sz):
    for p in ['/System/Library/Fonts/SFNS.ttf','/System/Library/Fonts/Helvetica.ttc']:
        try: return ImageFont.truetype(p,sz)
        except: pass
    return ImageFont.load_default()
RED=(235,30,45)
def auto_marks(js,W,H):
    d=json.load(open(M+js)); out=[]
    for f in d['findings']:
        if f['type'] not in('truncated-ellipsis','clipped-no-ellipsis'): continue
        x,y,w,h=f['box']
        if y<0 or y+h>H or x+w>W or w<4: continue
        out.append(dict(box=[x,y,w,h],label='',color=RED if f['type']=='truncated-ellipsis' else (255,140,0)))
    return out
def annotate(src,out,marks,title):
    im=Image.open(src).convert('RGB'); W,H=im.size
    s=1.0 if W>=900 else (2.0 if W<600 else 1.5)   # upscale small natives so labels stay legible
    if s!=1.0: im=im.resize((int(W*s),int(H*s)),Image.LANCZOS)
    if isinstance(marks,str): marks=auto_marks(marks.split(':',1)[1],W,H)
    top=46; pad=24
    cv=Image.new('RGB',(im.width+2*pad,im.height+2*pad+top),(18,18,22)); cv.paste(im,(pad,pad+top))
    d=ImageDraw.Draw(cv); f=font(15); fb=font(17)
    d.text((pad,14),title,fill=(255,255,255),font=fb)
    T=lambda x,y:(x*s+pad,y*s+pad+top)
    n=0; legend=[]
    for m in marks:
        c=tuple(m.get('color',RED))
        if m.get('box') and m['box'][2]>1:
            x,y,w,h=m['box']; x0,y0=T(x,y); x1,y1=T(x+w,y+h)
            for k in range(3): d.rectangle([x0-2-k,y0-2-k,x1+2+k,y1+2+k],outline=c)
            if m.get('label'):
                n+=1; r=12
                cx=x0-4-r if x0-4-r>r else x1+4+r; cy=y0-4-r if y0-4-r>top+r else y1+4+r
                d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=c,outline=(255,255,255)); d.text((cx,cy),str(n),fill=(255,255,255),font=f,anchor='mm')
                txt=f"{n}. {m['label']}"
                if 'lpos' in m: lx,ly=T(*m['lpos'])
                else: lx,ly=x0,y1+10
                bb=d.textbbox((lx,ly),txt,font=f)
                if bb[2]>cv.width-6: lx-=bb[2]-cv.width+10
                if lx<6: lx=6
                bb=d.textbbox((lx,ly),txt,font=f)
                if bb[3]>cv.height-6: ly=y0-30; bb=d.textbbox((lx,ly),txt,font=f)
                d.rectangle([bb[0]-6,bb[1]-4,bb[2]+6,bb[3]+4],fill=c); d.text((lx,ly),txt,fill=(255,255,255),font=f)
        if m.get('measure'):
            x1,y1,x2,y2,t=m['measure']; a=T(x1,y1); b=T(x2,y2); C=(0,150,255)
            d.line([a,b],fill=C,width=2)
            for p in (a,b):
                if abs(a[1]-b[1])<1: d.line([p[0],p[1]-7,p[0],p[1]+7],fill=C,width=2)
                else: d.line([p[0]-7,p[1],p[0]+7,p[1]],fill=C,width=2)
            mx,my=(a[0]+b[0])/2+8,(a[1]+b[1])/2-10; bb=d.textbbox((mx,my),t,font=f)
            d.rectangle([bb[0]-4,bb[1]-3,bb[2]+4,bb[3]+3],fill=(0,100,200)); d.text((mx,my),t,fill=(255,255,255),font=f)
    cv.save(out); return out
def crop(src,out,box,scale):
    im=Image.open(src).convert('RGB')
    if box is None: box=[0,0,im.width,im.height]
    x,y,w,h=box; c=im.crop((x,y,x+w,y+h)); c=c.resize((int(w*scale),int(h*scale)),Image.LANCZOS); c.save(out); return out
if __name__=='__main__':
    only=set(sys.argv[1:])
    man={}
    for i in ISSUES:
        if only and i['id'] not in only: continue
        files={'original':[],'annotated':[],'closeup':[]}
        for k,e in enumerate(i['ev']):
            suf='' if k==0 else f'-{k+1}'; ext=os.path.splitext(e['src'])[1]
            on=f"{i['id']}-original{suf}{ext}"; shutil.copy2(O+e['src'],O+on); files['original'].append(dict(file=on,source=e['src']))
            an=f"{i['id']}-annotated{suf}.png"; annotate(O+e['src'],AN+an,e['marks'],f"{i['id']} [{i['sev']}] — {e['src']}"); files['annotated'].append(an)
        if i['close']:
            c=i['close']; cn=f"{i['id']}-closeup.png"; crop(O+c['src'],CL+cn,c.get('box'),c.get('scale',1.0 if c.get('box') is None else 2)); files['closeup'].append(dict(file=cn,source=c['src'],box=c.get('box')))
        man[i['id']]=files
    old={}
    if os.path.exists(A+'/evidence/manifest.json') and only: old=json.load(open(A+'/evidence/manifest.json'))
    old.update(man); json.dump(old,open(A+'/evidence/manifest.json','w'),indent=1)
    print('done',len(man))
