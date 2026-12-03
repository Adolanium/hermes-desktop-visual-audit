# ISSUE-014: Command palette list is capped at 320px (≈9 of 62 rows) regardless of window height; search text is smaller than the items

## Recheck on 0.23.6+1294

**Reproduced** · 62 command options occupy 2,205 px of scrollable content in a 320 px list.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-014-annotated.png) · [palette-measured](../evidence/screenshots/original/R3-palette-measured.png) · [palette-measured measurements](../evidence/measurements/revalidation/palette-measured.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Sizing |
| Platform scope | SHARED |
| Affected screen | Command palette (⌘K / sidebar search) |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

The palette opens at the very top of the window (y=12) with a 320px max-height list, so on an 820px window only 9 of 62 commands are visible and the rest of the window stays empty. The search input uses 12px text while list items use 14px. There is no backdrop dimming (overlay background transparent).

## Expected behavior

List height scales with the window (e.g. min(60vh, …)); input text at least as large as items; a subtle scrim to separate the palette from content.

## Actual behavior

Dialog 544×366 at (491,12); list 320px tall, scrollHeight 2205px; input 12px.

## Why this is a problem

Most commands require scrolling; the small input text reduces readability of the primary interaction.

## Reproduction steps

1. Press ⌘K (or click the search icon next to "Hermes Agent").
2. Scroll the list.

## Measurements

62 items, 320px viewport, scrollHeight 2205px. Overlay background rgba(0,0,0,0).

## Technical observations

max-height: 320px on the list container.

## Suggested correction

Use max-height: min(70vh, 560px); input 14–15px; add a translucent backdrop.

## Evidence

- Original: [ISSUE-014-original.png](../evidence/screenshots/original/ISSUE-014-original.png) (copy of `SCR-CommandPalette.png`)
- Annotated: [ISSUE-014-annotated.png](../evidence/screenshots/annotated/ISSUE-014-annotated.png)
- Measurements: [SCR-CommandPalette.json](../evidence/measurements/SCR-CommandPalette.json)

![annotated](../evidence/screenshots/annotated/ISSUE-014-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
