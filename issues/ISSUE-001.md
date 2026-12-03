# ISSUE-001: All navigation disappears below 640px window width; the window can still be resized down to 400px

## Recheck on 0.23.6+1294

**Reproduced** · Chats has no primary navigation target at 400 × 620. Agents has a working reveal button on this build. The original scope applies to Chats.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-001-annotated.png) · [home-min-check](../evidence/screenshots/original/R3-home-min-check.png) · [home-min-check measurements](../evidence/measurements/revalidation/home-min-check.json) · [agents-recovery](../evidence/screenshots/original/R3-agents-recovery.png) · [agents-recovery measurements](../evidence/measurements/revalidation/agents-recovery.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P1** |
| Category | Responsive |
| Platform scope | SHARED |
| Affected screen | App shell (global navigation, chat list) — all routes |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 400×620 (window minimum) up to 639px wide; verified at 400, 500, 600, 610, 620, 630, 639 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

Below a 640px window width the global navigation rail (Chats, Agents, Connections, Plugins & skills, Library, Routines, Notifications, Settings) is collapsed to width 0 and the chat list is also hidden. No hamburger, rail icon or "show sidebar" control replaces it. The native window minimum is 400×620, so a user can legitimately resize into a state with no visible way to navigate. The macOS accessibility tree at 400px only exposes the right-sidebar toggle and the composer.

## Expected behavior

Either the minimum window width prevents the collapsed state, or a compact navigation affordance (icon rail, menu button or drawer toggle) stays visible at every allowed width.

## Actual behavior

Only the composer and the "Show right sidebar" button remain. The global nav has width 0 (data-global-nav-collapsed stays "false"). Navigation is only possible through ⌘K / shortcuts that users must already know.

## Why this is a problem

Users who tile windows narrowly (Split View, Stage Manager, small laptop halves) lose all wayfinding; the app looks broken/empty and there is no visible recovery.

## Reproduction steps

1. Open Hermes (any route, e.g. Chats).
2. Drag the window edge (or use Window › Move & Resize) to make the window narrower than 640px.
3. Observe the left area: the navigation rail and chat list are gone and no control brings them back.

## Measurements

Breakpoint: nav width 200px at ≥640px, 0px at ≤639px. Minimum native window: 400×620 (requested 300×300 → clamped to 400×620). AX tree at 400px: 11 actionable elements, none navigational.

## Technical observations

CDP: document.querySelector("[data-slot=global-nav]").getBoundingClientRect().width → 0 at 639px, 200 at 640px. app_list_windows confirms native bounds 400×620. Chat-list panel separately hides below 1024px (see ISSUE-008).

## Suggested correction

Raise BrowserWindow minWidth to ≥ the smallest layout that keeps navigation (e.g. 640–720px), or render a collapsed icon rail / menu button below the breakpoint instead of width 0.

## Evidence

- Original: [ISSUE-001-original.png](../evidence/screenshots/original/ISSUE-001-original.png) (copy of `RSZ-minimum-window-home.png`)
- Annotated: [ISSUE-001-annotated.png](../evidence/screenshots/annotated/ISSUE-001-annotated.png)
- Original: [ISSUE-001-original-2.png](../evidence/screenshots/original/ISSUE-001-original-2.png) (copy of `MTX-Compact-800x600-home.png`)
- Annotated: [ISSUE-001-annotated-2.png](../evidence/screenshots/annotated/ISSUE-001-annotated-2.png)
- Close-up: [ISSUE-001-closeup.png](../evidence/screenshots/closeups/ISSUE-001-closeup.png) (from `NATIVE-min-window-400x620.jpg`, full frame)
- Video: [VID-ISSUE-001-resize-sweep-nav-disappears.mp4](../evidence/videos/VID-ISSUE-001-resize-sweep-nav-disappears.mp4)
- Measurements: [MTX-Compact-800x600-home.json](../evidence/measurements/MTX-Compact-800x600-home.json)
- Measurements: [RSZ-minimum-window-home.json](../evidence/measurements/RSZ-minimum-window-home.json)

![annotated](../evidence/screenshots/annotated/ISSUE-001-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
