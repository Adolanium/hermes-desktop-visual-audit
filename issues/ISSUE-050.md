# ISSUE-050 · The sidebar button covers the first letters of page headings

| Field | Value |
|---|---|
| Severity | P2 |
| Category | Alignment |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Agents, Routines and Memory Graph · collapsed navigation |
| Application version | 0.23.6+1294 |
| Window dimensions | 400 × 620 |
| Theme | Mono · Dark · Blue |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

At compact widths the floating Show sidebar button occupies the same space as the page title. The first letter appears inside the button.

## Expected behavior

The title and the control that opens navigation should occupy separate space.

## Actual behavior

Agents and Routines both paint their leading glyphs across the reveal button. Library places its button on a separate line.

## User impact

The header is difficult to read and the overlapping symbol obscures what opens the sidebar.

## Reproduction steps

1. Open Agents in the main navigation.
2. Reduce the window to 400 px wide and inspect the first letter of Agents.
3. Open the sidebar and choose Routines to see the same collision.

## Measurements

On Agents, the button occupies x=8–38, y=53–83. The title text range starts at (16, 53), giving a 22 × 30 px intersection of bounding boxes.

## Technical observations

Hit testing at (23, 70) returns Show sidebar. The screenshot shows painted glyphs crossing the control. The button opens navigation on this route.

## Suggested correction

Reserve an inline button slot in the compact header or offset the heading by the button width and gap.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-050-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-050-annotated.png) from R3-agents-title-overlap.png.
- [Original](../evidence/screenshots/original/ISSUE-050-original-2.png) and [annotation](../evidence/screenshots/annotated/ISSUE-050-annotated-2.png) from R3-routines-title-overlap.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-050-closeup.png)
- [Recording](../evidence/videos/ISSUE-050-reproduction.mp4)
- [Measurement · agents-title-overlap.json](../evidence/measurements/revalidation/agents-title-overlap.json)
- [Measurement · routines-title-overlap.json](../evidence/measurements/revalidation/routines-title-overlap.json)

![ISSUE-050 annotation](../evidence/screenshots/annotated/ISSUE-050-annotated.png)
