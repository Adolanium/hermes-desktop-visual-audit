# ISSUE-036: Attachments behave inconsistently: images become a chip showing an internal storage path, text files are pasted as raw absolute paths

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Interaction |
| Platform scope | SHARED |
| Affected screen | Composer — attachments (image and text files) |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always (drop events were synthesised via CDP Input.dispatchDragEvent; the drag-over highlight could not be verified with synthetic events) |

## Description

Dropping an image creates a chip whose subtitle is the copy stored in ~/Library/Application Support/Hermes/composer-images (hover shows the full internal path). Dropping .txt files instead inserts their absolute paths as inline text mentions, so a long file name wraps across four lines of the draft. The chip remove "×" is a 14×14px target. Removing an image chip leaves its copied file in composer-images.

## Expected behavior

All attachments use the same chip treatment showing the original file name (not an internal path), with a remove target of at least 24×24px. Removing an attachment cleans up the copy.

## Actual behavior

Image chip subtitle "/Users/…/Library/Appli…"; text files become raw "@/private/…/notes.txt" text; remove target 14×14; file left behind after removal.

## Why this is a problem

Internal paths are noise and can expose folder names; raw paths make drafts hard to read and edit; the tiny × is hard to hit.

## Reproduction steps

1. Open Chats (new chat).
2. Drag an image and two .txt files (one with a long name) onto the composer.
3. Hover the image chip; try to remove it with the ×.

## Measurements

Remove button 14×14px. Chip subtitle shows the internal copy path, not the source.

## Technical observations

Images go through composer-images storage; text files go through the @-mention path inserter.

## Suggested correction

Unify on the chip component, show the source file name, enlarge the remove target, and delete stored copies when a chip is removed.

## Evidence

- Original: [ISSUE-036-original.png](../evidence/screenshots/original/ISSUE-036-original.png) (copy of `S2-attach-dropped.png`)
- Annotated: [ISSUE-036-annotated.png](../evidence/screenshots/annotated/ISSUE-036-annotated.png)
- Original: [ISSUE-036-original-2.png](../evidence/screenshots/original/ISSUE-036-original-2.png) (copy of `S2-attach-chip-hover.png`)
- Annotated: [ISSUE-036-annotated-2.png](../evidence/screenshots/annotated/ISSUE-036-annotated-2.png)
- Close-up: [ISSUE-036-closeup.png](../evidence/screenshots/closeups/ISSUE-036-closeup.png) (from `S2-attach-chip-hover.png`, crop [640, 270, 720, 240])
- Measurements: [S2-attach-chip-hover.json](../evidence/measurements/S2-attach-chip-hover.json)
- Measurements: [S2-attach-dropped.json](../evidence/measurements/S2-attach-dropped.json)

![annotated](../evidence/screenshots/annotated/ISSUE-036-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
