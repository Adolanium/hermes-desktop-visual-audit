# ISSUE-035: Skill detail repeats its intro paragraph, and the skills search placeholder is cut off

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Content |
| Platform scope | SHARED |
| Affected screen | Plugins & skills › Skills — list and detail |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

The detail pane for "apple-notes" shows "Use memo to manage Apple Notes directly from the terminal…" twice: once in the summary block and again under the H1. The search field placeholder "Try "software-development…" is truncated mid-word without an ellipsis.

## Expected behavior

The intro appears once. The placeholder fits the field or is shortened.

## Actual behavior

Duplicate paragraph (y≈352 and y≈614). Placeholder clipped at the field edge.

## Why this is a problem

Duplicated copy looks like a rendering bug. A clipped placeholder is a visible polish problem on a primary control.

## Reproduction steps

1. Open Plugins & skills › Skills.
2. Select "apple-notes"; read the right pane.
3. Look at the search field placeholder.

## Measurements

Search field 224px wide; placeholder text width > field content box.

## Technical observations

Summary block renders the SKILL.md first paragraph, and the body renders it again.

## Suggested correction

Skip the first paragraph in the body when it is used as the summary; shorten the placeholder or let the field grow.

## Evidence

- Original: [ISSUE-035-original.png](../evidence/screenshots/original/ISSUE-035-original.png) (copy of `S2-skills-tab.png`)
- Annotated: [ISSUE-035-annotated.png](../evidence/screenshots/annotated/ISSUE-035-annotated.png)
- Measurements: [S2-skills-tab.json](../evidence/measurements/S2-skills-tab.json)

![annotated](../evidence/screenshots/annotated/ISSUE-035-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
