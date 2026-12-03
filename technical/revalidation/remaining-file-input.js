const fs=await import('node:fs'), crypto=await import('node:crypto');
const dir=root+'technical/revalidation/.remaining-test-profile/drop-fixtures/',dest=root+'technical/revalidation/.remaining-test-profile/electron/composer-images/';
const listing=()=>fs.readdirSync(dest).map(file=>({file,sha256:crypto.createHash('sha256').update(fs.readFileSync(dest+file)).digest('hex')}));
const state=()=>ev(`(()=>{const r=e=>{let b=e.getBoundingClientRect();return [b.x,b.y,b.width,b.height]};let edit=document.querySelector('[contenteditable=true]'), range=new Range();range.selectNodeContents(edit);let title=[...document.querySelectorAll('[title]')].find(e=>e.title.includes('composer-images'));return {draft:edit.innerText,editor:r(edit),lineTops:[...new Set([...range.getClientRects()].map(b=>Math.round(b.top)))],chipPath:title?.title,chipRect:title?r(title):null,buttons:[...document.querySelectorAll('button')].filter(e=>/audit-swatch/.test(e.ariaLabel)).map(e=>[e.ariaLabel,r(e)]),events:window.auditDrop.filter(a=>a[0]==='drop')}})()`);
let prior=(await ui()).find(v=>v.startsWith('Remove audit-swatch'));if(prior)await btn(prior);
await ev('window.auditDrop=[]');
await record('FINAL-036',async()=>{
 for(let [prefix,label] of [['audit-swatch','image'],['short-note','short'],['long-note','long']]){
  let target=(await state()).editor;let name=fs.readdirSync(dir).find(f=>f.startsWith(prefix));let data={items:[],files:[dir+name],dragOperationsMask:1};
  for(let type of ['dragEnter','dragOver','drop'])await call('Input.dispatchDragEvent',{type,x:target[0]+65,y:target[1]+10,data});
  await sleep(300);let proof=await state();await cap('remaining-file-'+label,{proof,copies:listing()});
 }
 let here=await state();if(here.chipRect){let [x,y,w,h]=here.chipRect;await call('Input.dispatchMouseEvent',{type:'mouseMoved',x:x+w/2,y:y+h/2});await sleep(900);await cap('remaining-file-hover',{proof:await state()})}
 await btn((await ui()).find(x=>x.startsWith('Remove audit-swatch')));await cap('remaining-file-removed',{proof:await state(),copies:listing()});
});
await hit('[contenteditable=true]',null);await key('a',4);await key('Backspace');
return (await state()).draft;
