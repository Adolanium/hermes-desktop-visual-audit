from pathlib import Path
import os,sys,json,signal,subprocess
w=Path(__file__).resolve().parent/'.remaining-test-profile';h=w/'home/.hermes';p=json.loads((h/'gateway.pid').read_text())
assert p.get('kind')=='hermes-gateway' and p.get('hermes_home')==str(h)
cmd=subprocess.check_output(['ps','-p',str(p['pid']),'-o','command='],text=True)
assert 'gateway run' in cmd
os.kill(p['pid'],signal.SIGTERM)
print('Stopped isolated Hermes gateway',p['pid'])
