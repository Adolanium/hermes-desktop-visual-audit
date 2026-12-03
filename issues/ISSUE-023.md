# ISSUE-023: Quick Entry shortcut field shows a raw Electron accelerator ("CommandOrControl+Shift+Space") cut off in a 193px input

## Recheck on 0.23.6+1294

**Reproduced** · The shortcut field still shows a partial raw accelerator and measures 191 px inside for 249 px of content.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-023-annotated.png) · [advanced-settings](../evidence/screenshots/original/R3-advanced-settings.png) · [advanced-settings measurements](../evidence/measurements/revalidation/advanced-settings.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Overflow |
| Platform scope | SHARED |
| Affected screen | Settings › Advanced › Desktop & startup — Quick Entry shortcut |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

The shortcut input displays "CommandOrControl+Shi" — the value is wider than the field (249px vs 191px), and the developer-facing accelerator syntax is shown instead of platform symbols (⌘⇧Space).

## Expected behavior

A shortcut recorder showing ⌘ ⇧ Space keycaps (like the Keyboard Shortcuts page), sized to fit.

## Actual behavior

Value clipped; Electron syntax visible.

## Why this is a problem

Users cannot read their own shortcut; terminology is confusing.

## Reproduction steps

1. Settings › Advanced (Desktop & startup).
2. Look at Quick Entry shortcut.

## Measurements

input 193×36, scrollWidth 249 / clientWidth 191.

## Technical observations

Plain <input> bound to the accelerator string.

## Suggested correction

Reuse the keycap recorder component; format accelerators per platform.

## Evidence

- Original: [ISSUE-023-original.png](../evidence/screenshots/original/ISSUE-023-original.png) (copy of `ISS-quick-entry-field.png`)
- Annotated: [ISSUE-023-annotated.png](../evidence/screenshots/annotated/ISSUE-023-annotated.png)
- Close-up: [ISSUE-023-closeup.png](../evidence/screenshots/closeups/ISSUE-023-closeup.png) (from `ISS-quick-entry-field.png`, crop [460, 470, 800, 90])

![annotated](../evidence/screenshots/annotated/ISSUE-023-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
