# ISSUE-018: Several text elements fail WCAG contrast and many labels are 10–10.4px

## Recheck on 0.23.6+1294

**Reproduced** · The 12 px plugin links measured 2.80:1 in Light, the billing warning 2.84:1, and the catalog footnote 2.30:1 in Light and 2.57:1 in Dark. The Light COMPOSER shortcuts label measured 3.43:1 at 10.24 px. The model menu displayed 10 px prices.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-018-annotated.png) · [mode-light-plugins-ready](../evidence/screenshots/original/R3-mode-light-plugins-ready.png) · [mode-light-plugins-ready measurements](../evidence/measurements/revalidation/mode-light-plugins-ready.json) · [mode-light-billing](../evidence/screenshots/original/R3-mode-light-billing.png) · [mode-light-billing measurements](../evidence/measurements/revalidation/mode-light-billing.json) · [mode-light-footnote-visible](../evidence/screenshots/original/R3-mode-light-footnote-visible.png) · [mode-light-footnote-visible measurements](../evidence/measurements/revalidation/mode-light-footnote-visible.json) · [mode-dark-footnote-visible](../evidence/screenshots/original/R3-mode-dark-footnote-visible.png) · [mode-dark-footnote-visible measurements](../evidence/measurements/revalidation/mode-dark-footnote-visible.json) · [mode-light-keys-expanded](../evidence/screenshots/original/R3-mode-light-keys-expanded.png) · [mode-light-keys-expanded measurements](../evidence/measurements/revalidation/mode-light-keys-expanded.json) · [mode-dark-model-prices](../evidence/screenshots/original/R3-mode-dark-model-prices.png) · [mode-dark-model-prices measurements](../evidence/measurements/revalidation/mode-dark-model-prices.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P2** |
| Category | Accessibility |
| Platform scope | SHARED |
| Affected screen | Plugins & skills, Account & Plan, Keyboard Shortcuts, model picker |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) and Light · "Mono" theme, Blue accent (temporarily switched, restored afterwards) |
| Frequency | Always |

## Description

Light mode: plugin detail links "Repository"/"Documentation" #9a9a9a on white = 2.79:1; "No payment method on file" warning 2.84:1. Both modes: plugin catalog footnote 2.57:1 (dark) / 2.30:1 (light) at 10.4px. Keyboard Shortcuts group labels 3.93:1 at 10.24px. Plugins list uses 10.4px for author names (27 instances) and model picker prices are 10px.

## Expected behavior

Body text ≥4.5:1, large text ≥3:1, and no functional text below ~11px.

## Actual behavior

See measurements; computed with alpha-composited backgrounds.

## Why this is a problem

Hard to read for low-vision users and on low-quality displays.

## Reproduction steps

1. Switch to Light (Settings › Appearance).
2. Open Plugins & skills and read "Repository / Documentation" in the detail pane.
3. Open Settings › Account & Plan.

## Measurements

2.79:1 (12px), 2.84:1 (13px), 2.30–2.57:1 (10.4px), 3.93:1 (10.24px).

## Technical observations

Computed by the audit script (canvas-normalised colours, composited background stack).

## Suggested correction

Use the secondary-text token that meets 4.5:1 in both modes; raise minimum font size to 11–12px.

## Evidence

- Original: [ISSUE-018-original.png](../evidence/screenshots/original/ISSUE-018-original.png) (copy of `LIGHT-plugins.png`)
- Annotated: [ISSUE-018-annotated.png](../evidence/screenshots/annotated/ISSUE-018-annotated.png)
- Original: [ISSUE-018-original-2.png](../evidence/screenshots/original/ISSUE-018-original-2.png) (copy of `LIGHT-account.png`)
- Annotated: [ISSUE-018-annotated-2.png](../evidence/screenshots/annotated/ISSUE-018-annotated-2.png)
- Original: [ISSUE-018-original-3.png](../evidence/screenshots/original/ISSUE-018-original-3.png) (copy of `SCR-Plugins_skills-1526x820.png`)
- Annotated: [ISSUE-018-annotated-3.png](../evidence/screenshots/annotated/ISSUE-018-annotated-3.png)
- Close-up: [ISSUE-018-closeup.png](../evidence/screenshots/closeups/ISSUE-018-closeup.png) (from `LIGHT-plugins.png`, crop [780, 200, 660, 110])
- Measurements: [LIGHT-account.json](../evidence/measurements/LIGHT-account.json)
- Measurements: [LIGHT-plugins.json](../evidence/measurements/LIGHT-plugins.json)
- Measurements: [SCR-Plugins_skills-1526x820.json](../evidence/measurements/SCR-Plugins_skills-1526x820.json)

![annotated](../evidence/screenshots/annotated/ISSUE-018-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
