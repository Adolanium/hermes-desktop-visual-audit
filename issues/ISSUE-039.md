# ISSUE-039: Expanded tool output is an 80px box showing 4 of 38 lines, with raw "1|" line prefixes and no sign that it scrolls

## Recheck on 0.23.6+1294

**Reproduced** · The stored Info.plist tool result showed numbered output in an 80 px scroller with 704 px of content.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-039-annotated.png) · [read-tool-box](../evidence/screenshots/original/R3-read-tool-box.png) · [read-tool-box measurements](../evidence/measurements/revalidation/read-tool-box.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Interaction |
| Platform scope | SHARED |
| Affected screen | Chat — expanded tool card (file read) |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

Expanding "Read Info.plist" shows a preview limited to 80px (four lines at 11.2px). The remaining 34 lines are only reachable by scrolling inside the box. macOS overlay scrollbars stay hidden, so there is no fade, "show more" or line count. Line numbers are printed inline as "1|", "2|" instead of a styled gutter.

## Expected behavior

Expanded output shows a useful amount (or expands fully on demand), shows that more content exists, and renders line numbers as a non-selectable gutter.

## Actual behavior

pre.max-h-20 (80px), scrollHeight 704px; 38 lines; inline "N|" prefixes copied with the text.

## Why this is a problem

Users think the file has four lines; copying includes the "N|" prefixes.

## Reproduction steps

1. Ask the agent to read a file with its file tool (read-only).
2. Expand the tool card.

## Measurements

Preview: font 11.2px, max-height 80px, scrollHeight 704px, 38 lines.

## Technical observations

Tool result text is rendered verbatim, including the tool's own "N|" numbering.

## Suggested correction

Strip the tool's numbering into a gutter, add a fade plus "Show all N lines", and allow a larger max height.

## Evidence

- Original: [ISSUE-039-original.png](../evidence/screenshots/original/ISSUE-039-original.png) (copy of `S2-toolcard-expanded.png`)
- Annotated: [ISSUE-039-annotated.png](../evidence/screenshots/annotated/ISSUE-039-annotated.png)
- Close-up: [ISSUE-039-closeup.png](../evidence/screenshots/closeups/ISSUE-039-closeup.png) (from `S2-toolcard-expanded.png`, crop [577, 377, 906, 122])
- Measurements: [S2-toolcard-expanded.json](../evidence/measurements/S2-toolcard-expanded.json)

![annotated](../evidence/screenshots/annotated/ISSUE-039-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
