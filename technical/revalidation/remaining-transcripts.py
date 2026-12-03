from pathlib import Path
import sqlite3,hashlib,json
p=Path.home()/'.hermes/state.db';c=sqlite3.connect('file:'+str(p)+'?mode=ro',uri=True)
def summarize(q):
 digest=hashlib.sha256();n=0
 for row in c.execute(q):
  digest.update(json.dumps(row,ensure_ascii=True,default=str).encode()+b'\n');n+=1
 return dict(rows=n,sha256=digest.hexdigest())
print(json.dumps({'sessions':summarize('select id from sessions order by id'),'messages':summarize('select session_id,id,role,content from messages order by session_id,id')},indent=2))
