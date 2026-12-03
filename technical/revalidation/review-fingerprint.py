from pathlib import Path
import subprocess,json,hashlib,sys
t=Path(__file__).resolve().parent; h=Path.home();a=h/'Library/Application Support/Hermes';bundle=h/'.hermes/hermes-agent/apps/desktop/release/mac-arm64/Hermes.app'
paths=[h/'.hermes/config.yaml',h/'.hermes/ui-preferences.json',a/'window-state.json',bundle/'Contents/Resources/app.asar']
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def output(*cmd):return subprocess.check_output(cmd,text=True).strip()
r={'hashes':{p.name:digest(p) for p in paths},'transcripts':json.loads(output(sys.executable,str(t/'remaining-transcripts.py'))),'images':sorted(f.name for f in (a/'composer-images').glob('*')),'main':[x.strip() for x in output('ps','-ax','-o','command=').splitlines() if x.strip().startswith(str(bundle/'Contents/MacOS/Hermes'))],'window':output('osascript','-e','tell application "System Events" to tell process "Hermes" to get {count windows,position of window 1,size of window 1}')}
print(json.dumps(r,indent=2))
