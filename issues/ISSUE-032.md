# ISSUE-032: Slack and Matrix brand tiles are nearly invisible on the dark list background

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Accessibility |
| Platform scope | SHARED |
| Affected screen | Connections › Messaging — platform list |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always (Dark mode) |

## Description

The Messaging list shows a brand tile per platform. Slack falls back to a letter "S" in dark aubergine on a dark tile, and the Matrix logo is black on near-black, so both icons all but disappear. Other entries (Telegram, Discord, WhatsApp, Email) are clearly visible.

## Expected behavior

Every brand tile is recognisable (≥3:1 non-text contrast), for example by using the light/white variant of the logo or a lighter tile background.

## Actual behavior

Slack fallback glyph rgb(74,21,75) on its tile: about 1.34:1. Matrix glyph is not distinguishable from its tile.

## Why this is a problem

Icons are the fastest way to scan a list of 20+ platforms. Two invisible icons look like missing images.

## Reproduction steps

1. Open Connections › Messaging.
2. Look at the Slack and Matrix rows in the left list.

## Measurements

Slack glyph rgb(74,21,75) → contrast ≈1.34:1 against its tile.

## Technical observations

Slack row uses a letter fallback instead of the brand SVG.

## Suggested correction

Use the brand-approved light variants on dark backgrounds, or give tiles a light surface.

## Evidence

- Original: [ISSUE-032-original.png](../evidence/screenshots/original/ISSUE-032-original.png) (copy of `S2-messaging-tab.png`)
- Annotated: [ISSUE-032-annotated.png](../evidence/screenshots/annotated/ISSUE-032-annotated.png)
- Close-up: [ISSUE-032-closeup.png](../evidence/screenshots/closeups/ISSUE-032-closeup.png) (from `S2-messaging-tab.png`, crop [290, 240, 220, 200])
- Measurements: [S2-messaging-tab.json](../evidence/measurements/S2-messaging-tab.json)

![annotated](../evidence/screenshots/annotated/ISSUE-032-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
