import {spawn} from 'node:child_process';
import {mkdtempSync,writeFileSync,rmSync,existsSync,readFileSync} from 'node:fs';
import {fileURLToPath,pathToFileURL} from 'node:url';
import path from 'node:path';
const root=fileURLToPath(new URL('../../',import.meta.url));
const profile=mkdtempSync(path.join(root,'technical/revalidation/.browser-'));
const browser=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--remote-debugging-pipe','--disable-gpu','--disable-extensions','--disable-background-networking','--no-first-run','--disable-sync','--user-data-dir='+profile,'about:blank'],{stdio:['ignore','ignore','ignore','pipe','pipe']});
let id=0,buf='',pending=new Map();
browser.stdio[4].on('data',part=>{buf+=part.toString();let at;while((at=buf.indexOf('\0'))!==-1){let o=JSON.parse(buf.slice(0,at));buf=buf.slice(at+1);if(o.id){const [ok,fail]=pending.get(o.id)||[];pending.delete(o.id);o.error?fail?.(Error(o.error.message)):ok?.(o.result)}}});
function call(method,params={},sessionId){return new Promise((ok,fail)=>{let i=++id;pending.set(i,[ok,fail]);browser.stdio[3].write(JSON.stringify({id:i,method,params,sessionId})+'\0')})}
const sleep=t=>new Promise(ok=>setTimeout(ok,t));
try{
const {targetInfos}=await call('Target.getTargets');const page=targetInfos.find(t=>t.type==='page');const {sessionId}=await call('Target.attachToTarget',{targetId:page.targetId,flatten:true});
const run=async expression=>{let r=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true},sessionId);if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description);return r.result.value};
await call('Page.navigate',{url:pathToFileURL(path.join(root,'index.html')).href},sessionId);
for(let k=0;k<40&&!await run('document.querySelectorAll(".ic").length');k++)await sleep(150);
const res=await run(`(async()=>{const errors=[],sleep=t=>new Promise(r=>setTimeout(r,t));let checked=0;
const urls=new Set();
function remember(){for(const e of document.querySelectorAll('a[href],img[src],video[src]')){const url=new URL(e.href||e.src,location.href);if(url.protocol==='file:'){url.hash='';urls.add(url.href)}}}
remember();
for(const issue of D.issues){location.hash=issue.id;await sleep(30);if(!document.querySelector('#detail.on')||!document.querySelector('#detail').innerText.includes(issue.title))errors.push(issue.id+' detail');
remember();for(const img of document.querySelectorAll('#dBody img')){try{await img.decode();checked++}catch{errors.push(img.src)}}}
location.hash='issues';await sleep(75);
const q=document.querySelector('#q');q.value='ISSUE-002';q.dispatchEvent(new Event('input'));let search=document.querySelectorAll('.ic').length;q.value='';q.dispatchEvent(new Event('input'));
document.querySelector('[data-s=P1]').click();let severity=document.querySelectorAll('.ic').length;document.querySelector('[data-s=P1]').click();
location.hash='ISSUE-007';await sleep(70);document.querySelector('.cmpwrap [data-m=slider]').click();let slider=!!document.querySelector('.cmpview input[type=range]');document.querySelector('#dBody img[data-z]').click();let zoom=!!document.querySelector('.lb.on');document.querySelector('#lbX').click();
location.hash='issues';await sleep(65);
const st=document.querySelector('#statusSel');let newCount=null;if(st){st.value='New';st.dispatchEvent(new Event('change'));newCount=document.querySelectorAll('.ic').length;st.value='';st.dispatchEvent(new Event('change'))}
const filters={};for(const [id,key,value] of [['catSel','cat','Responsive'],['scoSel','scope','MACOS']]){const select=document.getElementById(id);select.value=value;select.dispatchEvent(new Event('change'));const shown=document.querySelectorAll('.ic').length;const expected=D.issues.filter(i=>i[key]===value).length;filters[key]={shown,expected};if(shown!==expected)errors.push(key+' filter');select.value='';select.dispatchEvent(new Event('change'))}
const coverage={}; for(const b of document.querySelectorAll('#covTabs button')){b.click();remember();coverage[b.dataset.t]=document.querySelectorAll('#covBody tr').length}
const media=[];for(const video of document.querySelectorAll('#vids video')){if(video.readyState<1)await Promise.race([new Promise(r=>video.addEventListener('loadedmetadata',r,{once:true})),sleep(2000)]);media.push({file:video.currentSrc.split('/').at(-1),width:video.videoWidth,duration:video.duration});if(!video.videoWidth)errors.push('video '+video.src)}
return {issues:D.issues.length,decodedDetailImages:checked,errors,search,severity,slider,zoom,newCount,filters,coverage,media,urls:[...urls]}})()`);
for(const url of res.urls){const f=fileURLToPath(url);if(!f.startsWith(root)||!existsSync(f))res.errors.push('link '+f)}
res.uniqueLocalLinks=res.urls.length;delete res.urls;
const expected=JSON.parse(readFileSync(path.join(root,'technical/revalidation/counts.json'),'utf8'));
if(res.errors.length||res.issues!==47+expected.new||res.search!==1||res.severity!==3||res.newCount!==expected.new||!res.zoom||!res.slider)process.exitCode=1;
writeFileSync(path.join(root,'technical/revalidation/dashboard-live-check.json'),JSON.stringify(res,null,2));console.log(res);
}finally{await call('Browser.close').catch(()=>{});if(browser.exitCode===null)await new Promise(ok=>browser.once('exit',ok));rmSync(profile,{recursive:true,force:true})}
