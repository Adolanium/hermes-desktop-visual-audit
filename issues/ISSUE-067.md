# ISSUE-067 · Separated diff hunks have no line ranges or omitted-line count

| Field | Value |
|---|---|
| Severity | P3 |
| Category | Content |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Review · multi-hunk diff |
| Application version | 0.23.6+1294 |
| Window dimensions | 1526 × 820 |
| Theme | Mono · Dark · Blue |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

Two changes far apart in one source file are displayed as runs of context separated by one blank row. The rendered review supplies no source coordinates for either block.

## Expected behavior

Show a hunk range or an omitted-line count at each discontinuity so a reader can locate the changes.

## Actual behavior

The fixture has two seven-line Git hunks starting at lines 8 and 79. The end of the first block and the beginning of the second appear one blank row apart.

## User impact

A reviewer cannot determine from the pane whether the changes are adjacent or dozens of lines apart.

## Reproduction steps

1. Change lines 11 and 82 of the same file while retaining the intervening source.
2. Open that file in Review and scroll through the transition between hunks.
3. Compare the rendered boundary with the two ranges returned by Git.

## Measurements

Git reported ranges 8–14 and 79–85, omitting 64 intervening source lines. The renderer placed a 20 px blank row between the two blocks and displayed no range label.

## Technical observations

The live DOM records the adjacent context rows and their y coordinates. The fixture receipt preserves both original Git hunk headers.

## Suggested correction

Render a range or a labeled 64-lines-omitted separator at the boundary.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-067-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-067-annotated.png) from R3-review-hunks-top.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-067-closeup.png)
- [Measurement · review-hunks-top.json](../evidence/measurements/revalidation/review-hunks-top.json)
- [Measurement · review-hunks-bottom.json](../evidence/measurements/revalidation/review-hunks-bottom.json)
- [Measurement · review-git-hunks.json](../evidence/measurements/revalidation/review-git-hunks.json)

![ISSUE-067 annotation](../evidence/screenshots/annotated/ISSUE-067-annotated.png)
