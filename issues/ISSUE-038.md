# ISSUE-038: Quarter tiling cannot fit on a 1080p display: the 620px minimum height makes the window overlap the next quarter

## Recheck on 0.23.6+1294

**Reproduced** · The native Window › Move & Resize › Top Left action produced a 960 × 620 window. The earlier overlap with a second app remains an inference.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-038-annotated.png) · [quarter-tile-current](../evidence/screenshots/original/R3-quarter-tile-current.png) · [quarter-tile-current measurements](../evidence/measurements/revalidation/quarter-tile-current.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Responsive |
| Platform scope | MACOS |
| Affected screen | Window tiling (Window › Move & Resize) on a 1920×1080 display |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | Quarter tile requested 960×520 → window stays 960×620 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always on 1080p |

## Description

macOS quarter tiling asks for roughly 960×520 on a 1920×1080 screen. Hermes enforces a 620px minimum height, so the window stays 960×620 and overlaps the quarter below it. Left-half tiling (960×960) works but lands below the 1024px chat-list breakpoint (ISSUE-008).

## Expected behavior

A minimum height that fits a quarter tile on common 1080p displays, or a layout that still works at about 520px tall.

## Actual behavior

Window remains 960×620 after Window › Move & Resize › top-left quarter.

## Why this is a problem

Tiling is a common macOS workflow; the window spills into neighbouring tiles.

## Reproduction steps

1. On a 1920×1080 display, choose Window › Move & Resize › Top Left (quarter).
2. Check the window size: 960×620 instead of about 960×520.

## Measurements

Native window after quarter tile: 960×620.

## Technical observations

BrowserWindow minHeight 620.

## Suggested correction

Lower minHeight (e.g. 480–520) and verify the composer/nav still fit.

## Evidence

- Original: [ISSUE-038-original.png](../evidence/screenshots/original/ISSUE-038-original.png) (copy of `S2-tile-quarter-960x620.png`)
- Annotated: [ISSUE-038-annotated.png](../evidence/screenshots/annotated/ISSUE-038-annotated.png)
- Close-up: [ISSUE-038-closeup.png](../evidence/screenshots/closeups/ISSUE-038-closeup.png) (from `NATIVE-S2-quarter-tile-960x620.jpg`, full frame)
- Measurements: [S2-tile-quarter-960x620.json](../evidence/measurements/S2-tile-quarter-960x620.json)

![annotated](../evidence/screenshots/annotated/ISSUE-038-annotated.png)
