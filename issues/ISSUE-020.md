# ISSUE-020: Native menus: duplicate "Toggle Full Screen", duplicate "Check for Updates…", empty Help menu, no Settings… (⌘,) in the app menu

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Other |
| Platform scope | MACOS |
| Affected screen | Native macOS menu bar |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | n/a (menu bar) |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

View menu lists "Toggle Full Screen" twice (fn F and ⌃⌘F). "Check for Updates…" appears in both the Hermes and Help menus, and Help contains nothing else (no documentation link). The Hermes app menu lacks "Settings…" (⌘,) even though the command palette advertises ⌘, for Settings. Production build exposes Reload / Force Reload / Toggle Developer Tools.

## Expected behavior

Single full-screen item, Settings… ⌘, in the app menu, Help with documentation, developer items hidden in release builds.

## Actual behavior

As described; observed via native screenshots and the accessibility menu listing.

## Why this is a problem

Violates macOS conventions users rely on; duplicates look sloppy.

## Reproduction steps

1. Click the View menu.
2. Click the Hermes and Help menus.

## Measurements

—

## Technical observations

Electron role "togglefullscreen" plus macOS automatic "Enter Full Screen" item → duplicate.

## Suggested correction

Remove the explicit togglefullscreen item (macOS adds one) or set NSUserDefaults to disable auto item; add a Settings… role item; populate Help.

## Evidence

- Original: [ISSUE-020-original.jpg](../evidence/screenshots/original/ISSUE-020-original.jpg) (copy of `NATIVE-menu-View.jpg`)
- Annotated: [ISSUE-020-annotated.png](../evidence/screenshots/annotated/ISSUE-020-annotated.png)
- Original: [ISSUE-020-original-2.jpg](../evidence/screenshots/original/ISSUE-020-original-2.jpg) (copy of `NATIVE-menu-Help.jpg`)
- Annotated: [ISSUE-020-annotated-2.png](../evidence/screenshots/annotated/ISSUE-020-annotated-2.png)
- Original: [ISSUE-020-original-3.jpg](../evidence/screenshots/original/ISSUE-020-original-3.jpg) (copy of `NATIVE-menu-Hermes.jpg`)
- Annotated: [ISSUE-020-annotated-3.png](../evidence/screenshots/annotated/ISSUE-020-annotated-3.png)

![annotated](../evidence/screenshots/annotated/ISSUE-020-annotated.png)
