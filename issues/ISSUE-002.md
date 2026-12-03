# ISSUE-002: Markdown renderer turns a lone "*" before punctuation into an unterminated <em>: a character is dropped and the rest of the paragraph is italicised

## Recheck on 0.23.6+1294

**Reproduced** · The existing cron reply still renders two asterisks followed by 145 italic characters. The archived source comparison has three asterisks.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-002-annotated.png) · [cron-chat](../evidence/screenshots/original/R3-cron-chat.png) · [cron-chat measurements](../evidence/measurements/revalidation/cron-chat.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P1** |
| Category | Typography |
| Platform scope | SHARED |
| Affected screen | Chat transcript — assistant markdown rendering |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always (when "*" is immediately followed by punctuation and has no closing partner). "0 8 * * * and" in a later message rendered correctly. |

## Description

The stored assistant message is: Paused "Daily AI & Tech Brief" (0 8 * * *) — no more runs… The transcript renders "(0 8 * * " followed by an <em> that runs to the end of the paragraph. The final "*" of the cron expression disappears and everything after it is italic. CommonMark would leave an unclosed "*" as a literal asterisk; this looks like the streaming "auto-close incomplete markdown" repair also being applied to finished messages.

## Expected behavior

Text identical to the stored message: "(0 8 * * *)" with all five fields and no italics.

## Actual behavior

Rendered HTML: Paused "Daily AI &amp; Tech Brief" (0 8 * * <em>) — no more runs. …delete it.</em>

## Why this is a problem

It silently changes content. A user who copies the schedule gets an invalid 4-field cron expression, and the visual emphasis suggests meaning that is not there. Cron expressions, globs (*.js) and math are common in agent output.

## Reproduction steps

1. Open the chat "Stop cron jobs for AI briefs" (or ask the agent for a sentence containing "(0 8 * * *)").
2. Read the final assistant paragraph.
3. Compare with the raw message (state.db messages.content).

## Measurements

The stored expression has five fields, including three literal asterisks. The rendered expression shows four fields, including two literal asterisks. The earlier DOM inspection recorded 172 characters of unintended emphasis.

## Technical observations

DOM: p.innerHTML contains "(0 8 * * <em>) — no more runs …</em>". Source verified read-only via sqlite3 ~/.hermes/state.db. Renderer markers show data-streamdown attributes (Streamdown/remend-style incomplete-markdown repair).

## Suggested correction

Only run incomplete-markdown repair on the live streaming tail, never on completed messages; or use a CommonMark-compliant emphasis pass for finalized content. Add a regression test with "(0 8 * * *)".

## Evidence

- Original: [ISSUE-002-original.png](../evidence/screenshots/original/ISSUE-002-original.png) (copy of `SCR-Chat-existing-top.png`)
- Annotated: [ISSUE-002-annotated.png](../evidence/screenshots/annotated/ISSUE-002-annotated.png)
- Close-up: [ISSUE-002-closeup.png](../evidence/screenshots/closeups/ISSUE-002-closeup.png) (from `SCR-Chat-existing-top.png`, crop [570, 262, 920, 56])
- Measurements: [SCR-Chat-existing-top.json](../evidence/measurements/SCR-Chat-existing-top.json)

![annotated](../evidence/screenshots/annotated/ISSUE-002-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
