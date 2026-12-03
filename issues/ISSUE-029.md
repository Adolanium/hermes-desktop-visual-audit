# ISSUE-029: Spacing and Light/Dark are duplicated between the basic and Advanced sections, with different options

## Recheck on 0.23.6+1294

**Reproduced** · Light/Dark and spacing labels occur in both the basic and expanded Appearance controls.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-029-annotated.png) · [appearance](../evidence/screenshots/original/R3-appearance.png) · [appearance measurements](../evidence/measurements/revalidation/appearance.json) · [advanced-appearance-controls](../evidence/screenshots/original/R3-advanced-appearance-controls.png) · [advanced-appearance-controls measurements](../evidence/measurements/revalidation/advanced-appearance-controls.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Visual Consistency |
| Platform scope | SHARED |
| Affected screen | Settings › Appearance (basic vs Advanced) |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

Basic shows Spacing (Comfortable/Compact) and Light/Dark. Advanced repeats Spacing under Layout and Theme mode under "This device", where mode adds "System". Users cannot tell which control wins.

## Expected behavior

Each setting appears once (Advanced can link to the basic control).

## Actual behavior

Duplicate controls with different option sets.

## Why this is a problem

Confusing; risk of conflicting state.

## Reproduction steps

1. Settings › Appearance; note Spacing and Light/Dark.
2. Expand Advanced; find Layout › Spacing and This device › Theme.

## Measurements

—

## Technical observations

—

## Suggested correction

Remove duplicates; add "System" to the basic control.

## Evidence

- Original: [ISSUE-029-original.png](../evidence/screenshots/original/ISSUE-029-original.png) (copy of `SCR-Settings-Appearance-1526x820.png`)
- Annotated: [ISSUE-029-annotated.png](../evidence/screenshots/annotated/ISSUE-029-annotated.png)
- Original: [ISSUE-029-original-2.png](../evidence/screenshots/original/ISSUE-029-original-2.png) (copy of `SCR-Settings-Appearance-Advanced-2.png`)
- Annotated: [ISSUE-029-annotated-2.png](../evidence/screenshots/annotated/ISSUE-029-annotated-2.png)
- Original: [ISSUE-029-original-3.png](../evidence/screenshots/original/ISSUE-029-original-3.png) (copy of `SCR-Settings-Appearance-Advanced-3.png`)
- Annotated: [ISSUE-029-annotated-3.png](../evidence/screenshots/annotated/ISSUE-029-annotated-3.png)
- Measurements: [SCR-Settings-Appearance-1526x820.json](../evidence/measurements/SCR-Settings-Appearance-1526x820.json)
- Measurements: [SCR-Settings-Appearance-Advanced-2.json](../evidence/measurements/SCR-Settings-Appearance-Advanced-2.json)
- Measurements: [SCR-Settings-Appearance-Advanced-3.json](../evidence/measurements/SCR-Settings-Appearance-Advanced-3.json)

![annotated](../evidence/screenshots/annotated/ISSUE-029-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
