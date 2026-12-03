from pathlib import Path
import json,collections
root=Path(__file__).resolve().parents[2];t=root/'technical/revalidation';o=root/'evidence/screenshots/original';m=root/'evidence/measurements/revalidation'
screens_text="""baseline|Chats · empty composer|Primary navigation, conversation list and composer
test-chat|Conversation · existing audit chat|History, message actions, transcript, code, tables and panels
agents|Agents directory|Inspected the default agent card and creation controls
agent-settings|Agent profile · Overview|Opened profile and checked cards and actions
agent-history|Agent profile · History|Opened History and inspected search, rows and actions
agent-settings-tab|Agent settings · General|Inspected identity and files controls
profile-instructions|Agent settings · Instructions|Viewed the instructions editor
profile-model-settled|Agent settings · Model|Inspected loaded model and fallback fields
profile-chat-options|Agent settings · Chat|Inspected response controls
profile-memory-options|Agent settings · Memory & Context|Viewed memory options
profile-voice-options|Agent settings · Voice|Viewed input and output controls
profile-tools|Agent settings · Tools|Inspected tool list, search and switch layout
profile-skills|Agent settings · Skills|Inspected catalog links and installed list
profile-plugins|Agent settings · Plugins|Inspected installed list and status
profile-messaging|Agent settings · Messaging|Inspected channels entry point
profile-routines|Agent settings · Routines|Inspected existing schedule row
profile-safety|Agent settings · Safety & Approvals|Inspected available approval modes
profile-workspace|Agent settings · Workspace|Inspected working-directory and execution-mode controls
profile-runtime|Agent settings · Runtime & Limits|Inspected execution and limit controls
connections|Connections · Apps|Catalog, filters, search, cards and Add MCP
messaging|Connections · Messaging|Inspected Telegram setup and the platform list
plugins|Plugins & skills · Plugins|Inspected catalog, detail and search
skills|Plugins & skills · Skills|Inspected selected skill and scrolled its documentation
library|Library · All|Inspected the populated links table
library-links|Library · Links|Opened View all and inspected the populated table
library-images|Library · Images|Selected tab and inspected empty category
library-files|Library · Files|Selected tab and inspected empty category
routines|Routines|Inspected the paused routine and creation sheet
routine-detail|Routine detail|Opened schedule details and expanded instruction text
appearance|Settings · Appearance|Inspected basic controls and expanded Advanced
billing|Settings · Account & Plan|Viewed plan, credit and payment UI
notifications-settings|Settings · Notifications|Inspected notification and sound controls
shortcuts|Settings · Keyboard Shortcuts|Inspected shortcut groups
machines|Settings · Machines|Inspected connection modes and saved-machine controls
history|Settings · Chats & History|Inspected archive and new-chat configuration
archive-list|Settings · Archived chats|Opened archive list
about|Settings · About & Updates|Verified version and inspected maintenance controls
advanced-settings|Settings · Desktop & startup|Inspected awake, shortcut and startup settings
spawn-tree|Spawn tree|Opened from the palette and inspected empty activity
memory-graph|Memory Graph|Timeline, hover labels, keyboard traversal and import/export dialog
usage|Command Center · Usage|Inspected date range, chart and category summaries
center-system|Command Center · System|Inspected the log viewer and filters
center-maintenance|Command Center · Maintenance|Inspected diagnostic and memory sections
center-chats|Command Center · Chats|Inspected filtering and chat actions
terminal-workspace|Integrated terminal|Opened, inspected native shell prompt and tested split widths
browser-empty|Integrated browser|Dismissed import prompt and inspected address and navigation controls
file-tree-audit-folder|Workspace file browser|Expanded Desktop and the audit folder
file-open-result|Workspace file preview|Double-clicked the audit summary and inspected the rendered Markdown"""
states_text="""baseline|Composer|Empty, disabled Send
draft-single|Composer|Single-line unsent draft
draft-multiline|Composer|34 additional lines of pasted text
draft-resize|Composer|Focused multiline draft after native resize
model-menu|Composer|Model picker with current selection and search
effort-menu|Composer|Thinking effort menu
approval-menu|Composer|Approval mode menu
context-menu|Composer|Add context menu
attach-url|Composer|URL attachment dialog
prompt-snippets|Composer|Prompt snippets picker
voice-roles|Composer|Disabled GPT-Live and explanation row
chat-filters|Chats|Sort and status filters
chat-search|Chats|Inline sidebar search
group-create|Chats|New group dialog
chat-dots-menu|Chats|Row actions via ellipsis
chat-right-click|Chats|Row actions via secondary click
chat-list-hidden|Chats|Responsive collapsed list
chat-list-recovery|Chats|Collapsed list opened as a drawer
home-min-check|Chats|Minimum-width home
cron-chat|Transcript|Existing completed cron response
conversation-top|Transcript|Markdown heading, list and table
conversation-code|Transcript|Horizontal code overflow
conversation-end|Transcript|Stored tool and response history
clamped-message|Transcript|Clamped user message
message-click-state|Transcript|Clicked clamped message and entered editing
read-tool-box|Transcript|Expanded read-tool output
jump-pill-table|Transcript|Scrolled transcript under the jump button
chat-sidebar|Conversation|Right sidebar open
workspace-button-clipped|Conversation|Both sidebars and reduced workspace target
new-agent|Agents|New agent dialog
dialog-clipping-confirmed|Agents|New agent after breakpoint transition
agents-title-overlap|Agents|Compact header with sidebar hidden
agents-recovery|Agents|Compact sidebar opened
agents-keyboard|Agents|Page actions and keyboard focus traversal
add-mcp|Connections|Add MCP dialog
add-mcp-min|Connections|Add MCP after resize
connections-filters|Connections|Filter controls
connections-empty|Connections|Unmatched query
telegram-guide-hover|Messaging|BotFather field-link hover
skill-headings|Skills|Documentation scrolled to lower headings
plugin-empty|Plugins|Unmatched query
new-routine|Routines|New routine entry sheet
new-routine-min|Routines|New routine at minimum width
routine-blank|Routines|Blank schedule form
routine-template-choices|Routines|Template chooser
routine-instructions|Routines|Expanded existing instructions
settings|Settings|Navigation menu
system|Settings|System status popover
appearance-scrolls|Appearance|Nested scroll areas
pet-section|Appearance|Pet picker and description
advanced-appearance-controls|Appearance|Expanded theme and spacing controls
profile-model|Agent model|Loading skeleton
whats-new|About|Current build information dialog
palette-measured|Global search|Full command list
palette-min|Global search|Compact command list
global-search-action|Global search|Search result for Keyboard shortcuts
notification-center|Notifications|Updates popover
graph-scrub|Memory Graph|Timeline scrubber moved
graph-playing|Memory Graph|Timeline playback
graph-file-menu|Memory Graph|Import/export map dialog
graph-pointer-label|Memory Graph|Skill-node hover
graph-focus-path|Memory Graph|Full keyboard focus cycle
usage-week|Usage|Seven-day range
usage-missing-day|Usage|Thirty-day range with nonconsecutive dates
center-search-promise|Command Center|Empty chat search
center-search-action|Command Center|Unmatched action search
center-search-match|Command Center|Matching chat-title search
system-log-filters|Command Center|Compact log toolbar
terminal-composer-collapse|Terminal|Minimum-width terminal alongside composer
terminal-closed-min|Terminal|Minimum-width composer after hiding terminal
browser-pane|Browser|Profile import prompt
browser-actions|Browser|Page actions menu
fullscreen|Window|Fullscreen API transition
quarter-tile-current|Window|Native top-left quarter tile"""
extra_path=t/'coverage-extra.json';extra=json.loads(extra_path.read_text()) if extra_path.exists() else {'screens':[],'states':[]}
def rows(v):return [x.split('|') for x in v.splitlines()]
screens=[];states=[]
for k,n,detail in rows(screens_text)+extra['screens']:
 f='R3-'+k+'.png';assert (o/f).exists(),f
 j=json.loads((m/(k+'.json')).read_text());screens.append([n,j['hash'] or '#/',f,detail])
