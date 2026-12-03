# Hermes Desktop visual and UX audit

**Build 0.23.6+1294 · macOS 27.2.1 · 3 December 2026**

The live passes on build 0.23.6+1294 confirmed 66 issues, including 19 newly filed findings. Of the 47 earlier reports, 47 reproduced at least one filed defect. The native full-screen command now appears once, and the live release notes use different wording from the earlier feed.

[Code review and diff findings](inventory/code-review-audit.md) · [Six-issue follow-up](inventory/remaining-issue-validation.md) · [Appearance-mode findings](inventory/appearance-mode-audit.md) · [Dashboard](index.html) · [Validation ledger](inventory/existing-issue-validation.md) · [Screens](inventory/current-screens.md) · [Interaction states](inventory/current-interactions.md) · [Viewports](inventory/current-viewports.md)

## Current findings

**Severity** · P0 0 · P1 3 · P2 27 · P3 36

**Category** · Responsive 9 · Alignment 3 · Sizing 2 · Overflow 6 · Content 7 · Other 2 · Accessibility 12 · Interaction 9 · Typography 5 · Spacing 2 · Visual Consistency 7 · Truncation 2

**Platform scope** · SHARED 62 · MACOS 4. Windows and Linux were not visually tested.

## Five highest-priority examples

1. [ISSUE-049](issues/ISSUE-049.md) · New Agent and Add MCP dialogs lose three quarters of their surface below 640 px
2. [ISSUE-002](issues/ISSUE-002.md) · A completed reply drops an asterisk from a cron schedule and italicizes the rest of the paragraph
3. [ISSUE-001](issues/ISSUE-001.md) · Chats loses its primary navigation at the supported 400 px minimum width
4. [ISSUE-052](issues/ISSUE-052.md) · Log filters and search are clipped beyond the Command Center window
5. [ISSUE-056](issues/ISSUE-056.md) · The terminal split leaves only 40 px for composing a message

## Coverage and evidence

**64 screens · 163 interaction states · 22 screenshot-documented viewport sizes · 407 original captures · 81 annotated images · 19 issue close-ups · 22 videos**.

The current annotations include 47 later-build reproductions and 34 images for 19 newly filed findings. The complete two-build package now contains 694 source captures, 156 annotations and 33 MP4 files. Original capture counts exclude issue-named copies and recording frames. The viewport count excludes intermediate video-only sweep sizes.

## Code review and diff follow-up

Seven new findings cover file navigation, change markers, untracked folders, layout, denied-command wording, turn attribution and missing hunk ranges. Quick Entry, a live subagent, approval and gateway recovery were also exercised. [Full results and evidence](inventory/code-review-audit.md)

## Six earlier rechecks

Native menus, Finder file drops, onboarding, both update screens and sending from a reopened chat were exercised. Every report retained a reproducible defect. The native full-screen duplication and earlier release-note prefixes did not recur. [Results, controls and restoration](inventory/remaining-issue-validation.md)

## Light, Classic and Advanced follow-up

The mode-specific pass added four P2 reports. Classic Settings exposes three unnamed configuration controls and lets keyboard focus move behind its backdrop. The Classic status bar clips its build indicator at minimum width, and Memory Graph date labels have low visible contrast in both appearances. Eight earlier findings reproduced. [Mode report and evidence](inventory/appearance-mode-audit.md)

## New findings

