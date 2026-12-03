# ISSUE-051 · The workspace picker collapses to an 8 px button in a three-pane chat

| Field | Value |
|---|---|
| Severity | P2 |
| Category | Sizing |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Conversation › composer toolbar with both sidebars open |
| Application version | 0.23.6+1294 |
| Window dimensions | 1024 × 700 |
| Theme | Mono · Dark · Blue |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

The composer keeps its workspace, approval, model and reasoning controls on one cramped row. The workspace button loses its name and most of its icon.

## Expected behavior

A compact toolbar should keep the project control identifiable and clickable, using another row or an overflow menu if needed.

## Actual behavior

The workspace button measures 8 × 24 px. At normal width the same control shows a folder icon and the active directory name.

## User impact

The active working directory is difficult to verify before sending a request.

## Reproduction steps

1. Open an existing chat with a workspace.
2. Open the right sidebar and resize the window to 1024 × 700.
3. Inspect the first control in the composer and compare it with the same chat at 1526 px wide.

## Measurements

The workspace button is at x=501 with width 8 and scrollWidth 19. The composer surface is 193.3 px wide.

## Technical observations

The workspace button allows flex shrink. Its content overflows its box inside a clipped composer surface. This occurs with the model picker closed.

## Suggested correction

Give the workspace affordance a usable minimum width and reflow or group secondary controls as the chat column narrows.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-051-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-051-annotated.png) from R3-workspace-button-clipped.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-051-closeup.png)
- [Recording](../evidence/videos/ISSUE-051-reproduction.mp4)
- [Measurement · workspace-button-clipped.json](../evidence/measurements/revalidation/workspace-button-clipped.json)
- [Measurement · conversation-pane-1024.json](../evidence/measurements/revalidation/conversation-pane-1024.json)

![ISSUE-051 annotation](../evidence/screenshots/annotated/ISSUE-051-annotated.png)
