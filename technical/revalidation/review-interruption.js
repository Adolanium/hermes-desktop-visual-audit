const child=await import('node:child_process');let states=[];
const now=()=>ev(`(()=>({text:document.body.innerText.split('\\n').filter(l=>/disconnect|reconnect|offline|connecting|gateway is|retry|unavailable|restarting/i.test(l)).slice(0,10),controls:[...document.querySelectorAll('button')].map(e=>e.ariaLabel||e.innerText).filter(x=>/status:|reconnect|retry/i.test(x)).slice(0,10),send:document.querySelector('[contenteditable][role=textbox]')?.getAttribute('contenteditable')}))()`);
await cap('review-gateway-before',{proof:await now()});
const result=child.execFileSync('python3',[root+'technical/revalidation/review-stop-gateway.py'],{encoding:'utf8'}).trim();
for(let i=0;i<55;i++){let state=await now();states.push({ms:i*340,state});if(state.text.length||state.controls.some(s=>/disconnect|offline|connecting/i.test(s))){await cap('review-gateway-interrupted',{proof:state,result,elapsedSample:i});break}await sleep(340)}
return states.at(-1);
