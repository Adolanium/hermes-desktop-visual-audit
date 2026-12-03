await key('Escape');
const profiles=[['compact',800,600],['small',1024,700],['standard',1280,800],['large',1440,900],['wide',1680,1050],['ultrawide',1920,1080],['tall',1100,1200],['minimum',400,480]];
const pages=[['home','/'],['agents','/profiles'],['connections','/connections'],['plugins','/capabilities'],['library','/artifacts'],['routines','/cron'],['appearance','/settings?tab=config%3Aappearance&page=general'],['agent','/settings?agentProfile=default&connection=local']];
const out=[];
try{for(const [name,w,h] of profiles){let dims=await resize(w,h);for(const [page,url] of pages){await route(url);await cap('matrix-'+name+'-'+page,{requested:[w,h]})}out.push([name,dims.inner])}}finally{await resize(1526,820);await route('/')}
return out;
