# ISSUE-055 · Memory Graph node labels are available on hover and absent from keyboard navigation

| Field | Value |
|---|---|
| Severity | P2 |
| Category | Accessibility |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Memory Graph › populated graph canvas |
| Application version | 0.23.6+1294 |
| Window dimensions | 1526 × 820 |
| Theme | Mono · Dark · Blue |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

Pointing at the white skill node reveals its name and its relationship to a memory. There is no equivalent node focus target or accessible list in the graph.

## Expected behavior

Keyboard and assistive-technology users should be able to discover the same nodes, labels and relationships.

## Actual behavior

Tab visits playback, the timeline, import/export, close and the global navigation. It returns to playback without visiting a single node.

## User impact

A keyboard-only user can operate the timeline while missing the information the graph exists to show.

## Reproduction steps

1. Open the command palette and choose Memory Graph with existing graph data.
2. Point at a visible node and observe the label.
3. Move the pointer away and press Tab through a complete cycle.

## Measurements

An 18-step trace includes a complete 13-stop cycle. The canvas has no individual node controls in the renderer accessibility tree.

## Technical observations

The pointed node and connected label are drawn on the canvas. The graph exposes a semantic timeline slider and real buttons, which provides a control case for the accessibility-tree inspection.

## Suggested correction

Expose a keyboard-operable node list or a navigable graph with accessible names and relationship descriptions.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-055-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-055-annotated.png) from R3-graph-pointer-label.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-055-closeup.png)
- [Recording](../evidence/videos/ISSUE-055-reproduction.mp4)
- [Measurement · graph-focus-path.json](../evidence/measurements/revalidation/graph-focus-path.json)
- [Measurement · graph-pointer-label.json](../evidence/measurements/revalidation/graph-pointer-label.json)

![ISSUE-055 annotation](../evidence/screenshots/annotated/ISSUE-055-annotated.png)
