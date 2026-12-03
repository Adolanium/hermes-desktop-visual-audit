import {writeFileSync,readFileSync,existsSync,mkdirSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import path from 'node:path';
const root=fileURLToPath(new URL('../../',import.meta.url));
const targets=await (await fetch('http://127.0.0.1:9222/json/list')).json();
const which=process.env.HERMES_AUDIT_SURFACE||'';
const target=targets.find(t=>t.type==='page'&&t.url.startsWith('file:')&&t.url.includes('Hermes.app/')&&(new URL(t.url).searchParams.get('win')||'')===which);
if(!target)throw Error('No installed Hermes renderer target');
const ws=new WebSocket(target.webSocketDebuggerUrl);
await new Promise((ok,fail)=>{ws.onopen=ok;ws.onerror=fail});
let seq=0;const pending=new Map(),events=[];
ws.onmessage=({data})=>{const m=JSON.parse(data);if(m.id){const p=pending.get(m.id);if(!p)return;pending.delete(m.id);m.error?p.reject(Error(m.error.message)):p.resolve(m.result)}else if((m.method==='Runtime.consoleAPICalled'&&['error','warning'].includes(m.params.type))||m.method==='Network.loadingFailed'||m.method==='Runtime.exceptionThrown'||(m.method==='Log.entryAdded'&&m.params.entry.level==='error'))events.push({method:m.method,type:m.params?.type??m.params?.entry?.source??'',error:m.params.errorText??m.params.exceptionDetails?.text??''})};
async function call(method,params={}){const id=++seq;return new Promise((resolve,reject)=>{pending.set(id,{resolve,reject});ws.send(JSON.stringify({id,method,params}))})}
async function ev(expression){let r=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description||r.exceptionDetails.text);return r.result.value}
const sleep=(n=320)=>new Promise(r=>setTimeout(r,n));
const rect=e=>e.getBoundingClientRect();
const status=()=>ev(`({hash:location.hash,outer:[outerWidth,outerHeight,screenX,screenY],inner:[innerWidth,innerHeight,devicePixelRatio],title:document.title,theme:[document.documentElement.dataset.hermesTheme,document.documentElement.className],shell:document.querySelector('[data-shell]')?.dataset.shell})`);
const inspect=()=>ev(`[...document.querySelectorAll('button,input,textarea,[role=button],[role=tab],[role=menuitem],[role=option],[contenteditable=true],h1,h2,h3,a')].map(e=>{let r=e.getBoundingClientRect();if(e.closest('[inert],[aria-hidden=true]'))return ['', '', '',0,0,0,0];return [e.tagName,e.getAttribute('role')||'',(e.getAttribute('aria-label')||e.getAttribute('placeholder')||e.getAttribute('title')||e.innerText||'').trim().replace(/\\s+/g,' ').slice(0,68),Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)]}).filter(a=>a[5]&&a[6]&&a[4]<innerHeight&&a[4]+a[6]>0&&a[3]<innerWidth&&a[3]+a[5]>0)`);
async function key(key,modifiers=0){let n={Escape:27,Tab:9,Enter:13,ArrowDown:40,ArrowUp:38,Backspace:8,End:35,Home:36}[key]??key.toUpperCase().charCodeAt(0);for(let type of ['rawKeyDown','keyUp'])await call('Input.dispatchKeyEvent',{type,key,code:key.length===1?'Key'+key.toUpperCase():key,windowsVirtualKeyCode:n,nativeVirtualKeyCode:n,modifiers});await sleep(110)}
async function xy(x,y,button='left'){await call('Input.dispatchMouseEvent',{type:'mouseMoved',x,y});for(const type of ['mousePressed','mouseReleased'])await call('Input.dispatchMouseEvent',{type,x,y,button,clickCount:1});await sleep()}
async function hit(selector,exact,idx=0){let at=await ev(`(()=>{let ls=[...document.querySelectorAll(${JSON.stringify(selector)})].filter(e=>e.getClientRects().length&&!e.closest('[inert],[aria-hidden=true]')&&(${JSON.stringify(exact??null)}===null||[e.getAttribute('aria-label'),e.getAttribute('title'),e.innerText?.trim(),e.getAttribute('placeholder')].includes(${JSON.stringify(exact??null)})));let e=ls[${idx}];if(!e)return null;e.scrollIntoView({block:'nearest'});let r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()`);if(!at)throw Error('Missing '+selector+' '+exact);await xy(...at)}
async function route(hash){await ev('location.hash='+JSON.stringify(hash));await sleep(500)}
async function resize(w,h){await ev(`window.resizeTo(${w},${h})`);await sleep(350);return status()}
const labelSafe=s=>{if(!/^[a-z0-9-]+$/i.test(s))throw Error('Invalid label');return s};
async function safeFrame(){
 const risky=await ev(`(()=>{const visible=e=>{const r=e.getBoundingClientRect();return r.width&&r.height&&r.top<innerHeight&&r.bottom>0&&r.left<innerWidth&&r.right>0};const email=/[A-Z0-9._%+-]+@[A-Z0-9.-]+\\.[A-Z]{2,}/i;return [...document.querySelectorAll('input,textarea,p,span,label,a,div')].some(e=>visible(e)&&(email.test(e.value||'')||(e.children.length===0&&email.test(e.textContent||''))||(e.matches('input[type=password]')&&e.value)))})()`);
 if(risky)throw Error('Identifying field in viewport; omit full screenshot');
}
async function record(name,action){
 labelSafe(name);const dir=path.join(root,'evidence/videos','R3-frames-'+name);mkdirSync(dir,{recursive:true});
 const frames=[];let end=false;const start=performance.now();
 const capturing=(async()=>{while(!end){
 await safeFrame();const t=performance.now()-start;const {data}=await call('Page.captureScreenshot',{format:'png',captureBeyondViewport:false});
 const file='f'+String(frames.length).padStart(4,'0')+'.png';
 writeFileSync(path.join(dir,file),Buffer.from(data,'base64'));frames.push({file,milliseconds:t});await sleep(50)
 }})();try{await sleep(600);await action();await sleep(700)}finally{end=true;await capturing;writeFileSync(path.join(dir,'frames.json'),JSON.stringify(frames))}
}
async function shot(name,extra={}){labelSafe(name);await safeFrame();let dims=await status();let p=path.join(root,'evidence/screenshots/original','R3-'+name+'.png');let {data}=await call('Page.captureScreenshot',{format:'png',captureBeyondViewport:false});writeFileSync(p,Buffer.from(data,'base64'));writeFileSync(path.join(root,'evidence/measurements/revalidation',name+'.json'),JSON.stringify({...dims,...extra},null,2));return dims}
await Promise.all(['Runtime.enable','Network.enable','Log.enable','Page.enable'].map(k=>call(k)));
const geom=()=>ev(readFileSync(path.join(root,'technical/revalidation/visible-geometry.js'),'utf8'));
const ui=async()=> (await inspect()).map(a=>a[2]).filter(Boolean);
const cap=async(name,extra={})=>shot(name,{geometry:await geom(),...extra});
const btn=(name,idx=0)=>hit('button,[role=button],[role=tab],[role=menuitem]',name,idx);
const command=process.argv[2]==='--file'?readFileSync(process.argv[3],'utf8'):process.argv[2];try{
const result=await (new Function('s','return (async()=>{const {call,ev,status,inspect,key,xy,hit,route,resize,shot,record,sleep,events,root,ws,geom,ui,cap,btn}=s;'+command+'})()'))({call,ev,status,inspect,key,xy,hit,route,resize,shot,record,sleep,events,root,ws,geom,ui,cap,btn});
if(result!==undefined)console.log(JSON.stringify(result,null,1));}finally{ws.close()}
