from pathlib import Path
import subprocess
from PIL import Image
root=Path(__file__).resolve().parents[2]
def live(cmd):
 return subprocess.run(['node','technical/revalidation/live.mjs',cmd],cwd=root,check=True,capture_output=True,text=True).stdout
live("await cap('graph-pointer-start')")
with Image.open(root/'evidence/screenshots/original/R3-graph-pointer-start.png') as im:
 pix=im.convert('RGB').load()
 pts=[(x,y) for x in range(615,1100) for y in range(274,693) if min(pix[x,y])>145]
print(len(pts))
if not 20<len(pts)<200: raise SystemExit('No isolated skill dot')
x=sum(p[0] for p in pts)/len(pts);y=sum(p[1] for p in pts)/len(pts)
print(x,y)
print(live(f"""await call('Input.dispatchMouseEvent',{{type:'mouseMoved',x:{x},y:{y}}});await sleep(180);await cap('graph-pointer-label',{{pointer:[{x},{y}]}});return await ev("document.body.innerText.slice(-120)")"""))
