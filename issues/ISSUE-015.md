# ISSUE-015: Command palette uses different names and icons for the same destinations (and reuses the plug icon for a different page)

## Recheck on 0.23.6+1294

**Reproduced** · The palette still calls Plugins & skills “Capabilities” and lists Messaging alongside Connections.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-015-annotated.png) · [palette](../evidence/screenshots/original/R3-palette.png) · [palette measurements](../evidence/measurements/revalidation/palette.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Visual Consistency |
| Platform scope | SHARED |
| Affected screen | Command palette vs global navigation |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

The nav says "Plugins & skills" (plug icon) and "Connections" (link icon); the palette says "Capabilities" and gives "Connections" the plug icon. Library and Agents also use different icons (box vs document, people vs robot). "Messaging" in the palette is a tab inside Connections.

## Expected behavior

Same label and icon for a destination everywhere.

## Actual behavior

Palette: Connections (plug), Capabilities (tools), Library (box), Agents (people). Nav: Connections (link circles), Plugins & skills (plug), Library (document), Agents (robot).

## Why this is a problem

Users scanning by icon land on the wrong page; naming drift ("Capabilities" route vs "Plugins & skills" label) is confusing.

## Reproduction steps

1. Compare the left navigation with the GO TO section of ⌘K.

## Measurements

—

## Technical observations

Route is #/capabilities while the visible label is "Plugins & skills".

## Suggested correction

Drive both from one navigation config (label + icon).

## Evidence

- Original: [ISSUE-015-original.png](../evidence/screenshots/original/ISSUE-015-original.png) (copy of `SCR-CommandPalette.png`)
- Annotated: [ISSUE-015-annotated.png](../evidence/screenshots/annotated/ISSUE-015-annotated.png)
- Close-up: [ISSUE-015-closeup.png](../evidence/screenshots/closeups/ISSUE-015-closeup.png) (from `SCR-CommandPalette.png`, crop [0, 90, 1040, 290])
- Measurements: [SCR-CommandPalette.json](../evidence/measurements/SCR-CommandPalette.json)

![annotated](../evidence/screenshots/annotated/ISSUE-015-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
