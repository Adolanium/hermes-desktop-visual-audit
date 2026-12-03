# Hermes Agent Desktop: Visual & UX Audit Report

[Later-build validation ledger](inventory/existing-issue-validation.md) covers the installed 19:06 build and qualifies the original findings below.

- App version: **0.23.6+1219**, Electron 44.10.2 / Chromium 152.0.7977.169
- Platform: macOS 27.2.1 (build 26B131), Apple Silicon (arm64); Single display 1920×1080 at 120 Hz, scale factor 1× (no Retina/HiDPI available) 2× rendering checked via CDP device-scale emulation only (S2-hidpi2x-*), not on a physical Retina display.
- Method: the real installed app driven through Chrome DevTools Protocol plus native macOS automation (computer use). No source or binary was changed. Settings were changed only where the user approved it, and each was restored (Light mode; in session 2: classic interface, Advanced mode, theme, accent, text size and spacing).
- Date: 2026-12-03 (two passes: the initial audit, then a second pass on the previously untested areas)

## Executive summary

I found **47 confirmed issues**: 0 P0, 2 P1, 11 P2, 34 P3. There are also 15 unverified observations. Everything is backed by real screenshots of the running app (287 captures), 75 annotated images, 29 close-ups, 11 videos and 246 measurement files.

The most serious problems are about responsiveness and trust in content. Below 640px wide the app removes every navigation control, even though the window can shrink to 400px. Below 1024px the chat list disappears behind a hidden affordance. The markdown renderer also changes assistant text: a lone `*` becomes an unclosed italic and the character is dropped, which corrupts cron expressions.

The conversation view has several interaction defects. Clicking a truncated message enters edit mode, the jump pill covers content, tool labels are truncated at a fixed tiny width, and the model picker hides the model name.

The second pass (ISSUE-032 to ISSUE-048) found inconsistent attachment handling, four different empty-state designs, developer-facing text in the Voice menu and the update changelog, onboarding copy that contradicts Settings, and a theme grid that reorders when you pick a theme. ISSUE-031 (composer dimmed for ~5 s) was withdrawn after video re-tests could not reproduce a lasting dim (see OBS-15). New videos cover ISSUE-040, ISSUE-044 and ISSUE-047.

The rest is mostly consistency polish: three segmented-control styles, three dialog and button scales, inconsistent page headers, focus rings, menu sizes and naming. It also includes accessibility gaps (links indistinguishable from text, contrast failures in light mode, 10px text, sub-24px targets) and macOS menu-bar conventions.

## Totals

### By severity

| Key | Count |
|---|---|
| P0 | 0 |
| P1 | 2 |
| P2 | 11 |
| P3 | 34 |

### By category

| Key | Count |
|---|---|
| Interaction | 8 |
| Visual Consistency | 7 |
| Responsive | 6 |
| Accessibility | 6 |
| Typography | 5 |
| Overflow | 4 |
| Content | 3 |
| Alignment | 2 |
| Spacing | 2 |
| Truncation | 2 |
| Sizing | 1 |
| Other | 1 |

### By platform scope

| Key | Count |
|---|---|
| SHARED | 43 |
| MACOS | 4 |
| WINDOWS | 0 |
| LINUX | 0 |
| UNKNOWN | 0 |

## Coverage

- Screens inspected: **26** ([inventory](inventory/screen-inventory.md))
- Interaction states: **72** ([coverage](inventory/interaction-coverage.md))
- Viewport configurations: **16** + a 54-frame width sweep ([matrix](inventory/viewport-matrix.md))
- Original screenshots: **287** captures (+75 renamed per-issue copies `ISSUE-XXX-original*`)
- Annotated screenshots: **75**; close-ups: **29**; videos: **11**; measurement files: **246**

## Five most serious findings

