"""Bound the visible contrast of the date text using the actual unmodified graph captures."""
from collections import Counter
from pathlib import Path
import json
from PIL import Image
root=Path(__file__).resolve().parents[2]
def lum(rgb):
    values=[x/255 for x in rgb]
    return sum((t/12.92 if t<=0.04045 else ((t+0.055)/1.055)**2.4)*weight for t,weight in zip(values,[.2126,.7152,.0722]))
def ratio(a,b):
    x,y=sorted([lum(a),lum(b)])
    return round((y+0.05)/(x+0.05),2)
boxes={'Dec 2 date':(830,238,890,252),'Dec 1 date':(830,307,890,320)}
for source in ['mode-light-graph-advanced','mode-light-graph-ring-labels','mode-dark-graph-ring-labels']:
    image=Image.open(root/f'evidence/screenshots/original/R3-{source}.png').convert('RGB')
    file=root/f'evidence/measurements/revalidation/{source}.json'
    data=json.loads(file.read_text());output=[]
    for label,box in boxes.items():
        c=Counter(image.crop(box).get_flattened_data())
        darkest=min(c,key=lum);lightest=max(c,key=lum)
        output.append(dict(label=label,box=box,lightest=lightest,darkest=darkest,maximumPixelContrast=ratio(lightest,darkest),mostCommon=c.most_common(2)))
    data['rasterContrast']=output
    file.write_text(json.dumps(data,indent=2)+'\n');print(source,[(x['label'],x['darkest'],x['lightest'],x['maximumPixelContrast']) for x in output])
