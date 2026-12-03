# ISSUE-007: The floating "N messages" / "Scroll to bottom" pill overlaps transcript content (table cells, code blocks)

## Recheck on 0.23.6+1294

**Reproduced** · The jump button covered the bottom rows of the table at 1024 × 700. This pass used a completed transcript.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-007-annotated.png) · [jump-pill-table](../evidence/screenshots/original/R3-jump-pill-table.png) · [jump-pill-table measurements](../evidence/measurements/revalidation/jump-pill-table.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P2** |
| Category | Responsive |
| Platform scope | SHARED |
| Affected screen | Chat transcript — "N messages" / "Scroll to bottom" jump pill |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1024×700, 800×620, 1526×820 (right sidebar open) |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | State-dependent (scroll position + content under the pill) |

## Description

When the transcript is not scrolled to the bottom, a floating pill appears centred above the composer. It has no reserved space, so it sits on top of whatever message content is there: table cells ("float", "3.14"), code blocks, list items.

## Expected behavior

The pill floats in a reserved gutter, or the transcript gets bottom padding equal to the pill height so content can scroll clear of it.

## Actual behavior

Pill (z-index 20) covers transcript text; measured 6.9px vertical overlap over a code block at 1526×820 with right sidebar, and full overlap of a table row at 1024×700.

## Why this is a problem

It hides message content, especially in data-heavy answers (tables, code) users are trying to read while new output streams in.

## Reproduction steps

1. Open a chat with a long answer containing a table or code block.
2. Scroll up so the pill appears (or let a response stream in while scrolled up).
3. Resize the window to 1024×700 or open the right sidebar.

## Measurements

Pill 108×32 at (786,591); code block (589,572,502×26): overlapY 6.9px. At 1024×700 pill ≈ (722,471,113×32) over the "gamma | float | 3.14" row.

## Technical observations

Pill is absolutely positioned (z-index 20) inside the transcript; transcript bottom padding does not account for it.

## Suggested correction

Add scroll-padding/bottom spacer equal to pill height + margin, or position the pill in the composer dock (outside the scroll area).

## Evidence

- Original: [ISSUE-007-original.png](../evidence/screenshots/original/ISSUE-007-original.png) (copy of `ISS-jump-pill-over-table-1024x700.png`)
- Annotated: [ISSUE-007-annotated.png](../evidence/screenshots/annotated/ISSUE-007-annotated.png)
- Original: [ISSUE-007-original-2.png](../evidence/screenshots/original/ISSUE-007-original-2.png) (copy of `PANE-right-sidebar-open.png`)
- Annotated: [ISSUE-007-annotated-2.png](../evidence/screenshots/annotated/ISSUE-007-annotated-2.png)
- Close-up: [ISSUE-007-closeup.png](../evidence/screenshots/closeups/ISSUE-007-closeup.png) (from `ISS-jump-pill-over-table-1024x700.png`, crop [440, 440, 560, 90])
- Video: [VID-ISSUE-007-streaming-resize-jump-pill-overlap.mp4](../evidence/videos/VID-ISSUE-007-streaming-resize-jump-pill-overlap.mp4)
- Measurements: [PANE-right-sidebar-open.json](../evidence/measurements/PANE-right-sidebar-open.json)

![annotated](../evidence/screenshots/annotated/ISSUE-007-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
