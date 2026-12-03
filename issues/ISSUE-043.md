# ISSUE-043: "Uninstall Hermes" card is narrower and offset from the other cards, and the update toast covers it

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Alignment |
| Platform scope | SHARED |
| Affected screen | Settings › About & Updates |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

The Version and Advanced cards span x 444–1268 (824px), but the "Uninstall Hermes" card spans x 520–1191 (672px), so its edges do not line up with anything above. After "Check for updates", the "Update ready" toast overlaps the right side of the uninstall card.

## Expected behavior

All cards share the content width; toasts do not cover destructive controls.

## Actual behavior

Uninstall card 672px wide, inset 76px left / 77px right.

## Why this is a problem

Misaligned cards look unfinished; hiding part of a destructive control under a toast invites misclicks.

## Reproduction steps

1. Settings › About & Updates.
2. Click "Check for updates" (only checks).

## Measurements

Version card x=444 w=824; Uninstall card x=520 w=672.

## Technical observations

Danger-zone card uses a different max-width container.

## Suggested correction

Put the danger-zone card in the same container as the other cards; offset toasts from page content.

## Evidence

- Original: [ISSUE-043-original.png](../evidence/screenshots/original/ISSUE-043-original.png) (copy of `S2-check-updates-t4s.png`)
- Annotated: [ISSUE-043-annotated.png](../evidence/screenshots/annotated/ISSUE-043-annotated.png)
- Measurements: [S2-check-updates-t4s.json](../evidence/measurements/S2-check-updates-t4s.json)

![annotated](../evidence/screenshots/annotated/ISSUE-043-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
