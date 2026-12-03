# ISSUE-012: Three segmented controls on one screen use three different visual styles

## Recheck on 0.23.6+1294

**Reproduced** · The Light/Dark, spacing and chat text-size selectors retain visibly different selected treatments in the same settings view.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-012-annotated.png) · [appearance](../evidence/screenshots/original/R3-appearance.png) · [appearance measurements](../evidence/measurements/revalidation/appearance.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P2** |
| Category | Visual Consistency |
| Platform scope | SHARED |
| Affected screen | Settings › Appearance |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

Light/Dark: borderless track, selected = solid blue fill. Comfortable/Compact: bordered track, selected = solid blue fill with inset border. Small/Default/Large: outlined track, selected = dark navy fill with blue border, plus different height and corner radius. The Advanced section uses the navy style throughout.

## Expected behavior

One segmented-control component with one selected style.

## Actual behavior

Three styles on the same card stack, which makes "selected" look different from row to row.

## Why this is a problem

Users read different styles as different control types; it looks unfinished.

## Reproduction steps

1. Open Settings › Appearance.
2. Compare the Light/Dark, Spacing and Text size controls.

## Measurements

Light/Dark 123×34; Comfortable/Compact 205×36; Small/Default/Large 228×36, selected fill navy rgb(…) vs blue rgb(0,0,242).

## Technical observations

At least two component variants (aria-pressed buttons with different class sets).

## Suggested correction

Consolidate to one SegmentedControl variant.

## Evidence

- Original: [ISSUE-012-original.png](../evidence/screenshots/original/ISSUE-012-original.png) (copy of `SCR-Settings-Appearance-1526x820.png`)
- Annotated: [ISSUE-012-annotated.png](../evidence/screenshots/annotated/ISSUE-012-annotated.png)
- Close-up: [ISSUE-012-closeup.png](../evidence/screenshots/closeups/ISSUE-012-closeup.png) (from `SCR-Settings-Appearance-1526x820.png`, crop [990, 280, 260, 340])
- Measurements: [SCR-Settings-Appearance-1526x820.json](../evidence/measurements/SCR-Settings-Appearance-1526x820.json)

![annotated](../evidence/screenshots/annotated/ISSUE-012-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
