# ISSUE-046: Chat tab titles are clipped mid-letter with no ellipsis ("Reply with a H2 headi")

## Recheck on 0.23.6+1294

**Reproduced** · The Advanced tab rendered 159.2 px of title text inside a 144 px label at 1526 and 400 px. The overflow was clipped without an ellipsis or mask. This build supplies the full name in a title tooltip and accessible label.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-046-annotated.png) · [mode-advanced-chat-wide](../evidence/screenshots/original/R3-mode-advanced-chat-wide.png) · [mode-advanced-chat-wide measurements](../evidence/measurements/revalidation/mode-advanced-chat-wide.json) · [mode-advanced-chat-min](../evidence/screenshots/original/R3-mode-advanced-chat-min.png) · [mode-advanced-chat-min measurements](../evidence/measurements/revalidation/mode-advanced-chat-min.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Truncation |
| Platform scope | SHARED |
| Affected screen | Advanced interface mode — chat tab strip |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

In Advanced mode the tab strip above the chat clips long titles at the tab edge without an ellipsis or fade, cutting the last glyph.

## Expected behavior

Ellipsis or fade, with the full title in a tooltip.

## Actual behavior

"Reply with a H2 headi" with a half-cut glyph (detector: clipped-no-ellipsis).

## Why this is a problem

Looks broken; users cannot tell the title is longer.

## Reproduction steps

1. Settings › Appearance › Advanced › Interface mode: Advanced.
2. Open a chat with a long title.

## Measurements

Tab label box 160px; text overflow: clip.

## Technical observations

Tab label uses overflow hidden without text-overflow: ellipsis.

## Suggested correction

Add text-overflow: ellipsis (or mask fade) and a title attribute.

## Evidence

- Original: [ISSUE-046-original.png](../evidence/screenshots/original/ISSUE-046-original.png) (copy of `S2-advanced-chat.png`)
- Annotated: [ISSUE-046-annotated.png](../evidence/screenshots/annotated/ISSUE-046-annotated.png)
- Close-up: [ISSUE-046-closeup.png](../evidence/screenshots/closeups/ISSUE-046-closeup.png) (from `S2-advanced-chat.png`, crop [540, 10, 340, 44])
- Measurements: [S2-advanced-chat.json](../evidence/measurements/S2-advanced-chat.json)

![annotated](../evidence/screenshots/annotated/ISSUE-046-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
