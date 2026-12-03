# ISSUE-008: Below 1024px the chat list disappears and the only way back is clicking the already-selected "Chats" item

## Recheck on 0.23.6+1294

**Reproduced** · The list disappeared at 1023 px and clicking the selected Chats item opened the drawer.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-008-annotated.png) · [chat-list-hidden](../evidence/screenshots/original/R3-chat-list-hidden.png) · [chat-list-hidden measurements](../evidence/measurements/revalidation/chat-list-hidden.json) · [chat-list-recovery](../evidence/screenshots/original/R3-chat-list-recovery.png) · [chat-list-recovery measurements](../evidence/measurements/revalidation/chat-list-recovery.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P2** |
| Category | Responsive |
| Platform scope | SHARED |
| Affected screen | Chats — chat list panel |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 640–1023px wide (tested 640, 700, 800, 900, 1000, 1023) |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

Between 640 and 1023px the chat list panel is removed. Re-opening it requires clicking the "Chats" nav item, which already looks selected, so nothing suggests it does anything. There is no "show chats" button, collapse chevron or hint.

## Expected behavior

A visible toggle (icon button) appears when the list collapses, or the selected Chats item shows an affordance (chevron/badge) that it opens a drawer.

## Actual behavior

Main area shows only the composer/transcript; clicking "Chats" opens the list as an overlay drawer.

## Why this is a problem

Users lose their conversation list on common small-laptop widths (e.g. half of a 1920px display = 960px) with no visible recovery.

## Reproduction steps

1. Open Chats at ≥1024px; the chat list is visible.
2. Resize the window to 900px wide.
3. Look for the chat list; then click "Chats" in the nav.

## Measurements

Chat list visible at 1024px (x 231), hidden at 1023px. Drawer opens over content on click.

## Technical observations

Breakpoint 1024px (min-width). "Search chats" button present only ≥1024px.

## Suggested correction

Show a sidebar toggle in the content header when collapsed (common pattern), or keep a slim chats rail.

## Evidence

- Original: [ISSUE-008-original.png](../evidence/screenshots/original/ISSUE-008-original.png) (copy of `RSZ-900x800-home-no-chatlist.png`)
- Annotated: [ISSUE-008-annotated.png](../evidence/screenshots/annotated/ISSUE-008-annotated.png)
- Original: [ISSUE-008-original-2.png](../evidence/screenshots/original/ISSUE-008-original-2.png) (copy of `RSZ-900x800-after-click-Chats.png`)
- Annotated: [ISSUE-008-annotated-2.png](../evidence/screenshots/annotated/ISSUE-008-annotated-2.png)
- Video: [VID-ISSUE-001-resize-sweep-nav-disappears.mp4](../evidence/videos/VID-ISSUE-001-resize-sweep-nav-disappears.mp4)
- Measurements: [RSZ-900x800-after-click-Chats.json](../evidence/measurements/RSZ-900x800-after-click-Chats.json)
- Measurements: [RSZ-900x800-home-no-chatlist.json](../evidence/measurements/RSZ-900x800-home-no-chatlist.json)

![annotated](../evidence/screenshots/annotated/ISSUE-008-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
