# ISSUE-009: Connections and Plugins keep two-column layouts at compact widths, truncating names and descriptions to one or two words

## Recheck on 0.23.6+1294

**Reproduced** · Connections retained paired cards with clipped descriptions at 800 px. Plugins retained list/detail columns with truncated labels. At 400 px Connections switched to one column.

[Annotated recheck](../evidence/screenshots/annotated/R3-ISSUE-009-annotated.png) · [matrix-compact-connections](../evidence/screenshots/original/R3-matrix-compact-connections.png) · [matrix-compact-connections measurements](../evidence/measurements/revalidation/matrix-compact-connections.json) · [matrix-compact-plugins](../evidence/screenshots/original/R3-matrix-compact-plugins.png) · [matrix-compact-plugins measurements](../evidence/measurements/revalidation/matrix-compact-plugins.json) · [Validation ledger](../inventory/existing-issue-validation.md)

## Filed on 0.23.6+1219

| Field | Value |
|---|---|
| Severity | **P2** |
| Category | Responsive |
| Platform scope | SHARED |
| Affected screen | Connections and Plugins & skills pages |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 800×620 (also visible at 1024×700 for Plugins detail) |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Always at compact widths |

## Description

At 800×620 the content column is ~600px but the Connections grid stays at two columns with a "Connect" button per card. Descriptions shrink to "Search, read, and edit…" and names like "Confluence" become "Conflue…". Plugins keeps the list/detail split, so author names become "mem…", "vecto…" and descriptions are cut after a few words.

## Expected behavior

Grids collapse to one column (and Plugins stacks list above detail or hides detail) when each column would fall below a usable width (~320px).

## Actual behavior

Measured 9 ellipsis truncations + 4 hard clips on Connections and 16 truncations + 8 clips on Plugins at 800×620 (versus 0 at 1280×800).

## Why this is a problem

The pages become unreadable at small but supported sizes; users cannot tell connectors apart.

## Reproduction steps

1. Resize the window to 800×620.
2. Open Connections, then Plugins & skills.
3. Read card names and descriptions.

## Measurements

See evidence/measurements/MTX-Compact-800x600-connections.json and -plugins.json (truncated-ellipsis / clipped-no-ellipsis entries with boxes).

## Technical observations

Fixed 2-column grid without a container-query/breakpoint fallback.

## Suggested correction

Use auto-fill/minmax grids or container queries; stack Plugins list/detail below ~900px.

## Evidence

- Original: [ISSUE-009-original.png](../evidence/screenshots/original/ISSUE-009-original.png) (copy of `MTX-Compact-800x600-connections.png`)
- Annotated: [ISSUE-009-annotated.png](../evidence/screenshots/annotated/ISSUE-009-annotated.png)
- Original: [ISSUE-009-original-2.png](../evidence/screenshots/original/ISSUE-009-original-2.png) (copy of `MTX-Compact-800x600-plugins.png`)
- Annotated: [ISSUE-009-annotated-2.png](../evidence/screenshots/annotated/ISSUE-009-annotated-2.png)
- Close-up: [ISSUE-009-closeup.png](../evidence/screenshots/closeups/ISSUE-009-closeup.png) (from `MTX-Compact-800x600-connections.png`, crop [200, 250, 600, 320])
- Measurements: [MTX-Compact-800x600-connections.json](../evidence/measurements/MTX-Compact-800x600-connections.json)
- Measurements: [MTX-Compact-800x600-plugins.json](../evidence/measurements/MTX-Compact-800x600-plugins.json)

![annotated](../evidence/screenshots/annotated/ISSUE-009-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