| Finding | Severity | Screen | Measured failure |
|---|---|---|---|
| [ISSUE-049](issues/ISSUE-049.md) | P1 | Agents › New agent · Connections › Add MCP server | At 400 × 620, only its lower-right 200 × 310 px quadrant is visible in the upper-left corner. |
| [ISSUE-050](issues/ISSUE-050.md) | P2 | Agents, Routines and Memory Graph · collapsed navigation | Agents and Routines both paint their leading glyphs across the reveal button. Library places its button on a separate line. |
| [ISSUE-051](issues/ISSUE-051.md) | P2 | Conversation › composer toolbar with both sidebars open | The workspace button measures 8 × 24 px. At normal width the same control shows a folder icon and the active directory name. |
| [ISSUE-052](issues/ISSUE-052.md) | P2 | Command Center › System › Recent logs | At minimum width the user sees the Recent logs heading and clipped lines. The log-search field starts 236 px beyond the right edge. |
| [ISSUE-053](issues/ISSUE-053.md) | P3 | Command Center › Chats › search | The known action Keyboard shortcuts returns no matching results. A chat-title fragment returns the expected chat. The same action appears in global Search. |
| [ISSUE-054](issues/ISSUE-054.md) | P2 | Command Center › Usage › Daily tokens | November 28 and November 30 are adjacent. Their centers are the same distance apart as November 30 and December 1. |
| [ISSUE-055](issues/ISSUE-055.md) | P2 | Memory Graph › populated graph canvas | Tab visits playback, the timeline, import/export, close and the global navigation. It returns to playback without visiting a single node. |
| [ISSUE-056](issues/ISSUE-056.md) | P2 | Chats › integrated Terminal › compact split view | The message editor is 40 px wide. The placeholder, toolbar and Send label are clipped, while an idle shell occupies most of the window. |
| [ISSUE-057](issues/ISSUE-057.md) | P2 | Classic Settings › compact title bar | All three controls are focusable unnamed buttons at rest. Hover adds an accessible description for each. The adjacent Close settings button has a name at rest. |
| [ISSUE-058](issues/ISSUE-058.md) | P2 | Classic chat › Advanced status bar | At 400 px the build label loses the build number and the (+2) suffix. The same footer shows the entire label at 800 px. |
| [ISSUE-059](issues/ISSUE-059.md) | P2 | Classic Settings › keyboard navigation | After the Settings search control, Tab focused Scroll tabs left behind the backdrop. A separate run reached the underlying chat tab, new-session button, backend, workspace, approval mode and version. |
| [ISSUE-060](issues/ISSUE-060.md) | P2 | Memory Graph › dated rings | The maximum contrast between any two rendered pixels in each tested Light label was 1.73:1. The corresponding Dark label crops topped out at 1.57:1 and 1.59:1. |
| [ISSUE-061](issues/ISSUE-061.md) | P2 | Review · changed-file tree | The file rows are outside sequential focus. The accessibility tree exposes the sampled .nvmrc row as a group. The next six Tab presses reached the commit field, Generate commit message, the agent PR action and then main navigation. |
| [ISSUE-062](issues/ISSUE-062.md) | P2 | Review · selected file diff | For the one-line replacement, the diff shows 26 followed by 30. Neither line includes a sign, a change-type label or generated leading content. The header supplies aggregate counts. |
| [ISSUE-063](issues/ISSUE-063.md) | P2 | Review · untracked directories | Both list and tree views showed plots as a single entry and displayed “No diff to show.” Staging the folder exposed autumn.txt and spring.txt. Selecting spring.txt then displayed its added line. |
| [ISSUE-064](issues/ISSUE-064.md) | P2 | Chats · file preview and Review side by side | At 1100 px, only 25 px of the 280 px Review pane remained on screen. Stage all, Refresh tree and Close were outside the viewport. Closing Preview exposed a usable Review pane at the same width. |
| [ISSUE-065](issues/ISSUE-065.md) | P2 | Chat · tool approval and completed tool card | The title said “Ran chmod 777 audit-permission.txt.” Its expanded output reported exit −1 and “BLOCKED: Command denied by user.” The disposable file still had mode 0600. |
| [ISSUE-066](issues/ISSUE-066.md) | P2 | Review · Last turn scope | The local model returned one text reply and requested no tools. Last turn still listed requirements.txt and showed the exact +1/−2 change captured before the turn. |
| [ISSUE-067](issues/ISSUE-067.md) | P3 | Review · multi-hunk diff | The fixture has two seven-line Git hunks starting at lines 8 and 79. The end of the first block and the beginning of the second appear one blank row apart. |

## Validation and interpretation

All 47 prior reports received an evidence check and an individual later-build disposition. The 75 original aliases matched their source files. The 11 earlier videos decoded. The later-build ledger corrects the field/asterisk count in ISSUE-002 and the target-size example in ISSUE-021. ISSUE-031 remains withdrawn.

Observed dimensions are CSS pixels at 1× unless marked otherwise. Resizing used the installed Electron BrowserWindow. macOS AX confirmed full-screen state and triggered quarter tiling. DOM geometry and genuine renderer captures were compared for each new finding. For the chart, the adjacent bars’ own date titles establish the missing calendar interval. For Memory Graph, a full keyboard cycle and the AX tree corroborate the hover screenshot.

[47-row validation ledger](inventory/existing-issue-validation.md) · [Current environment](technical/revalidation/environment.md) · [Restoration](technical/revalidation/restoration.md)

## Untested and partial coverage

- **Appearance coverage** · Verified Mono Light and Dark, Classic Hermes, Classic and redesigned interfaces, Simple and Advanced modes, and Blue and Green accents. Other accent and theme combinations were not exhaustively tested.
- **Live generation and approvals** · Paid or external model calls, live microphone and voice-provider sessions remain untested. The installed gateway handled local streamed replies, file writes, a real child agent, clarification and approval rejection. The administrator password prompt was cancelled.
- **Settings and external effects** · The update check, notes and toast were exercised against the production channel. Installation, uninstall, purchases, OAuth and external provider saves were outside this pass. Onboarding was completed in a disposable profile.
- **Attachments and review** · Verified populated Review, Uncommitted, Branch and Last turn, multi-hunk diffs, tracked and untracked files, tree/list, staging and unstaging, file Preview/Source/Diff and a disposable edit/save. Commit, push, pull-request publication and confirmed revert were not executed.
- **Native and hardware coverage** · Verified Quick Entry with a temporary shortcut, current-chat delivery, native menus and quarter tiling. The original shortcut did not summon a window in this run. Gateway interruption and recovery were tested in isolation. Full OS network loss, a second monitor, physical HiDPI, Windows and Linux remain unverified.
- **Platform and instrumentation** · SHARED is an inference from the renderer implementation visible through CDP. Event observation was sampled. No continuous full-session network or console assertion is made.

## Earlier audit

[Earlier full report](REPORT-1219.md) · [Earlier dashboard](audit-1219.html)

[Package verification](technical/revalidation/package-verification.md)
