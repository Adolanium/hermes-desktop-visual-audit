import cdp,time,json,os,sys,subprocess
c=cdp.C(); A=os.path.expanduser('~/Desktop/Hermes-Desktop-Visual-Audit'); O=A+'/evidence/screenshots/original/'
AUD=open(os.path.dirname(os.path.abspath(__file__))+'/audit.js').read()
import guard
def go(h): c.ev(f"location.hash={json.dumps(h)}"); time.sleep(1.5)
def click(q,idx=0):
    r=cdp.find(c,q,idx)
    if not r: raise SystemExit('NOTFOUND '+q)
    cdp.mouse(c,r[0],r[1]); time.sleep(.8); return r
def cap(name,wait=.5):
    time.sleep(wait); c.shot(O+name+'.png'); res=c.ev(AUD); res['route']=c.ev('location.hash'); res['window']=c.ev('[outerWidth,outerHeight]')
    open(A+f'/evidence/measurements/{name}.json','w').write(guard.scrub_text(json.dumps(res,indent=1))); print(name,res['counts'])
def openchat(t='Reply with a H2 heading'):
    go('#/'); r=cdp.find(c,'text:'+t); cdp.mouse(c,r[0],r[1]); time.sleep(1.8)
SET='#/settings?tab=config%3Aappearance&page=general'
