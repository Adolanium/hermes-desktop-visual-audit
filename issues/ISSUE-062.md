# ISSUE-062 · Review uses color alone to identify added and removed lines

| Field | Value |
|---|---|
| Severity | P2 |
| Category | Accessibility |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Review · selected file diff |
| Application version | 0.23.6+1294 |
| Window dimensions | 1526 × 820 |
| Theme | Mono · Dark · Blue |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

The line-by-line change type disappears when the colored fills and overview strip cannot be distinguished.

## Expected behavior

Each changed line should have a visible change marker and an accessible addition or deletion label.

## Actual behavior

For the one-line replacement, the diff shows 26 followed by 30. Neither line includes a sign, a change-type label or generated leading content. The header supplies aggregate counts.

## User impact

A reader who cannot distinguish the fills has to infer which value was removed and which replaced it.

## Reproduction steps

1. Open the uncommitted diff for .nvmrc after replacing 26 with 30.
2. Compare the file-level +1/−1 counts with the signs and labels on the actual rows.
3. Select the multi-hunk file and compare another set of added and removed rows.

## Measurements

Both colored rows measured 20 px high. Their text was exactly 26 and 30. Both aria-label values were empty and neither row had generated before or after content.

## Technical observations

The live DOM and screenshots record the red and green row backgrounds and matching strip. Git independently identifies 26 as deleted and 30 as added.

## Suggested correction

Render a stable + or − in a gutter and expose addition or deletion to assistive technology.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-062-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-062-annotated.png) from R3-review-diff-color-detail.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-062-closeup.png)
- [Recording](../evidence/videos/ISSUE-062-reproduction.mp4)
- [Measurement · review-diff-color-detail.json](../evidence/measurements/revalidation/review-diff-color-detail.json)
- [Measurement · review-diff-color-hunks.json](../evidence/measurements/revalidation/review-diff-color-hunks.json)

![ISSUE-062 annotation](../evidence/screenshots/annotated/ISSUE-062-annotated.png)
