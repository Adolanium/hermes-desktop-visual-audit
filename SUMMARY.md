# Hermes Desktop visual and UX audit

**Build 0.23.6+1294 · macOS 27.2.1 · 3 December 2026**

The live passes on build 0.23.6+1294 confirmed 66 issues, including 19 newly filed findings. Of the 47 earlier reports, 47 reproduced at least one filed defect. The native full-screen command now appears once, and the live release notes use different wording from the earlier feed.

[Code review and diff findings](inventory/code-review-audit.md) · [Six-issue follow-up](inventory/remaining-issue-validation.md) · [Appearance-mode findings](inventory/appearance-mode-audit.md) · [Dashboard](index.html) · [Validation ledger](inventory/existing-issue-validation.md) · [Screens](inventory/current-screens.md) · [Interaction states](inventory/current-interactions.md) · [Viewports](inventory/current-viewports.md)

## Current findings

**Severity** · P0 0 · P1 3 · P2 27 · P3 36

**Category** · Responsive 9 · Alignment 3 · Sizing 2 · Overflow 6 · Content 7 · Other 2 · Accessibility 12 · Interaction 9 · Typography 5 · Spacing 2 · Visual Consistency 7 · Truncation 2

**Platform scope** · SHARED 62 · MACOS 4. Windows and Linux were not visually tested.

## Five highest-priority examples

1. [ISSUE-049](issues/ISSUE-049.md) · New Agent and Add MCP dialogs lose three quarters of their surface below 640 px
2. [ISSUE-002](issues/ISSUE-002.md) · A completed reply drops an asterisk from a cron schedule and italicizes the rest of the paragraph
3. [ISSUE-001](issues/ISSUE-001.md) · Chats loses its primary navigation at the supported 400 px minimum width
4. [ISSUE-052](issues/ISSUE-052.md) · Log filters and search are clipped beyond the Command Center window
5. [ISSUE-056](issues/ISSUE-056.md) · The terminal split leaves only 40 px for composing a message

## Coverage and evidence

**64 screens · 163 interaction states · 22 screenshot-documented viewport sizes · 407 original captures · 81 annotated images · 19 issue close-ups · 22 videos**.

The current annotations include 47 later-build reproductions and 34 images for 19 newly filed findings. The complete two-build package now contains 694 source captures, 156 annotations and 33 MP4 files. Original capture counts exclude issue-named copies and recording frames. The viewport count excludes intermediate video-only sweep sizes.

[Current limitations](inventory/current-limitations.md) · [Earlier summary](SUMMARY-1219.md)
