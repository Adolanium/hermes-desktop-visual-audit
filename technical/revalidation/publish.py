from pathlib import Path
from collections import Counter
import json,re,html,shutil
p=Path(__file__).resolve().parents[2];t=p/'technical/revalidation'
src=p/'audit-1219.html'
if not src.exists():shutil.copyfile(p/'index.html',src)
base=src.read_text();D=json.loads(re.search(r'const D=(\{.*?\});\n',base,re.S)[1])
hist=D['issues'];verdict=json.loads((t/'live-verdicts.json').read_text());new=json.loads((t/'new-dashboard-records.json').read_text());cov=json.loads((t/'current-coverage.json').read_text());status=Counter(v[0] for v in verdict.values())
for i in hist:
 n=str(int(i['id'][6:]));state,reason,ev=verdict[n];i.update(status=state,recheck=reason,fresh=ev,version='0.23.6+1219')
annotated=json.loads((t/'annotated-rechecks.json').read_text())
for i in hist:
 if i['id'] in annotated:i['currentAnnotation']=annotated[i['id']]
for i in hist:
 if i['id']=='ISSUE-044':i['currentVideo']='ISSUE-044-mode-reproduction.mp4'
remaining=json.loads((t/'remaining-results.json').read_text())
for issue in hist:
 item=remaining.get(str(int(issue['id'][6:])))
 if item:
  issue['currentReceipts']=item['receipts']
  if item.get('video'):issue['currentVideo']=item['video']
current_videos=[v for i in new for v in i['video']]+[i['currentVideo'] for i in hist if i.get('currentVideo')]
current_videos=list(dict.fromkeys(current_videos+['ISSUE-036-file-drop-recheck.mp4']))
confirmed=new+[i for i in hist if i['status']=='Reproduced']
def counter(items,k):return dict(Counter(i[k] for i in items))
allissues=new+hist
st=dict(screens=len(cov['screens']),states=len(cov['states']),viewports=len(cov['viewports']),orig=len(list((p/'evidence/screenshots/original').glob('R3-*'))),ann=sum(len(i['man']['annotated']) for i in new)+len(annotated),cl=sum(len(i['man']['closeup']) for i in new),vid=len(current_videos),meas=len(list((p/'evidence/measurements/revalidation').glob('*.json'))))
unc=[['Appearance modes','The installed app stayed in Mono Dark with Blue accent when the renderer received a light system preference. The Light, Classic and Advanced settings were not switched on this build. Earlier captures of those modes are in the archived report.'],['Live generation and approvals','No paid chat send, new stream, voice call, live subagent or approval prompt was initiated. Stored messages and tool results supplied conversation coverage.'],['Settings and external effects','No install, purchase, provider save, OAuth completion, update, destructive maintenance or onboarding completion was exercised.'],['Attachments and review','URL and snippet dialogs, a native file picker, file tree and Markdown preview were inspected. A native file drop and a populated code-review/diff screen were not exercised.'],['Native and hardware coverage','Quick Entry did not produce a Hermes window with its configured shortcut. Native menus and quarter tiling were inspected. No second display, physical HiDPI, Windows or Linux run.'],['Platform and instrumentation','SHARED is an inference from the renderer implementation visible through CDP. Event observation was sampled. No continuous full-session network or console assertion is made.']]
if (t/'current-limitations.json').exists():unc=json.loads((t/'current-limitations.json').read_text())
D.update(version='0.23.6+1294',env={'build':'a789234d31af · installed 3 Dec 2026 at 19:06 Jerusalem time','runtime':'Electron 44.10.2 / Chromium 152.0.7977.169','os':'macOS 27.2.1 (26B131) · Apple M4','display':'1920 × 1080 @ 1× · 120 Hz','theme':'Mono Light and Dark · Classic Hermes · Blue and Green · Classic and redesigned shells · Simple and Advanced','method':'Loopback CDP, macOS Accessibility and native window capture'},issues=allissues,top=['ISSUE-049','ISSUE-002','ISSUE-001','ISSUE-052','ISSUE-056'],stats=st,sev=counter(confirmed,'sev'),cat=counter(confirmed,'cat'),scope=counter(confirmed,'scope'),untested=unc,videos=current_videos,**cov)
D['currentCount']=len(confirmed);D['newCount']=len(new)
topTitles={i['id']:i['title'] for i in allissues}
topTitles.update({'ISSUE-001':'Chats loses its primary navigation at the supported 400 px minimum width','ISSUE-002':'A completed reply drops an asterisk from a cron schedule and italicizes the rest of the paragraph'})
D['currentTopTitles']={key:topTitles[key] for key in D['top']}
statsline=f"{status['Reproduced']} reproduced at least one filed defect. The native full-screen command now appears once, and the live release notes use different wording from the earlier feed."
summary=f"The live passes on build 0.23.6+1294 confirmed {len(confirmed)} issues, including {len(new)} newly filed findings. Of the 47 earlier reports, {statsline}"
template=(p/'technical/tooling/dashboard.html').read_text()
template=template.replace('<h1>Visual & UX audit: Hermes Agent Desktop</h1>','<h1>Hermes Desktop visual and UX audit</h1>')
# Use the follow-up's finding rows so the homepage and report list the same cases.
followup = (p/'inventory/code-review-audit.md').read_text()
review_ids = re.findall(r'^\| \[\d+ · [^]]+\]\(\.\./issues/(ISSUE-\d+)\.md\)', followup, re.M)
issues_by_id = {issue['id']: issue for issue in allissues}
review_rows = []
for issue_id in review_ids:
    issue = issues_by_id[issue_id]
    severity = html.escape(issue['sev'])
    title = html.escape(issue['title'])
    review_rows.append(f'<li><span class="sev {severity}">{severity}</span><a href="#{issue_id}">{title}</a></li>')
