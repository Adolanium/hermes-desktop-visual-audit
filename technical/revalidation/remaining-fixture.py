"""A temporary loopback inference endpoint for scroll tests in an isolated Hermes profile."""
from pathlib import Path
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
import json,time,sys
t=Path(__file__).resolve().parent
workspace=t/'.remaining-test-profile'
workspace.mkdir(mode=0o700,exist_ok=True)
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def reply(self,data,status=200):
  b=json.dumps(data).encode();self.send_response(status);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
 def do_GET(self):
  self.reply({'object':'list','data':[{'id':'mock-model','object':'model','owned_by':'local-audit'}]})
 def do_POST(self):
  data=json.loads(self.rfile.read(int(self.headers.get('Content-Length','0'))));messages=data.get('messages',[]);last=next((m.get('content') for m in reversed(messages) if m.get('role')=='user'),'')
  initial='AUDIT-LONG-TRANSCRIPT' in str(last)
  response='\n\n'.join(f'{i:02}. Disposable scroll checkpoint. The audit uses this paragraph to measure the transcript position.' for i in range(1,51)) if initial else ('AUDIT-END-CONTROL acknowledged.' if 'AUDIT-END-CONTROL' in str(last) else 'AUDIT-SCROLL-REPLY acknowledged.')
  with (workspace/'requests.jsonl').open('a') as f:f.write(json.dumps({'path':self.path,'model':data.get('model'),'stream':bool(data.get('stream')),'longFixture':initial,'time':time.time()})+'\n')
  stamp=int(time.time());common=dict(id=f'chatcmpl-audit-{time.time_ns()}',created=stamp,model='mock-model')
  if 'chat/completions' not in self.path:return self.reply({'error':{'message':'Disposable fixture supports chat completions only'}},404)
  if not data.get('stream'):return self.reply({**common,'object':'chat.completion','choices':[{'index':0,'message':{'role':'assistant','content':response},'finish_reason':'stop'}],'usage':{'prompt_tokens':36,'completion_tokens':250 if initial else 8,'total_tokens':286 if initial else 44}})
  self.send_response(200);self.send_header('Content-Type','text/event-stream');self.send_header('Cache-Control','no-cache');self.end_headers()
  for i in range(0,len(response),100):
   event={**common,'object':'chat.completion.chunk','choices':[{'index':0,'delta':{'content':response[i:i+100],**({'role':'assistant'} if i==0 else {})},'finish_reason':None}]}
   self.wfile.write(('data: '+json.dumps(event)+'\n\n').encode());self.wfile.flush();time.sleep(.018)
  final={**common,'object':'chat.completion.chunk','choices':[{'index':0,'delta':{},'finish_reason':'stop'}],'usage':{'prompt_tokens':36,'completion_tokens':250 if initial else 8,'total_tokens':286 if initial else 44}}
  self.wfile.write(('data: '+json.dumps(final)+'\n\ndata: [DONE]\n\n').encode());self.wfile.flush()
server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
(workspace/'port').write_text(str(server.server_port))
print('Disposable local inference service ready',flush=True);server.serve_forever()
