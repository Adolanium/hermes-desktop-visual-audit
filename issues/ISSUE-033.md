# ISSUE-033: Icon-only external-link buttons next to setup fields have no accessible name, and the tooltip "Open docs" does not match where they go

## Recheck on 0.23.6+1294

**Reproduced** · The BotFather destination is now an anchor. Its computed accessible name is empty. The general setup-guide link has a name.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-033-annotated.png) · [telegram-guide-hover](../evidence/screenshots/original/R3-telegram-guide-hover.png) · [telegram-guide-hover measurements](../evidence/measurements/revalidation/telegram-guide-hover.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Accessibility |
| Platform scope | SHARED |
| Affected screen | Connections › Messaging — platform setup form |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

Each credential field (e.g. "Paste Telegram bot token") has a small external-link icon button on the right. The button has no aria-label (screen readers announce only "button"). On hover the tooltip says "Open docs", but for Telegram the target is the BotFather chat link, not documentation.

## Expected behavior

Buttons expose a name that describes the destination, e.g. "Open @BotFather in Telegram". The tooltip and the name match.

## Actual behavior

Icon button with no accessible name. Tooltip "Open docs" for a t.me/BotFather target.

## Why this is a problem

Screen-reader users cannot tell what the buttons do, and sighted users expect documentation but get an external app.

## Reproduction steps

1. Open Connections › Messaging › Telegram.
2. Hover the icon to the right of "Paste Telegram bot token".
3. Inspect the button: no aria-label or text.

## Measurements

Button 32×32, accessible name "" (detector: no-accessible-name).

## Technical observations

Tooltip comes from a generic "Open docs" label shared by all field-level links.

## Suggested correction

Give each link button an aria-label built from its destination and reuse it for the tooltip.

## Evidence

- Original: [ISSUE-033-original.png](../evidence/screenshots/original/ISSUE-033-original.png) (copy of `S2-messaging-iconlink-tooltip.png`)
- Annotated: [ISSUE-033-annotated.png](../evidence/screenshots/annotated/ISSUE-033-annotated.png)
- Close-up: [ISSUE-033-closeup.png](../evidence/screenshots/closeups/ISSUE-033-closeup.png) (from `S2-messaging-iconlink-tooltip.png`, crop [1150, 580, 200, 100])
- Measurements: [S2-messaging-iconlink-tooltip.json](../evidence/measurements/S2-messaging-iconlink-tooltip.json)

![annotated](../evidence/screenshots/annotated/ISSUE-033-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
