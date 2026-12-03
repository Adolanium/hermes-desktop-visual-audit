((labels)=>{
 const canvas=document.createElement('canvas'); canvas.height=canvas.width=1;
 const ctx=canvas.getContext('2d',{willReadFrequently:true});
 function rgba(col){ctx.clearRect(0,0,1,1);ctx.fillStyle=col;ctx.fillRect(0,0,1,1);const [r,g,b,a]=ctx.getImageData(0,0,1,1).data;return [r,g,b,a/255]}
 function mix(f,b){return f.slice(0,3).map((v,k)=>v*f[3]+b[k]*(1-f[3]))}
 function lum(rgb){return rgb.map(v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4}).reduce((l,v,k)=>l+v*[.2126,.7152,.0722][k],0)}
 function rect(e){let r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height].map(n=>Math.round(n*10)/10)}
 const els=[...document.querySelectorAll('body *')].filter(e=>e.checkVisibility()&&!e.closest('[inert]'));
 return labels.flatMap(pattern=>{
  const e=els.find(el=>el.childNodes.length>0&&[...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim().toLowerCase().startsWith(pattern.toLowerCase()))&&el.getBoundingClientRect().width>0);
  if(!e)return [];
  const stack=[];for(let n=e;n;n=n.parentElement){const color=rgba(getComputedStyle(n).backgroundColor);stack.push(color);if(color[3]===1)break}
  const background=stack.reverse().reduce((b,f)=>mix(f,b),getComputedStyle(document.documentElement).colorScheme==='dark'?[0,0,0]:[255,255,255]);
  const style=getComputedStyle(e),foreground=mix(rgba(style.color),background),a=lum(foreground),b=lum(background);
  return [{label:pattern,rect:rect(e),font:style.fontSize,color:style.color,background:background.map(Math.round),ratio:+((Math.max(a,b)+.05)/(Math.min(a,b)+.05)).toFixed(2)}]
 })
})
