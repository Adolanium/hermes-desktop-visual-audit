# ISSUE-028: In full screen the nav keeps its 56px top inset reserved for the (hidden) traffic lights

## Recheck on 0.23.6+1294

**Reproduced** · The macOS AXFullScreen attribute was true at 1920 × 1080. The renderer retained its 59 px Search-control top offset. The native About dialog also confirmed the installed build.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-028-annotated.png) · [native-fullscreen](../evidence/screenshots/original/R3-native-fullscreen.png) · [native-fullscreen measurements](../evidence/measurements/revalidation/native-fullscreen.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Spacing |
| Platform scope | MACOS |
| Affected screen | App shell in macOS full screen |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1920×1080 (full screen) |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

The brand row stays at y=56 in full-screen mode, leaving an empty band at the top of the navigation even though the window controls are hidden.

## Expected behavior

Reduce the inset when the window is full screen (Electron enter-full-screen event).

## Actual behavior

navHeaderY = 56 in both windowed and full-screen mode.

## Why this is a problem

Wasted space; minor polish.

## Reproduction steps

1. View › Toggle Full Screen (⌃⌘F).
2. Look at the top of the left navigation.

## Measurements

Header y=56px.

## Technical observations

No full-screen class toggled on the shell.

## Suggested correction

Toggle a data attribute on enter/leave-full-screen and drop the inset.

## Evidence

- Original: [ISSUE-028-original.png](../evidence/screenshots/original/ISSUE-028-original.png) (copy of `FS-fullscreen-connections.png`)
- Annotated: [ISSUE-028-annotated.png](../evidence/screenshots/annotated/ISSUE-028-annotated.png)
- Measurements: [FS-fullscreen-connections.json](../evidence/measurements/FS-fullscreen-connections.json)

![annotated](../evidence/screenshots/annotated/ISSUE-028-annotated.png)
