import re,os,json,glob,urllib.parse
os.chdir(os.path.expanduser('~/Desktop/Hermes-Desktop-Visual-Audit'))
bad=[];n=0
for md in glob.glob('**/*.md',recursive=True):
    for m in re.finditer(r'\]\(([^)]+)\)',open(md).read()):
        u=m.group(1).split('#')[0]
        if not u or u.startswith('http'): continue
        n+=1
        target=os.path.normpath(os.path.join(os.path.dirname(md),urllib.parse.unquote(u)))
        if not os.path.exists(target): bad.append((md,u))
h=open('index.html').read(); D=json.loads(re.search(r'const D=(\{.*?\});\n',h,re.S).group(1)); P=[]
for i in D['issues']:
    m=i['man'];P+=['evidence/screenshots/original/'+o['file'] for o in m['original']]+['evidence/screenshots/annotated/'+a for a in m['annotated']]+['evidence/screenshots/closeups/'+c['file'] for c in m['closeup']]+['evidence/videos/'+v for v in i['video']]+['issues/'+i['id']+'.md']+['evidence/measurements/'+x for x in i['meas_files']]
P+=['evidence/screenshots/original/'+s[2] for s in D['screens']]+[s[2] for s in D['states']]+['evidence/screenshots/original/'+r['file']+'.png' for r in D['matrix']]+['evidence/videos/'+v for v in D['videos']]
for o in D['obs']: P+=[('evidence/videos/' if e.endswith('.mp4') else 'evidence/screenshots/original/')+e for e in o['evidence']]
P+=re.findall(r"\['((?:REPORT|SUMMARY)\.md|(?:issues|inventory|technical)/[^']+)'",h)
for p in P:
    n+=1
    if not os.path.exists(p): bad.append(('index.html',p))
out=f'Link check: {n} relative links checked in all .md files and index.html; {len(bad)} broken.\n{bad}\nDashboard render check: see technical/revalidation/dashboard-live-check.json for the current build and technical/dashboard-check.txt for the earlier audit.\n'
open('technical/link-check.txt','w').write(out); print(out)
