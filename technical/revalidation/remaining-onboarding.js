const dialog=()=>ev(`(()=>{let d=document.querySelector('[role=dialog]');if(!d)return {dialogs:0};let r=d.getBoundingClientRect();return {dialogs:1,box:[r.x,r.y,r.width,r.height],text:d.innerText,controls:[...d.querySelectorAll('button,input,a,select,[role=switch],[role=checkbox]')].map(e=>e.ariaLabel||e.innerText),focus:document.activeElement?.innerText?.slice(0,30)}})()`);
await record('FINAL-040',async()=>{
 await cap('remaining-onboarding-appearance',{proof:await dialog()});
 await key('Escape');let focus=[];for(let i=0;i<6;i++){await key('Tab');focus.push((await dialog()).focus)}
 await cap('remaining-onboarding-escape',{proof:await dialog(),focus});
 await btn('Continue');await cap('remaining-onboarding-model',{proof:await dialog()});
 await btn('Back');await cap('remaining-onboarding-back',{proof:await dialog()});
 await btn('Continue');await btn('Finish setup');await cap('remaining-onboarding-finished',{proof:await dialog()});
});return await dialog();
