# ISSUE-006: Model picker truncates the selected model name to 67px ("DeepSe…") while price and discount badges take the space

## Recheck on 0.23.6+1294

**Reproduced** · The selected picker label measured 67 px for 163 px of text.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-006-annotated.png) · [model-menu](../evidence/screenshots/original/R3-model-menu.png) · [model-menu measurements](../evidence/measurements/revalidation/model-menu.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P2** |
| Category | Overflow |
| Platform scope | SHARED |
| Affected screen | Composer — model picker popover |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always (with model pricing enabled — default on) |

## Description

In the model picker the current model row shows "DeepSe…" followed by "$0.03/$0.12", "·$0.0006", "−80%", "HIGH", a check and a chevron. The model name (the most important information) gets 67px, while the 10px price text keeps its full width. The "Run locally" hint is also truncated.

## Expected behavior

The model name gets priority (or the popover is wider / prices wrap to a second line).

## Actual behavior

Name span clientWidth 67px vs scrollWidth 163px; "Qwen3.6 35B-A3B fits this machine · 21.9 GB downlo…" truncated.

## Why this is a problem

Users cannot read which model they are selecting, which defeats the purpose of the picker; with similar names (Flash vs Flash 1017) truncation is ambiguous.

## Reproduction steps

1. Focus the composer.
2. Click the model selector ("DeepSeek V4.1 Flash 1017").
3. Look at the Nous Portal model row.

## Measurements

Name: 67/163px. Price text 10px (tiny). Discount text contrast 4.35:1 at 10px.

## Technical observations

Flex row without min-width priority; prices are flex:none.

## Suggested correction

Give the name flex:1 1 auto with a sensible min-width (e.g. 50%), move price/discount to a second line or tooltip, or widen the popover.

## Evidence

- Original: [ISSUE-006-original.png](../evidence/screenshots/original/ISSUE-006-original.png) (copy of `POP-composer-Model.png`)
- Annotated: [ISSUE-006-annotated.png](../evidence/screenshots/annotated/ISSUE-006-annotated.png)
- Close-up: [ISSUE-006-closeup.png](../evidence/screenshots/closeups/ISSUE-006-closeup.png) (from `POP-composer-Model.png`, crop [1075, 370, 320, 170])
- Measurements: [POP-composer-Model.json](../evidence/measurements/POP-composer-Model.json)

![annotated](../evidence/screenshots/annotated/ISSUE-006-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
