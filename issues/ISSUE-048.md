# ISSUE-048: Classic Settings sidebar truncates its own labels ("Passwords & Log…", "Keyboard Shortc…") while the content area has room

## Recheck on 0.23.6+1294

**Reproduced** · Classic Settings clipped Passwords & Logins (121 px) and Keyboard Shortcuts (120 px) into 114 px label boxes in a 1526 px window. At 400 px the sidebar changed into a section menu.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-048-annotated.png) · [mode-classic-settings-wide](../evidence/screenshots/original/R3-mode-classic-settings-wide.png) · [mode-classic-settings-wide measurements](../evidence/measurements/revalidation/mode-classic-settings-wide.json) · [mode-classic-settings-compact](../evidence/screenshots/original/R3-mode-classic-settings-compact.png) · [mode-classic-settings-compact measurements](../evidence/measurements/revalidation/mode-classic-settings-compact.json) · [mode-classic-sections-min](../evidence/screenshots/original/R3-mode-classic-sections-min.png) · [mode-classic-sections-min measurements](../evidence/measurements/revalidation/mode-classic-sections-min.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Truncation |
| Platform scope | SHARED |
| Affected screen | Classic interface — Settings modal navigation |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · Mono · "Redesigned interface" off (temporarily, restored afterwards) |
| Frequency | Always (classic interface) |

## Description

With "Redesigned interface" turned off, Settings opens as a modal with a 190px sidebar. Two section labels are truncated with ellipses, although the content pane has hundreds of pixels of unused width.

## Expected behavior

Sidebar wide enough for its labels (or labels shortened).

## Actual behavior

"Passwords & Log…", "Keyboard Shortc…".

## Why this is a problem

Users must guess the section names.

## Reproduction steps

1. Settings › Appearance: turn off "Redesigned interface".
2. Open Settings from the gear.

## Measurements

Sidebar label width 120px.

## Technical observations

Fixed sidebar width.

## Suggested correction

Widen the sidebar to fit the longest label, or allow wrapping.

## Evidence

- Original: [ISSUE-048-original.png](../evidence/screenshots/original/ISSUE-048-original.png) (copy of `S2-classic-settings.png`)
- Annotated: [ISSUE-048-annotated.png](../evidence/screenshots/annotated/ISSUE-048-annotated.png)
- Close-up: [ISSUE-048-closeup.png](../evidence/screenshots/closeups/ISSUE-048-closeup.png) (from `S2-classic-settings.png`, crop [60, 410, 200, 310])
- Measurements: [S2-classic-settings.json](../evidence/measurements/S2-classic-settings.json)

![annotated](../evidence/screenshots/annotated/ISSUE-048-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
