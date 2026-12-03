import json,urllib.request,websocket,sys,time
t=[x for x in json.load(urllib.request.urlopen('http://127.0.0.1:9222/json/list')) if x['type']=='page'][0]
ws=websocket.create_connection(t['webSocketDebuggerUrl'],suppress_origin=True)
for i,m in enumerate(['Runtime.enable','Log.enable','Network.enable']): ws.send(json.dumps({'id':i+1,'method':m,'params':{}}))
out=open(sys.argv[1],'a')
while True:
    r=json.loads(ws.recv()); m=r.get('method')
    if m=='Runtime.consoleAPICalled' and r['params']['type'] in ('error','warning','assert'):
        out.write(json.dumps({'t':time.strftime('%H:%M:%S'),'kind':'console.'+r['params']['type'],'text':' '.join(str(a.get('value',a.get('description','')))[:400] for a in r['params']['args'])})+'\n')
    elif m=='Runtime.exceptionThrown':
        out.write(json.dumps({'t':time.strftime('%H:%M:%S'),'kind':'exception','text':r['params']['exceptionDetails'].get('exception',{}).get('description','')[:600]})+'\n')
    elif m=='Log.entryAdded' and r['params']['entry']['level'] in ('error','warning'):
        e=r['params']['entry']; out.write(json.dumps({'t':time.strftime('%H:%M:%S'),'kind':'log.'+e['level'],'text':e.get('text','')[:400],'url':e.get('url')})+'\n')
    elif m=='Network.loadingFailed':
        p=r['params']; out.write(json.dumps({'t':time.strftime('%H:%M:%S'),'kind':'network.failed','text':p.get('errorText'),'type':p.get('type'),'canceled':p.get('canceled')})+'\n')
    elif m=='Network.responseReceived' and r['params']['response']['status']>=400:
        p=r['params']['response']; out.write(json.dumps({'t':time.strftime('%H:%M:%S'),'kind':'network.http%d'%p['status'],'text':p['url'][:300]})+'\n')
    out.flush()
