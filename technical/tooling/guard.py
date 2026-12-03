"""Email guard: every saved capture is redacted before it lands in the audit folder.
1) DOM pass: rects of text nodes / form values / attributes that contain an email address.
2) Black boxes painted over those rects.
3) OCR pass (macOS Vision) over the saved image; any email-like text found is boxed too.
4) If OCR still finds email-like text after redaction, the file is deleted and an error raised.
Extra private patterns can be supplied at runtime via the GUARD_EXTRA env var (never written to disk)."""
import os,re,json,subprocess
from PIL import Image,ImageDraw
EMAIL=r'[A-Za-z0-9._%+-]+\s?@\s?[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}'
OCR=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ocr2')
def pat(): 
    x=os.environ.get('GUARD_EXTRA','').strip(); return EMAIL+('|'+x if x else '')
DOMJS=r'''((P)=>{const rx=new RegExp(P,'i'),out=[];const add=(r,why)=>{if(r.width>0&&r.height>0)out.push([r.x,r.y,r.width,r.height,why])};
const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
while(n=w.nextNode()){const t=n.nodeValue;if(!t||!rx.test(t))continue;const g=new RegExp(P,'ig');let m;while(m=g.exec(t)){const rg=document.createRange();rg.setStart(n,m.index);rg.setEnd(n,m.index+m[0].length);for(const r of rg.getClientRects())add(r,'text');const pe=n.parentElement;if(pe)add(pe.getBoundingClientRect(),'parent');if(!m[0].length)break}}
for(const e of document.querySelectorAll('input,textarea,[contenteditable=true]')){const v=e.value??e.innerText;if(v&&rx.test(v))add(e.getBoundingClientRect(),'field')}
for(const e of document.querySelectorAll('[title],[aria-label],[placeholder]')){for(const a of ['title','aria-label','placeholder']){const v=e.getAttribute(a);if(v&&rx.test(v)&&e.getBoundingClientRect().width)add(e.getBoundingClientRect(),'attr:'+a)}}
return out})'''
def dom_rects(c):
    return c.ev(DOMJS+'('+json.dumps(pat())+')') or []
def ocr_hits(path):
    r=subprocess.run([OCR,path],env=dict(os.environ,OCRPAT=pat()),capture_output=True,text=True)
    hits=[]
    for l in r.stdout.splitlines():
        p=l.split('\t')
        if len(p)>=6 and re.search(pat(),p[5],re.I): hits.append([int(p[1]),int(p[2]),int(p[3]),int(p[4]),'ocr'])
    return hits
def paint(path,rects,scale=1.0,pad=3):
    im=Image.open(path).convert('RGB'); d=ImageDraw.Draw(im)
    for x,y,w,h,*_ in rects:
        d.rectangle([x*scale-pad,y*scale-pad,(x+w)*scale+pad,(y+h)*scale+pad],fill=(0,0,0))
        if w*scale>70 and h*scale>12: d.text((x*scale+4,y*scale+max(0,(h*scale-11)/2)),'REDACTED',fill=(255,255,255))
    im.save(path)
def guard_file(path,dom=None,scale=1.0):
    log=[]
    if dom: paint(path,dom,scale); log.append(('dom',len(dom)))
    for k in range(3):
        h=ocr_hits(path)
        if not h: break
        paint(path,h,1.0,pad=4); log.append(('ocr',len(h)))
    if ocr_hits(path):
        os.remove(path); raise RuntimeError('email still visible after redaction; capture discarded: '+path)
    if log and '/evidence/' in path:
        open(path.split('/evidence/')[0]+'/technical/redaction-log.txt','a').write(f'{os.path.relpath(path,path.split("/evidence/")[0])}\t{log}\n')
    return log
def scrub_text(s):
    return re.sub(pat(),'[REDACTED-EMAIL]',s,flags=re.I)
