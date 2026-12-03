"""Run the installed executable with its data and provider confined to the disposable profile."""
from pathlib import Path
import json,os,sys
t=Path(__file__).resolve().parent;w=t/'.remaining-test-profile';port=int((w/'port').read_text())
original=Path.home();bundle=original/'.hermes/hermes-agent/apps/desktop/release/mac-arm64/Hermes.app/Contents/MacOS/Hermes'
sandbox=w/'home';hermes=sandbox/'.hermes';electron=w/'electron';fixture=w/'drop-fixtures'
for d in (sandbox,hermes,electron,fixture): d.mkdir(parents=True,exist_ok=True,mode=0o700)
config=hermes/'config.yaml'
if not config.exists():
 config.write_text(f'''model:
  default: mock-model
  provider: custom
  base_url: http://127.0.0.1:{port}/v1
  context_length: 64000
custom_providers:
  - name: Mock
    base_url: http://127.0.0.1:{port}/v1
    key_env: OPENAI_API_KEY
auxiliary:
  title_generation:
    enabled: false
onboarding:
  run: false
stt:
  enabled: false
''')
 (hermes/'.env').write_text('OPENAI_API_KEY=disposable-loopback-test\n')
 pref=json.loads((original/'.hermes/ui-preferences.json').read_text())
 allowed=['hermes-desktop-mode-v1','hermes-desktop-theme-v2','hermes.desktop.interfaceMode.v1','hermes.desktop.guidance.v1']
 pref['values']={k:v for k,v in pref['values'].items() if k in allowed}
 (hermes/'ui-preferences.json').write_text(json.dumps(pref,indent=2)+'\n')
 (electron/'window-state.json').write_text(json.dumps({'x':0,'y':30,'width':1526,'height':820,'isMaximized':False}))
(fixture/'short-note.txt').write_text('Disposable text attachment for Hermes visual QA.\n')
(fixture/('long-note-'+'visual-audit-'*10+'end.txt')).write_text('Second disposable text attachment.\n')
env={k:os.environ[k] for k in ('PATH','LANG','LC_ALL','TMPDIR','USER','LOGNAME','__CF_USER_TEXT_ENCODING') if k in os.environ}
env.update(HOME=str(sandbox),HERMES_HOME=str(hermes),HERMES_DESKTOP_USER_DATA_DIR=str(electron),HERMES_DESKTOP_ISOLATED_BACKEND='1',HERMES_DESKTOP_HERMES=str(original/'.hermes/hermes-agent/.hermes/bin/hermes'),HERMES_DESKTOP_SKIP_PROTOCOL_REGISTRATION='1',OPENAI_API_KEY='disposable-loopback-test',OPENAI_BASE_URL=f'http://127.0.0.1:{port}/v1',XDG_CONFIG_HOME=str(sandbox/'.config'),XDG_CACHE_HOME=str(sandbox/'.cache'),XDG_DATA_HOME=str(sandbox/'.local/share'),NO_PROXY='127.0.0.1,localhost')
os.chdir(sandbox)
os.execve(str(bundle),[str(bundle),'--remote-debugging-port=9222','--remote-debugging-address=127.0.0.1','--user-data-dir='+str(electron)],env)