if not review_rows:
    raise ValueError('The code-review follow-up has no issue links')
latest = ('<h3 id="review-latest">Latest findings from code review and approvals</h3>'
          '<ul class="card latest-findings" aria-labelledby="review-latest">'
          + ''.join(review_rows) + '</ul>')
summary_card = '<div class="card" style="padding:16px 18px" id="exec"></div>'
template = template.replace(summary_card, summary_card + latest)
template = template.replace('</style>', """
.latest-findings{list-style:none;margin:0;padding:5px 16px}
.latest-findings li{display:flex;align-items:baseline;gap:10px;padding:7px 0}
.latest-findings li+li{border-top:1px solid var(--line)}
.latest-findings a{font-weight:600;min-width:0}
.latest-findings .sev{flex:none}
</style>""")
a=template.index("$('#lede').innerHTML=");b=template.index('function bars',a)
template=template[:a]+"""$('#lede').textContent='Installed macOS build '+D.version+' · 3 December 2026 · compared with 0.23.6+1219';
const tot=D.issues.length;
const K=[[D.currentCount,'Current confirmed'],[D.newCount,'New findings'],[D.sev.P1||0,'P1 issues'],[st.screens,'Screens inspected'],[st.states,'Interaction states'],[st.viewports,'Viewport sizes'],[st.orig,'New captures'],[st.ann,'New annotations'],[st.vid,'New videos']];
$('#kpis').innerHTML=K.map(([n,l])=>`<div class="card kpi"><b>${n}</b><span>${l}</span></div>`).join('');
$('#exec').innerHTML=`<p>"""+html.escape(summary)+"""</p><p>In the latest pass, Review hid files in an untracked folder until staging, and Last turn displayed an edit made before a reply-only turn. The approval transcript labeled a rejected command “Ran.”</p><p><a href="inventory/code-review-audit.md">Code review, diffs and local interactions</a> · <a href="inventory/remaining-issue-validation.md">Six remaining reports and evidence</a> · <a href="inventory/appearance-mode-audit.md">Light, Classic and Advanced retest</a> · <a href="inventory/existing-issue-validation.md">47-issue validation ledger</a> · <a href="audit-1219.html">Earlier build dashboard</a> · <a href="REPORT.md">Full report</a></p>`;
"""+template[b:]
template=template.replace('${esc(i.title)}</li>', '${esc(D.currentTopTitles[id]||i.title)}</li>')
template=template.replace('<section id="issues"><h2>Issue browser</h2>','<section id="issues"><h2>Issue browser</h2><p class="cap">Browse both builds. “New” and “Reproduced” contribute to the current-build severity, category and platform totals above.</p>')
template=template.replace('<div class="chips" id="sevChips"', '<select id="statusSel" aria-label="Validation status"><option value="">All findings</option><option>New</option><option>Reproduced</option><option>Partially reproduced</option><option>Different state</option><option>Archive only</option></select><div class="chips" id="sevChips"')
template=template.replace("let visible=[];","$('#statusSel').onchange=()=>render();\nlet visible=[];")
template=template.replace('D.issues.filter(i=>(!F.sev.size','D.issues.filter(i=>(!$(\'#statusSel\').value||i.status===$(\'#statusSel\').value)&&(!F.sev.size')
template=template.replace('${s} · ${D.sev[s]||0}','${s}')
template=template.replace('Object.keys(D.cat).sort()','[...new Set(D.issues.map(i=>i.cat))].sort()').replace('Object.keys(D.scope).forEach','[...new Set(D.issues.map(i=>i.scope))].forEach')
template=template.replace('<div class="t">${esc(i.title)}</div>','<div class="t">${esc(i.title)}</div><div class="cap">${esc(i.status)}</div>')
template=template.replace("['App version',D.version]","['Evidence build',i.version],['Current status',i.status]")
template=template.replace('<h3>Description</h3><p>${esc(i.desc)}</p>',"""<h3>Current-build result</h3><p>${esc(i.recheck||i.desc)}</p>${i.fresh?.length?`<div class="links">${i.fresh.map(n=>`<a href="${ORIG}R3-${n}.png">${esc(n)}</a>`).join('')}</div>`:''}${i.currentAnnotation?`<figure><div class="cmp"><img src="${ANN+i.currentAnnotation.file}" alt="Current build annotation" data-z></div><figcaption>Build 0.23.6+1294 · ${esc(i.currentAnnotation.caption)}</figcaption></figure>`:''}${i.currentVideo?`<figure><video controls preload="metadata" src="${VID+i.currentVideo}"></video><figcaption>Recording on build 0.23.6+1294</figcaption></figure>`:''}${i.currentReceipts?.length?`<div class="links">${i.currentReceipts.map(([label,path])=>`<a href="${esc(path)}">${esc(label)}</a>`).join('')}</div>`:''}<h3>Filed description</h3><p>${esc(i.desc)}</p>""")
template=template.replace('Heights above 960 were clamped by the display.','Requested window heights could be constrained by the desktop work area. Native full screen reached 1920 × 1080.')
template=template.replace('<h2>Unverified observations</h2>','<h2>Earlier-build observations</h2>')
template=template.replace("const docs=[[","const docs=[['inventory/existing-issue-validation.md','Current validation ledger'],['inventory/current-screens.md','Current screens'],['inventory/current-interactions.md','Current interaction states'],['inventory/current-viewports.md','Current viewports'],['technical/revalidation/environment.md','Current environment'],['technical/revalidation/restoration.md','Restoration'],['audit-1219.html','Earlier dashboard'],[")
template=template.replace('v.map(x=>`<td>${esc(x)}</td>`)','v.map((x,i)=>i===4?`<td><a href="${ORIG+esc(x)}">${esc(x)}</a></td>`:`<td>${esc(x)}</td>`)')
template=template.replace('overflow findings (truncated + clipped + beyond-viewport) per screen','geometry flags (clipped or beyond the viewport) per screen. Flags are leads and can include intentionally clipped content')
template=template.replace("['inventory/screen-inventory.md','Screen inventory']","['inventory/screen-inventory.md','Earlier screen inventory']")
(p/'index.html').write_text(template.replace('/*__DATA__*/',json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')))
sev=D['sev'];fmt=lambda d: ' · '.join(f'{k} {v}' for k,v in d.items())
links='[Code review and diff findings](inventory/code-review-audit.md) · [Six-issue follow-up](inventory/remaining-issue-validation.md) · [Appearance-mode findings](inventory/appearance-mode-audit.md) · [Dashboard](index.html) · [Validation ledger](inventory/existing-issue-validation.md) · [Screens](inventory/current-screens.md) · [Interaction states](inventory/current-interactions.md) · [Viewports](inventory/current-viewports.md)'
metrics=f"**{st['screens']} screens · {st['states']} interaction states · {st['viewports']} screenshot-documented viewport sizes · {st['orig']} original captures · {st['ann']} annotated images · {st['cl']} issue close-ups · {st['vid']} videos**."
overall={'orig':len([f for f in (p/'evidence/screenshots/original').iterdir() if f.suffix.lower() in ('.jpg','.png') and not f.name.startswith('ISSUE-')]),'ann':len(list((p/'evidence/screenshots/annotated').glob('*.png'))),'vid':len(list((p/'evidence/videos').glob('*.mp4')))}
head=['# Hermes Desktop visual and UX audit','',f'**Build 0.23.6+1294 · macOS 27.2.1 · 3 December 2026**','',summary,'',links,'','## Current findings','',f"**Severity** · P0 {sev.get('P0',0)} · P1 {sev.get('P1',0)} · P2 {sev.get('P2',0)} · P3 {sev.get('P3',0)}",'',f"**Category** · {fmt(D['cat'])}",'',f"**Platform scope** · {fmt(D['scope'])}. Windows and Linux were not visually tested.",'','## Five highest-priority examples','']
head += [f"{j}. [{id}](issues/{id}.md) · {html.escape(topTitles[id])}" for j,id in enumerate(D['top'],1)]
head+=['','## Coverage and evidence','',metrics,'',f"The current annotations include {len(annotated)} later-build reproductions and {sum(len(i['man']['annotated']) for i in new)} images for {len(new)} newly filed findings. The complete two-build package now contains {overall['orig']} source captures, {overall['ann']} annotations and {overall['vid']} MP4 files. Original capture counts exclude issue-named copies and recording frames. The viewport count excludes intermediate video-only sweep sizes.",'']
for name in ('REPORT.md','SUMMARY.md'):
 orig=p/name;arch=p/(name[:-3]+'-1219.md')
 if not arch.exists():shutil.copyfile(orig,arch)
(p/'SUMMARY.md').write_text('\n'.join(head+['[Current limitations](inventory/current-limitations.md) · [Earlier summary](SUMMARY-1219.md)'])+'\n')
table=['| Finding | Severity | Screen | Measured failure |','|---|---|---|---|']+[f"| [{i['id']}](issues/{i['id']}.md) | {i['sev']} | {i['screen']} | {i['act']} |" for i in new]
report=head+['## Code review and diff follow-up','','Seven new findings cover file navigation, change markers, untracked folders, layout, denied-command wording, turn attribution and missing hunk ranges. Quick Entry, a live subagent, approval and gateway recovery were also exercised. [Full results and evidence](inventory/code-review-audit.md)','','## Six earlier rechecks','','Native menus, Finder file drops, onboarding, both update screens and sending from a reopened chat were exercised. Every report retained a reproducible defect. The native full-screen duplication and earlier release-note prefixes did not recur. [Results, controls and restoration](inventory/remaining-issue-validation.md)','','## Light, Classic and Advanced follow-up','','The mode-specific pass added four P2 reports. Classic Settings exposes three unnamed configuration controls and lets keyboard focus move behind its backdrop. The Classic status bar clips its build indicator at minimum width, and Memory Graph date labels have low visible contrast in both appearances. Eight earlier findings reproduced. [Mode report and evidence](inventory/appearance-mode-audit.md)','','## New findings','',*table,'','## Validation and interpretation','','All 47 prior reports received an evidence check and an individual later-build disposition. The 75 original aliases matched their source files. The 11 earlier videos decoded. The later-build ledger corrects the field/asterisk count in ISSUE-002 and the target-size example in ISSUE-021. ISSUE-031 remains withdrawn.','','Observed dimensions are CSS pixels at 1× unless marked otherwise. Resizing used the installed Electron BrowserWindow. macOS AX confirmed full-screen state and triggered quarter tiling. DOM geometry and genuine renderer captures were compared for each new finding. For the chart, the adjacent bars’ own date titles establish the missing calendar interval. For Memory Graph, a full keyboard cycle and the AX tree corroborate the hover screenshot.','','[47-row validation ledger](inventory/existing-issue-validation.md) · [Current environment](technical/revalidation/environment.md) · [Restoration](technical/revalidation/restoration.md)','','## Untested and partial coverage','']+[f'- **{a}** · {b}' for a,b in unc]+['','## Earlier audit','','[Earlier full report](REPORT-1219.md) · [Earlier dashboard](audit-1219.html)','','[Package verification](technical/revalidation/package-verification.md)']
(p/'REPORT.md').write_text('\n'.join(report)+'\n')
(p/'inventory/current-limitations.md').write_text('# Untested and partial coverage · 0.23.6+1294\n\n'+'\n'.join(f'- **{a}** · {b}' for a,b in unc)+'\n')
(t/'counts.json').write_text(json.dumps(dict(current=len(confirmed),new=len(new),currentSeverity=D['sev'],currentCategory=D['cat'],currentScope=D['scope'],newSeverity=counter(new,'sev'),newCategory=counter(new,'cat'),legacyStatus=status,coverage=st,wholePackage=overall),indent=2));print((t/'counts.json').read_text())
