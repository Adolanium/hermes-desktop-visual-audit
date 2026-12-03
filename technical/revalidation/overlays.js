const out=[];
async function take(id){await sleep(250);await cap(id);out.push([id,(await ui()).slice(-30)])}
await route('/profiles');await btn('New agent');await take('new-agent');await resize(400,620);await take('new-agent-min');await key('Escape');await resize(1526,820);
await route('/connections');await btn('Add MCP server');await take('add-mcp');await resize(400,620);await take('add-mcp-min');await key('Escape');await resize(1526,820);
await route('/cron');await btn('New routine');await take('new-routine');await resize(400,620);await take('new-routine-min');await key('Escape');await resize(1526,820);
await route('/');await btn('Search');await take('palette');await resize(400,620);await take('palette-min');await key('Escape');await resize(1526,820);
await route('/');for(const [b,n] of [['Open model picker','model-menu'],['Approval mode: Smart','approval-menu'],['Add context','context-menu'],['Voice','voice-menu'],['Filters','chat-filters'],['Search chats','chat-search']]){await btn(b);await take(n);await key('Escape')}
return out;
