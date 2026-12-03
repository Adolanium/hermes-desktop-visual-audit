const fs=await import('node:fs');
const source=fs.readFileSync(root+'technical/tooling/scroller.js','utf8');
const state=async()=>{await ev(source);return ev(`(()=>{let sc=window.__sc,editor=document.querySelector('[contenteditable=true]'),jump=document.querySelector('.thread-jump-button');if(!sc)return {};let rect=e=>{let b=e.getBoundingClientRect();return [b.x,b.y,b.width,b.height]};let box=rect(sc),cutoff=editor?rect(editor)[1]:innerHeight;let nodes=[...sc.querySelectorAll('*')].filter(e=>e.children.length===0&&/AUDIT-(SCROLL-SEND|SCROLL-REPLY|END-CONTROL)/.test(e.textContent.trim())).map(e=>({text:e.textContent.trim(),bounds:rect(e),overlapsVisibleTranscript:rect(e)[1]<cutoff&&rect(e)[1]+rect(e)[3]>box[1]}));return {scrollTop:sc.scrollTop,scrollHeight:sc.scrollHeight,clientHeight:sc.clientHeight,viewport:box,editorTop:cutoff,jump:jump?{text:jump.innerText,hidden:jump.getAttribute('aria-hidden'),bounds:rect(jump)}:null,nodes}})()`)};
const send=async(text)=>{await hit('[contenteditable=true]',null);await call('Input.insertText',{text});await key('Enter')};
const snapshot=async(label)=>cap('remaining-scroll-'+label,{proof:await state()});
const waitReply=async(str)=>{for(let i=0;i<65;i++){if(await ev('document.body.innerText.includes('+JSON.stringify(str)+')')&&!(await ui()).includes('Stop'))return;await sleep(150)}throw Error('Reply missing '+str)};
await record('FINAL-047',async()=>{
 await snapshot('initial');await call('Input.dispatchMouseEvent',{type:'mouseWheel',x:900,y:410,deltaX:0,deltaY:-895});await sleep(950);await snapshot('up');
 await btn('New chat');await hit('button.portal-session-open','AUDIT-LONG-TRANSCRIPT');await sleep(900);await snapshot('reopened');
 let cur=await state();if(cur.scrollHeight-cur.clientHeight-cur.scrollTop<80){await call('Input.dispatchMouseEvent',{type:'mouseWheel',x:900,y:420,deltaX:0,deltaY:-895});await sleep(750);await snapshot('reopened-wheel')}
 await send('AUDIT-SCROLL-SEND');await snapshot('submitted');await waitReply('AUDIT-SCROLL-REPLY acknowledged.');await snapshot('reply');
 let b=await state();if(b.jump?.hidden!=='true')await hit('.thread-jump-button',null);
 await sleep(850);await snapshot('bottom');await send('AUDIT-END-CONTROL');await waitReply('AUDIT-END-CONTROL acknowledged.');await snapshot('control');
});return await state();
