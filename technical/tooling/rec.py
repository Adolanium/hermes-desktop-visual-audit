"""Record real CDP screenshots of the running app as video frames.
Every frame: DOM rects for the privacy guard are collected at capture time, then
guard.guard_file() (DOM + OCR redaction) runs on each frame before encoding.
Captions show real elapsed time and the action that just fired."""
import os, time, json, base64, subprocess, glob
import cdp, guard
import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont
A = os.path.expanduser('~/Desktop/Hermes-Desktop-Visual-Audit'); V = A + '/evidence/videos'
c = cdp.C()

def font(sz):
    try: return ImageFont.truetype('/System/Library/Fonts/SFNS.ttf', sz)
    except Exception: return ImageFont.load_default()

def record(name, duration, actions, title):
    """actions: list of (t_seconds, label, fn)."""
    d = f'{V}/frames-{name}'; os.makedirs(d, exist_ok=True)
    for f in glob.glob(d + '/*'): os.remove(f)
    meta = []; pending = sorted(actions, key=lambda a: a[0]); t0 = time.time(); k = 0; fired = []
    while True:
        el = time.time() - t0
        while pending and pending[0][0] <= el:
            t, label, fn = pending.pop(0); fn(); fired.append((round(time.time() - t0, 2), label))
        if el > duration: break
        dom = guard.dom_rects(c)
        data = c.call('Page.captureScreenshot', format='png', captureBeyondViewport=False)['data']
        p = f'{d}/f{k:04d}.png'; open(p, 'wb').write(base64.b64decode(data))
        meta.append(dict(f=os.path.basename(p), t=round(time.time() - t0, 2), dom=dom)); k += 1
    for m in meta:  # privacy guard on every frame
        guard.guard_file(f"{d}/{m['f']}", m['dom'], scale=1)
    json.dump(dict(title=title, frames=[dict(f=m['f'], t=m['t']) for m in meta], actions=fired), open(f'{d}/timeline.json', 'w'), indent=1)
    return encode(name, title)

def encode(name, title):
    d = f'{V}/frames-{name}'; tl = json.load(open(f'{d}/timeline.json')); fr = tl['frames']; acts = tl['actions']
    tmp = d + '/_enc'; os.makedirs(tmp, exist_ok=True); top = 58
    lst = open(tmp + '/list.txt', 'w')
    for i, m in enumerate(fr):
        im = Image.open(f"{d}/{m['f']}").convert('RGB'); W, H = im.width + im.width % 2, im.height + im.height % 2
        cv = Image.new('RGB', (W, H + top), (20, 20, 20)); cv.paste(im, (0, top)); dr = ImageDraw.Draw(cv)
        dr.text((10, 7), f"{title}", fill=(255, 255, 255), font=font(16))
        last = [a for a in acts if a[0] <= m['t']]
        lab = f"▶ {last[-1][1]} (at {last[-1][0]:.1f}s)" if last else ''
        dr.text((10, 32), f"t = {m['t']:.2f}s   frame {i+1}/{len(fr)}   real CDP screenshots   {lab}", fill=(255, 210, 80), font=font(15))
        ep = f'{tmp}/e{i:04d}.png'; cv.save(ep)
        dur = (fr[i + 1]['t'] - m['t']) if i + 1 < len(fr) else 1.0
        lst.write(f"file '{ep}'\nduration {max(dur,0.04):.3f}\n")
    lst.write(f"file '{ep}'\n"); lst.close()
    out = f'{V}/VID-{name}.mp4'
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', tmp + '/list.txt',
                    '-fps_mode', 'vfr', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-vf', 'pad=ceil(iw/2)*2:ceil(ih/2)*2', out], check=True)
    for f in glob.glob(tmp + '/*'): os.remove(f)
    os.rmdir(tmp)
    print(out, len(fr), 'frames', round(fr[-1]['t'], 1), 's', os.path.getsize(out), 'bytes', 'actions:', acts)
    return out
