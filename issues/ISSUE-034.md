# ISSUE-034: Skill documentation headings collapse to body size: H2/H3 are 14px, the same as paragraphs, while H1 is 40px

## Recheck on 0.23.6+1294

**Reproduced** · The rendered skill document still uses 14 px for lower-level headings alongside 14 px paragraphs.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-034-annotated.png) · [skills](../evidence/screenshots/original/R3-skills.png) · [skills measurements](../evidence/measurements/revalidation/skills.json) · [skill-headings](../evidence/screenshots/original/R3-skill-headings.png) · [skill-headings measurements](../evidence/measurements/revalidation/skill-headings.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Typography |
| Platform scope | SHARED |
| Affected screen | Plugins & skills › Skills — skill documentation pane |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

In the skill detail pane the rendered SKILL.md uses a 40px Oswald H1 ("Apple Notes"), but H2 and H3 ("Prerequisites", "When to Use", "Quick Reference", "View Notes") render at 14px/500, the same size as body text. Section and sub-section headings look identical, and the jump from 40px to 14px is abrupt. Chat markdown renders H2 at about 16px, so the two markdown surfaces disagree.

## Expected behavior

A consistent heading scale shared with the chat renderer (e.g. H1 > H2 > H3 > body).

## Actual behavior

H1 40px; H2 14px/500; H3 14px/500; body 14px/400.

## Why this is a problem

Long skill docs become hard to scan; "Quick Reference" (H2) and "View Notes" (H3) look like peers.

## Reproduction steps

1. Open Plugins & skills › Skills.
2. Select "apple-notes" and scroll the right pane.

## Measurements

Computed font-size: h1 40px, h2 14px, h3 14px, p 14px. Chat transcript h2: 16.1px.

## Technical observations

Skill docs use a different prose class from the chat markdown.

## Suggested correction

Reuse the chat markdown typography tokens, or define h2/h3 sizes in the skill prose styles.

## Evidence

- Original: [ISSUE-034-original.png](../evidence/screenshots/original/ISSUE-034-original.png) (copy of `S2-skill-detail-scrolled.png`)
- Annotated: [ISSUE-034-annotated.png](../evidence/screenshots/annotated/ISSUE-034-annotated.png)
- Original: [ISSUE-034-original-2.png](../evidence/screenshots/original/ISSUE-034-original-2.png) (copy of `S2-skills-tab.png`)
- Annotated: [ISSUE-034-annotated-2.png](../evidence/screenshots/annotated/ISSUE-034-annotated-2.png)
- Close-up: [ISSUE-034-closeup.png](../evidence/screenshots/closeups/ISSUE-034-closeup.png) (from `S2-skill-detail-scrolled.png`, crop [790, 430, 420, 90])
- Measurements: [S2-skill-detail-scrolled.json](../evidence/measurements/S2-skill-detail-scrolled.json)
- Measurements: [S2-skills-tab.json](../evidence/measurements/S2-skills-tab.json)

![annotated](../evidence/screenshots/annotated/ISSUE-034-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
