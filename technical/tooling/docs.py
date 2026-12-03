import os,sys,json,collections,glob,html
sys.path.insert(0,os.path.dirname(__file__))
from issues import ISSUES,OBS,V
from data import *
A=os.path.expanduser('~/Desktop/Hermes-Desktop-Visual-Audit')
O='evidence/screenshots/original/'; VD='evidence/videos/'
man=json.load(open(A+'/evidence/manifest.json'))
def ev_path(f):
    return (VD if f.endswith('.mp4') else O)+f
for f in [s[2] for s in SCREENS]+[s[2] for s in STATES]+[e for o in OBS for e in o['evidence']]:
    assert os.path.exists(A+'/'+ev_path(f)),f
SEV=collections.Counter(i['sev'] for i in ISSUES); CAT=collections.Counter(i['cat'] for i in ISSUES); SCO=collections.Counter(i['scope'] for i in ISSUES)
origs=[f for f in os.listdir(A+'/'+O) if f.lower().endswith(('.png','.jpg'))]
raw_origs=[f for f in origs if not f.startswith('ISSUE-')]
anns=[f for f in os.listdir(A+'/evidence/screenshots/annotated') if f.endswith('.png')]
cls=[f for f in os.listdir(A+'/evidence/screenshots/closeups') if f.endswith('.png')]
vids=[f for f in os.listdir(A+'/'+VD) if f.endswith('.mp4')]
meas=[f for f in os.listdir(A+'/evidence/measurements') if f.endswith('.json')]
NV=len(VIEWPORTS)
TOP=['ISSUE-001','ISSUE-002','ISSUE-003','ISSUE-007','ISSUE-008']
def W(rel,txt):
    p=A+'/'+rel; os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write(txt)
# ---------- issues
def issue_md(i):
    m=man[i['id']]; up='../'
    L=[f"# {i['id']}: {i['title']}","",
       "| Field | Value |","|---|---|",
       f"| Severity | **{i['sev']}** |",f"| Category | {i['cat']} |",f"| Platform scope | {i['scope']} |",
       f"| Affected screen | {i['screen']} |",f"| Application version | {V} |",f"| Window dimensions | {i['dims']} |",
       f"| Theme / appearance | {i['theme']} |",f"| Frequency | {i['freq']} |","",
       "## Description","",i['desc'],"","## Expected behavior","",i['exp'],"","## Actual behavior","",i['act'],"",
       "## Why this is a problem","",i['why'],"","## Reproduction steps",""]
    L+= [f"{k+1}. {s}" for k,s in enumerate(i['steps'])]
    L+=["","## Measurements","",i['meas'],"","## Technical observations","",i['tech'],"","## Suggested correction","",i['fix'],"","## Evidence",""]
    for k,o in enumerate(m['original']):
        a=m['annotated'][k]
        L.append(f"- Original: [{o['file']}]({up}{O}{o['file']}) (copy of `{o['source']}`)")
        L.append(f"- Annotated: [{a}]({up}evidence/screenshots/annotated/{a})")
    for c in m['closeup']: L.append(f"- Close-up: [{c['file']}]({up}evidence/screenshots/closeups/{c['file']}) (from `{c['source']}`{', crop '+str(c['box']) if c['box'] else ', full frame'})")
    for v in i['video']: L.append(f"- Video: [{v}]({up}{VD}{v})")
    js=set(os.path.splitext(o['source'])[0]+'.json' for o in m['original'])
    for j in sorted(js):
        if os.path.exists(A+'/evidence/measurements/'+j): L.append(f"- Measurements: [{j}]({up}evidence/measurements/{j})")
    L+=["",f"![annotated]({up}evidence/screenshots/annotated/{m['annotated'][0]})",""]
    if i['scope']=='SHARED': L+=["> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.",""]
    return '\n'.join(L)
