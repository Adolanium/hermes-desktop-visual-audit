"""Loopback-only model fixture for exercising Hermes with inert review data."""
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from pathlib import Path
import json,time
w=Path(__file__).resolve().parent/'.remaining-test-profile'
class Fixture(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def reply(self,payload):
  b=json.dumps(payload).encode();self.send_response(200);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
 def do_GET(self):self.reply({'object':'list','data':[{'id':'mock-model','object':'model','owned_by':'loopback'}]})
 def do_POST(self):
  data=json.loads(self.rfile.read(int(self.headers.get('Content-Length',0))));msgs=data.get('messages',[]);schemas={x['function']['name']:x['function'].get('parameters',{}) for x in data.get('tools',[]) if 'function' in x};(w/'tool-names.json').write_text(json.dumps(schemas))
  if 'chat/completions' not in self.path:return self.reply({})
  user=next((str(x.get('content')) for x in reversed(msgs) if x.get('role')=='user'),'');last=msgs[-1]['role'] if msgs else '';command=None;text='The disposable garden review is ready.'
  if last=='user' and 'AUDIT-FILE' in user and 'write_file' in schemas:command=('write_file',{'path':str(w/'home/review-samples/garden-turn.md'),'content':'# Garden turn\n\nWater the seedlings.\n'})
  if last=='user' and 'AUDIT-ASK' in user and 'terminal' in schemas:command=('terminal',{'command':'sudo -V' if 'AUDIT-ASK-GATE' in user else 'pwd','workdir':str(w/'home/review-samples')})
  if last=='user' and 'AUDIT-PERMISSION' in user and 'terminal' in schemas:command=('terminal',{'command':'chmod 777 audit-permission.txt','workdir':str(w/'home/review-samples')})
  if last=='user' and user.startswith('AUDIT-CHILD') and 'delegate_task' in schemas:command=('delegate_task',{'tasks':[{'goal':'Reply with the words Garden child ready. No tools needed.'}]})
  if last=='user' and 'AUDIT-CHOICE' in user and 'clarify' in schemas:command=('clarify',{'questions':[{'question':'Which garden plot should be reviewed?','choices':['Spring','Autumn']}]})
  if 'garden child ready' in user.lower() and not user.startswith('AUDIT-CHILD'):time.sleep(14);text='Garden child ready.'
  meta={'model':data.get('model'),'stream':data.get('stream',False),'action':command[0] if command else 'reply'}
  with (w/'review-requests.jsonl').open('a') as f:f.write(json.dumps(meta)+'\n')
  common={'id':'chatcmpl-audit-'+str(time.time_ns()),'created':int(time.time()),'model':'mock-model'}
  item={'role':'assistant','content':None if command else text}
  if command:item['tool_calls']=[{'id':'call_audit_'+str(time.time_ns()),'type':'function','function':{'name':command[0],'arguments':json.dumps(command[1])}}]
  end='tool_calls' if command else 'stop'
  if not data.get('stream'):return self.reply({**common,'object':'chat.completion','choices':[{'index':0,'message':item,'finish_reason':end}],'usage':{'prompt_tokens':30,'completion_tokens':9,'total_tokens':39}})
  if command:item['tool_calls'][0]['index']=0
  self.send_response(200);self.send_header('Content-Type','text/event-stream');self.end_headers()
  for delta,stop in [(item,None),({},end)]:
   self.wfile.write(('data: '+json.dumps({**common,'object':'chat.completion.chunk','choices':[{'index':0,'delta':delta,'finish_reason':stop}]})+'\n\n').encode());self.wfile.flush()
  self.wfile.write(b'data: [DONE]\n\n')
server=ThreadingHTTPServer(('127.0.0.1',int((w/'port').read_text()) if (w/'port').exists() else 0),Fixture);(w/'port').write_text(str(server.server_port));server.serve_forever()
