# ISSUE-061 · Keyboard navigation skips every changed file in Review

| Field | Value |
|---|---|
| Severity | P2 |
| Category | Accessibility |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Review · changed-file tree |
| Application version | 0.23.6+1294 |
| Window dimensions | 1526 × 820 |
| Theme | Mono · Dark · Blue |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

The changed-file rows respond to a pointer. Tab passes directly from the last scope button to the commit-message field.

## Expected behavior

Keyboard users should be able to select a changed file and open its diff.

## Actual behavior

The file rows are outside sequential focus. The accessibility tree exposes the sampled .nvmrc row as a group. The next six Tab presses reached the commit field, Generate commit message, the agent PR action and then main navigation.

## User impact

Keyboard users can reach the controls for committing the changes before they can inspect a single file.

## Reproduction steps

1. Open a disposable chat in a changed Git workspace and open Review with ⌘G.
2. Move focus to Last turn in the scope row, leave the pointer outside the tree, then press Tab.
3. Compare the resulting focus with clicking a filename.

## Measurements

The sampled file row was 24 px tall and had tabIndex −1. Clicking .nvmrc opened its +1/−1 diff. The focus jump also reproduced in a second workspace.

## Technical observations

The live accessibility query returned a group for .nvmrc. The DOM trace records focus after each actual Tab press.

## Suggested correction

Give the changed-file list a keyboard selection model and open the selected file with Enter.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-061-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-061-annotated.png) from R3-review-keyboard-first-tab.png.
- [Original](../evidence/screenshots/original/ISSUE-061-original-2.png) and [annotation](../evidence/screenshots/annotated/ISSUE-061-annotated-2.png) from R3-review-tree-pointer.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-061-closeup.png)
- [Recording](../evidence/videos/ISSUE-061-reproduction.mp4)
- [Measurement · review-keyboard-first-tab.json](../evidence/measurements/revalidation/review-keyboard-first-tab.json)
- [Measurement · review-tree-keyboard.json](../evidence/measurements/revalidation/review-tree-keyboard.json)
- [Measurement · review-tree-pointer.json](../evidence/measurements/revalidation/review-tree-pointer.json)

![ISSUE-061 annotation](../evidence/screenshots/annotated/ISSUE-061-annotated.png)
