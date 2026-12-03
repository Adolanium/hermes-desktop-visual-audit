# ISSUE-060 · Memory Graph date labels have less than 1.8:1 visible contrast in both appearances

| Field | Value |
|---|---|
| Severity | P2 |
| Category | Accessibility |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Memory Graph › dated rings |
| Application version | 0.23.6+1294 |
| Window dimensions | 1526 × 820 |
| Theme | Mono · Light and Dark · Blue · Advanced |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

The dates that identify the graph rings are painted in very faint text. The outer two dates almost blend into their backgrounds in Light and Dark.

## Expected behavior

Ring dates should remain legible at the default zoom in either appearance.

## Actual behavior

The maximum contrast between any two rendered pixels in each tested Light label was 1.73:1. The corresponding Dark label crops topped out at 1.57:1 and 1.59:1.

## User impact

Users need these labels to connect the positions of memories with calendar dates. The date for the selected timeline position does not identify each ring.

## Reproduction steps

1. Select Mono and Light in Settings › Appearance.
2. Open Memory Graph with dated history and inspect the Dec 1 and Dec 2 ring labels at native scale.
3. Switch to Dark and repeat at the same dimensions.

## Measurements

In the 1526 × 820 source, the two text crops occupy x=830–890 at y=238–252 and 307–320. Light pixels ranged from RGB 196,196,196 to 254,254,254. A second Light run returned the same result.

## Technical observations

Measurements use the darkest and lightest pixels inside the native screenshot text crops. This bounds the visible contrast of the rasterized labels and includes antialiasing. The graph is painted on a canvas. ISSUE-055 separately covers keyboard access to the nodes.

## Suggested correction

Increase the text opacity or use a stronger theme-aware foreground for the date labels. Check the rendered result against each label backing.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-060-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-060-annotated.png) from R3-mode-light-graph-ring-labels.png.
- [Original](../evidence/screenshots/original/ISSUE-060-original-2.png) and [annotation](../evidence/screenshots/annotated/ISSUE-060-annotated-2.png) from R3-mode-dark-graph-ring-labels.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-060-closeup.png)
- [Measurement · mode-light-graph-ring-labels.json](../evidence/measurements/revalidation/mode-light-graph-ring-labels.json)
- [Measurement · mode-light-graph-advanced.json](../evidence/measurements/revalidation/mode-light-graph-advanced.json)
- [Measurement · mode-dark-graph-ring-labels.json](../evidence/measurements/revalidation/mode-dark-graph-ring-labels.json)

![ISSUE-060 annotation](../evidence/screenshots/annotated/ISSUE-060-annotated.png)
