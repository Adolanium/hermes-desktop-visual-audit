# ISSUE-016: Orphaned section description rendered without its heading above "Choose a pet"

## Recheck on 0.23.6+1294

**Reproduced** · The pet adoption explanation appears without a section title before the Choose a pet control.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-016-annotated.png) · [pet-section](../evidence/screenshots/original/R3-pet-section.png) · [pet-section measurements](../evidence/measurements/revalidation/pet-section.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Typography |
| Platform scope | SHARED |
| Affected screen | Settings › Appearance › Advanced (Pet section) |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

A 12px tertiary paragraph ("Adopt an animated petdex mascot that floats over the app…") appears directly after the "Reopen Last Chat on Launch" row with no section title, so it reads as part of the previous setting.

## Expected behavior

A section heading (e.g. "Pet") above the description, as other Advanced groups have (Text, Chat, Layout, This device).

## Actual behavior

<p> description is the first child of an untitled group container.

## Why this is a problem

Breaks the visual hierarchy and misattributes the text.

## Reproduction steps

1. Settings › Appearance › expand Advanced.
2. Scroll to the bottom ("Choose a pet").

## Measurements

p at (476,313) 672×32, 12px, colour 64% white.

## Technical observations

Group container lacks the h3.appearance-advanced-group-title sibling.

## Suggested correction

Add the missing group title.

## Evidence

- Original: [ISSUE-016-original.png](../evidence/screenshots/original/ISSUE-016-original.png) (copy of `SCR-Settings-Appearance-Advanced-6.png`)
- Annotated: [ISSUE-016-annotated.png](../evidence/screenshots/annotated/ISSUE-016-annotated.png)
- Close-up: [ISSUE-016-closeup.png](../evidence/screenshots/closeups/ISSUE-016-closeup.png) (from `SCR-Settings-Appearance-Advanced-6.png`, crop [460, 240, 800, 180])
- Measurements: [SCR-Settings-Appearance-Advanced-6.json](../evidence/measurements/SCR-Settings-Appearance-Advanced-6.json)

![annotated](../evidence/screenshots/annotated/ISSUE-016-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
