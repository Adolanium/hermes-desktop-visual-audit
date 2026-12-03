const fs=await import('node:fs'),crypto=await import('node:crypto'),child=await import('node:child_process'),run=(await import('node:util')).promisify(child.execFile);
const scratch=root+'technical/revalidation/.remaining-test-profile/',copyDir=scratch+'electron/composer-images/',sha=f=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
const proof=()=>ev(`(()=>{let editor=document.querySelector('[contenteditable=true]'),chip=document.querySelector('[data-slot=composer-attachment]'),r=e=>{if(!e)return null;let b=e.getBoundingClientRect();return [b.x,b.y,b.width,b.height]};let range=new Range();range.selectNodeContents(editor);return {drops:window.auditNativeDrops,draft:editor.innerText.trim(),references:[...editor.querySelectorAll('[data-ref-kind]')].map(e=>[e.dataset.refKind,e.title]),lineTops:[...new Set([...range.getClientRects()].map(b=>Math.round(b.top)))],chip:chip?.innerText,chipBounds:r(chip),removeBounds:r([...document.querySelectorAll('button')].find(e=>e.ariaLabel?.startsWith('Remove audit-swatch'))),tooltips:[...document.querySelectorAll('[role=tooltip],[data-slot=tooltip-content]')].map(e=>e.textContent),editor:r(editor),screenOrigin:[screenX,screenY]}})()`);
await btn((await ui()).find(v=>v.startsWith('Remove audit-swatch')));await ev('window.auditNativeDrops=[]');
await record('NATIVE-036',async()=>{
 for(const [name,label] of [['audit-swatch','image'],['short-note','short'],['long-note','long']]){
  let {editor:[x,y,w,h],screenOrigin:[sx,sy]}=await proof();
  let operation=await run(scratch+'native-drag',[name,String(sx+x+80),String(sy+y+h/2)]);await sleep(400);
  let value=await proof();if(value.drops.length!==['image','short','long'].indexOf(label)+1)throw Error('Missing Finder drop '+label);
  await cap('remaining-finder-'+label,{operation:operation.stdout.trim(),proof:value});
 }
 let value=await proof();let [x,y,w,h]=value.chipBounds;
 await call('Input.dispatchMouseEvent',{type:'mouseMoved',x:x+w/2,y:y+h/2});await sleep(1100);await cap('remaining-finder-hover',{proof:await proof()});
 let filename=value.chip.split('\n')[0];let originalHash=sha(scratch+'drop-fixtures/audit-swatch.png');await btn('Remove '+filename);await sleep(400);
 await cap('remaining-finder-removed',{proof:await proof(),filename,sourceSha256:originalHash,copyAfterRemovalSha256:sha(copyDir+filename)});
});return await proof();