for k,n,state in rows(states_text)+extra['states']:
 f='evidence/screenshots/original/R3-'+k+'.png';assert (root/f).exists(),f;states.append([n,state,f])
matrix=[]
for f in sorted(m.glob('matrix-*.json')):
 _,profile,screen=f.stem.split('-',2);j=json.loads(f.read_text());g=j['geometry'];matrix.append({'profile':profile,'screen':screen,'actual':j['inner'][:2],'file':'R3-'+f.stem,'counts':{'clipped-no-ellipsis':sum(1 for x in g['clipped'] if x['client']>1),'beyond-viewport-x':len(g['outside'])}})
configs={}
for f in sorted(m.glob('*.json')):
 j=json.loads(f.read_text())
 if not isinstance(j,dict) or not j.get('inner'):continue
 k=tuple(j['inner'][:2]);configs.setdefault(k,(f.stem,j.get('requested')))
vs=[[name,' × '.join(map(str,req)) if req else '—',f'{w} × {h}',('Native Quick Entry helper window' if name.startswith('review-quick') and h==168 else 'Observed renderer viewport on the native window'),'R3-'+name+'.png'] for (w,h),(name,req) in sorted(configs.items())]
def md(path,title,heads,records):
 lines=['# '+title,'','| '+' | '.join(heads)+' |','|'+'---|'*len(heads)]+['| '+' | '.join(row)+' |' for row in records]
 (root/path).write_text('\n'.join(lines)+'\n')
md('inventory/current-screens.md','Inspected screens · 0.23.6+1294',['Screen','Route','What was inspected','Evidence'],[[n,'`'+r+'`',desc,f'[Capture](../evidence/screenshots/original/{f})'] for n,r,f,desc in screens])
md('inventory/current-interactions.md','Exercised interaction states · 0.23.6+1294',['Area','State','Evidence'],[[n,s,f'[Capture](../{f})'] for n,s,f in states])
md('inventory/current-viewports.md','Measured window configurations · 0.23.6+1294',['Example','Requested where recorded','Actual','Evidence'],[[n,req,actual,f'[Capture](../evidence/screenshots/original/{f})'] for n,req,actual,_,f in vs])
(t/'current-coverage.json').write_text(json.dumps(dict(screens=screens,states=states,matrix=matrix,viewports=vs),indent=2))
print(len(screens),len(states),len(vs),len(matrix))
