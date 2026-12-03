import json, sys, base64, urllib.request, websocket, time, os
def target():
    t=[x for x in json.load(urllib.request.urlopen('http://127.0.0.1:9222/json/list')) if x['type']=='page']
    return t[0]
class C:
    def __init__(s):
        s.t=target(); s.ws=websocket.create_connection(s.t['webSocketDebuggerUrl'],max_size=None,suppress_origin=True); s.i=0
    def call(s,m,**p):
        s.i+=1; s.ws.send(json.dumps({'id':s.i,'method':m,'params':p}))
        while True:
            r=json.loads(s.ws.recv())
            if r.get('id')==s.i:
                if 'error' in r: raise Exception(r['error'])
                return r['result']
    def ev(s,js):
        r=s.call('Runtime.evaluate',expression=js,returnByValue=True,awaitPromise=True)
        if 'exceptionDetails' in r: return {'EXC':r['exceptionDetails'].get('exception',{}).get('description')}
        return r['result'].get('value')
    def shot(s,path,clip=None):
        p={'format':'png','captureBeyondViewport':False}
        if clip: p['clip']=dict(x=clip[0],y=clip[1],width=clip[2],height=clip[3],scale=1)
        d=s.call('Page.captureScreenshot',**p)['data']; open(path,'wb').write(base64.b64decode(d)); return path
    def win(s):
        w=s.call('Browser.getWindowForTarget',targetId=s.t['id']); return w
    def resize(s,w,h,left=None,top=None):
        s.ev(f'window.resizeTo({w},{h})');time.sleep(0.9);return s.ev('[outerWidth,outerHeight,innerWidth,innerHeight,screenX,screenY]')
    def _old(s,w,h,left=None,top=None):
        wid=s.win()['windowId']
        s.call('Browser.setWindowBounds',windowId=wid,bounds={'windowState':'normal'})
        b={'width':w,'height':h}
        if left is not None: b['left']=left; b['top']=top
        s.call('Browser.setWindowBounds',windowId=wid,bounds=b); time.sleep(0.8)
        return s.win()['bounds'], s.ev('[innerWidth,innerHeight,devicePixelRatio]')
    def state(s,st):
        wid=s.win()['windowId']; s.call('Browser.setWindowBounds',windowId=wid,bounds={'windowState':st}); time.sleep(1.5); return s.win()['bounds']
