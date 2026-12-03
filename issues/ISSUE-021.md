# ISSUE-021: Many interactive targets are below 24×24px (18px "+" buttons, 20px chat rows, 24px "Connect" buttons)

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Accessibility |
| Platform scope | SHARED |
| Affected screen | Chats sidebar, Connections, Settings |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

Chats sidebar "New group chat" and "New agent: This device" buttons are 18×18px; the collapse chevron is 20×20px; chat rows and the "Agents" section header are 20px tall; every "Connect" button on Connections is 24px tall; Settings "Show options" buttons are 16×36px.

## Expected behavior

Targets ≥24×24px (WCAG 2.5.8), ideally 28–32px on desktop.

## Actual behavior

Up to 49 sub-24px targets per screen (Plugins).

## Why this is a problem

Harder to hit with trackpads and for motor-impaired users.

## Reproduction steps

1. Open Chats; inspect the "+" buttons beside Agents and This device.
2. Open Connections.

## Measurements

18×18, 20×20, 262×20, 68×24, 16×36 px.

## Technical observations

Collected by the audit script (small-target entries in each measurement JSON).

## Suggested correction

Increase hit area with padding or ::before hit-slop while keeping icon size.

## Evidence

- Original: [ISSUE-021-original.png](../evidence/screenshots/original/ISSUE-021-original.png) (copy of `BASE-01-full-window-1526x820.png`)
- Annotated: [ISSUE-021-annotated.png](../evidence/screenshots/annotated/ISSUE-021-annotated.png)
- Original: [ISSUE-021-original-2.png](../evidence/screenshots/original/ISSUE-021-original-2.png) (copy of `SCR-Connections-1526x820.png`)
- Annotated: [ISSUE-021-annotated-2.png](../evidence/screenshots/annotated/ISSUE-021-annotated-2.png)
- Close-up: [ISSUE-021-closeup.png](../evidence/screenshots/closeups/ISSUE-021-closeup.png) (from `BASE-01-full-window-1526x820.png`, crop [215, 160, 320, 200])
- Measurements: [SCR-Connections-1526x820.json](../evidence/measurements/SCR-Connections-1526x820.json)

![annotated](../evidence/screenshots/annotated/ISSUE-021-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
