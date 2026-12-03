from pathlib import Path
from collections import Counter
from PIL import Image,ImageDraw,ImageFont
import json,re,hashlib,subprocess
root=Path(__file__).resolve().parents[2]
d=json.loads(re.search(r'const D=(\{.*?\});\n',(root/'index.html').read_text(),re.S)[1])
manifest=json.loads((root/'evidence/manifest.json').read_text())
result={}
rows=[]
for i in d['issues']:
 id=i['id']
 if int(id.split('-')[1])>48: continue
 m=manifest[id]
 checks={'originals':[],'annotations':[],'crops':[],'videos':[],'measurements':[]}
 for k,v in enumerate(m['original']):
  a=root/'evidence/screenshots/original'/v['file']
  b=a.with_name(v['source'])
  with Image.open(a) as im: im.verify()
  checks['originals'].append({'file':a.name,'sourceIdentical':a.read_bytes()==b.read_bytes()})
 for v in m['annotated']:
  a=root/'evidence/screenshots/annotated'/v
  with Image.open(a) as im: im.verify()
  checks['annotations'].append(a.name)
 for v in m['closeup']:
  a=root/'evidence/screenshots/closeups'/v['file']
  with Image.open(a) as im: im.verify()
  checks['crops'].append(a.name)
 for v in i['video']:
  a=root/'evidence/videos'/v
  checks['videos'].append([v,a.stat().st_size])
 for v in i['meas_files']:
  a=root/'evidence/measurements'/v
  json.loads(a.read_text())
  checks['measurements'].append(a.name)
 result[id]=checks
 rows.append((id,root/'evidence/screenshots/annotated'/m['annotated'][0]))
(root/'technical/revalidation/archive-integrity.json').write_text(json.dumps(result,indent=2))
for group in range(0,len(rows),8):
 ims=rows[group:group+8]
 sheet=Image.new('RGB',(1200,((len(ims)+1)//2)*306),'#25272c')
 draw=ImageDraw.Draw(sheet)
 for j,(id,a) in enumerate(ims):
  with Image.open(a) as im:
   im.thumbnail((595,282))
   x=j%2*600;y=j//2*306
   sheet.paste(im,(x,y+21))
   draw.text((x+6,y+3),id,fill='white')
 sheet.save(root/f'technical/revalidation/legacy-sheet-{group//8+1}.jpg',quality=88)
print(len(result),'issues',sum(len(v['originals']) for v in result.values()),'original aliases',[(k,a['file']) for k,v in result.items() for a in v['originals'] if not a['sourceIdentical']])
