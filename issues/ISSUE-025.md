# ISSUE-025: Markdown H2 is only 16.1px against 14px body text, so headings barely stand out

## Recheck on 0.23.6+1294

**Reproduced** · The Rendering Check H2 measured 16.1 px in the stored audit conversation.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-025-annotated.png) · [conversation-top](../evidence/screenshots/original/R3-conversation-top.png) · [conversation-top measurements](../evidence/measurements/revalidation/conversation-top.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Typography |
| Platform scope | SHARED |
| Affected screen | Chat transcript — markdown headings |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

"## Rendering Check" renders at 16.1px / 600 weight; list and paragraph text is 14px / 400. The hierarchy relies on weight alone.

## Expected behavior

Clear scale step for H1–H3 (e.g. 20/18/16px) in assistant messages.

## Actual behavior

H2 16.1px.

## Why this is a problem

Long structured answers are harder to scan.

## Reproduction steps

1. Ask for a reply with an H2 heading (or open "Reply with a H2 heading").

## Measurements

H2 16.1px/20.9px line-height, margin 20/8px; body 14px/22.4px.

## Technical observations

—

## Suggested correction

Increase heading sizes in the conversation typography scale.

## Evidence

- Original: [ISSUE-025-original.png](../evidence/screenshots/original/ISSUE-025-original.png) (copy of `SEND-03-response-top.png`)
- Annotated: [ISSUE-025-annotated.png](../evidence/screenshots/annotated/ISSUE-025-annotated.png)
- Measurements: [SEND-03-response-top.json](../evidence/measurements/SEND-03-response-top.json)

![annotated](../evidence/screenshots/annotated/ISSUE-025-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
