(()=>{
const vw=innerWidth,vh=innerHeight,R=[];
const vis=e=>{const s=getComputedStyle(e);if(s.visibility==='hidden'||s.display==='none'||+s.opacity===0)return false;const r=e.getBoundingClientRect();return r.width>0&&r.height>0};
const lbl=e=>(e.getAttribute('aria-label')||e.getAttribute('data-slot')||e.innerText||e.getAttribute('title')||'').trim().replace(/\s+/g,' ').slice(0,50);
const sel=e=>{let s=e.tagName.toLowerCase();if(e.id)s+='#'+e.id;const ds=e.getAttribute('data-slot');if(ds)s+=`[data-slot=${ds}]`;return s};
const box=r=>[Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)];
const all=[...document.querySelectorAll('body *')].filter(vis).filter(e=>{const r=e.getBoundingClientRect();return !(r.width<=1&&r.height<=1)});
// 1 outside viewport horizontally
for(const e of all){const r=e.getBoundingClientRect();if(r.right>vw+1&&r.left<vw&&r.width<vw*1.5){const p=e.parentElement;const ps=p&&getComputedStyle(p);R.push({type:'beyond-viewport-x',el:sel(e),label:lbl(e),box:box(r),over:Math.round(r.right-vw)})}}
// 2 text clipped without ellipsis
for(const e of all){if(e.children.length>2)continue;const s=getComputedStyle(e);if(!e.innerText||!e.innerText.trim())continue;
 if(e.scrollWidth>e.clientWidth+1&&(s.overflowX==='hidden'||s.overflow==='hidden'||s.overflowX==='clip')){R.push({type:s.textOverflow==='ellipsis'?'truncated-ellipsis':'clipped-no-ellipsis',el:sel(e),label:lbl(e),box:box(e.getBoundingClientRect()),scrollW:e.scrollWidth,clientW:e.clientWidth})}
 if(e.scrollHeight>e.clientHeight+2&&(s.overflowY==='hidden'||s.overflowY==='clip')&&!s.webkitLineClamp?.match(/\d/)&&e.clientHeight>0){R.push({type:'clipped-vertical',el:sel(e),label:lbl(e),box:box(e.getBoundingClientRect()),scrollH:e.scrollHeight,clientH:e.clientHeight})}}
// 3 small targets
for(const e of all.filter(e=>e.matches('button,a[href],[role=button],input,select,[role=menuitem],[role=tab],[role=switch],[role=checkbox]'))){const r=e.getBoundingClientRect();if(r.width<24||r.height<24)R.push({type:'small-target',el:sel(e),label:lbl(e),box:box(r)});
 const name=(e.getAttribute('aria-label')||e.textContent||e.getAttribute('title')||e.getAttribute('aria-labelledby')||e.querySelector('[aria-label],img[alt]')?.getAttribute('aria-label')||e.querySelector('img[alt]')?.alt||'').trim();if(!name&&e.tagName!=='INPUT')R.push({type:'no-accessible-name',el:sel(e),box:box(r),html:e.outerHTML.slice(0,160)})}
// 4 horizontal scrollers unexpected
for(const e of all){const s=getComputedStyle(e);if((s.overflowX==='auto'||s.overflowX==='scroll')&&e.scrollWidth>e.clientWidth+1)R.push({type:'h-scroll',el:sel(e),label:lbl(e).slice(0,30),box:box(e.getBoundingClientRect()),scrollW:e.scrollWidth,clientW:e.clientWidth})}
// 5 contrast
const _cv=document.createElement('canvas');_cv.width=_cv.height=1;const _cx=_cv.getContext('2d',{willReadFrequently:true});const _pc={};const parse=c=>{if(_pc[c])return _pc[c];_cx.clearRect(0,0,1,1);_cx.fillStyle='#000';_cx.fillStyle=c;_cx.fillRect(0,0,1,1);const d=_cx.getImageData(0,0,1,1).data;return _pc[c]=[d[0],d[1],d[2],d[3]/255]};
const lum=([r,g,b])=>{const f=v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4};return .2126*f(r)+.7152*f(g)+.0722*f(b)};
const bgOf=e=>{let stack=[];for(let n=e;n;n=n.parentElement){const c=parse(getComputedStyle(n).backgroundColor);if(c&&(c[3]===undefined||c[3]>0)){stack.push(c);if(c[3]===undefined||c[3]>=.95)break}}let base=[0,0,0];if(stack.length){const last=stack[stack.length-1];base=last.slice(0,3)}for(let i=stack.length-2;i>=0;i--){const c=stack[i],a=c[3]??1;base=base.map((v,j)=>v*(1-a)+c[j]*a)}return base};
const seen=new Set();
for(const e of all){const t=[...e.childNodes].filter(n=>n.nodeType===3&&n.textContent.trim()).map(n=>n.textContent.trim()).join(' ');if(!t)continue;const s=getComputedStyle(e);const fg=parse(s.color);if(!fg)continue;const a=(fg[3]??1)*+s.opacity;const bg=bgOf(e);const f=fg.slice(0,3).map((v,j)=>v*a+bg[j]*(1-a));const L1=lum(f),L2=lum(bg);const cr=(Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05);const fs=parseFloat(s.fontSize);const big=fs>=24||(fs>=18.66&&+s.fontWeight>=700);if(cr<(big?3:4.5)){const k=t.slice(0,40)+cr.toFixed(1);if(seen.has(k))continue;seen.add(k);R.push({type:'low-contrast',el:sel(e),label:t.slice(0,40),ratio:+cr.toFixed(2),fontSize:fs,color:s.color,box:box(e.getBoundingClientRect())})}}
// 6 tiny text
for(const e of all){const t=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());if(!t)continue;const fs=parseFloat(getComputedStyle(e).fontSize);if(fs<11)R.push({type:'tiny-text',el:sel(e),label:lbl(e),fontSize:fs,box:box(e.getBoundingClientRect())})}
const doc={vw,vh,docScrollW:document.documentElement.scrollWidth,docScrollH:document.documentElement.scrollHeight,bodyScrollW:document.body.scrollWidth};
const counts={};R.forEach(r=>counts[r.type]=(counts[r.type]||0)+1);
return {doc,counts,findings:R.slice(0,400)};
})()
