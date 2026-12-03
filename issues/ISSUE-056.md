# ISSUE-056 · The terminal split leaves only 40 px for composing a message

| Field | Value |
|---|---|
| Severity | P2 |
| Category | Responsive |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Chats › integrated Terminal › compact split view |
| Application version | 0.23.6+1294 |
| Window dimensions | 400 × 620 |
| Theme | Mono · Dark · Blue |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

The terminal stays beside the chat at the minimum window width. The chat becomes a narrow strip even with the conversation list hidden.

## Expected behavior

At small widths the terminal should open as a separate view or overlay and preserve a useful editing width.

## Actual behavior

The message editor is 40 px wide. The placeholder, toolbar and Send label are clipped, while an idle shell occupies most of the window.

## User impact

A user working with both surfaces cannot read or compose a normal line of text in the chat.

## Reproduction steps

1. Open Chats and choose Toggle terminal in the command palette. Dismiss the palette.
2. Resize the window to 400 × 620.
3. Hide the terminal and compare the available editing area.

## Measurements

The composer dock is 66 px wide and the editor is 40 px wide at x=24. The terminal text surface alone measures 272 px.

## Technical observations

The reduced space affects the entire chat. The earlier workspace-button finding concerns toolbar allocation within a three-pane conversation. No command was entered in the terminal.

## Suggested correction

Set a minimum useful width for the chat and switch terminal presentation before that width is crossed.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-056-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-056-annotated.png) from R3-terminal-composer-collapse.png.
- [Original](../evidence/screenshots/original/ISSUE-056-original-2.png) and [annotation](../evidence/screenshots/annotated/ISSUE-056-annotated-2.png) from R3-terminal-closed-min.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-056-closeup.png)
- [Recording](../evidence/videos/ISSUE-056-reproduction.mp4)
- [Measurement · terminal-composer-collapse.json](../evidence/measurements/revalidation/terminal-composer-collapse.json)
- [Measurement · terminal-closed-min.json](../evidence/measurements/revalidation/terminal-closed-min.json)

![ISSUE-056 annotation](../evidence/screenshots/annotated/ISSUE-056-annotated.png)
