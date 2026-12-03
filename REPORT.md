# Hermes Agent Desktop: Visual & UX Audit Report

- App version: **0.23.6+1219**, Electron 44.10.2 / Chromium 152.0.7977.169
- Platform: macOS 27.2.1 (build 26B131), Apple Silicon (arm64); Single display 1920×1080 at 120 Hz, scale factor 1× (no Retina/HiDPI available)
- Method: the real installed app driven through Chrome DevTools Protocol plus native macOS automation (computer use). No source, binary or setting was changed (apart from the approved, restored Light-mode test).
- Date: 2026-12-03

## Executive summary

I found **30 confirmed issues**: 0 P0, 2 P1, 11 P2, 17 P3. There are also 9 unverified observations. Everything is backed by real screenshots of the running app (172 captures), 50 annotated images, 20 close-ups, 5 videos and 150 measurement files.

The most serious problems are about responsiveness and trust in content. Below 640px wide the app removes every navigation control, even though the window can shrink to 400px. Below 1024px the chat list disappears behind a hidden affordance. The markdown renderer also changes assistant text: a lone `*` becomes an unclosed italic and the character is dropped, which corrupts cron expressions.

The conversation view has several interaction defects. Clicking a truncated message enters edit mode, the jump pill covers content, tool labels are truncated at a fixed tiny width, and the model picker hides the model name.

The rest is mostly consistency polish: three segmented-control styles, three dialog and button scales, inconsistent page headers, focus rings, menu sizes and naming. It also includes accessibility gaps (links indistinguishable from text, contrast failures in light mode, 10px text, sub-24px targets) and macOS menu-bar conventions.

## Totals

### By severity

| Key | Count |
|---|---|
| P0 | 0 |
| P1 | 2 |
| P2 | 11 |
| P3 | 17 |

### By category

| Key | Count |
|---|---|
| Responsive | 5 |
| Visual Consistency | 5 |
| Typography | 4 |
| Overflow | 4 |
| Accessibility | 4 |
| Interaction | 3 |
| Spacing | 2 |
| Alignment | 1 |
| Sizing | 1 |
| Other | 1 |

### By platform scope

| Key | Count |
|---|---|
| SHARED | 27 |
| MACOS | 3 |
| WINDOWS | 0 |
| LINUX | 0 |
| UNKNOWN | 0 |

## Coverage

- Screens inspected: **18** ([inventory](inventory/screen-inventory.md))
- Interaction states: **50** ([coverage](inventory/interaction-coverage.md))
- Viewport configurations: **13** + a 54-frame width sweep ([matrix](inventory/viewport-matrix.md))
- Original screenshots: **172** captures (+50 renamed per-issue copies `ISSUE-XXX-original*`)
- Annotated screenshots: **50**; close-ups: **20**; videos: **5**; measurement files: **150**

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
| [ISSUE-021](issues/ISSUE-021.md) | P3 | Accessibility | SHARED | Many interactive targets are below 24×24px (18px "+" buttons, 20px chat rows, 24px "Connect" buttons) |
| [ISSUE-022](issues/ISSUE-022.md) | P3 | Visual Consistency | SHARED | Page headers are inconsistent: Library has no subtitle and lower tabs, Settings title starts 90px lower, and primary CTAs differ in style |
| [ISSUE-023](issues/ISSUE-023.md) | P3 | Overflow | SHARED | Quick Entry shortcut field shows a raw Electron accelerator ("CommandOrControl+Shift+Space") cut off in a 193px input |
| [ISSUE-024](issues/ISSUE-024.md) | P3 | Interaction | SHARED | Nested scroll areas inside the scrolling Settings page (theme gallery max-h 384px, pet picker 288px) |
| [ISSUE-025](issues/ISSUE-025.md) | P3 | Typography | SHARED | Markdown H2 is only 16.1px against 14px body text, so headings barely stand out |
| [ISSUE-026](issues/ISSUE-026.md) | P3 | Interaction | SHARED | Voice menu exposes config keys ("set OPENAI_API_KEY or voice.gpt_live.api_key") and opens leftward over the sidebar while the adjacent "+" menu opens rightward |
| [ISSUE-027](issues/ISSUE-027.md) | P3 | Overflow | MACOS | Long code lines scroll horizontally with no visible scrollbar or fade, so the cut-off looks like the end of the line |
| [ISSUE-028](issues/ISSUE-028.md) | P3 | Spacing | MACOS | In full screen the nav keeps its 56px top inset reserved for the (hidden) traffic lights |
| [ISSUE-029](issues/ISSUE-029.md) | P3 | Visual Consistency | SHARED | Spacing and Light/Dark are duplicated between the basic and Advanced sections, with different options |
| [ISSUE-030](issues/ISSUE-030.md) | P3 | Responsive | SHARED | Shrinking the window with a long draft leaves the caret out of view (composer shows lines 12–22 while the caret is on line 30) |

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
- Console log captured during the session: [console-log.jsonl](technical/console-log.jsonl). It contains 102 font-preload warnings (Oswald and Mona Sans preloaded without a matching `crossorigin`, so they load twice), 1 aria-hidden/focus warning, and no JS exceptions or failed requests.

## Untested areas

See [untested-areas.md](inventory/untested-areas.md). In short: Messaging and Skills tabs, install/connect/OAuth flows, memory graph, terminal and file preview, attachments, voice, approval prompts, error and offline states, multi-window and Quick Entry, persistent interface modes and themes, Retina, and Windows/Linux.

## Remaining uncertainty

- SHARED issues are inferred to affect Windows and Linux but were verified on macOS only.
- No Retina display was available, so 1px hairline and icon-sharpness issues at 2× are unknown.
- Wide, Ultrawide and Tall heights were clamped to 960px by the display. Behaviour at true 1050–1200px heights is extrapolated.
- Some measurements come from automated detectors (contrast, truncation, target size). Each filed instance was checked visually, but detector totals include below-the-fold content.
- Content-dependent issues (ISSUE-002, ISSUE-007) depend on specific message content. They were reproduced with real messages, not synthetic DOM.
- The user data seen (3 chats, 1 routine, 1 agent) is small, so behaviour with hundreds of chats or agents (list virtualisation, long names) was not tested.