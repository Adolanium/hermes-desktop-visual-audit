# ISSUE-047: Reopened chat restores an old scroll position, and sending a message does not scroll to it: your own message and the reply stay off-screen behind a "3 messages" pill

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Interaction |
| Platform scope | SHARED |
| Affected screen | Chat — sending from a scrolled-up position |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | 2/2 from a restored mid position (second run recorded on video: pill goes 5 → 7 messages, reply lands off-screen); follows correctly when already at the bottom |

## Description

Opening the test chat restored a mid-transcript scroll position. After typing and pressing Enter, the view stayed where it was. The new user message, tool card and reply were all below the fold, indicated only by a "3 messages" jump pill. When the view was already at the bottom (second send), it followed correctly.

## Expected behavior

Sending always scrolls to your new message (common chat behaviour), and reopening a chat starts at the latest message or offers a clear jump.

## Actual behavior

View unchanged after send; pill "3 messages".

## Why this is a problem

Users think the send failed or miss the reply.

## Reproduction steps

1. Scroll up in a chat, switch away, and reopen it (or open a chat that restores mid-scroll).
2. Type a message and press Enter.

## Measurements

—

## Technical observations

Auto-scroll only applies when the view is pinned to the bottom.

## Suggested correction

Force scroll-to-bottom on local send.

## Evidence

- Original: [ISSUE-047-original.png](../evidence/screenshots/original/ISSUE-047-original.png) (copy of `S2-send-readfile-t8s.png`)
- Annotated: [ISSUE-047-annotated.png](../evidence/screenshots/annotated/ISSUE-047-annotated.png)
- Video: [VID-ISSUE-047-send-while-scrolled-up-stays-put.mp4](../evidence/videos/VID-ISSUE-047-send-while-scrolled-up-stays-put.mp4)
- Measurements: [S2-send-readfile-t8s.json](../evidence/measurements/S2-send-readfile-t8s.json)

![annotated](../evidence/screenshots/annotated/ISSUE-047-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
