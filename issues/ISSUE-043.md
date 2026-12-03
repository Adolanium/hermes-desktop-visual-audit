# ISSUE-043: "Uninstall Hermes" card is narrower and offset from the other cards, and the update toast covers it

## Recheck on 0.23.6+1294

**Reproduced** · About & Updates showed an 824 px Advanced row, 760 px Version section and 672 px uninstall card. The Update ready toast covered 69 × 48 px of the card, including 52 × 35 px of the Uninstall Everything button.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-043-annotated.png) · [remaining-update-uninstall](../evidence/screenshots/original/R3-remaining-update-uninstall.png) · [remaining-update-uninstall measurements](../evidence/measurements/revalidation/remaining-update-uninstall.json) · [remaining-update-card-toast](../evidence/screenshots/original/R3-remaining-update-card-toast.png) · [remaining-update-card-toast measurements](../evidence/measurements/revalidation/remaining-update-card-toast.json) · [Current recording](../evidence/videos/ISSUE-042-043-update-recheck.mp4) · [Card widths and overlap](../evidence/measurements/revalidation/remaining-update-uninstall.json) · [Six-issue follow-up](../inventory/remaining-issue-validation.md) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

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