for i in ISSUES: W(f"issues/{i['id']}.md",issue_md(i))
L=["# Unverified observations (not filed as defects)","","These were noticed during the audit but could not be confirmed as defects, or may be intended behaviour. They are listed so nothing is silently dropped.",""]
for o in OBS:
    L+=[f"## {o['id']}: {o['title']}","",o['detail'],"","Evidence: "+", ".join(f"[{e}](../{ev_path(e)})" for e in o['evidence']),""]
L+=["## OBS-07: Two settings buttons measured at 2.13:1 contrast","","\"Use theme font\" and \"Use default\" (Settings › Appearance › Advanced, 12px) measure 2.13:1. They may be in a disabled state (opacity 0.64), which WCAG exempts, so this is not filed.","","Evidence: [MTX-Standard-1280x800-settings-appearance.json](../evidence/measurements/MTX-Standard-1280x800-settings-appearance.json)","",
    "## OBS-08: Agent settings container extends 17px beyond the viewport","","On Agent settings at every matrix size, a 1056px-wide div extends 17px past the right edge of the viewport. No horizontal scrollbar or visible clipping appeared (the scroll container clips it), so the impact is unknown.","","Evidence: [MTX-Standard-1280x800-agent-settings.json](../evidence/measurements/MTX-Standard-1280x800-agent-settings.json)","",
    "## OBS-09: aria-hidden applied while a descendant keeps focus","","Chromium logged \"Blocked aria-hidden on an element because its descendant retained focus\" once (11:00:37) during the popover/dialog tests. Which component triggered it was not isolated. It suggests an overlay sets aria-hidden on the app root before moving focus.","","Evidence: [console-log.jsonl](../technical/console-log.jsonl)",""]
W("issues/UNVERIFIED-OBSERVATIONS.md",'\n'.join(L))
# ---------- inventory
L=["# Screen inventory","",f"{len(SCREENS)} distinct screens/pages were opened and inspected in the running app. Overlays, popovers and dialogs are listed in interaction-coverage.md.","","| # | Screen | Route | Representative evidence | Coverage |","|---|---|---|---|---|"]
for k,(n,r,e,c) in enumerate(SCREENS): L.append(f"| {k+1} | {n} | `{r}` | [{e}](../{O}{e}) | {c} |")
W("inventory/screen-inventory.md",'\n'.join(L))
L=["# Interaction coverage","",f"{len(STATES)} distinct interaction states were exercised and captured.","","| # | Area | State | Evidence |","|---|---|---|---|"]
for k,(a,s,e) in enumerate(STATES): L.append(f"| {k+1} | {a} | {s} | [{e}](../{ev_path(e)}) |")
L+=["","Safety: no chat was deleted, archived, renamed or restored. No connector, plugin or account action was taken. Only two test prompts were sent (approved), with no tools. Edit mode was cancelled with Escape (message count verified unchanged in state.db). The native open panel was cancelled."]
W("inventory/interaction-coverage.md",'\n'.join(L))
mx=json.load(open(A+'/evidence/measurements/viewport-matrix-summary.json'))
L=["# Viewport matrix","",f"{NV} viewport configurations were tested, plus a 54-frame width sweep from 1526px down to 400px (video VID-ISSUE-001).","","| Profile | Requested | Actual (renderer) | Note | Evidence |","|---|---|---|---|---|"]
for p in VIEWPORTS: L.append("| "+" | ".join(p)+" |")
L+=["","## Matrix results (automated detector counts per screen)","","Each matrix profile was captured on 9 screens (63 captures). Counts come from `tools/audit.js` (see technical/cdp-observations.md). Low-contrast and tiny-text counts include content below the fold.","","| Profile | Screen | Findings | Screenshot | Data |","|---|---|---|---|---|"]
for r in mx:
    c=', '.join(f"{k} {v}" for k,v in sorted(r['counts'].items())) or '—'
    L.append(f"| {r['profile']} | {r['screen']} | {c} | [png](../{O}{r['file']}.png) | [json](../evidence/measurements/{r['file']}.json) |")
