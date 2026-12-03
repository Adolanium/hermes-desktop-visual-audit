# Summary: Hermes Agent Desktop visual & UX audit

[Later-build validation ledger](inventory/existing-issue-validation.md) covers the installed 19:06 build and qualifies the original findings below.

**Version 0.23.6+1219** · macOS 27.2.1 · 1920×1080 @1× · audited 2026-12-03 against the real running app (CDP + native automation).

**47 confirmed issues**: P0 0 · P1 2 · P2 11 · P3 34  ·  SHARED 43 · MACOS 4

Coverage: 26 screens · 72 interaction states · 16 viewport configurations + width sweep · 287 original screenshots · 75 annotated · 29 close-ups · 11 videos.

## Top five

1. **ISSUE-001 (P1, Responsive)**: All navigation disappears below 640px window width; the window can still be resized down to 400px. Users who tile windows narrowly (Split View, Stage Manager, small laptop halves) lose all wayfinding; the app looks broken/empty and there is no visible recovery.
2. **ISSUE-002 (P1, Typography)**: Markdown renderer turns a lone "*" before punctuation into an unterminated <em>: a character is dropped and the rest of the paragraph is italicised. It silently changes content. A user who copies the schedule gets an invalid 4-field cron expression, and the visual emphasis suggests meaning that is not there. Cron expressions, globs (*.js) and math are common in agent output.
3. **ISSUE-003 (P2, Interaction)**: Clicking a truncated user message to read it puts the message into edit mode instead of expanding it. Reading a long prompt is a common action; turning it into editing risks accidental re-sends and branch creation, and causes a layout jump.
4. **ISSUE-007 (P2, Responsive)**: The floating "N messages" / "Scroll to bottom" pill overlaps transcript content (table cells, code blocks). It hides message content, especially in data-heavy answers (tables, code) users are trying to read while new output streams in.
5. **ISSUE-008 (P2, Responsive)**: Below 1024px the chat list disappears and the only way back is clicking the already-selected "Chats" item. Users lose their conversation list on common small-laptop widths (e.g. half of a 1920px display = 960px) with no visible recovery.

## Open the dashboard

`index.html` in this folder (fully offline, relative paths). The full write-up is in `REPORT.md`.