const fs=await import('node:fs'),cp=await import('node:child_process'),crypto=await import('node:crypto'),w=root+'technical/revalidation/.remaining-test-profile/home/ordinary-garden',file=w+'/requirements.txt',requests=root+'technical/revalidation/.remaining-test-profile/review-requests.jsonl';
const receipt=()=>({sha256:crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex'),modifiedMs:fs.statSync(file).mtimeMs,text:fs.readFileSync(file,'utf8').trim(),fileDiff:cp.execFileSync('git',['-C',w,'diff','--','requirements.txt'],{encoding:'utf8'})});const history=()=>fs.readFileSync(requests,'utf8').trim().split('\n').map(JSON.parse);
const measure=()=>ev(fs.readFileSync(root+'technical/revalidation/review-dom.js','utf8'));const take=async(n,extra)=>cap('review-lastturn-'+n,{proof:await measure(),file:receipt(),...extra});
await btn('Refresh tree');await hit('[data-slot=review-pane] [title="requirements.txt"]',null);await sleep(400);const prior=history().length;await take('before',{requestsBefore:prior});
await record('ISSUE-066',async()=>{
 await hit('[contenteditable=true][role=textbox]',null);await call('Input.insertText',{text:'Garden status only. Make no changes.'});await key('Enter');
 for(let i=0;i<50;i++){await sleep(180);if(history().length>prior && (await ui()).includes('Send'))break}
 await btn('Last turn');await sleep(370);let arr=await ev("[...document.querySelectorAll('[data-slot=review-pane] span[title]')].map(e=>e.title)");
 if(arr.includes('requirements.txt'))await hit('[data-slot=review-pane] [title="requirements.txt"]',null);await sleep(300);await take('after',{requestsDuringTurn:history().slice(prior),paneText:await ev("document.querySelector('[data-slot=review-pane]').innerText")});
});return await ev("document.querySelector('[data-slot=review-pane]').innerText.slice(-460)");
