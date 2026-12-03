const native=await import('node:child_process');
const geometry=()=>ev(`(()=>{let rect=e=>{let r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height].map(n=>Math.round(n*10)/10)};let leaves=[...document.querySelectorAll('body *')].filter(e=>e.checkVisibility()&&!e.children.length&&e.textContent.trim());let nodes=leaves.filter(e=>/update ready|update available|what.s new|uninstall hermes|^version$|checking for updates/i.test(e.textContent.trim()));const card=e=>{let a=[];for(let n=e,j=0;n&&j<8;n=n.parentElement,j++){let s=getComputedStyle(n);a.push({tag:n.tagName,role:n.getAttribute('role'),class:n.className?.toString().slice(0,100),rect:rect(n),z:s.zIndex,pos:s.position})}return a};return {nodes:nodes.map(e=>[e.textContent.trim().slice(0,65),card(e)]),dialogs:[...document.querySelectorAll('[role=dialog]')].filter(e=>e.checkVisibility()).map(e=>({rect:rect(e),text:e.innerText.slice(0,1600)})),notifications:[...document.querySelectorAll('[role=status],[role=alert],[data-sonner-toast]')].filter(e=>e.checkVisibility()).map(e=>[e.innerText.slice(0,160),rect(e)])}})()`);
let timeline=[];
await record('REMAINING-042',async()=>{
 native.execFileSync('/usr/bin/swift',[root+'technical/revalidation/remaining-check-updates.swift'],{timeout:12000});
 for(let i=0;i<15;i++){await sleep(240);let g=await geometry();timeline.push([i,g.nodes.map(e=>e[0]),g.notifications]);if(g.nodes.some(e=>/update ready|update available/i.test(e[0])))break}
 if((await geometry()).dialogs.length)await key('Escape');await sleep(200);await cap('remaining-update-card-toast',{detail:await geometry(),timeline});
 await btn('What’s new');await sleep(280);await cap('remaining-update-dialog',{detail:await geometry()});
});
return [(await geometry()).dialogs,timeline.slice(-2)];