if __name__=='__main__' and sys.argv[1] in ('eval','shot','win','resize','state'):
    c=C(); cmd=sys.argv[1]
    if cmd=='eval': print(json.dumps(c.ev(sys.argv[2] if sys.argv[2]!='-' else sys.stdin.read()),indent=1))
    elif cmd=='shot': print(c.shot(sys.argv[2], [float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None))
    elif cmd=='win': print(c.win())
    elif cmd=='resize': print(c.resize(int(sys.argv[2]),int(sys.argv[3]),*( [int(sys.argv[4]),int(sys.argv[5])] if len(sys.argv)>5 else [])))
    elif cmd=='state': print(c.state(sys.argv[2]))

FIND='''((q)=>{const vis=e=>{const r=e.getBoundingClientRect();const s=getComputedStyle(e);return r.width>0&&r.height>0&&s.visibility!=='hidden'};let els;
if(q.startsWith('css:'))els=[...document.querySelectorAll(q.slice(4))];
else{const [mode,t]=q.includes(':')&&/^(text|aria|exact)$/.test(q.split(':')[0])?[q.split(':')[0],q.slice(q.indexOf(':')+1)]:['text',q];
 const cand=[...document.querySelectorAll('button,a,[role],input,textarea,label,li,span,div,p,h1,h2,h3,summary')];
 els=cand.filter(e=>{const al=(e.getAttribute('aria-label')||'');const tx=(e.innerText||'').trim();
  if(mode==='aria')return al===t; if(mode==='exact')return tx===t||al===t; return tx===t||al===t||(tx.length<80&&tx.toLowerCase().includes(t.toLowerCase()))});
 els.sort((a,b)=>(a.innerText||'').length-(b.innerText||'').length);
 const inter=els.filter(e=>e.matches('button,a,[role=button],[role=menuitem],[role=tab],[role=option],input,textarea,[role=switch],[role=radio],[role=checkbox]')||e.closest('button,a,[role=button],[role=menuitem],[role=tab],[role=option]'));
 if(inter.length)els=inter.map(e=>e.closest('button,a,[role=button],[role=menuitem],[role=tab],[role=option]')||e);}
els=els.filter(vis);const idx=%d;const e=els[idx];if(!e)return null;e.scrollIntoView({block:'nearest'});const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2,(e.innerText||e.getAttribute('aria-label')||'').slice(0,40),els.length]})(%s)'''
def find(c,q,idx=0):
    return c.ev(FIND%(idx,json.dumps(q)))
def mouse(c,x,y,kind='click',button='left',mods=0):
    c.call('Input.dispatchMouseEvent',type='mouseMoved',x=x,y=y,modifiers=mods)
    if kind=='hover': return
    cc=2 if kind=='dbl' else 1
    for n in range(1,cc+1):
        c.call('Input.dispatchMouseEvent',type='mousePressed',x=x,y=y,button=button,clickCount=n,modifiers=mods)
        c.call('Input.dispatchMouseEvent',type='mouseReleased',x=x,y=y,button=button,clickCount=n,modifiers=mods)
KEYS={'Enter':(13,'\r'),'Escape':(27,''),'Tab':(9,''),'Backspace':(8,''),'ArrowDown':(40,''),'ArrowUp':(38,''),'ArrowLeft':(37,''),'ArrowRight':(39,''),'Space':(32,' '),'Delete':(46,'')}
def key(c,k,mods=0):
    parts=k.split('+'); base=parts[-1]; m=0
    for p in parts[:-1]: m|={'alt':1,'ctrl':2,'meta':4,'cmd':4,'shift':8}[p]
    code,txt=KEYS.get(base,(ord(base.upper()) if len(base)==1 else 0, base if len(base)==1 else ''))
    kname={'Space':' '}.get(base,base)
    d=dict(key=kname,windowsVirtualKeyCode=code,nativeVirtualKeyCode=code,modifiers=m,code=('Key'+base.upper()) if len(base)==1 and base.isalpha() else kname)
    if txt and not (m&6): d['text']=txt
    c.call('Input.dispatchKeyEvent',type='keyDown' if 'text' in d else 'rawKeyDown',**d)
    d.pop('text',None); c.call('Input.dispatchKeyEvent',type='keyUp',**d)
if __name__=='__main__' and sys.argv[1] in ('click','hover','rclick','dbl','key','type','xy','find','cap'):
    c=C(); cmd=sys.argv[1]
    if cmd in('click','hover','rclick','dbl'):
        q=sys.argv[2]; idx=int(sys.argv[3]) if len(sys.argv)>3 else 0
        if q.startswith('@'):
            x,y=map(float,q[1:].split(',')); r=[x,y,'xy',1]
        else: r=find(c,q,idx)
        if not r: print('NOTFOUND',q); sys.exit(1)
        time.sleep(0.15); mouse(c,r[0],r[1],{'click':'click','hover':'hover','rclick':'click','dbl':'dbl'}[cmd],'right' if cmd=='rclick' else 'left'); time.sleep(0.6); print('OK',r)
    elif cmd=='find': print(find(c,sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 0))
    elif cmd=='key':
        for k in sys.argv[2:]: key(c,k); time.sleep(0.25)
        print('OK')
    elif cmd=='type': c.call('Input.insertText',text=sys.argv[2]); print('OK')
    elif cmd=='cap':
        A=os.path.expanduser('~/Desktop/Hermes-Desktop-Visual-Audit'); name=sys.argv[2]
        time.sleep(float(os.environ.get('WAIT','0.4')))
        p=c.shot(f'{A}/evidence/screenshots/original/{name}.png')
        res=c.ev(open(os.path.dirname(os.path.abspath(__file__))+'/audit.js').read())
        res['route']=c.ev('location.hash'); res['window']=c.ev('[outerWidth,outerHeight]')
        json.dump(res,open(f'{A}/evidence/measurements/{name}.json','w'),indent=1)
        print(p, res['route'], res['window'], res['counts'])
