const fs=await import('node:fs'),measure=()=>ev(fs.readFileSync(root+'technical/revalidation/review-dom.js','utf8'));
const snap=async(n,extra={})=>cap('review-'+n,{proof:await measure(),...extra});
const row=async f=>{await hit('[data-slot=review-pane] [title="'+f+'"]',null);await sleep(330)};
await snap('hunks-top');let ds="[data-slot=review-diff] [data-slot=file-diff-panel] .overflow-auto";
let center=await ev(`(()=>{let b=document.querySelector('${ds}').getBoundingClientRect();return [b.x+b.width/2,b.y+b.height/2]})()`);
await call('Input.dispatchMouseEvent',{type:'mouseWheel',x:center[0],y:center[1],deltaX:0,deltaY:255});await sleep(450);await snap('hunks-bottom');
await row('.nvmrc');await record('ISSUE-062',async()=>{
 await snap('diff-color-detail');await row('activate.fish');await snap('diff-color-hunks');
});let repro=await measure();let d=repro.diff;await btn('Revert all');await sleep(300);await cap('review-revert-confirm',{dialog:await ev("document.querySelector('[role=dialog],[role=alertdialog]')?.innerText")});await key('Escape');
await btn('More actions');await cap('review-commit-actions',{choices:await ui().then(x=>x.slice(-12))});await key('Escape');await row('.nvmrc');
const results=[];for(let [w,h] of [[1100,720],[800,620],[640,620],[400,620]]){await resize(w,h);await sleep(300);await snap('width-'+w);let p=await measure();results.push([w,p.pane,p.diff,p.footer])}
await resize(1526,820);return results;
