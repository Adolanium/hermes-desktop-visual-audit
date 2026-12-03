import cdp,time,json,os,sys
c=cdp.C(); A=os.path.expanduser('~/Desktop/Hermes-Desktop-Visual-Audit')
LIST=r'''(()=>{const out=[];for(const b of document.querySelectorAll('button,a,[role=button]')){const r=b.getBoundingClientRect();if(r.width<4||r.height<4||r.y<0||r.y>innerHeight||r.x>innerWidth)continue;
const s=getComputedStyle(b);if(s.visibility==='hidden'||s.opacity==='0')continue;const txt=(b.textContent||'').replace(/\s+/g,'').trim();if(txt.length>2)continue;if(!b.querySelector('svg,img'))continue;
out.push({x:r.x+r.width/2,y:r.y+r.height/2,w:Math.round(r.width),h:Math.round(r.height),aria:b.getAttribute('aria-label'),title:b.getAttribute('title'),slot:b.getAttribute('data-slot')})}return out})()'''
TIP=r'''[...document.querySelectorAll('[role=tooltip],[data-slot=tooltip-content]')].filter(e=>e.getBoundingClientRect().width>0).map(e=>e.innerText.trim()).join(' | ')'''
pages=[('chats-home','#/'),('agents','#/profiles'),('connections','#/connections'),('plugins','#/capabilities'),('library','#/artifacts'),('routines','#/cron'),('settings','#/settings?tab=config%3Aappearance&page=general')]
res={}
for name,h in pages:
    c.ev(f"location.hash={json.dumps(h)}"); time.sleep(1.4)
    items=c.ev(LIST) or []; rows=[]
    for it in items:
        cdp.mouse(c,10,400,'hover'); time.sleep(.25)
        cdp.mouse(c,it['x'],it['y'],'hover'); time.sleep(.9)
        it['tooltip']=c.ev(TIP) or ''; rows.append(it)
    res[name]=rows
    n=len(rows); t=sum(1 for r in rows if r['tooltip']); a=sum(1 for r in rows if r['aria'] or r['title'])
    print(f"{name}: icon-only {n}, tooltip {t}, aria/title {a}; missing tooltip: {[ (r['aria'] or r['title'] or '?', r['w'],r['h']) for r in rows if not r['tooltip']]}")
cdp.mouse(c,10,400,'hover')
json.dump(res,open(A+'/evidence/measurements/S2-tooltip-survey.json','w'),indent=1)
