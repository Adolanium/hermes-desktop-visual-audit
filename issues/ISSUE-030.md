# ISSUE-030: Shrinking the window with a long draft leaves the caret out of view (composer shows lines 12–22 while the caret is on line 30)

## Recheck on 0.23.6+1294

**Reproduced** · After shrinking, the editor ended at y=440 and the caret began at y=460.3. The transient draft was cleared.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-030-annotated.png) · [draft-multiline](../evidence/screenshots/original/R3-draft-multiline.png) · [draft-multiline measurements](../evidence/measurements/revalidation/draft-multiline.json) · [draft-resize](../evidence/screenshots/original/R3-draft-resize.png) · [draft-resize measurements](../evidence/measurements/revalidation/draft-resize.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Responsive |
| Platform scope | SHARED |
| Affected screen | Composer — long draft while resizing |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 → 800×620 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

With a 30-line draft the composer caps at 288px and shows the last lines. After resizing to 800×620 the composer shrinks but keeps its old scrollTop, so the caret line is hidden below the visible area.

## Expected behavior

Composer keeps the caret (or bottom) in view after a resize.

## Actual behavior

Visible lines 12–22; caret on line 30.

## Why this is a problem

Users typing lose sight of where they are.

## Reproduction steps

1. Type ~30 lines in the composer (Shift+Enter).
2. Resize the window to 800×620.

## Measurements

Editor max-height 288px; scrollHeight 672px.

## Technical observations

No scroll-into-view of selection on resize.

## Suggested correction

On resize, call selection scrollIntoView / pin to bottom when caret was at end.

## Evidence

- Original: [ISSUE-030-original.png](../evidence/screenshots/original/ISSUE-030-original.png) (copy of `CMP-04-multiline-30.png`)
- Annotated: [ISSUE-030-annotated.png](../evidence/screenshots/annotated/ISSUE-030-annotated.png)
- Original: [ISSUE-030-original-2.png](../evidence/screenshots/original/ISSUE-030-original-2.png) (copy of `RSZ-composer30lines-800x600.png`)
- Annotated: [ISSUE-030-annotated-2.png](../evidence/screenshots/annotated/ISSUE-030-annotated-2.png)
- Measurements: [CMP-04-multiline-30.json](../evidence/measurements/CMP-04-multiline-30.json)
- Measurements: [RSZ-composer30lines-800x600.json](../evidence/measurements/RSZ-composer30lines-800x600.json)

![annotated](../evidence/screenshots/annotated/ISSUE-030-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
