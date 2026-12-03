# ISSUE-037: Four different "no results" designs, and the Connections search field shows no focus ring

## Recheck on 0.23.6+1294

**Reproduced** · The same unmatched query produced a Clear all link in Connections, Clear filters in Plugins and Skills, and no reset action in the Library empty panel. After Tab and Shift-Tab, the last three search wrappers had a blue inset ring. Connections showed no change in outline, shadow, background or border across the input and its first three ancestors.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-037-annotated.png) · [mode-empty-connections](../evidence/screenshots/original/R3-mode-empty-connections.png) · [mode-empty-connections measurements](../evidence/measurements/revalidation/mode-empty-connections.json) · [mode-empty-plugins](../evidence/screenshots/original/R3-mode-empty-plugins.png) · [mode-empty-plugins measurements](../evidence/measurements/revalidation/mode-empty-plugins.json) · [mode-empty-skills](../evidence/screenshots/original/R3-mode-empty-skills.png) · [mode-empty-skills measurements](../evidence/measurements/revalidation/mode-empty-skills.json) · [mode-empty-library](../evidence/screenshots/original/R3-mode-empty-library.png) · [mode-empty-library measurements](../evidence/measurements/revalidation/mode-empty-library.json) · [mode-connection-focus-comparison](../evidence/screenshots/original/R3-mode-connection-focus-comparison.png) · [mode-connection-focus-comparison measurements](../evidence/measurements/revalidation/mode-connection-focus-comparison.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Visual Consistency |
| Platform scope | SHARED |
| Affected screen | Search empty states — Connections, Plugins, Skills, Library |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always |

## Description

The same "nothing matches" situation looks different on each page. Connections uses a tall centred card with a link-style "Clear all". Plugins and Skills use a compact box glued to the header divider with a "Clear filters" button. Library uses a bordered box with no action at all. While typing, the Connections search field has no focus ring, but the other three do.

## Expected behavior

One empty-state component (title, hint, one consistent clear action) and a visible focus ring on every search field.

## Actual behavior

4 layouts, 3 different clear actions ("Clear all" link / "Clear filters" button / none). Plugins and Skills boxes start at y=166 with 0px gap under the divider.

## Why this is a problem

Inconsistent patterns make the app feel stitched together. A missing focus ring hides where keyboard input goes.

## Reproduction steps

1. Type "zzqxw-nonexistent" into the search of Connections, Plugins, Skills and Library.
2. Compare the empty states and the search-field focus styling.

## Measurements

Plugins/Skills empty box top = header divider (0px gap). Connections search: no outline/box-shadow while focused.

## Technical observations

Each page renders its own empty-state markup.

## Suggested correction

Extract a shared EmptyState component; add the focus-visible ring used elsewhere to the Connections search input.

## Evidence

- Original: [ISSUE-037-original.png](../evidence/screenshots/original/ISSUE-037-original.png) (copy of `S2-empty-search-connections.png`)
- Annotated: [ISSUE-037-annotated.png](../evidence/screenshots/annotated/ISSUE-037-annotated.png)
- Original: [ISSUE-037-original-2.png](../evidence/screenshots/original/ISSUE-037-original-2.png) (copy of `S2-empty-search-plugins.png`)
- Annotated: [ISSUE-037-annotated-2.png](../evidence/screenshots/annotated/ISSUE-037-annotated-2.png)
- Original: [ISSUE-037-original-3.png](../evidence/screenshots/original/ISSUE-037-original-3.png) (copy of `S2-empty-search-library.png`)
- Annotated: [ISSUE-037-annotated-3.png](../evidence/screenshots/annotated/ISSUE-037-annotated-3.png)

![annotated](../evidence/screenshots/annotated/ISSUE-037-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
