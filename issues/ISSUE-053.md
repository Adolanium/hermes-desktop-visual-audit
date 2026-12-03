# ISSUE-053 · The Command Center chat filter promises views and actions it cannot find

| Field | Value |
|---|---|
| Severity | P3 |
| Category | Content |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Command Center › Chats › search |
| Application version | 0.23.6+1294 |
| Window dimensions | 400 × 620 and 1526 × 820 |
| Theme | Mono · Dark · Blue |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

The field uses the global command palette’s placeholder even though its results are limited to chat records.

## Expected behavior

The placeholder should describe the searchable records, or the field should provide the views and actions it advertises.

## Actual behavior

The known action Keyboard shortcuts returns no matching results. A chat-title fragment returns the expected chat. The same action appears in global Search.

## User impact

Users can conclude that an available command is missing or try the wrong search repeatedly.

## Reproduction steps

1. Open Command Center › Chats and read the empty search field.
2. Enter Keyboard shortcuts, then replace it with a fragment of an existing chat title.
3. Repeat Keyboard shortcuts in the global command palette.

## Measurements

The 336 px compact field displays “Search chats, views, and actions”. The settled action query yields zero results. The chat-title positive control yields one.

## Technical observations

The mismatch occurs in the inline list filter. Both comparison queries were entered through the UI.

## Suggested correction

Use a chat-specific placeholder such as “Search chats” or expose command results here.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-053-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-053-annotated.png) from R3-center-search-promise.png.
- [Original](../evidence/screenshots/original/ISSUE-053-original-2.png) and [annotation](../evidence/screenshots/annotated/ISSUE-053-annotated-2.png) from R3-center-search-action.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-053-closeup.png)
- [Recording](../evidence/videos/ISSUE-053-reproduction.mp4)
- [Measurement · center-search-promise.json](../evidence/measurements/revalidation/center-search-promise.json)
- [Measurement · center-search-match.json](../evidence/measurements/revalidation/center-search-match.json)
- [Measurement · global-search-action.json](../evidence/measurements/revalidation/global-search-action.json)

![ISSUE-053 annotation](../evidence/screenshots/annotated/ISSUE-053-annotated.png)
