# ISSUE-063 · Review hides the contents of an untracked folder until it is staged

| Field | Value |
|---|---|
| Severity | P2 |
| Category | Interaction |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Review · untracked directories |
| Application version | 0.23.6+1294 |
| Window dimensions | 1526 × 820 |
| Theme | Mono · Dark · Blue |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

A new folder is presented as one selectable file. Opening it gives an empty diff and no way to inspect its contents within Review.

## Expected behavior

Untracked folders should expand into their individual files before staging, with added content available for inspection.

## Actual behavior

Both list and tree views showed plots as a single entry and displayed “No diff to show.” Staging the folder exposed autumn.txt and spring.txt. Selecting spring.txt then displayed its added line.

## User impact

Reviewers have to change the index or leave the Review pane to inspect new files.

## Reproduction steps

1. In an ordinary Git workspace, add two new text files under a previously untracked folder.
2. Select the folder in the uncommitted list and tree.
3. Stage that disposable folder and open one of the resulting individual rows.

## Measurements

Git listed two untracked files while Review showed one row and zero diff lines. After staging both files, Review displayed both names with +1 each. A separate four-file folder reproduced the empty pre-stage view.

## Technical observations

The paired receipts include the actual Git porcelain output and a directory listing. The two-file control used an ordinary index without sparse checkout.

## Suggested correction

Enumerate untracked children for Review and show new-file content before staging.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-063-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-063-annotated.png) from R3-review-ordinary-tree.png.
- [Original](../evidence/screenshots/original/ISSUE-063-original-2.png) and [annotation](../evidence/screenshots/annotated/ISSUE-063-annotated-2.png) from R3-review-ordinary-individual.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-063-closeup.png)
- [Recording](../evidence/videos/ISSUE-063-reproduction.mp4)
- [Measurement · review-ordinary-list.json](../evidence/measurements/revalidation/review-ordinary-list.json)
- [Measurement · review-ordinary-tree.json](../evidence/measurements/revalidation/review-ordinary-tree.json)
- [Measurement · review-ordinary-staged.json](../evidence/measurements/revalidation/review-ordinary-staged.json)
- [Measurement · review-ordinary-individual.json](../evidence/measurements/revalidation/review-ordinary-individual.json)
- [Measurement · review-untracked-directory-tree.json](../evidence/measurements/revalidation/review-untracked-directory-tree.json)

![ISSUE-063 annotation](../evidence/screenshots/annotated/ISSUE-063-annotated.png)
