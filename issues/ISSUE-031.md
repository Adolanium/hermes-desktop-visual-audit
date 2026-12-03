# ISSUE-031: Composer looks disabled for about 5 seconds after a chat opens, although it already accepts input

| Field | Value |
|---|---|
| Severity | **P2** |
| Category | Interaction |
| Platform scope | SHARED |
| Affected screen | Chat — composer right after opening a chat |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | 2/2 reproductions |

## Description

Opening an existing chat renders the composer greyed out (placeholder, chips and controls dimmed) for roughly five seconds. During that time typing works and Send is enabled, so the dimming is purely visual. It then fades back to full brightness. This also explains OBS-03 from the first pass.

## Expected behavior

The composer is shown at full strength as soon as it accepts input, or it is truly disabled (with a reason) until it is ready.

## Actual behavior

Mean brightness of the composer label area drops from 39.6 to 27.9 at 0.5s after opening and only returns to 41.6 at about 5.4s. Typing during the dimmed phase inserts text and Send is enabled.

## Why this is a problem

A greyed composer reads as "not ready / disabled". Users wait or click around instead of typing, and the state contradicts the actual behaviour.

## Reproduction steps

1. Open Chats and click an existing chat (e.g. "Reply with a H2 heading").
2. Look at the composer within the first second.
3. Type a character while it is still dim: it appears and Send becomes active.
4. Wait ~5s: the composer returns to normal brightness.

## Measurements

Composer label-region luminance: 39.6 (settled) → 27.9 (0.5s after open) → 41.6 (5.4s). Typing accepted at 1s.

## Technical observations

Captured via CDP Page.captureScreenshot at fixed delays. Computed opacity of the composer root stays 1, so the dim comes from a child state/transition, likely a "hydrating" style.

## Suggested correction

Drop the dim style once the editor is interactive, or gate input until the composer is ready and show why.

## Evidence

- Original: [ISSUE-031-original.png](../evidence/screenshots/original/ISSUE-031-original.png) (copy of `S2-composer-dimmed-after-open.png`)
- Annotated: [ISSUE-031-annotated.png](../evidence/screenshots/annotated/ISSUE-031-annotated.png)
- Original: [ISSUE-031-original-2.png](../evidence/screenshots/original/ISSUE-031-original-2.png) (copy of `S2-composer-after-8s.png`)
- Annotated: [ISSUE-031-annotated-2.png](../evidence/screenshots/annotated/ISSUE-031-annotated-2.png)
- Original: [ISSUE-031-original-3.png](../evidence/screenshots/original/ISSUE-031-original-3.png) (copy of `S2-composer-typing-while-dimmed.png`)
- Annotated: [ISSUE-031-annotated-3.png](../evidence/screenshots/annotated/ISSUE-031-annotated-3.png)
- Close-up: [ISSUE-031-closeup.png](../evidence/screenshots/closeups/ISSUE-031-closeup.png) (from `S2-composer-dimmed-after-open.png`, crop [550, 630, 960, 160])

![annotated](../evidence/screenshots/annotated/ISSUE-031-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
