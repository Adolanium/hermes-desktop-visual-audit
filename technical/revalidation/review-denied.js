const fs=await import('node:fs'),path=root+'technical/revalidation/.remaining-test-profile/home/review-samples/audit-permission.txt';
const receipt=async()=>({permissionBits:(fs.statSync(path).mode&0o777).toString(8),card:await ev(`(()=>{let b=[...document.querySelectorAll('button')].find(e=>e.innerText==='Ran chmod 777 audit-permission.txt');let r=b.getBoundingClientRect();let out=[...document.querySelectorAll('*')].find(e=>!e.children.length&&e.innerText?.startsWith('BLOCKED: Command denied by user.'));let br=out?.getBoundingClientRect();return {title:b.innerText,expanded:b.getAttribute('aria-expanded'),titleBounds:[r.x,r.y,r.width,r.height],denial:out?.innerText,denialBounds:br?[br.x,br.y,br.width,br.height]:null}})()`)});
await record('ISSUE-065',async()=>{
 await btn('Ran chmod 777 audit-permission.txt');await cap('review-denied-collapsed',{proof:await receipt()});
 await btn('Ran chmod 777 audit-permission.txt');await cap('review-denied-expanded',{proof:await receipt()});
});await btn('Ran chmod 777 audit-permission.txt');
await hit('[contenteditable=true][role=textbox]',null);await call('Input.insertText',{text:'AUDIT-CHILD Use the disposable garden helper.'});await key('Enter');await sleep(650);await cap('review-child-running');return (await ui()).slice(-15);
