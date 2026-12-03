import json,os
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
a=json.load(open(S+'/ui-preferences.backup2.json'));b=json.load(open(os.path.expanduser('~/.hermes/ui-preferences.json')))
def flat(d,p=''):
  o={}
  for k,v in (d.items() if isinstance(d,dict) else []):
    if isinstance(v,dict): o.update(flat(v,p+k+'.'))
    else: o[p+k]=v
  return o
fa,fb=flat(a),flat(b)
print({k:(fa.get(k),fb.get(k)) for k in set(fa)|set(fb) if fa.get(k)!=fb.get(k) and not any(x in k.lower() for x in ('revision','updated','timestamp'))})