1. **ISSUE-001 (P1, Responsive)**: All navigation disappears below 640px window width; the window can still be resized down to 400px. Users who tile windows narrowly (Split View, Stage Manager, small laptop halves) lose all wayfinding; the app looks broken/empty and there is no visible recovery.
2. **ISSUE-002 (P1, Typography)**: Markdown renderer turns a lone "*" before punctuation into an unterminated <em>: a character is dropped and the rest of the paragraph is italicised. It silently changes content. A user who copies the schedule gets an invalid 4-field cron expression, and the visual emphasis suggests meaning that is not there. Cron expressions, globs (*.js) and math are common in agent output.
3. **ISSUE-003 (P2, Interaction)**: Clicking a truncated user message to read it puts the message into edit mode instead of expanding it. Reading a long prompt is a common action; turning it into editing risks accidental re-sends and branch creation, and causes a layout jump.
4. **ISSUE-007 (P2, Responsive)**: The floating "N messages" / "Scroll to bottom" pill overlaps transcript content (table cells, code blocks). It hides message content, especially in data-heavy answers (tables, code) users are trying to read while new output streams in.
5. **ISSUE-008 (P2, Responsive)**: Below 1024px the chat list disappears and the only way back is clicking the already-selected "Chats" item. Users lose their conversation list on common small-laptop widths (e.g. half of a 1920px display = 960px) with no visible recovery.

## All issues

