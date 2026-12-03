const fs=await import('node:fs'),cp=await import('node:child_process'),w=root+'technical/revalidation/.remaining-test-profile/home/ordinary-garden',measure=()=>ev(fs.readFileSync(root+'technical/revalidation/review-dom.js','utf8'));
const sample=async n=>cap('review-ordinary-'+n,{proof:await measure(),paneText:await ev("document.querySelector('[data-slot=review-pane]').innerText"),ordinaryIndex:!fs.existsSync(w+'/.git/info/sparse-checkout'),folderFiles:fs.readdirSync(w+'/plots'),gitList:cp.execFileSync('git',['-C',w,'status','--short','--untracked-files=all'],{encoding:'utf8'}).trimEnd().split('\n')});
await record('ORDINARY-063',async()=>{
 await hit('[data-slot=review-pane] [title=plots]',null);await sleep(420);await sample('list');
 await btn('View as tree');await hit('[data-slot=review-pane] [title=plots]',null);await sleep(410);await sample('tree');
 await hit('[data-slot=review-diff] button[aria-label=Stage]',null);await sleep(850);await sample('staged');
 if((await ui()).includes('View as list'))await btn('View as list');await sleep(300);
 let names=await ev("[...document.querySelectorAll('[data-slot=review-pane] span[title]')].map(e=>e.title)");
 let name=names.find(x=>x.includes('spring.txt'));if(name){await hit('[data-slot=review-pane] span[title="'+name+'"]',null);await sleep(350);await sample('individual')}
});return await ev("document.querySelector('[data-slot=review-pane]').innerText.slice(0,500)");
