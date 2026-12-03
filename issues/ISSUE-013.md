# ISSUE-013: Creation dialogs use three layouts and three button sizes (44px, 24px and 36px primary buttons)

## Recheck on 0.23.6+1294

**Reproduced** · New Agent, Add MCP and New Routine still display different layouts and footer control heights.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-013-annotated.png) · [new-agent](../evidence/screenshots/original/R3-new-agent.png) · [new-agent measurements](../evidence/measurements/revalidation/new-agent.json) · [add-mcp](../evidence/screenshots/original/R3-add-mcp.png) · [add-mcp measurements](../evidence/measurements/revalidation/add-mcp.json) · [new-routine](../evidence/screenshots/original/R3-new-routine.png) · [new-routine measurements](../evidence/measurements/revalidation/new-routine.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Visual Consistency |
| Platform scope | SHARED |
| Affected screen | Creation dialogs: New agent, Add MCP server, New routine |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

New agent is a 448px centred modal with 44px-tall footer buttons (14px text). Add MCP server is a 544px centred modal with 24px buttons (12px text) and a lowercase subtitle. New routine is a 640px full-height right sheet with 36px buttons and a text-only Cancel (28px).

## Expected behavior

One dialog pattern and one button scale for comparable creation flows.

## Actual behavior

Primary button heights 44 / 24 / 36px; fonts 14 / 12 / 14px.

## Why this is a problem

Inconsistent affordances; the 24px buttons in Add MCP are below the comfortable target size.

## Reproduction steps

1. Agents › New agent: look at the footer.
2. Connections › Add MCP server: look at the footer.
3. Routines › New routine: look at the footer.

## Measurements

Cancel 79×44 / Create agent 119×44; Edit mcp.json 97×24 / Save 48×24; Cancel 64×28 / Create in chat 146×36 / Create routine 127×36.

## Technical observations

Different Button size props per dialog.

## Suggested correction

Standardise dialog shell + footer button size (e.g. 36px).

## Evidence

- Original: [ISSUE-013-original.png](../evidence/screenshots/original/ISSUE-013-original.png) (copy of `ISS-dialog-new-agent.png`)
- Annotated: [ISSUE-013-annotated.png](../evidence/screenshots/annotated/ISSUE-013-annotated.png)
- Original: [ISSUE-013-original-2.png](../evidence/screenshots/original/ISSUE-013-original-2.png) (copy of `ISS-dialog-add-mcp.png`)
- Annotated: [ISSUE-013-annotated-2.png](../evidence/screenshots/annotated/ISSUE-013-annotated-2.png)
- Original: [ISSUE-013-original-3.png](../evidence/screenshots/original/ISSUE-013-original-3.png) (copy of `ISS-dialog-new-routine.png`)
- Annotated: [ISSUE-013-annotated-3.png](../evidence/screenshots/annotated/ISSUE-013-annotated-3.png)

![annotated](../evidence/screenshots/annotated/ISSUE-013-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
