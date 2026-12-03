# ISSUE-003: Clicking a truncated user message to read it puts the message into edit mode instead of expanding it

## Recheck on 0.23.6+1294

**Reproduced** · Clicking the faded user bubble moved focus into a contenteditable named Edit message. Escape cancelled.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-003-annotated.png) · [clamped-message](../evidence/screenshots/original/R3-clamped-message.png) · [clamped-message measurements](../evidence/measurements/revalidation/clamped-message.json) · [message-click-state](../evidence/screenshots/original/R3-message-click-state.png) · [message-click-state measurements](../evidence/measurements/revalidation/message-click-state.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P2** |
| Category | Interaction |
| Platform scope | SHARED |
| Affected screen | Chat transcript — clamped user message bubble |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 (right sidebar open) and 1100×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

Long user messages are clamped to 92px with a fade mask and cursor:pointer, suggesting "click to expand". Clicking the bubble instead turns it into an editable field ("Edit message", contentEditable) with a send arrow, and the bubble jumps to full transcript width. There is no separate "Show more" control.

## Expected behavior

Clicking the clamped text expands it (or a visible "Show more" control does). Editing needs an explicit action (the existing hover "Edit message" button).

## Actual behavior

The bubble becomes a focused contentEditable "Edit message" box; pressing Enter would re-submit/branch the conversation.

## Why this is a problem

Reading a long prompt is a common action; turning it into editing risks accidental re-sends and branch creation, and causes a layout jump.

## Reproduction steps

1. Open a chat with a long user message (≥5 lines) while the right sidebar is open or the window is narrow so the bubble is clamped.
2. Click on the faded bubble text.
3. Observe the bubble switch to an editable field with a send arrow; press Escape to cancel.

## Measurements

Clamped bubble: max-height 92px, scrollHeight 112–134px, mask linear-gradient(black 55%, transparent). After click: width 360 → 526px, document.activeElement = div[aria-label="Edit message"][contenteditable].

## Technical observations

The clamp container has cursor:pointer; the click handler is the edit-entry handler. Message count in state.db unchanged after Escape (4).

## Suggested correction

Make the clamp toggle an explicit expand/collapse (button with aria-expanded) and keep edit behind the hover "Edit message" action or a double-click.

## Evidence

- Original: [ISSUE-003-original.png](../evidence/screenshots/original/ISSUE-003-original.png) (copy of `PANE-right-sidebar-open.png`)
- Annotated: [ISSUE-003-annotated.png](../evidence/screenshots/annotated/ISSUE-003-annotated.png)
- Original: [ISSUE-003-original-2.png](../evidence/screenshots/original/ISSUE-003-original-2.png) (copy of `PANE-right-user-bubble-clicked.png`)
- Annotated: [ISSUE-003-annotated-2.png](../evidence/screenshots/annotated/ISSUE-003-annotated-2.png)
- Close-up: [ISSUE-003-closeup.png](../evidence/screenshots/closeups/ISSUE-003-closeup.png) (from `PANE-right-user-bubble-clicked.png`, crop [570, 240, 540, 120])
- Video: [VID-ISSUE-003-click-truncated-bubble-enters-edit.mp4](../evidence/videos/VID-ISSUE-003-click-truncated-bubble-enters-edit.mp4)
- Measurements: [PANE-right-sidebar-open.json](../evidence/measurements/PANE-right-sidebar-open.json)
- Measurements: [PANE-right-user-bubble-clicked.json](../evidence/measurements/PANE-right-user-bubble-clicked.json)

![annotated](../evidence/screenshots/annotated/ISSUE-003-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
