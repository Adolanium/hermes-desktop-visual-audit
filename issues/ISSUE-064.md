# ISSUE-064 · An open file preview pushes most of Review outside the window

| Field | Value |
|---|---|
| Severity | P2 |
| Category | Responsive |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Chats · file preview and Review side by side |
| Application version | 0.23.6+1294 |
| Window dimensions | 1526 × 820, 1250 × 720 and 1100 × 720 |
| Theme | Mono · Dark · Blue |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

Shrinking a chat with both file Preview and Review open moves the Review pane past the right edge. The shell offers no horizontal page scroll to reach the hidden controls.

## Expected behavior

Keep Review reachable by resizing the panes or offering an explicit way to switch between them at this width.

## Actual behavior

At 1100 px, only 25 px of the 280 px Review pane remained on screen. Stage all, Refresh tree and Close were outside the viewport. Closing Preview exposed a usable Review pane at the same width.

## User impact

On a laptop-sized window the user loses the file diff and its actions while the pane is still open.

## Reproduction steps

1. Open a file preview in chat, then open a populated Review pane with ⌘G.
2. Resize the window from 1526 px to 1250 px and then 1100 px wide.
3. Close the preview and compare Review at 1100 px again.

## Measurements

At 1100 px the pane spanned x = 1075–1355. At 1250 px it started at x = 1108 and ended at 1388. At 1100 px without Preview it fit between x = 749.9 and 1093. The document width stayed 1100 px.

## Technical observations

Hit tests at the offscreen button centers failed. The same controls were hittable at full width. Existing ISSUE-051 concerns the workspace picker inside the composer.

## Suggested correction

Constrain adjacent pane widths to available space or switch one pane into a tab before its header actions leave the viewport.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-064-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-064-annotated.png) from R3-review-two-panes-1100.png.
- [Original](../evidence/screenshots/original/ISSUE-064-original-2.png) and [annotation](../evidence/screenshots/annotated/ISSUE-064-annotated-2.png) from R3-review-review-alone-1100.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-064-closeup.png)
- [Recording](../evidence/videos/ISSUE-064-reproduction.mp4)
- [Measurement · review-two-panes-wide.json](../evidence/measurements/revalidation/review-two-panes-wide.json)
- [Measurement · review-two-panes-1250.json](../evidence/measurements/revalidation/review-two-panes-1250.json)
- [Measurement · review-two-panes-1100.json](../evidence/measurements/revalidation/review-two-panes-1100.json)
- [Measurement · review-review-alone-1100.json](../evidence/measurements/revalidation/review-review-alone-1100.json)

![ISSUE-064 annotation](../evidence/screenshots/annotated/ISSUE-064-annotated.png)
