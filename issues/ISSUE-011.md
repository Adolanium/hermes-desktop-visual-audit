# ISSUE-011: Settings header is fixed at 191px (31% of a 620px window) with a ~110px empty band, and content is hard-clipped under it

## Recheck on 0.23.6+1294

**Reproduced** · The Appearance scrolling region starts at y=191 in an 820 px window. The short-window capture shows the cost of the fixed header.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-011-annotated.png) · [appearance-header](../evidence/screenshots/original/R3-appearance-header.png) · [appearance-header measurements](../evidence/measurements/revalidation/appearance-header.json) · [matrix-compact-appearance](../evidence/screenshots/original/R3-matrix-compact-appearance.png) · [matrix-compact-appearance measurements](../evidence/measurements/revalidation/matrix-compact-appearance.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P2** |
| Category | Spacing |
| Platform scope | SHARED |
| Affected screen | Settings pages (all sections) |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1100×620 and 1100×820 (also 1526×820) |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

Every Settings section keeps the breadcrumb and large title in a non-scrolling header that starts at y=111 and ends at y=191. The area above the breadcrumb is empty. The scrolling area begins at y=191 with no divider or fade, so rows are sliced mid-line as you scroll (e.g. the "Floating Composer" title cut in half, colour swatches cut horizontally).

## Expected behavior

Header aligned with other pages (title near y≈30) and either scrolls away or collapses to a compact sticky bar with a divider.

## Actual behavior

Fixed header 191px; scroll viewport 622px at 820 high and only 422px at 620 high.

## Why this is a problem

Wastes nearly a third of the vertical space on small windows and makes scrolling look broken.

## Reproduction steps

1. Open Settings › Appearance.
2. Resize the window to 620px tall.
3. Scroll the page and watch the content under the title.

## Measurements

Breadcrumb y=111; scroll container top y=191; header share 23% (820) / 31% (620). Other top-level pages start their title at y≈30.

## Technical observations

Scroll container "h-full min-h-0 overflow-y-auto" begins below a static header block.

## Suggested correction

Reduce top padding to match other pages and put the header inside the scroll container (or make it a compact sticky bar with a border/fade).

## Evidence

- Original: [ISSUE-011-original.png](../evidence/screenshots/original/ISSUE-011-original.png) (copy of `ISS-settings-sticky-header-1100x620.png`)
- Annotated: [ISSUE-011-annotated.png](../evidence/screenshots/annotated/ISSUE-011-annotated.png)
- Original: [ISSUE-011-original-2.png](../evidence/screenshots/original/ISSUE-011-original-2.png) (copy of `SCR-Settings-Appearance-Advanced-6.png`)
- Annotated: [ISSUE-011-annotated-2.png](../evidence/screenshots/annotated/ISSUE-011-annotated-2.png)
- Close-up: [ISSUE-011-closeup.png](../evidence/screenshots/closeups/ISSUE-011-closeup.png) (from `SCR-Settings-Appearance-Advanced-6.png`, crop [440, 100, 860, 130])
- Measurements: [ISS-settings-sticky-header-1100x620.json](../evidence/measurements/ISS-settings-sticky-header-1100x620.json)
- Measurements: [SCR-Settings-Appearance-Advanced-6.json](../evidence/measurements/SCR-Settings-Appearance-Advanced-6.json)

![annotated](../evidence/screenshots/annotated/ISSUE-011-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
