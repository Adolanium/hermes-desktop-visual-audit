# ISSUE-024: Nested scroll areas inside the scrolling Settings page (theme gallery max-h 384px, pet picker 288px)

## Recheck on 0.23.6+1294

**Reproduced** · The theme list measured 384/830 px and the pet list 288/1372 px for visible/content height inside the Settings scroller.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-024-annotated.png) · [appearance-scrolls](../evidence/screenshots/original/R3-appearance-scrolls.png) · [appearance-scrolls measurements](../evidence/measurements/revalidation/appearance-scrolls.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Interaction |
| Platform scope | SHARED |
| Affected screen | Settings › Appearance › Advanced (theme gallery, pet picker) |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

The theme gallery and the pet list each have their own vertical scrollbar inside the already-scrolling page. Wheel scrolling over them gets captured, and their own scrollbars appear next to the page scrollbar.

## Expected behavior

Show a limited grid with "Show all", or let the content flow in the page scroll.

## Actual behavior

Two inner scrollers (830px and 1372px of content).

## Why this is a problem

Scroll-trapping is disorienting, especially with trackpads.

## Reproduction steps

1. Settings › Appearance › Advanced.
2. Scroll through Theme and Choose a pet.

## Measurements

.max-h-96 (384px, scrollHeight 830); .h-72 (288px, scrollHeight 1372).

## Technical observations

—

## Suggested correction

Remove inner overflow or paginate.

## Evidence

- Original: [ISSUE-024-original.png](../evidence/screenshots/original/ISSUE-024-original.png) (copy of `SCR-Settings-Appearance-Advanced-6.png`)
- Annotated: [ISSUE-024-annotated.png](../evidence/screenshots/annotated/ISSUE-024-annotated.png)
- Measurements: [SCR-Settings-Appearance-Advanced-6.json](../evidence/measurements/SCR-Settings-Appearance-Advanced-6.json)

![annotated](../evidence/screenshots/annotated/ISSUE-024-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
