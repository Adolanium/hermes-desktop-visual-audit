# ISSUE-041: Voice menu exposes developer configuration text and puts the disabled-reason line in its own clickable menu item

## Recheck on 0.23.6+1294

**Reproduced** · A disabled GPT-Live radio is followed by a separate non-disabled menuitem containing the explanation and config keys.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-041-annotated.png) · [voice-roles](../evidence/screenshots/original/R3-voice-roles.png) · [voice-roles measurements](../evidence/measurements/revalidation/voice-roles.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Content |
| Platform scope | SHARED |
| Affected screen | Composer › Voice menu |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always without an OpenAI key |

## Description

The Voice menu shows "Voice conversation — no OpenAI API key (set OPENAI_API_KEY or voice.gpt_live.api_key)". The text names an environment variable and a config key, which most users cannot act on in the GUI. That line is a separate role="menuitem" after the disabled "GPT-Live" radio, so it is focusable and announced as an action rather than as the reason GPT-Live is disabled. Some rows have icons and others do not.

## Expected behavior

A plain-language reason attached to the disabled option ("Needs an OpenAI API key — Add key"), linking to the provider settings.

## Actual behavior

menuitem "Voice conversation / no OpenAI API key (set OPENAI_API_KEY or voice.gpt_live.api_key)".

## Why this is a problem

Confusing for non-developers; extra focus stop for keyboard and screen-reader users.

## Reproduction steps

1. Open any chat.
2. Click the microphone (Voice) button in the composer.

## Measurements

Menu: 10 roles, including the extra menuitem at y≈590.

## Technical observations

Disabled radio + sibling menuitem for the hint.

## Suggested correction

Render the hint as aria-describedby text of the disabled radio, in plain language, with a settings link.

## Evidence

- Original: [ISSUE-041-original.png](../evidence/screenshots/original/ISSUE-041-original.png) (copy of `S2-voice-after-click.png`)
- Annotated: [ISSUE-041-annotated.png](../evidence/screenshots/annotated/ISSUE-041-annotated.png)
- Close-up: [ISSUE-041-closeup.png](../evidence/screenshots/closeups/ISSUE-041-closeup.png) (from `S2-voice-after-click.png`, crop [236, 436, 404, 306])
- Measurements: [S2-voice-after-click.json](../evidence/measurements/S2-voice-after-click.json)

![annotated](../evidence/screenshots/annotated/ISSUE-041-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
