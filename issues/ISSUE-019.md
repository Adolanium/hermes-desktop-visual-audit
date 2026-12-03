# ISSUE-019: Inconsistent focus indicator (browser default ring on text buttons) and Tab order that visits the page before the left navigation

## Recheck on 0.23.6+1294

**Reproduced** · Tab visited the four page actions before Search and the navigation. Open in Settings used an auto outline amid solid outlines.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-019-annotated.png) · [agents-keyboard](../evidence/screenshots/original/R3-agents-keyboard.png) · [agents-keyboard measurements](../evidence/measurements/revalidation/agents-keyboard.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Accessibility |
| Platform scope | SHARED |
| Affected screen | Agents page (keyboard navigation) — representative of app-wide focus handling |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

Most controls show a 2px #8585ff outline when focused, but "Open in Settings" falls back to Chromium's default 1px auto ring in light blue hugging the glyphs. Tab order starts at the page header actions, then content, and only then reaches the left navigation, which is visually first.

## Expected behavior

One focus style everywhere with offset; Tab order following visual order (nav → content), or a skip link.

## Actual behavior

Focus sequence: Import agent → New agent → agent card → Open in Settings → Search → Chats → … → Settings.

## Why this is a problem

Keyboard users get inconsistent cues and an unexpected focus path.

## Reproduction steps

1. Open Agents.
2. Click empty space, then press Tab repeatedly.
3. Watch the focus ring on "Open in Settings".

## Measurements

Default ring: outline auto 1px rgb(153,200,255); custom: solid 2px rgb(133,133,255).

## Technical observations

Text-variant button lacks the focus-visible utility classes.

## Suggested correction

Apply the shared focus-visible style to link-style buttons; reorder DOM or add skip links.

## Evidence

- Original: [ISSUE-019-original.png](../evidence/screenshots/original/ISSUE-019-original.png) (copy of `KBD-tab-04.png`)
- Annotated: [ISSUE-019-annotated.png](../evidence/screenshots/annotated/ISSUE-019-annotated.png)
- Original: [ISSUE-019-original-2.png](../evidence/screenshots/original/ISSUE-019-original-2.png) (copy of `KBD-tab-01.png`)
- Annotated: [ISSUE-019-annotated-2.png](../evidence/screenshots/annotated/ISSUE-019-annotated-2.png)
- Close-up: [ISSUE-019-closeup.png](../evidence/screenshots/closeups/ISSUE-019-closeup.png) (from `KBD-tab-04.png`, crop [1250, 360, 200, 56])

![annotated](../evidence/screenshots/annotated/ISSUE-019-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
