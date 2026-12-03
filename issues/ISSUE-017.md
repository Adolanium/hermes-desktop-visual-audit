# ISSUE-017: Right-click menu renders submenu items ("Appearance", "Move to project") at 12px in 24px rows; the same items are 14px/32px in the "…" menu

## Recheck on 0.23.6+1294

**Reproduced** · The context submenu triggers measure 12 px type in 24 px rows. Other context items measure 14 px in 32 px rows. The parallel actions menu was opened for comparison.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-017-annotated.png) · [chat-right-click](../evidence/screenshots/original/R3-chat-right-click.png) · [chat-right-click measurements](../evidence/measurements/revalidation/chat-right-click.json) · [chat-dots-menu](../evidence/screenshots/original/R3-chat-dots-menu.png) · [chat-dots-menu measurements](../evidence/measurements/revalidation/chat-dots-menu.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Typography |
| Platform scope | SHARED |
| Affected screen | Chat row right-click context menu |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

Opening the chat row menu with right-click shows two items noticeably smaller and tighter than their neighbours. The "…" button menu with the same items renders them consistently at 14px.

## Expected behavior

All items 14px / 32px in both menus.

## Actual behavior

Appearance and Move to project: font-size 12px, height 24px.

## Why this is a problem

Looks like a rendering glitch and reduces target size.

## Reproduction steps

1. Right-click a chat in the chat list.
2. Compare "Appearance" and "Move to project" with the other items.
3. Open the same menu via the "…" button for comparison.

## Measurements

Context menu: 10 items 14px/32px, 2 items 12px/24px. Dots menu: all 14px/32px.

## Technical observations

Submenu triggers in the context-menu variant use the small menu size token.

## Suggested correction

Share the menu item size token between context and dropdown variants.

## Evidence

- Original: [ISSUE-017-original.png](../evidence/screenshots/original/ISSUE-017-original.png) (copy of `ISS-context-menu.png`)
- Annotated: [ISSUE-017-annotated.png](../evidence/screenshots/annotated/ISSUE-017-annotated.png)
- Close-up: [ISSUE-017-closeup.png](../evidence/screenshots/closeups/ISSUE-017-closeup.png) (from `ISS-context-menu.png`, crop [350, 330, 270, 410])

![annotated](../evidence/screenshots/annotated/ISSUE-017-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