L+=["","## Breakpoints found","","- **< 640px**: global navigation and chat list collapse to width 0 with no replacement (ISSUE-001).","- **< 1024px**: chat list panel hidden; opens as a drawer only by clicking \"Chats\" (ISSUE-008).","- Settings content and Agent settings collapse to a single column correctly at compact widths (checked, not a defect).","- Maximum window height is 960px on this display, so Wide, Ultrawide and Tall heights were clamped (recorded honestly above)."]
W("inventory/viewport-matrix.md",'\n'.join(L))
L=["# Untested areas","","These areas were **not** inspected, or only partly. Nothing here is claimed as verified.","","| Area | Reason |","|---|---|"]+[f"| {a} | {b} |" for a,b in UNTESTED]
W("inventory/untested-areas.md",'\n'.join(L))
# ---------- technical
W("technical/application-environment.md",'\n'.join(["# Application environment",""]+[f"- **{k}**: {v}" for k,v in ENV.items()]+["","Restoration: after the audit the app was quit and relaunched normally (no debugging flags). `~/.hermes/ui-preferences.json` theme keys were verified identical to the pre-audit backup. The only data added is the approved test chat \"Reply with a H2 heading\" (2 prompts in session 1, 2 read-only prompts in session 2). Session 2 restoration details are in [session-2-restoration.md](session-2-restoration.md)."]))
W("technical/cdp-observations.md",open(os.path.dirname(__file__)+'/cdp.md').read())
W("technical/design-system-observations.md",open(os.path.dirname(__file__)+'/ds.md').read())
W("technical/platform-scope.md",'\n'.join(["# Platform scope","",
 "All visual verification was done on **macOS 27.2.1 only** (1× display). Windows and Linux were not run, and no claim is made about how they render.","",
 "| Scope | Meaning | Count | Issues |","|---|---|---|---|",
 f"| SHARED | Caused by renderer code (React/CSS/markdown) that is the same on all platforms. Expected everywhere, verified on macOS only. | {SCO['SHARED']} | "+', '.join(i['id'] for i in ISSUES if i['scope']=='SHARED')+" |",
 f"| MACOS | Depends on macOS behaviour: native menu bar, overlay scrollbars, full screen and traffic-light inset. | {SCO['MACOS']} | "+', '.join(i['id'] for i in ISSUES if i['scope']=='MACOS')+" |",
 "| WINDOWS | — (not tested) | 0 | — |","| LINUX | — (not tested) | 0 | — |","| UNKNOWN | — | 0 | — |","",
 "Notes on platform-sensitive items:","","- ISSUE-027 (no scroll affordance on code blocks) is MACOS because macOS hides overlay scrollbars. Windows and many Linux setups show classic scrollbars, which would partly fix it.",
 "- ISSUE-020: Windows and Linux use an in-window or no menu bar; the duplicate \"Toggle Full Screen\" comes from macOS's automatic menu item.",
 "- ISSUE-028: the 56px traffic-light inset is macOS-specific (titleBarStyle hiddenInset).",
 "- Font rendering, contrast and focus rings may look slightly different on Windows (ClearType/DirectWrite) and Linux (FreeType). Measured ratios come from CSS colours, so they should hold."]))
# ---------- REPORT / SUMMARY
def table(counter,order=None):
    keys=order or sorted(counter,key=lambda k:-counter[k]); return '\n'.join(["| Key | Count |","|---|---|"]+[f"| {k} | {counter.get(k,0)} |" for k in keys])
stats=dict(screens=len(SCREENS),states=len(STATES),viewports=NV,orig=len(raw_origs),orig_total=len(origs),ann=len(anns),cl=len(cls),vid=len(vids),meas=len(meas))
def top5():
    out=[]
    for t in TOP:
        i=[x for x in ISSUES if x['id']==t][0]; out.append(f"{len(out)+1}. **{i['id']} ({i['sev']}, {i['cat']})**: {i['title']}. {i['why']}")
    return '\n'.join(out)
