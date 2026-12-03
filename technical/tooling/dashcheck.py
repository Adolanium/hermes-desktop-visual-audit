import json,time,base64,sys,urllib.request,websocket
pages=json.load(urllib.request.urlopen('http://127.0.0.1:9333/json'))
ws=websocket.create_connection([p for p in pages if p['type']=='page'][0]['webSocketDebuggerUrl'],suppress_origin=True)
n=[0];logs=[]
def call(m,**p):
    n[0]+=1; ws.send(json.dumps(dict(id=n[0],method=m,params=p)))
    while True:
        r=json.loads(ws.recv())
        if r.get('method')=='Runtime.exceptionThrown': logs.append(r['params']['exceptionDetails'].get('exception',{}).get('description'))
        if r.get('method')=='Runtime.consoleAPICalled' and r['params']['type'] in('error','warning'): logs.append(str(r['params']['args'])[:200])
        if r.get('id')==n[0]: return r
def ev(js): return call('Runtime.evaluate',expression=js,returnByValue=True,awaitPromise=True)['result'].get('result',{}).get('value')
def shot(path,full=False):
    p=dict(format='png')
    if full: p['captureBeyondViewport']=True; m=call('Page.getLayoutMetrics')['result']['cssContentSize']; p['clip']=dict(x=0,y=0,width=m['width'],height=min(m['height'],6000),scale=1)
    open(path,'wb').write(base64.b64decode(call('Page.captureScreenshot',**p)['result']['data']))
call('Runtime.enable');call('Page.enable')
call('Emulation.setDeviceMetricsOverride',width=int(sys.argv[2]) if len(sys.argv)>2 else 1440,height=900,deviceScaleFactor=1,mobile=False)
if len(sys.argv)>3: call('Emulation.setEmulatedMedia',features=[dict(name='prefers-color-scheme',value=sys.argv[3])])
call('Page.navigate',url='file:///Users/adolan/Desktop/Hermes-Desktop-Visual-Audit/index.html'); time.sleep(2.5)
out=sys.argv[1]
print('thumbs',ev("(async()=>{const b=[...document.querySelectorAll('.ic .thumb')].map(t=>t.style.backgroundImage.slice(5,-2));const r=await Promise.all(b.map(u=>new Promise(res=>{const i=new Image();i.onload=()=>res(1);i.onerror=()=>res(u);i.src=u})));return [b.length,r.filter(x=>x!==1)]})()"))
print('hscroll',ev("[document.documentElement.scrollWidth,innerWidth]"))
shot(out+'-overview.png',True)
# open every issue, ensure imgs/videos load
res=ev("""(async()=>{const bad=[];for(const i of D.issues){location.hash=i.id;await new Promise(r=>setTimeout(r,250));
 const imgs=[...document.querySelectorAll('#dBody img')];await Promise.all(imgs.map(im=>im.complete?1:new Promise(r=>{im.onload=im.onerror=r})));
 imgs.forEach(im=>{if(!im.naturalWidth)bad.push(i.id+':'+im.src)});
 for(const v of document.querySelectorAll('#dBody video')){await new Promise(r=>{if(v.readyState>=1)r();v.onloadedmetadata=r;v.onerror=()=>{bad.push(i.id+':video:'+v.src);r()};setTimeout(r,3000)});if(v.readyState<1)bad.push(i.id+':video-not-ready:'+v.src)}}
 return bad})()""")
print('detail problems',res)
ev("location.hash='ISSUE-007'"); time.sleep(1); shot(out+'-detail.png')
ev("document.querySelector('#detail').scrollTop=700"); time.sleep(.4); shot(out+'-detail2.png')
ev("document.querySelector('.cmpwrap .mode button[data-m=slider]').click()"); time.sleep(.6); ev("document.querySelector('#detail').scrollTop=650"); time.sleep(.3); shot(out+'-slider.png')
ev("document.querySelector('#dBody img[data-z]').click()"); time.sleep(.6); shot(out+'-lightbox.png')
ev("document.querySelector('#lbX').click();location.hash='issues'"); time.sleep(.4)
print('filter',ev("document.querySelector('[data-s=P1]').click();const a=document.querySelector('#count').textContent;document.querySelector('[data-s=P1]').click();const q=document.querySelector('#q');q.value='markdown';q.dispatchEvent(new Event('input'));const b=document.querySelector('#count').textContent;q.value='';q.dispatchEvent(new Event('input'));const s=document.querySelector('#scoSel');s.value='MACOS';s.dispatchEvent(new Event('change'));const c=document.querySelector('#count').textContent;s.value='';s.dispatchEvent(new Event('change'));[a,b,c]"))
ev("document.querySelector('#covTabs [data-t=Viewports]').click();document.querySelector('#coverage').scrollIntoView()"); time.sleep(.5); shot(out+'-coverage.png')
v=ev("(async()=>{const r=[];for(const v of document.querySelectorAll('#vids video')){await new Promise(x=>{if(v.readyState>=1)x();v.onloadedmetadata=x;setTimeout(x,3000)});r.push([v.src.split('/').pop(),v.readyState,Math.round(v.duration*10)/10,v.videoWidth])}return r})()")
print('videos',v); print('console',logs)
