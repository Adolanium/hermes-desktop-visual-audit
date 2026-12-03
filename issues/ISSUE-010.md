# ISSUE-010: Links in assistant messages look exactly like body text until hovered

## Recheck on 0.23.6+1294

**Reproduced** · The visible link and its parent both used rgb(234,234,234). The resting link had no underline.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-010-annotated.png) · [link-appearance](../evidence/screenshots/original/R3-link-appearance.png) · [link-appearance measurements](../evidence/measurements/revalidation/link-appearance.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P2** |
| Category | Accessibility |
| Platform scope | SHARED |
| Affected screen | Chat transcript — links in assistant markdown |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

A markdown link ("[link](https://example.com)") renders as an <a> with the same colour (rgb 234,234,234), weight and no underline as surrounding text. The underline appears only on hover.

## Expected behavior

Links are distinguishable without hover: underline and/or link colour with ≥3:1 contrast against body text (WCAG 1.4.1).

## Actual behavior

a.ref: color rgb(234,234,234), text-decoration none; parent li: same colour/weight.

## Why this is a problem

Users (especially keyboard and low-vision users) cannot see that something is clickable; important references in agent answers are missed.

## Reproduction steps

1. Ask the agent for a reply containing a markdown link (or open the "Reply with a H2 heading" chat).
2. Look at "Second bullet item with a link".
3. Hover the word "link" to see the only visual change.

## Measurements

Contrast link vs body: 1.00:1. text-decoration-line: none (rest) / underline (hover).

## Technical observations

a.ref.wrap-anywhere inherits currentColor.

## Suggested correction

Give .ref links an underline (text-underline-offset 2–3px) or the theme link colour at rest.

## Evidence

- Original: [ISSUE-010-original.png](../evidence/screenshots/original/ISSUE-010-original.png) (copy of `SEND-03-response-top.png`)
- Annotated: [ISSUE-010-annotated.png](../evidence/screenshots/annotated/ISSUE-010-annotated.png)
- Original: [ISSUE-010-original-2.png](../evidence/screenshots/original/ISSUE-010-original-2.png) (copy of `ISS-link-hover.png`)
- Annotated: [ISSUE-010-annotated-2.png](../evidence/screenshots/annotated/ISSUE-010-annotated-2.png)
- Close-up: [ISSUE-010-closeup.png](../evidence/screenshots/closeups/ISSUE-010-closeup.png) (from `SEND-03-response-top.png`, crop [577, 280, 320, 70])
- Measurements: [SEND-03-response-top.json](../evidence/measurements/SEND-03-response-top.json)

![annotated](../evidence/screenshots/annotated/ISSUE-010-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