R=["# Hermes Agent Desktop: Visual & UX Audit Report","",f"- App version: **{VERSION}**, Electron 44.10.2 / Chromium 152.0.7977.169",f"- Platform: {ENV['os']}; {ENV['display']}","- Method: the real installed app driven through Chrome DevTools Protocol plus native macOS automation (computer use). No source or binary was changed. Settings were changed only where the user approved it, and each was restored (Light mode; in session 2: classic interface, Advanced mode, theme, accent, text size and spacing).","- Date: 2026-12-03 (two passes: the initial audit, then a second pass on the previously untested areas)","",
   "## Executive summary","",
   f"I found **{len(ISSUES)} confirmed issues**: {SEV.get('P0',0)} P0, {SEV['P1']} P1, {SEV['P2']} P2, {SEV['P3']} P3. There are also {len(OBS)+3} unverified observations. Everything is backed by real screenshots of the running app ({stats['orig']} captures), {stats['ann']} annotated images, {stats['cl']} close-ups, {stats['vid']} videos and {stats['meas']} measurement files.","",
   "The most serious problems are about responsiveness and trust in content. Below 640px wide the app removes every navigation control, even though the window can shrink to 400px. Below 1024px the chat list disappears behind a hidden affordance. The markdown renderer also changes assistant text: a lone `*` becomes an unclosed italic and the character is dropped, which corrupts cron expressions.",
   "","The conversation view has several interaction defects. Clicking a truncated message enters edit mode, the jump pill covers content, tool labels are truncated at a fixed tiny width, and the model picker hides the model name.",
   "","The second pass (ISSUE-032 to ISSUE-048) found inconsistent attachment handling, four different empty-state designs, developer-facing text in the Voice menu and the update changelog, onboarding copy that contradicts Settings, and a theme grid that reorders when you pick a theme. ISSUE-031 (composer dimmed for ~5 s) was withdrawn after video re-tests could not reproduce a lasting dim (see OBS-15). New videos cover ISSUE-040, ISSUE-044 and ISSUE-047.","",
   "The rest is mostly consistency polish: three segmented-control styles, three dialog and button scales, inconsistent page headers, focus rings, menu sizes and naming. It also includes accessibility gaps (links indistinguishable from text, contrast failures in light mode, 10px text, sub-24px targets) and macOS menu-bar conventions.","",
   "## Totals","",f"### By severity\n\n{table(SEV,['P0','P1','P2','P3'])}","",f"### By category\n\n{table(CAT)}","",f"### By platform scope\n\n{table(SCO,['SHARED','MACOS','WINDOWS','LINUX','UNKNOWN'])}","",
   "## Coverage","",f"- Screens inspected: **{stats['screens']}** ([inventory](inventory/screen-inventory.md))",f"- Interaction states: **{stats['states']}** ([coverage](inventory/interaction-coverage.md))",f"- Viewport configurations: **{stats['viewports']}** + a 54-frame width sweep ([matrix](inventory/viewport-matrix.md))",f"- Original screenshots: **{stats['orig']}** captures (+{stats['orig_total']-stats['orig']} renamed per-issue copies `ISSUE-XXX-original*`)",f"- Annotated screenshots: **{stats['ann']}**; close-ups: **{stats['cl']}**; videos: **{stats['vid']}**; measurement files: **{stats['meas']}**","",
   "## Five most serious findings","",top5(),"",
   "## All issues","","| ID | Sev | Category | Scope | Title |","|---|---|---|---|---|"]+[f"| [{i['id']}](issues/{i['id']}.md) | {i['sev']} | {i['cat']} | {i['scope']} | {i['title']} |" for i in ISSUES]+[
   "","See also [unverified observations](issues/UNVERIFIED-OBSERVATIONS.md).","",
   "## Confirmed non-defects (checked, working as expected)","",
   "- Composer grows with content and caps at 288px with internal scroll; long unbroken strings wrap (CMP-01…05).","- Code blocks have working Copy buttons on hover (SEND-06).","- Light/Dark switching is instant, with no flash of unstyled content (VID-REF-theme-switch).","- Streaming renders progressively without layout jumps in the transcript itself (VID-REF-streaming-response).","- The Import agent native open panel is correctly centred over the window (NATIVE-import-agent-open-panel-fullscreen.jpg).","- Settings and Agent settings reflow to one column at compact widths.","- No document-level horizontal scrolling at any tested size (docScrollW == viewport width in all 63 matrix captures).","",
   "## Technical notes","","- [Application environment](technical/application-environment.md)","- [CDP observations & methodology](technical/cdp-observations.md)","- [Design-system observations](technical/design-system-observations.md)","- [Platform scope](technical/platform-scope.md)","- Console log captured during the session: [console-log.jsonl](technical/console-log.jsonl). It contains 102 font-preload warnings (Oswald and Mona Sans preloaded without a matching `crossorigin`, so they load twice), 1 aria-hidden/focus warning, and no JS exceptions or failed requests. Session 2 log: [console-log-session2.jsonl](technical/console-log-session2.jsonl).","- Privacy guard: every session-2 capture went through a redaction guard. Email addresses and the account owner's name are found via DOM rects and on-device OCR and blacked out before saving, and logs are text-scrubbed. See [redaction-log.txt](technical/redaction-log.txt). The guard deliberately over-redacts (e.g. a generic mail-provider host hint on the Email connector page).","",
   "## Untested areas","","See [untested-areas.md](inventory/untested-areas.md). After the second pass, what is still untested: the approval prompt UI, actual install / OAuth / update / purchase / uninstall actions, the microphone permission prompt (already granted), Quick Entry, memory graph / terminal / file browser / diff UI, OS-level offline, physical Retina and multi-monitor, and Windows/Linux.","",
   "## Remaining uncertainty","",
   "- SHARED issues are inferred to affect Windows and Linux but were verified on macOS only.","- No physical Retina display was available. 2× was checked only through CDP device-scale emulation (clean), not on real hardware.","- Wide, Ultrawide and Tall heights were clamped to 960px by the display. Behaviour at true 1050–1200px heights is extrapolated.","- Some measurements come from automated detectors (contrast, truncation, target size). Each filed instance was checked visually, but detector totals include below-the-fold content.","- Content-dependent issues (ISSUE-002, ISSUE-007) depend on specific message content. They were reproduced with real messages, not synthetic DOM.","- The user data seen (3 chats, 1 routine, 1 agent) is small, so behaviour with hundreds of chats or agents (list virtualisation, long names) was not tested."]
