# ISSUE-004: Agent card sits in one column of a two-column grid inside a full-width panel: chevron floats mid-panel and the right half is dead space

## Recheck on 0.23.6+1294

**Reproduced** · One agent occupies the left grid cell. Its chevron stops near the middle of the full-width panel.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-004-annotated.png) · [agents](../evidence/screenshots/original/R3-agents.png) · [agents measurements](../evidence/measurements/revalidation/agents.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P2** |
| Category | Alignment |
| Platform scope | SHARED |
| Affected screen | Agents page — "Your agents" card |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 (also every matrix size ≥1024) |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always with one agent (any odd number of agents leaves the last row half-empty). |

## Description

The "Your agents" section draws a full-width rounded panel, but the single agent card is a grid item in column 1 of a 528px 528px grid. The chevron that signals "open" ends up at x≈828–844, roughly the horizontal centre of the 1152px panel, and the right 584px of the panel is not clickable and shows no hover.

## Expected behavior

A single card stretches across the panel with the chevron at the right edge (as in Routines, where the chevron sits at the right), or the panel shrinks to the card.

## Actual behavior

Card 544px wide inside a 1152px panel; chevron at 52% of the panel width; hovering the right half shows default cursor and no highlight.

## Why this is a problem

Looks misaligned compared with every other list row in the app and makes most of the visual target unclickable.

## Reproduction steps

1. Open Agents from the left navigation.
2. Look at the "Hermes · Default · This device" card.
3. Hover over the right half of the card panel.

## Measurements

Panel: x 284, w 1152. Card (button.agent-directory-card): x 308, w 544, h 62. Grid: grid-template-columns 528px 528px. Chevron: x 828, w 16. elementFromPoint(1200,229) = .agent-directory-grid, cursor auto.

## Technical observations

div.agent-directory-grid { display:grid; grid-template-columns: 528px 528px } with a single child.

## Suggested correction

Use grid-template-columns: repeat(auto-fill, minmax(…,1fr)) with the panel background on the card itself, or span a lone card across all columns.

## Evidence

- Original: [ISSUE-004-original.png](../evidence/screenshots/original/ISSUE-004-original.png) (copy of `ISS-agents-card-hover-right.png`)
- Annotated: [ISSUE-004-annotated.png](../evidence/screenshots/annotated/ISSUE-004-annotated.png)
- Close-up: [ISSUE-004-closeup.png](../evidence/screenshots/closeups/ISSUE-004-closeup.png) (from `ISS-agents-card-hover-left.png`, crop [280, 170, 1160, 115])

![annotated](../evidence/screenshots/annotated/ISSUE-004-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
