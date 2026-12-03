# ISSUE-027: Long code lines scroll horizontally with no visible scrollbar or fade, so the cut-off looks like the end of the line

## Recheck on 0.23.6+1294

**Reproduced** · A code block measured 882 px inside for 1,848 px of content. The resting screenshot has no visible end-of-line overflow cue.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-027-annotated.png) · [conversation-code](../evidence/screenshots/original/R3-conversation-code.png) · [conversation-code measurements](../evidence/measurements/revalidation/conversation-code.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Overflow |
| Platform scope | MACOS |
| Affected screen | Chat transcript — code blocks with long lines |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always on macOS (overlay scrollbars) |

## Description

A 300-character bash line renders in a code block 882px wide with scrollWidth 1848px. With macOS overlay scrollbars nothing indicates more content; the text is hard-cut at the right edge ("| xa").

## Expected behavior

A right-edge fade/shadow or always-visible thin scrollbar when content overflows, or a wrap toggle.

## Actual behavior

Hard cut, no affordance.

## Why this is a problem

Users copy or read incomplete commands.

## Reproduction steps

1. Ask for a code block with a ~300-character single line.
2. Look at the right edge of the code block.

## Measurements

pre: clientWidth 882, scrollWidth 1848.

## Technical observations

overflow-x:auto on pre; macOS hides overlay scrollbars until scroll.

## Suggested correction

Add overflow shadows or a wrap toggle.

## Evidence

- Original: [ISSUE-027-original.png](../evidence/screenshots/original/ISSUE-027-original.png) (copy of `SEND-04-second-response-top.png`)
- Annotated: [ISSUE-027-annotated.png](../evidence/screenshots/annotated/ISSUE-027-annotated.png)
- Close-up: [ISSUE-027-closeup.png](../evidence/screenshots/closeups/ISSUE-027-closeup.png) (from `SEND-04-second-response-top.png`, crop [577, 330, 906, 50])
- Measurements: [SEND-04-second-response-top.json](../evidence/measurements/SEND-04-second-response-top.json)

![annotated](../evidence/screenshots/annotated/ISSUE-027-annotated.png)