W("REPORT.md",'\n'.join(R))
SM=["# Summary: Hermes Agent Desktop visual & UX audit","",f"**Version {VERSION}** · macOS 27.2.1 · 1920×1080 @1× · audited 2026-12-03 against the real running app (CDP + native automation).","",
    f"**{len(ISSUES)} confirmed issues**: P0 {SEV.get('P0',0)} · P1 {SEV['P1']} · P2 {SEV['P2']} · P3 {SEV['P3']}  ·  SHARED {SCO['SHARED']} · MACOS {SCO['MACOS']}","",
    f"Coverage: {stats['screens']} screens · {stats['states']} interaction states · {stats['viewports']} viewport configurations + width sweep · {stats['orig']} original screenshots · {stats['ann']} annotated · {stats['cl']} close-ups · {stats['vid']} videos.","",
    "## Top five","",top5(),"","## Open the dashboard","","`index.html` in this folder (fully offline, relative paths). The full write-up is in `REPORT.md`."]
W("SUMMARY.md",'\n'.join(SM))
# ---------- dashboard data
D=dict(version=VERSION,env=ENV,stats=stats,sev=SEV,cat=CAT,scope=SCO,top=TOP,
  issues=[dict(i,ev=None,close=None,man=man[i['id']],
     meas_files=sorted(set(os.path.splitext(o['source'])[0]+'.json' for o in man[i['id']]['original'] if os.path.exists(A+'/evidence/measurements/'+os.path.splitext(o['source'])[0]+'.json')))) for i in ISSUES],
  obs=OBS,screens=SCREENS,states=[(a,s,ev_path(e)) for a,s,e in STATES],viewports=VIEWPORTS,matrix=mx,untested=UNTESTED,
  videos=sorted(vids))
