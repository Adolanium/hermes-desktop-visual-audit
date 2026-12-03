(() => {
 const r = e => {
   const a=e.getBoundingClientRect();
   return [a.x,a.y,a.width,a.height].map(n=>Math.round(n*10)/10)
 };
 const scrolls=[], clipped=[], outside=[], headings=[];
 for(const e of document.querySelectorAll('body *')){
   if(!e.getClientRects().length) continue;
   const [x,y,w,h]=r(e), style=getComputedStyle(e);
   if(!w||!h||y+h<0||y>=innerHeight||style.visibility==='hidden')continue;
   const desc=(e.getAttribute('aria-label')||e.getAttribute('placeholder')||e.title||'').slice(0,60);
   const typ=e.tagName.toLowerCase(),cls=e.className?.toString()?.slice(0,90);
   if(e.scrollHeight>e.clientHeight+2 && ['auto','scroll'].includes(style.overflowY)){
     scrolls.push({typ,cls,rect:r(e),height:e.clientHeight,scrollHeight:e.scrollHeight})
   }
   if(e.matches('h1,h2,h3'))headings.push({title:e.innerText?.slice(0,75),rect:r(e),font:style.fontSize});
   if(x+w>innerWidth+1&&e.matches('button,input,a,[role=tab],[role=menuitem],h1,h2'))outside.push({typ,desc,cls,rect:r(e)});
   if(e.children.length===0&&e.scrollWidth>e.clientWidth+2&&e.clientWidth>0&&x+w>0&&x<innerWidth){
     clipped.push({typ,cls,desc,rect:r(e),contentWidth:e.scrollWidth,client:e.clientWidth,overflow:style.overflowX,textOverflow:style.textOverflow})
   }
 }
 return {viewport:[innerWidth,innerHeight],scrolls,headings,outside,clipped,documentWidth:document.documentElement.scrollWidth};
})()
