# ISSUE-026: Voice menu exposes config keys ("set OPENAI_API_KEY or voice.gpt_live.api_key") and opens leftward over the sidebar while the adjacent "+" menu opens rightward

## Recheck on 0.23.6+1294

**Reproduced** · The microphone menu opens to the left of the composer control and displays configuration keys. The adjacent Add context menu uses the other alignment.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-026-annotated.png) · [voice-menu](../evidence/screenshots/original/R3-voice-menu.png) · [voice-menu measurements](../evidence/measurements/revalidation/voice-menu.json) · [context-menu](../evidence/screenshots/original/R3-context-menu.png) · [context-menu measurements](../evidence/measurements/revalidation/context-menu.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Interaction |
| Platform scope | SHARED |
| Affected screen | Composer — Voice menu |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

The voice popover is end-aligned to the mic button and extends 400px left over the chat list. The neighbouring "+" (Add context) menu is start-aligned. The "Voice conversation" option shows a developer-facing configuration hint and does not look disabled.

## Expected behavior

Consistent alignment for adjacent composer menus; user-facing copy (e.g. "Add an OpenAI key in Settings") and a clear disabled state.

## Actual behavior

Menu x 240–637 over the sidebar.

## Why this is a problem

Inconsistent placement and jargon.

## Reproduction steps

1. Click the microphone button in the composer.

## Measurements

Popover 397×302 at (240,438).

## Technical observations

—

## Suggested correction

Align start like the "+" menu; rewrite the hint with a Settings link.

## Evidence

- Original: [ISSUE-026-original.png](../evidence/screenshots/original/ISSUE-026-original.png) (copy of `POP-composer-Voice.png`)
- Annotated: [ISSUE-026-annotated.png](../evidence/screenshots/annotated/ISSUE-026-annotated.png)
- Close-up: [ISSUE-026-closeup.png](../evidence/screenshots/closeups/ISSUE-026-closeup.png) (from `POP-composer-Voice.png`, crop [230, 430, 420, 320])
- Measurements: [POP-composer-Voice.json](../evidence/measurements/POP-composer-Voice.json)

![annotated](../evidence/screenshots/annotated/ISSUE-026-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
