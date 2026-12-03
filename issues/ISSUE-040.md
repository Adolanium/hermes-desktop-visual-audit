# ISSUE-040: Onboarding re-run: copy contradicts itself, a sentence has no control, Escape does nothing, and the dialog jumps between steps

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Content |
| Platform scope | SHARED |
| Affected screen | Settings › Advanced › Desktop & startup › "Run onboarding again" |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

Settings describes the action as "Open a new setup chat that walks through the first-run steps", but the dialog says "Setup never creates a conversation." Step 1 contains the line "Sharing usage metrics is optional." with no toggle or link next to it. Escape does not close the dialog, so Skip setup / Finish setup are the only exits. Moving from step 1 to step 2 changes the dialog height and moves its top edge by 20px.

## Expected behavior

One accurate description; every sentence about an option has its control; Escape behaves like "Skip setup" or is explained; the dialog keeps a stable top edge.

## Actual behavior

Contradictory copy; orphan sentence; Escape ignored (focus is correctly trapped: Tab cycles Light → Dark → System → Skip setup → Continue); dialog top 261px → 241px.

## Why this is a problem

Users cannot tell what the action does, and the metrics sentence suggests a missing choice.

## Reproduction steps

1. Settings › Advanced › Desktop & startup › Run onboarding again › Run again.
2. Read the dialog subtitle and step 1.
3. Press Escape.
4. Press Continue and watch the dialog edge.

## Measurements

Dialog y: 261 (step 1) → 241 (step 2). Escape: dialog count stays 1.

## Technical observations

Finishing writes onboarding.step: model to config.yaml and hermes-onboarding-skipped-v1=1 to ui-preferences, even when "Finish setup" (not Skip) is pressed.

## Suggested correction

Align the settings description with the dialog, add or remove the metrics control, support Escape, and anchor the dialog to the top.

## Evidence

- Original: [ISSUE-040-original.png](../evidence/screenshots/original/ISSUE-040-original.png) (copy of `S2-onboarding-t3s.png`)
- Annotated: [ISSUE-040-annotated.png](../evidence/screenshots/annotated/ISSUE-040-annotated.png)
- Original: [ISSUE-040-original-2.png](../evidence/screenshots/original/ISSUE-040-original-2.png) (copy of `S2-onboarding-step2.png`)
- Annotated: [ISSUE-040-annotated-2.png](../evidence/screenshots/annotated/ISSUE-040-annotated-2.png)
- Original: [ISSUE-040-original-3.png](../evidence/screenshots/original/ISSUE-040-original-3.png) (copy of `S2-onboarding-rerun-row.png`)
- Annotated: [ISSUE-040-annotated-3.png](../evidence/screenshots/annotated/ISSUE-040-annotated-3.png)
- Measurements: [S2-onboarding-rerun-row.json](../evidence/measurements/S2-onboarding-rerun-row.json)
- Measurements: [S2-onboarding-step2.json](../evidence/measurements/S2-onboarding-step2.json)
- Measurements: [S2-onboarding-t3s.json](../evidence/measurements/S2-onboarding-t3s.json)

![annotated](../evidence/screenshots/annotated/ISSUE-040-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
