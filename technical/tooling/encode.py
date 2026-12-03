import os,glob,sys
import imageio_ffmpeg, subprocess
from PIL import Image, ImageDraw, ImageFont
V=os.path.expanduser('~/Desktop/Hermes-Desktop-Visual-Audit/evidence/videos')
ff=imageio_ffmpeg.get_ffmpeg_exe()
def font(sz):
    try: return ImageFont.truetype('/System/Library/Fonts/SFNS.ttf',sz)
    except: return ImageFont.load_default()
jobs=[('frames-resize-sweep','VID-ISSUE-001-resize-sweep-nav-disappears.mp4',4,'ISSUE-001 · native window resized 1100→400→1100 px (height 700)'),
      ('frames-streaming-resize','VID-ISSUE-007-streaming-resize-jump-pill-overlap.mp4',4,'ISSUE-007 · resize during streaming; jump pill overlaps transcript'),
      ('frames-bubble-click-edit','VID-ISSUE-003-click-truncated-bubble-enters-edit.mp4',3,'ISSUE-003 · click on clamped user message enters edit mode'),
      ('frames-streaming-1','VID-REF-streaming-response.mp4',4,'Reference · streaming of a markdown response (DeepSeek V4.1 Flash)'),
      ('frames-theme-switch','VID-REF-theme-switch-light-to-dark.mp4',6,'Reference · Light→Dark switch (no flash observed)')]
for d,out,fps,cap in jobs:
    fs=sorted(glob.glob(f'{V}/{d}/f*.png'))
    if not fs: continue
    ims=[Image.open(f).convert('RGB') for f in fs]
    W=max(i.width for i in ims); H=max(i.height for i in ims); W+=W%2; H+=H%2; top=36
    tmp=f'{V}/{d}/_enc'; os.makedirs(tmp,exist_ok=True)
    for k,(f,i) in enumerate(zip(fs,ims)):
        c=Image.new('RGB',(W,H+top),(40,40,40)); c.paste(i,(0,top)); dr=ImageDraw.Draw(c)
        dr.rectangle([0,0,W,top],fill=(20,20,20)); dr.text((10,9),f'{cap}   frame {k+1}/{len(fs)}   viewport {i.width}x{i.height}',fill=(255,255,255),font=font(15))
        if i.width<W or i.height<H: dr.rectangle([i.width,top,W,H+top],fill=(255,0,255)) if False else None
        c.save(f'{tmp}/e{k:04d}.png')
    subprocess.run([ff,'-y','-loglevel','error','-framerate',str(fps),'-i',f'{tmp}/e%04d.png','-c:v','libx264','-pix_fmt','yuv420p','-vf','pad=ceil(iw/2)*2:ceil(ih/2)*2',f'{V}/{out}'],check=True)
    for f in glob.glob(f'{tmp}/*'): os.remove(f)
    os.rmdir(tmp); print(out, len(fs), os.path.getsize(f'{V}/{out}'))
