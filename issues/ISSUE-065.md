# ISSUE-065 · A rejected command is recorded as “Ran” in the collapsed transcript

| Field | Value |
|---|---|
| Severity | P2 |
| Category | Content |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Chat · tool approval and completed tool card |
| Application version | 0.23.6+1294 |
| Window dimensions | 1526 × 820 |
| Theme | Mono · Dark · Blue |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

After Reject, the persistent tool-card title implies that the proposed command executed.

## Expected behavior

The collapsed result should identify a rejected command without requiring the user to expand it.

## Actual behavior

The title said “Ran chmod 777 audit-permission.txt.” Its expanded output reported exit −1 and “BLOCKED: Command denied by user.” The disposable file still had mode 0600.

## User impact

The transcript gives the user a false account of whether an operation they refused took effect.

## Reproduction steps

1. Ask the local fixture to propose a permission change on its inert test file.
2. Reject the approval request and read the resulting collapsed tool card.
3. Expand it and compare the status with the observed file permissions.

## Measurements

The file had mode 0600 before and after rejection. The same row displayed the Ran title and a denial in its expanded body.

## Technical observations

The installed gateway produced the denial and the renderer supplied the Ran title. The loopback provider only proposed the command and returned a fixed final reply.

## Suggested correction

Use the tool result to distinguish rejected, failed and executed actions in the collapsed title.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-065-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-065-annotated.png) from R3-review-denial-detail.png.
- [Original](../evidence/screenshots/original/ISSUE-065-original-2.png) and [annotation](../evidence/screenshots/annotated/ISSUE-065-annotated-2.png) from R3-review-denied-collapsed.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-065-closeup.png)
- [Recording](../evidence/videos/ISSUE-065-reproduction.mp4)
- [Measurement · review-approval-wide.json](../evidence/measurements/revalidation/review-approval-wide.json)
- [Measurement · review-denied-collapsed.json](../evidence/measurements/revalidation/review-denied-collapsed.json)
- [Measurement · review-denial-detail.json](../evidence/measurements/revalidation/review-denial-detail.json)
- [Measurement · review-local-requests.json](../evidence/measurements/revalidation/review-local-requests.json)

![ISSUE-065 annotation](../evidence/screenshots/annotated/ISSUE-065-annotated.png)
