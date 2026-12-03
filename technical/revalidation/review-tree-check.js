const fs=await import('node:fs'),measure=()=>ev(fs.readFileSync(root+'technical/revalidation/review-dom.js','utf8'));
const capture=async(n,extra={})=>cap('review-'+n,{proof:await measure(),...extra});
await capture('split-colors');await hit('[data-slot=review-diff] button[aria-label=Stage]',null);await sleep(360);await capture('staged');await hit('[data-slot=review-diff] button[aria-label=Unstage]',null);await sleep(350);await capture('unstaged');
await btn('View as list');await capture('flat-list');await btn('View as tree');await btn('Branch');await capture('branch');await btn('Last turn');await capture('last-turn');await btn('Uncommitted');
await call('Input.dispatchMouseEvent',{type:'mouseMoved',x:1250,y:90});
await record('ISSUE-061',async()=>{
 await ev("[...document.querySelectorAll('[data-slot=review-pane] button')].find(b=>b.innerText==='Last turn').focus()");
 let focus=[];for(let i=0;i<6;i++){await key('Tab');focus.push((await measure()).focus)}
 const {root:doc}=await call('DOM.getDocument');let {nodeId}=await call('DOM.querySelector',{nodeId:doc.nodeId,selector:'[data-slot=review-pane] [draggable=true]'});let {node}=await call('DOM.describeNode',{nodeId});let ax=await call('Accessibility.getPartialAXTree',{backendNodeId:node.backendNodeId,fetchRelatives:false});await capture('tree-keyboard',{focus,axRow:ax.nodes.map(n=>[n.role?.value,n.name?.value,n.ignored])});
 await hit('[data-slot=review-pane] [title=".nvmrc"]',null);await capture('tree-pointer');
});return (await measure()).file;
