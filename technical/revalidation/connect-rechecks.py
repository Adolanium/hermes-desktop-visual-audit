"""Link build-specific findings from the original inventory, issue pages and ledger."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[2]
t=root/'technical/revalidation'
verdict=json.loads((t/'live-verdicts.json').read_text())
ann=json.loads((t/'annotated-rechecks.json').read_text())
manifest_path=root/'evidence/manifest.json'
manifest=json.loads(manifest_path.read_text())
inventory={'screen-inventory':'current-screens','interaction-coverage':'current-interactions','viewport-matrix':'current-viewports','untested-areas':'current-limitations'}
def intro(path,line):
    s=path.read_text()
    if line not in s:
        head,body=s.split('\n',1)
        path.write_text(head+'\n\n'+line+'\n'+body)
for name, target in inventory.items():
    intro(root/f'inventory/{name}.md',f'**Build 0.23.6+1294** · [Open the current record]({target}.md). The original inventory below covers build 0.23.6+1219.')
for name,target,label in [('application-environment','revalidation/environment.md','Later-build environment'),('cdp-observations','revalidation/environment.md','Later-build CDP and native inspection'),('design-system-observations','../REPORT.md','Later-build measurements and findings'),('platform-scope','../SUMMARY.md','Later-build scope totals')]:
    intro(root/f'technical/{name}.md',f'**Build 0.23.6+1294** · [{label}]({target}). The observations below cover build 0.23.6+1219.')
remaining=json.loads((t/'remaining-results.json').read_text())
ledger=root/'inventory/existing-issue-validation.md'
s=ledger.read_text()
for n,(status,reason,sources) in verdict.items():
    issue=f'ISSUE-{int(n):03}'
    p=root/f'issues/{issue}.md'
    lines=['## Recheck on 0.23.6+1294','',f'**{status}** · {reason}','']
    references=[]
    if issue in ann:
        a=ann[issue]
        references.append(f"[Annotated recheck](../evidence/screenshots/annotated/{a['file']})")
        manifest[issue]['recheck']=a
        item=f'| [{issue}](../issues/{issue}.md) | {status} | '
        s=s.replace(item,item+references[0]+' · ',1) if (item+references[0]) not in s else s
    for source in sources:
        references.append(f'[{source}](../evidence/screenshots/original/R3-{source}.png)')
        if (root/f'evidence/measurements/revalidation/{source}.json').is_file():
            references.append(f'[{source} measurements](../evidence/measurements/revalidation/{source}.json)')
    if n in remaining:
        item=remaining[n]
        if item.get('video'):
            references.append(f"[Current recording](../evidence/videos/{item['video']})")
        references.extend(f'[{label}](../{path})' for label,path in item['receipts'])
        references.append('[Six-issue follow-up](../inventory/remaining-issue-validation.md)')
    if n=='44':
        references.append('[Current theme-switch recording](../evidence/videos/ISSUE-044-mode-reproduction.mp4)')
    if n=='20':
        references.append('[Native menu trees](../evidence/measurements/revalidation/native-menu-trees.json)')
    references.append('[Validation ledger](../inventory/existing-issue-validation.md)')
    lines+=[' · '.join(references),'','## Filed on 0.23.6+1219','']
    original=p.read_text()
    head, body=original.split('\n',1)
    if '## Filed on 0.23.6+1219\n' in body:
        body=body.split('## Filed on 0.23.6+1219\n',1)[1]
    p.write_text(head+'\n\n'+'\n'.join(lines)+'\n'+body.lstrip('\n'))
ledger.write_text(s)
manifest_path.write_text(json.dumps(manifest,indent=2)+'\n')
