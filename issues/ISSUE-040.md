# ISSUE-040: Onboarding re-run dialog ignores Escape, jumps 20px between steps, and has a sentence about metrics with no control

## Recheck on 0.23.6+1294

**Reproduced** · Escape left the rerun dialog open. Continue moved its top from 260.2 to 239.7 px and Back restored it. The appearance step mentions optional metrics and offers only theme and navigation buttons. Finish closed setup and wrote the model step and skipped flag in the disposable profile.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-040-annotated.png) · [remaining-onboarding-appearance](../evidence/screenshots/original/R3-remaining-onboarding-appearance.png) · [remaining-onboarding-appearance measurements](../evidence/measurements/revalidation/remaining-onboarding-appearance.json) · [remaining-onboarding-escape](../evidence/screenshots/original/R3-remaining-onboarding-escape.png) · [remaining-onboarding-escape measurements](../evidence/measurements/revalidation/remaining-onboarding-escape.json) · [remaining-onboarding-model](../evidence/screenshots/original/R3-remaining-onboarding-model.png) · [remaining-onboarding-model measurements](../evidence/measurements/revalidation/remaining-onboarding-model.json) · [remaining-onboarding-back](../evidence/screenshots/original/R3-remaining-onboarding-back.png) · [remaining-onboarding-back measurements](../evidence/measurements/revalidation/remaining-onboarding-back.json) · [remaining-onboarding-finished](../evidence/screenshots/original/R3-remaining-onboarding-finished.png) · [remaining-onboarding-finished measurements](../evidence/measurements/revalidation/remaining-onboarding-finished.json) · [Current recording](../evidence/videos/ISSUE-040-onboarding-recheck.mp4) · [Tab cycle and Escape](../evidence/measurements/revalidation/remaining-onboarding-escape.json) · [Disposable profile after Finish](../evidence/measurements/revalidation/remaining-onboarding-persistence.json) · [Six-issue follow-up](../inventory/remaining-issue-validation.md) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Interaction |
| Platform scope | SHARED |
| Affected screen | Settings › Advanced › Desktop & startup › "Run onboarding again" |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always (recorded on video, plus 2 earlier runs) |

## Description

"Run again" opens a two-step "Set up your agent" dialog. Escape does nothing: the dialog stays open and only Skip setup / Finish setup close it. Moving from step 1 to step 2 (and back) changes the dialog height and moves its top edge by 20px, so the title jumps. Step 1 contains "Sharing usage metrics is optional." with no toggle or link next to it.

## Expected behavior

Escape behaves like "Skip setup" (or the dialog explains why it cannot be dismissed); the dialog keeps a stable top edge across steps; every sentence about an option has its control.

## Actual behavior

Escape ignored (focus is correctly trapped: Tab cycles Light → Dark → System → Skip setup → Continue). Dialog top 261px (step 1) → 241px (step 2) → 261px (Back). Orphan metrics sentence.

## Why this is a problem

Users expect Escape to close dialogs; the jumping title looks unpolished; the metrics sentence suggests a missing choice.

## Reproduction steps

1. Settings › Advanced › Desktop & startup › Run onboarding again › Run again.
2. Press Escape.
3. Press Continue, then Back, and watch the dialog title.

## Measurements

Dialog y: 261 (step 1) → 241 (step 2). Escape: dialog count stays 1.

## Technical observations

Finishing writes onboarding.step: model to config.yaml and hermes-onboarding-skipped-v1=1 to ui-preferences, even when "Finish setup" (not Skip) is pressed. The Settings row and the dialog use the same description ("…Setup never creates a conversation."), so the copy itself is consistent.

## Suggested correction

Support Escape, anchor the dialog to a fixed top position, and add or remove the metrics control.

## Evidence

- Original: [ISSUE-040-original.png](../evidence/screenshots/original/ISSUE-040-original.png) (copy of `S2-onboarding-t3s.png`)
- Annotated: [ISSUE-040-annotated.png](../evidence/screenshots/annotated/ISSUE-040-annotated.png)
- Original: [ISSUE-040-original-2.png](../evidence/screenshots/original/ISSUE-040-original-2.png) (copy of `S2-onboarding-step2.png`)
- Annotated: [ISSUE-040-annotated-2.png](../evidence/screenshots/annotated/ISSUE-040-annotated-2.png)
- Original: [ISSUE-040-original-3.png](../evidence/screenshots/original/ISSUE-040-original-3.png) (copy of `S2-onboarding-after-escape.png`)
- Annotated: [ISSUE-040-annotated-3.png](../evidence/screenshots/annotated/ISSUE-040-annotated-3.png)
- Video: [VID-ISSUE-040-onboarding-escape-ignored-dialog-jumps.mp4](../evidence/videos/VID-ISSUE-040-onboarding-escape-ignored-dialog-jumps.mp4)
- Measurements: [S2-onboarding-after-escape.json](../evidence/measurements/S2-onboarding-after-escape.json)
- Measurements: [S2-onboarding-step2.json](../evidence/measurements/S2-onboarding-step2.json)
- Measurements: [S2-onboarding-t3s.json](../evidence/measurements/S2-onboarding-t3s.json)

![annotated](../evidence/screenshots/annotated/ISSUE-040-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