| ID | Sev | Category | Scope | Title |
|---|---|---|---|---|
| [ISSUE-001](issues/ISSUE-001.md) | P1 | Responsive | SHARED | All navigation disappears below 640px window width; the window can still be resized down to 400px |
| [ISSUE-002](issues/ISSUE-002.md) | P1 | Typography | SHARED | Markdown renderer turns a lone "*" before punctuation into an unterminated <em>: a character is dropped and the rest of the paragraph is italicised |
| [ISSUE-003](issues/ISSUE-003.md) | P2 | Interaction | SHARED | Clicking a truncated user message to read it puts the message into edit mode instead of expanding it |
| [ISSUE-004](issues/ISSUE-004.md) | P2 | Alignment | SHARED | Agent card sits in one column of a two-column grid inside a full-width panel: chevron floats mid-panel and the right half is dead space |
| [ISSUE-005](issues/ISSUE-005.md) | P2 | Overflow | SHARED | Tool activity label truncated to 107px ("Reading tool deta…") although the card has ~650px of free space |
| [ISSUE-006](issues/ISSUE-006.md) | P2 | Overflow | SHARED | Model picker truncates the selected model name to 67px ("DeepSe…") while price and discount badges take the space |
| [ISSUE-007](issues/ISSUE-007.md) | P2 | Responsive | SHARED | The floating "N messages" / "Scroll to bottom" pill overlaps transcript content (table cells, code blocks) |
| [ISSUE-008](issues/ISSUE-008.md) | P2 | Responsive | SHARED | Below 1024px the chat list disappears and the only way back is clicking the already-selected "Chats" item |
| [ISSUE-009](issues/ISSUE-009.md) | P2 | Responsive | SHARED | Connections and Plugins keep two-column layouts at compact widths, truncating names and descriptions to one or two words |
| [ISSUE-010](issues/ISSUE-010.md) | P2 | Accessibility | SHARED | Links in assistant messages look exactly like body text until hovered |
| [ISSUE-011](issues/ISSUE-011.md) | P2 | Spacing | SHARED | Settings header is fixed at 191px (31% of a 620px window) with a ~110px empty band, and content is hard-clipped under it |
| [ISSUE-012](issues/ISSUE-012.md) | P2 | Visual Consistency | SHARED | Three segmented controls on one screen use three different visual styles |
| [ISSUE-013](issues/ISSUE-013.md) | P3 | Visual Consistency | SHARED | Creation dialogs use three layouts and three button sizes (44px, 24px and 36px primary buttons) |
| [ISSUE-014](issues/ISSUE-014.md) | P3 | Sizing | SHARED | Command palette list is capped at 320px (≈9 of 62 rows) regardless of window height; search text is smaller than the items |
| [ISSUE-015](issues/ISSUE-015.md) | P3 | Visual Consistency | SHARED | Command palette uses different names and icons for the same destinations (and reuses the plug icon for a different page) |
| [ISSUE-016](issues/ISSUE-016.md) | P3 | Typography | SHARED | Orphaned section description rendered without its heading above "Choose a pet" |
| [ISSUE-017](issues/ISSUE-017.md) | P3 | Typography | SHARED | Right-click menu renders submenu items ("Appearance", "Move to project") at 12px in 24px rows; the same items are 14px/32px in the "…" menu |
| [ISSUE-018](issues/ISSUE-018.md) | P2 | Accessibility | SHARED | Several text elements fail WCAG contrast and many labels are 10–10.4px |
| [ISSUE-019](issues/ISSUE-019.md) | P3 | Accessibility | SHARED | Inconsistent focus indicator (browser default ring on text buttons) and Tab order that visits the page before the left navigation |
| [ISSUE-020](issues/ISSUE-020.md) | P3 | Other | MACOS | Native menus: duplicate "Toggle Full Screen", duplicate "Check for Updates…", empty Help menu, no Settings… (⌘,) in the app menu |
| [ISSUE-021](issues/ISSUE-021.md) | P3 | Accessibility | SHARED | Chat sidebar buttons measure 18 × 18 px and chat rows measure 20 px high |
| [ISSUE-022](issues/ISSUE-022.md) | P3 | Visual Consistency | SHARED | Page headers are inconsistent: Library has no subtitle and lower tabs, Settings title starts 90px lower, and primary CTAs differ in style |
| [ISSUE-023](issues/ISSUE-023.md) | P3 | Overflow | SHARED | Quick Entry shortcut field shows a raw Electron accelerator ("CommandOrControl+Shift+Space") cut off in a 193px input |
| [ISSUE-024](issues/ISSUE-024.md) | P3 | Interaction | SHARED | Nested scroll areas inside the scrolling Settings page (theme gallery max-h 384px, pet picker 288px) |
| [ISSUE-025](issues/ISSUE-025.md) | P3 | Typography | SHARED | Markdown H2 is only 16.1px against 14px body text, so headings barely stand out |
| [ISSUE-026](issues/ISSUE-026.md) | P3 | Interaction | SHARED | Voice menu exposes config keys ("set OPENAI_API_KEY or voice.gpt_live.api_key") and opens leftward over the sidebar while the adjacent "+" menu opens rightward |
| [ISSUE-027](issues/ISSUE-027.md) | P3 | Overflow | MACOS | Long code lines scroll horizontally with no visible scrollbar or fade, so the cut-off looks like the end of the line |
| [ISSUE-028](issues/ISSUE-028.md) | P3 | Spacing | MACOS | In full screen the nav keeps its 56px top inset reserved for the (hidden) traffic lights |
| [ISSUE-029](issues/ISSUE-029.md) | P3 | Visual Consistency | SHARED | Spacing and Light/Dark are duplicated between the basic and Advanced sections, with different options |
| [ISSUE-030](issues/ISSUE-030.md) | P3 | Responsive | SHARED | Shrinking the window with a long draft leaves the caret out of view (composer shows lines 12–22 while the caret is on line 30) |
| [ISSUE-032](issues/ISSUE-032.md) | P3 | Accessibility | SHARED | Slack and Matrix brand tiles are nearly invisible on the dark list background |
| [ISSUE-033](issues/ISSUE-033.md) | P3 | Accessibility | SHARED | Icon-only external-link buttons next to setup fields have no accessible name, and the tooltip "Open docs" does not match where they go |
| [ISSUE-034](issues/ISSUE-034.md) | P3 | Typography | SHARED | Skill documentation headings collapse to body size: H2/H3 are 14px, the same as paragraphs, while H1 is 40px |
| [ISSUE-035](issues/ISSUE-035.md) | P3 | Content | SHARED | Skill detail repeats its intro paragraph, and the skills search placeholder is cut off |
| [ISSUE-036](issues/ISSUE-036.md) | P3 | Interaction | SHARED | Attachments behave inconsistently: images become a chip showing an internal storage path, text files are pasted as raw absolute paths |
| [ISSUE-037](issues/ISSUE-037.md) | P3 | Visual Consistency | SHARED | Four different "no results" designs, and the Connections search field shows no focus ring |
| [ISSUE-038](issues/ISSUE-038.md) | P3 | Responsive | MACOS | Quarter tiling cannot fit on a 1080p display: the 620px minimum height makes the window overlap the next quarter |
| [ISSUE-039](issues/ISSUE-039.md) | P3 | Interaction | SHARED | Expanded tool output is an 80px box showing 4 of 38 lines, with raw "1|" line prefixes and no sign that it scrolls |
| [ISSUE-040](issues/ISSUE-040.md) | P3 | Interaction | SHARED | Onboarding re-run dialog ignores Escape, jumps 20px between steps, and has a sentence about metrics with no control |
| [ISSUE-041](issues/ISSUE-041.md) | P3 | Content | SHARED | Voice menu exposes developer configuration text and puts the disabled-reason line in its own clickable menu item |
| [ISSUE-042](issues/ISSUE-042.md) | P3 | Content | SHARED | "What's new" lists raw commit messages (chore/refactor/perf prefixes, internal plan IDs), and the update toast floats above the modal backdrop |
| [ISSUE-043](issues/ISSUE-043.md) | P3 | Alignment | SHARED | "Uninstall Hermes" card is narrower and offset from the other cards, and the update toast covers it |
| [ISSUE-044](issues/ISSUE-044.md) | P3 | Interaction | SHARED | Selecting a theme moves it to the first slot, so the grid reorders under the pointer and the previous theme jumps away |
| [ISSUE-045](issues/ISSUE-045.md) | P3 | Visual Consistency | SHARED | Theme previews promise their own accent (e.g. gold), but the separate accent setting overrides it, so the applied theme does not match its card |
| [ISSUE-046](issues/ISSUE-046.md) | P3 | Truncation | SHARED | Chat tab titles are clipped mid-letter with no ellipsis ("Reply with a H2 headi") |
| [ISSUE-047](issues/ISSUE-047.md) | P3 | Interaction | SHARED | Reopened chat restores an old scroll position, and sending a message does not scroll to it: your own message and the reply stay off-screen behind a "3 messages" pill |
| [ISSUE-048](issues/ISSUE-048.md) | P3 | Truncation | SHARED | Classic Settings sidebar truncates its own labels ("Passwords & Log…", "Keyboard Shortc…") while the content area has room |

