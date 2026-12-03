# ISSUE-044: Selecting a theme moves it to the first slot, so the grid reorders under the pointer and the previous theme jumps away

## Recheck on 0.23.6+1294

**Reproduced** · Selecting Classic Hermes moved it from position 9 to 1. Mono moved from position 1 to 11. Two genuine theme selections confirmed the reorder, with a recording of the transition.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-044-annotated.png) · [mode-theme-grid-mono](../evidence/screenshots/original/R3-mode-theme-grid-mono.png) · [mode-theme-grid-mono measurements](../evidence/measurements/revalidation/mode-theme-grid-mono.json) · [mode-theme-grid-classic](../evidence/screenshots/original/R3-mode-theme-grid-classic.png) · [mode-theme-grid-classic measurements](../evidence/measurements/revalidation/mode-theme-grid-classic.json) · [Current theme-switch recording](../evidence/videos/ISSUE-044-mode-reproduction.mp4) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Interaction |
| Platform scope | SHARED |
| Affected screen | Settings › Appearance › Advanced › Theme grid |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

The grid shows the selected theme first. Choosing "Classic Hermes" (third row) moves it to the top-left, and "Mono" (previously first) drops to position 11, below the fold of the inner scroll area. To go back you have to scroll and search for the previous theme.

## Expected behavior

Stable order; the selected card is marked in place.

## Actual behavior

Order with Mono selected: Mono, Hermes Portal, Nous, … After choosing Classic Hermes: Classic Hermes, Hermes Portal, Nous, … Mono 11th.

## Why this is a problem

Reordering on click breaks spatial memory and makes comparing themes tedious.

## Reproduction steps

1. Settings › Appearance › Advanced.
2. Click "Classic Hermes" in the Theme grid.
3. Look for "Mono".

## Measurements

Mono index: 1 → 11.

## Technical observations

List sorted with the active theme first.

## Suggested correction

Keep a fixed order (or pin "current" as a separate label, not by sorting).

## Evidence

- Original: [ISSUE-044-original.png](../evidence/screenshots/original/ISSUE-044-original.png) (copy of `S2-classic-settings-theme.png`)
- Annotated: [ISSUE-044-annotated.png](../evidence/screenshots/annotated/ISSUE-044-annotated.png)
- Original: [ISSUE-044-original-2.png](../evidence/screenshots/original/ISSUE-044-original-2.png) (copy of `S2-theme-classic-hermes-settings.png`)
- Annotated: [ISSUE-044-annotated-2.png](../evidence/screenshots/annotated/ISSUE-044-annotated-2.png)
- Video: [VID-ISSUE-044-theme-grid-reorders-on-select.mp4](../evidence/videos/VID-ISSUE-044-theme-grid-reorders-on-select.mp4)
- Measurements: [S2-classic-settings-theme.json](../evidence/measurements/S2-classic-settings-theme.json)
- Measurements: [S2-theme-classic-hermes-settings.json](../evidence/measurements/S2-theme-classic-hermes-settings.json)

![annotated](../evidence/screenshots/annotated/ISSUE-044-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
