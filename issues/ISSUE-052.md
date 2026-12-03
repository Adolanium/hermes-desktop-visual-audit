# ISSUE-052 · Log filters and search are clipped beyond the Command Center window

| Field | Value |
|---|---|
| Severity | P2 |
| Category | Overflow |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Command Center › System › Recent logs |
| Application version | 0.23.6+1294 |
| Window dimensions | 400 × 620 |
| Theme | Mono · Dark · Blue |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

The log grid allows a child to grow beyond its track. The filter bar follows the wide log content past the window edge.

## Expected behavior

Filter controls should wrap within the visible panel. Long log lines can scroll inside the log viewer.

## Actual behavior

At minimum width the user sees the Recent logs heading and clipped lines. The log-search field starts 236 px beyond the right edge.

## User impact

Users lose pointer access to the controls needed to locate a specific log entry.

## Reproduction steps

1. Open the command palette and choose System under Command Center, or choose Usage and switch to System.
2. Resize the window to 400 × 620 and inspect Recent logs.
3. Widen the window and compare the filter row.

## Measurements

The grid track measures 336 px, its log child 758 px, and the main container 400 px with scrollWidth 790. The search input begins at x=636.

## Technical observations

The main container uses overflow:hidden. The horizontal overflow includes the toolbar on the same grid item as the log.

## Suggested correction

Allow the grid child to shrink, constrain the log body separately and wrap the filter and search controls.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-052-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-052-annotated.png) from R3-system-log-filters.png.
- [Original](../evidence/screenshots/original/ISSUE-052-original-2.png) and [annotation](../evidence/screenshots/annotated/ISSUE-052-annotated-2.png) from R3-center-system.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-052-closeup.png)
- [Recording](../evidence/videos/ISSUE-052-reproduction.mp4)
- [Measurement · system-log-filters.json](../evidence/measurements/revalidation/system-log-filters.json)
- [Measurement · center-system.json](../evidence/measurements/revalidation/center-system.json)

![ISSUE-052 annotation](../evidence/screenshots/annotated/ISSUE-052-annotated.png)