See also [unverified observations](issues/UNVERIFIED-OBSERVATIONS.md).

## Confirmed non-defects (checked, working as expected)

- Composer grows with content and caps at 288px with internal scroll; long unbroken strings wrap (CMP-01…05).
- Code blocks have working Copy buttons on hover (SEND-06).
- Light/Dark switching is instant, with no flash of unstyled content (VID-REF-theme-switch).
- Streaming renders progressively without layout jumps in the transcript itself (VID-REF-streaming-response).
- The Import agent native open panel is correctly centred over the window (NATIVE-import-agent-open-panel-fullscreen.jpg).
- Settings and Agent settings reflow to one column at compact widths.
- No document-level horizontal scrolling at any tested size (docScrollW == viewport width in all 63 matrix captures).

## Technical notes

- [Application environment](technical/application-environment.md)
- [CDP observations & methodology](technical/cdp-observations.md)
- [Design-system observations](technical/design-system-observations.md)
- [Platform scope](technical/platform-scope.md)
- Console log captured during the session: [console-log.jsonl](technical/console-log.jsonl). It contains 102 font-preload warnings (Oswald and Mona Sans preloaded without a matching `crossorigin`, so they load twice), 1 aria-hidden/focus warning, and no JS exceptions or failed requests. Session 2 log: [console-log-session2.jsonl](technical/console-log-session2.jsonl).
- Privacy guard: every session-2 capture went through a redaction guard. Email addresses and the account owner's name are found via DOM rects and on-device OCR and blacked out before saving, and logs are text-scrubbed. See [redaction-log.txt](technical/redaction-log.txt). The guard deliberately over-redacts (e.g. a generic mail-provider host hint on the Email connector page).

## Untested areas

See [untested-areas.md](inventory/untested-areas.md). After the second pass, what is still untested: the approval prompt UI, actual install / OAuth / update / purchase / uninstall actions, the microphone permission prompt (already granted), Quick Entry, memory graph / terminal / file browser / diff UI, OS-level offline, physical Retina and multi-monitor, and Windows/Linux.

## Remaining uncertainty

- SHARED issues are inferred to affect Windows and Linux but were verified on macOS only.
- No physical Retina display was available. 2× was checked only through CDP device-scale emulation (clean), not on real hardware.
- Wide, Ultrawide and Tall heights were clamped to 960px by the display. Behaviour at true 1050–1200px heights is extrapolated.
- Some measurements come from automated detectors (contrast, truncation, target size). Each filed instance was checked visually, but detector totals include below-the-fold content.
- Content-dependent issues (ISSUE-002, ISSUE-007) depend on specific message content. They were reproduced with real messages, not synthetic DOM.
- The user data seen (3 chats, 1 routine, 1 agent) is small, so behaviour with hundreds of chats or agents (list virtualisation, long names) was not tested.