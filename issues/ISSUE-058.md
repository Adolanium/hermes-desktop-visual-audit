# ISSUE-058 · Classic status bar cuts off the build number and its trailing indicator

| Field | Value |
|---|---|
| Severity | P2 |
| Category | Overflow |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Classic chat › Advanced status bar |
| Application version | 0.23.6+1294 |
| Window dimensions | 800 × 620 and 400 × 620 |
| Theme | Mono · Light · Blue · Classic shell · Advanced |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

The right-hand status group keeps the full-width version button inside a container that clips its trailing text.

## Expected behavior

The build label and its trailing indicator should remain readable or be represented by a clearly accessible compact control.

## Actual behavior

At 400 px the build label loses the build number and the (+2) suffix. The same footer shows the entire label at 800 px.

## User impact

The user cannot read the running build or the trailing status indicator at the narrow supported window size.

## Reproduction steps

1. Switch to Advanced interface mode and turn off Redesigned interface.
2. Open an existing chat and display the full status bar.
3. Resize from 800 × 620 to 400 × 620 and compare the bottom-right version button.

## Measurements

The 125.3 px version button spans x=325.6–450.9. Its clipping parent ends at x=396. About 55 px of the button extend past that edge.

## Technical observations

The group has overflow-x: clip, clientWidth 222 and scrollWidth 277. The document itself has no horizontal scrollbar.

## Suggested correction

Use a compact status arrangement with an accessible overflow control or shorten lower-priority fields before clipping the version.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-058-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-058-annotated.png) from R3-mode-classic-footer-min.png.
- [Original](../evidence/screenshots/original/ISSUE-058-original-2.png) and [annotation](../evidence/screenshots/annotated/ISSUE-058-annotated-2.png) from R3-mode-classic-footer-wide.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-058-closeup.png)
- [Recording](../evidence/videos/ISSUE-058-reproduction.mp4)
- [Measurement · mode-classic-footer-min.json](../evidence/measurements/revalidation/mode-classic-footer-min.json)
- [Measurement · mode-classic-footer-wide.json](../evidence/measurements/revalidation/mode-classic-footer-wide.json)

![ISSUE-058 annotation](../evidence/screenshots/annotated/ISSUE-058-annotated.png)
