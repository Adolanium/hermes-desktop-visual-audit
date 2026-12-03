# ISSUE-005: Tool activity label truncated to 107px ("Reading tool deta…") although the card has ~650px of free space

## Recheck on 0.23.6+1294

**Reproduced** · Reading tool details still overflowed a 107 px text box with 153 px of content.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-005-annotated.png) · [tool-labels](../evidence/screenshots/original/R3-tool-labels.png) · [tool-labels measurements](../evidence/measurements/revalidation/tool-labels.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P2** |
| Category | Overflow |
| Platform scope | SHARED |
| Affected screen | Chat transcript — expanded tool-call card ("Used 2 tools") |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 (all widths) |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

Inside an expanded "Used N tools" card, the step label "Reading tool details · 1 tool" is cut with a fade after "Reading tool deta". The label span has max-width: 70% of a parent that sizes to its content, so the percentage resolves against 153px and caps the label at 107px no matter how wide the card is.

## Expected behavior

The full label is visible; it only truncates when the card itself is too narrow.

## Actual behavior

Visible text "Reading tool deta" with a fade; scrollWidth 153px vs clientWidth 107px.

## Why this is a problem

Tool steps are the main way users follow what the agent did; cutting labels at a fixed tiny width hides that information for no reason.

## Reproduction steps

1. Open a chat where the agent used tools (e.g. "Stop cron jobs for AI briefs").
2. Expand the "Used 2 tools" card.
3. Read the first step label.

## Measurements

span.min-w-0.truncate: max-width 70%, width 107px. Parent button: max-width fit-content, width 153px. Card inner width ≈ 870px.

## Technical observations

Cyclic percentage: max-width % inside a max-content/fit-content parent resolves against the content-sized parent. Ancestor chain recorded in the CDP observations.

## Suggested correction

Remove max-width:70% (or move it to a container with a definite width) and let the flex row shrink with min-width:0.

## Evidence

- Original: [ISSUE-005-original.png](../evidence/screenshots/original/ISSUE-005-original.png) (copy of `SCR-Chat-toolcard-expanded.png`)
- Annotated: [ISSUE-005-annotated.png](../evidence/screenshots/annotated/ISSUE-005-annotated.png)
- Close-up: [ISSUE-005-closeup.png](../evidence/screenshots/closeups/ISSUE-005-closeup.png) (from `SCR-Chat-toolcard-expanded.png`, crop [577, 140, 520, 110])
- Measurements: [SCR-Chat-toolcard-expanded.json](../evidence/measurements/SCR-Chat-toolcard-expanded.json)

![annotated](../evidence/screenshots/annotated/ISSUE-005-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
