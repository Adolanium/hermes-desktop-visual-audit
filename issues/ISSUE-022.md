# ISSUE-022: Page headers are inconsistent: Library has no subtitle and lower tabs, Settings title starts 90px lower, and primary CTAs differ in style

## Recheck on 0.23.6+1294

**Reproduced** · Library lacks the description shown on Plugins. Settings and ordinary route headings still start at different vertical offsets.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-022-annotated.png) · [library](../evidence/screenshots/original/R3-library.png) · [library measurements](../evidence/measurements/revalidation/library.json) · [plugins](../evidence/screenshots/original/R3-plugins.png) · [plugins measurements](../evidence/measurements/revalidation/plugins.json) · [appearance](../evidence/screenshots/original/R3-appearance.png) · [appearance measurements](../evidence/measurements/revalidation/appearance.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Visual Consistency |
| Platform scope | SHARED |
| Affected screen | Top-level pages: Agents, Routines, Library, Connections, Plugins, Settings |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

Agents/Connections/Plugins/Routines place the title at y≈30 with a subtitle at y≈82. Library has no subtitle, so its tab bar sits at y=144 (vs 139) and its underline at 169 (vs 164). Settings starts at y=111. "New routine" is a solid blue primary button while "New agent" on Agents is outlined, although both are the main create action.

## Expected behavior

Shared page-header component (title, optional subtitle with reserved space, actions, tabs).

## Actual behavior

Different offsets and button variants per page.

## Why this is a problem

Content jumps when switching pages; the primary action is styled inconsistently.

## Reproduction steps

1. Switch between Agents, Library, Routines and Settings and watch the header.

## Measurements

Tabs y: Plugins 139, Library 144. Title y: pages 30, Settings 120. CTA: New routine bg rgb(0,0,242), New agent outlined.

## Technical observations

—

## Suggested correction

Use one header component with consistent slots; pick one variant for primary create actions.

## Evidence

- Original: [ISSUE-022-original.png](../evidence/screenshots/original/ISSUE-022-original.png) (copy of `SCR-Library-1526x820.png`)
- Annotated: [ISSUE-022-annotated.png](../evidence/screenshots/annotated/ISSUE-022-annotated.png)
- Original: [ISSUE-022-original-2.png](../evidence/screenshots/original/ISSUE-022-original-2.png) (copy of `SCR-Routines-1526x820.png`)
- Annotated: [ISSUE-022-annotated-2.png](../evidence/screenshots/annotated/ISSUE-022-annotated-2.png)
- Original: [ISSUE-022-original-3.png](../evidence/screenshots/original/ISSUE-022-original-3.png) (copy of `SCR-Agents-1526x820.png`)
- Annotated: [ISSUE-022-annotated-3.png](../evidence/screenshots/annotated/ISSUE-022-annotated-3.png)
- Measurements: [SCR-Agents-1526x820.json](../evidence/measurements/SCR-Agents-1526x820.json)
- Measurements: [SCR-Library-1526x820.json](../evidence/measurements/SCR-Library-1526x820.json)
- Measurements: [SCR-Routines-1526x820.json](../evidence/measurements/SCR-Routines-1526x820.json)

![annotated](../evidence/screenshots/annotated/ISSUE-022-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
