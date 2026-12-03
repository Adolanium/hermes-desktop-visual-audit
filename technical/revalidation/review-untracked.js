const fs=await import('node:fs'),cp=await import('node:child_process'),w=root+'technical/revalidation/.remaining-test-profile/home',proof=()=>ev(fs.readFileSync(root+'technical/revalidation/review-dom.js','utf8'));
const sample=async(label)=>cap('review-'+label,{proof:await proof(),paneText:await ev("document.querySelector('[data-slot=review-pane]').innerText"),untracked:cp.execFileSync('git',['-C',w,'ls-files','--others','--exclude-standard','--','review-samples'],{encoding:'utf8'}).trim().split('\n'),staged:cp.execFileSync('git',['-C',w,'diff','--cached','--name-only'],{encoding:'utf8'}).trim().split('\n')});
await record('ISSUE-063',async()=>{
 await btn('View as list');await hit('[data-slot=review-pane] [title="review-samples"]',null);await sleep(440);await sample('untracked-directory-list');
 await btn('View as tree');await hit('[data-slot=review-pane] [title="review-samples"]',null);await sleep(400);await sample('untracked-directory-tree');
 await hit('[data-slot=review-diff] button[aria-label=Stage]',null);await sleep(850);await sample('directory-staged');
 await btn('View as list');await sleep(300);await sample('directory-staged-list');
});return await ev("document.querySelector('[data-slot=review-pane]').innerText.slice(0,650)");