tpl=open(os.path.dirname(__file__)+'/dashboard.html').read()
W("index.html",tpl.replace('/*__DATA__*/',json.dumps(D,ensure_ascii=False).replace('</','<\\/')))
print(json.dumps(stats),dict(SEV),dict(SCO),dict(CAT))
W("technical/session-2-restoration.md",'\n'.join(["# Session 2: changes made and how they were restored","",
"Every change below was approved by the user (\"Toggle and restore display settings\", \"A few more cheap sends\", \"Run onboarding again\", \"Voice\", \"First screen only, then cancel\").","",
"| Change | Restored how | Verified |","|---|---|---|",
"| Relaunched Hermes with `--remote-debugging-port=9222` (127.0.0.1) | Quit and relaunched normally via `open -a /Applications/Hermes.app` | No `remote-debugging` argument; nothing listening on 9222 |",
"| Redesigned interface off (classic) | Toggled back on in classic Settings | `data-shell=portal`. The app stored the default explicitly (`hermes.desktop.agentShell.v1: true`); the key was removed after quitting |",
"| Interface mode Advanced | Set back to Simple | `hermes.desktop.interfaceMode.v1 = simple` |",
"| Theme Classic Hermes, accent Violet | Mono + Blue re-selected | `data-hermes-theme=mono`; ui-preferences values identical to baseline |",
"| Text size Small/Large, Compact spacing | Default / Comfortable re-selected | ui-preferences values identical to baseline |",
"| Onboarding re-run (Finish setup, no choices changed) | After quitting: removed the added `onboarding.step: model` line from `~/.hermes/config.yaml` and the added `hermes-onboarding-skipped-v1` key from `~/.hermes/ui-preferences.json` | config.yaml SHA-1 back to the baseline `e2ddb9ad…`; ui-preferences `values` identical to baseline (only the internal revision counter differs) |",
"| Test image dropped into the composer | Removed `~/Library/Application Support/Hermes/composer-images/test-image_6ee86d.png` (byte-identical to the test file) and the empty folder created at the same moment | Folder absent after relaunch |",
"| Two read-only chat prompts in the test chat (read Info.plist; `rm` of a file that did not exist) | Left in the test chat \"Reply with a H2 heading\" (approved test data) | Nothing written or deleted; the rm target never existed |",
"| Voice conversation started (mic already permitted) | Ended within seconds via End | No message sent |",
"| Update check, What's new, Install-from-Git dialog, Notion connect sheet, Updates filter | Closed / cancelled / filter cleared | No update, install, connection or purchase performed |","",
"Not restored, by design: `~/.hermes/auth.json` changed at 13:15:53, after the app had quit, only in the Nous token refresh/expiry fields. The background gateway refreshed the login token routinely, and rolling it back would break sign-in. `secure-token-storage.json` and `honcho.json` are unchanged (SHA-1 compared, contents never read). Cache and state files (`channel_directory.json`, `gateway_state.json`, `provider_models_cache.json`) are rewritten by the app itself.","",
"## Video recording pass (approved separately)","","Hermes was relaunched with the debug port again to record ISSUE-040, ISSUE-044, ISSUE-047 and the OBS-15 re-tests. Frames are real CDP screenshots (~11–28 fps), each passed through the privacy guard before encoding, with an independent OCR check on every 4th frame (308 frames, 0 hits). Changes during recording were undone the same way as above: theme set back to Mono in the clip itself; onboarding's `onboarding.step` line and `hermes-onboarding-skipped-v1` key removed after quitting; the test draft cleared. One more read-only prompt (\"Reply with just the word OK\") was sent in the test chat for the ISSUE-047 clip. Hermes was then relaunched normally.","",
"Credential files were never copied into the audit folder. Three were briefly copied to a private scratch backup and securely deleted at once; only their hashes were kept."]))
