import sys,json,time,os
sys.path.insert(0,os.path.dirname(__file__)); from cdp import C
A=os.path.expanduser('~/Desktop/Hermes-Desktop-Visual-Audit'); c=C()
AUD=open(os.path.dirname(__file__)+'/audit.js').read()
sizes=[('Compact',800,600),('Small',1024,700),('Standard',1280,800),('Large',1440,900),('Wide',1680,1050),('Ultrawide',1920,1080),('Tall',1100,1200)]
screens=[('home','#/'),('chat','#/local-b1c64d4c5196a3b4e95840292918992f5eb05854e6ffbfd23a23bd340c05bcad'),('agents','#/profiles'),('connections','#/connections'),('plugins','#/capabilities'),('library','#/artifacts'),('routines','#/cron'),('settings-appearance','#/settings?tab=config%3Aappearance&page=general'),('agent-settings','#/settings?agentProfile=default&connection=local')]
rows=[]
for name,w,h in sizes:
    c.ev(f'window.resizeTo({w},{h})'); time.sleep(1.0)
    actual=c.ev('[outerWidth,outerHeight,innerWidth,innerHeight]')
    for sn,route in screens:
        c.ev(f'location.hash={json.dumps(route)}'); time.sleep(1.4)
        fn=f'MTX-{name}-{w}x{h}-{sn}'
        c.shot(f'{A}/evidence/screenshots/original/{fn}.png')
        r=c.ev(AUD); r['route']=route; r['requested']=[w,h]; r['actual']=actual
        json.dump(r,open(f'{A}/evidence/measurements/{fn}.json','w'),indent=1)
        rows.append({'profile':name,'req':[w,h],'actual':actual,'screen':sn,'file':fn,'counts':r['counts'],'doc':r['doc']})
        print(fn,actual,r['counts'],flush=True)
json.dump(rows,open(f'{A}/evidence/measurements/viewport-matrix-summary.json','w'),indent=1)
