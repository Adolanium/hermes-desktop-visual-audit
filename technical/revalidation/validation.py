from pathlib import Path
import json,re,collections
p=Path(__file__).resolve().parents[2]
data=json.loads(re.search(r'const D=(\{.*?\});\n',(p/'index.html').read_text(),re.S)[1])
arch=json.loads((p/'technical/revalidation/archive-integrity.json').read_text())
notes={
1:'The 400 px screenshot and width-sweep video show the loss of the navigation rail.',
2:'The quoted raw schedule has five fields and three asterisks. The rendered example has four fields and two asterisks. The issue report and dashboard now correct the earlier asterisk count.',
3:'The clip records the transition from a clamped bubble to an editable field.',
4:'The chevron marks the edge of the first card. The empty column is visible. Whether the entire panel should act as a card is a design decision.',
5:'The truncation is visible within a card that has unused width.',
6:'The screenshot supports truncation of the selected model name in the picker.',
7:'The transcript overlap is visible in stills and the resize video.',
8:'The screenshots support disappearance of the chat list. Screen-reader and keyboard recovery require a separate test.',
9:'Compact-width screenshots show the two-column cards and truncated item descriptions.',
10:'The prior capture identifies a body-colored link. A screenshot alone cannot establish the hover styling.',
11:'The capture marks the fixed content boundary and blank upper band. Separate padding from the ordinary clipping at a scroll boundary.',
12:'Three variants are visible on the same screen. Their visual consistency is a design judgment.',
13:'The comparison uses controls from three different create flows. The height differences can be compared directly.',
14:'The capped palette leaves visible room below the list. Its maximum height alone does not establish a keyboard-access problem.',
15:'The earlier palette screenshot and navigation labels support the naming discrepancy.',
16:'The capture shows explanatory copy above the pet picker without a visible section title.',
17:'The earlier comparison uses two ways of opening the same chat actions.',
18:'Review ratios per text/background pair and control state. Small type by itself does not establish a contrast failure.',
19:'A focus outline is visible. Prior notes distinguish its styling from the tab order.',
20:'Archived native-menu captures are the evidence for menu contents. Renderer captures do not cover native menus.',
21:'A 68 × 24 px Connect button meets the stated 24 × 24 threshold. Smaller targets need a spacing and hit-area assessment before any WCAG failure claim.',
22:'The page-header comparison spans unrelated destinations. CTA color alone does not establish a defect.',
23:'The archived field visibly clips the long accelerator string.',
24:'The prior measurements identify two independently scrolling lists. A nested scroller alone does not establish scroll trapping.',
25:'The H2/body size difference is measurable. The claimed legibility impact is a design assessment.',
26:'The configuration language overlaps ISSUE-041. Count menu placement here and semantics under ISSUE-041.',
27:'The code block has horizontal overflow. Scrollbar visibility can depend on macOS scrollbar settings and input device.',
28:'Full-screen behavior has native and renderer evidence from the prior pass.',
29:'The earlier captures show equivalent controls at two levels of Appearance.',
30:'The two screenshots describe different window sizes and caret visibility. There is no dedicated video linked to this issue.',
32:'The low-contrast app tiles are visible in the archived dark-theme screenshots.',
33:'The tooltip can be read in the image. The accessible name and action target depend on the earlier semantic inspection.',
34:'The earlier skill screenshot and measurements compare the heading and paragraph sizes.',
35:'Two independent symptoms share this ID. Repetition in the displayed skill text may also depend on the skill content.',
36:'The prior test used synthetic drops. Native Finder drag-over behavior is still a separate question.',
37:'The earlier captures show empty states. Focus indicators should be tested separately for pointer and keyboard focus.',
38:'The captured 960 × 620 window exceeds the nominal quarter height. A single-window capture does not demonstrate overlap with a second tiled app.',
39:'The expanded output box and visible line prefixes can be checked against the captured read-only tool result.',
40:'The video records Escape and the transition between onboarding steps.',
41:'The extra menu item is distinct from the copied wording in ISSUE-026. Focusability needs a keyboard or accessibility-tree check.',
42:'Separate the release-note copy from the stacking order of the update toast.',
43:'Card widths are directly comparable. The toast is shared with ISSUE-042.',
44:'An archived video records the theme selection and resulting reorder.',
45:'The preview and applied accent differ. The separate accent setting matters when interpreting the result.',
46:'The crop shows a clipped title in the Advanced tab strip.',
47:'The archived clip documents a send with the transcript scrolled up. Reopening and sending are separate reproduction steps.',
48:'The classic Settings screenshot shows ellipses on sidebar labels.'
}
fresh_path=p/'technical/revalidation/live-verdicts.json'
fresh=json.loads(fresh_path.read_text()) if fresh_path.exists() else {}
rows=[]
for i in data['issues']:
 id=i['id'];n=int(id[6:])
 if id not in arch:continue
 f=fresh.get(str(n),['Archive only','No live retest recorded.',[]])
 ev=' · '.join('['+e+'](../evidence/screenshots/original/R3-'+e+'.png)' for e in f[2])
 rows.append(f"| [{id}](../issues/{id}.md) | {f[0]} | {f[1]} {ev} | {notes[n]} |")
counts=collections.Counter(fresh.get(str(int(i[6:])),['Archive only'])[0] for i in arch)
(p/'inventory/existing-issue-validation.md').write_text('\n'.join([
'# Validation of the 47 previously filed issues','',
'The earlier report covers 0.23.6+1219. The installed bundle was rebuilt at 19:06 Jerusalem time on 3 December 2026 from commit a789234d31af. The earlier dashboard was last written at 14:02. ISSUE-031 was withdrawn before this pass and retains its original ID in the observations.','',
'Each row distinguishes the status on the later build from evidence collected in the earlier sessions. '+', '.join(f'{n} {label.lower()}' for label,n in counts.items())+'.','',
'The 47 issue files and their evidence sets are present. All 75 issue-labeled originals match the source screenshots byte for byte. All 75 annotations and 29 crops decode. All 11 archived videos have a decodable midpoint frame. The original local dashboard opened all 47 details and decoded all 179 images in those views. Search, P1 filtering, screenshot comparison and zoom worked.','',
'| Finding | Later build | Recheck and fresh evidence | Qualification on earlier evidence |','|---|---|---|---|',*rows,'']))
