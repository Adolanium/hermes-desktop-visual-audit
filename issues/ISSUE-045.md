# ISSUE-045: Theme previews promise their own accent (e.g. gold), but the separate accent setting overrides it, so the applied theme does not match its card

## Recheck on 0.23.6+1294

**Reproduced** · The Classic Hermes preview used its gold-on-navy palette. After selection the chat surfaces changed to navy, but the navigation badge still used RGB 0,0,242 and the count text was RGB 133,133,255 with the separate Blue accent.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-045-annotated.png) · [mode-theme-grid-classic](../evidence/screenshots/original/R3-mode-theme-grid-classic.png) · [mode-theme-grid-classic measurements](../evidence/measurements/revalidation/mode-theme-grid-classic.json) · [mode-classic-theme-applied](../evidence/screenshots/original/R3-mode-classic-theme-applied.png) · [mode-classic-theme-applied measurements](../evidence/measurements/revalidation/mode-classic-theme-applied.json) · [mode-classic-theme-chat](../evidence/screenshots/original/R3-mode-classic-theme-chat.png) · [mode-classic-theme-chat measurements](../evidence/measurements/revalidation/mode-classic-theme-chat.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Visual Consistency |
| Platform scope | SHARED |
| Affected screen | Themes vs accent colour |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Classic Hermes" theme, Blue accent (temporarily switched, restored afterwards) |
| Frequency | Always with a non-default accent precedence |

## Description

The "Classic Hermes" card shows gold accents ("Gold on navy"). After applying it, the navy surfaces change but primary accents (logo tile, Agents counter, selected segmented control) stay blue because the separate accent colour wins. Only the theme card border and a jump-pill outline use gold.

## Expected behavior

Either the theme defines the accent and the accent picker is disabled or reset, or the previews are drawn with the current accent.

## Actual behavior

Applied theme mixes blue accent with gold theme details.

## Why this is a problem

What users pick is not what they get; mixed accents look accidental.

## Reproduction steps

1. Settings › Appearance › Advanced › choose "Classic Hermes".
2. Open Chats and compare with the card preview.

## Measurements

Logo tile and counter stay blue; card border gold.

## Technical observations

Accent picker value overrides theme accent tokens.

## Suggested correction

Decide precedence and show it in the UI ("Theme accent" option in the colour row).

## Evidence

- Original: [ISSUE-045-original.png](../evidence/screenshots/original/ISSUE-045-original.png) (copy of `S2-theme-classic-hermes-home.png`)
- Annotated: [ISSUE-045-annotated.png](../evidence/screenshots/annotated/ISSUE-045-annotated.png)
- Original: [ISSUE-045-original-2.png](../evidence/screenshots/original/ISSUE-045-original-2.png) (copy of `S2-classic-settings-theme.png`)
- Annotated: [ISSUE-045-annotated-2.png](../evidence/screenshots/annotated/ISSUE-045-annotated-2.png)
- Measurements: [S2-classic-settings-theme.json](../evidence/measurements/S2-classic-settings-theme.json)
- Measurements: [S2-theme-classic-hermes-home.json](../evidence/measurements/S2-theme-classic-hermes-home.json)

![annotated](../evidence/screenshots/annotated/ISSUE-045-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
