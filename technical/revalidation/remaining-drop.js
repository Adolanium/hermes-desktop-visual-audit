const child=await import('node:child_process'),util=await import('node:util'),fs=await import('node:fs');const run=util.promisify(child.execFile);
const t=root+'technical/revalidation/.remaining-test-profile/';
const receipts=[];
const editor=()=>ev(`(()=>{let e=[...document.querySelectorAll('[contenteditable=true]')].find(e=>e.checkVisibility());let r=e.getBoundingClientRect();return {x:screenX+r.x+Math.min(100,r.width/2),y:screenY+r.y+r.height/2,rect:[r.x,r.y,r.width,r.height],content:e.innerText,mentions:[...e.querySelectorAll('*')].map(n=>[n.tagName,n.innerText?.slice(0,45),n.getAttribute('data-type')]).slice(0,12)}})()`);
const chips=()=>ev(`[...document.querySelectorAll('button,[title]')].filter(e=>e.checkVisibility()&&/attachment|remove image|composer-images|audit-swatch/i.test([e.ariaLabel,e.title,e.innerText?.length<65?e.innerText:''].join(' '))).map(e=>{let r=e.getBoundingClientRect();return [e.tagName,e.ariaLabel,e.title,e.innerText?.trim().slice(0,75),[r.x,r.y,r.width,r.height]]})`);
const copyDir=t+'electron/composer-images';
const copies=()=>fs.existsSync(copyDir)?fs.readdirSync(copyDir):[];
await cap('remaining-drop-before',{editor:await editor(),copies:copies()});
await record('RECHECK-036',async()=>{
 for(const name of ['audit-swatch','short-note','long-note']){
  const at=await editor();let result=await run(t+'native-drag',[name,String(at.x),String(at.y)],{timeout:8000});
  await sleep(320);const receipt={source:'macOS Finder native drag',file:name,operation:result.stdout.trim(),editor:await editor(),chips:await chips(),copies:copies()};receipts.push(receipt);await cap('remaining-drop-'+name,{receipt});
 }
});
return receipts.map(r=>[r.file,r.editor.content.slice(0,50),r.chips.slice(-4),r.copies]);
