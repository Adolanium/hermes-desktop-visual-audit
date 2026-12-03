# ISSUE-021: Chat sidebar buttons measure 18 × 18 px and chat rows measure 20 px high

## Recheck on 0.23.6+1294

**Reproduced** · The sidebar Add control measured 18 × 18 px. This is a target-size observation. Effective hit areas and spacing exceptions were not evaluated.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-021-annotated.png) · [baseline](../evidence/screenshots/original/R3-baseline.png) · [baseline measurements](../evidence/measurements/revalidation/baseline.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Accessibility |
| Platform scope | SHARED |
| Affected screen | Chats sidebar, Connections, Settings |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

The Chats sidebar has 18 × 18 px Add buttons, a 20 × 20 px collapse chevron, and 20 px-high chat rows. Settings has 16 × 36 px Show options buttons. The comparison Connect button measures 68 × 24 px and meets the stated size threshold. The scan measured element boxes. Spacing and effective hit areas require separate assessment.

## Expected behavior

Targets ≥24×24px (WCAG 2.5.8), ideally 28–32px on desktop.

## Actual behavior

Up to 49 sub-24px targets per screen (Plugins).

## Why this is a problem

Harder to hit with trackpads and for motor-impaired users.

## Reproduction steps

1. Open Chats; inspect the "+" buttons beside Agents and This device.
2. Open Connections.

## Measurements

18×18, 20×20, 262×20, 68×24, 16×36 px.

## Technical observations

Collected by the audit script (small-target entries in each measurement JSON).

## Suggested correction

Increase hit area with padding or ::before hit-slop while keeping icon size.

## Evidence

- Original: [ISSUE-021-original.png](../evidence/screenshots/original/ISSUE-021-original.png) (copy of `BASE-01-full-window-1526x820.png`)
- Annotated: [ISSUE-021-annotated.png](../evidence/screenshots/annotated/ISSUE-021-annotated.png)
- Original: [ISSUE-021-original-2.png](../evidence/screenshots/original/ISSUE-021-original-2.png) (copy of `SCR-Connections-1526x820.png`)
- Annotated: [ISSUE-021-annotated-2.png](../evidence/screenshots/annotated/ISSUE-021-annotated-2.png)
- Close-up: [ISSUE-021-closeup.png](../evidence/screenshots/closeups/ISSUE-021-closeup.png) (from `BASE-01-full-window-1526x820.png`, crop [215, 160, 320, 200])
- Measurements: [SCR-Connections-1526x820.json](../evidence/measurements/SCR-Connections-1526x820.json)

![annotated](../evidence/screenshots/annotated/ISSUE-021-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
