# ISSUE-057 · Classic Settings exposes three unnamed configuration buttons

| Field | Value |
|---|---|
| Severity | P2 |
| Category | Accessibility |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Classic Settings › compact title bar |
| Application version | 0.23.6+1294 |
| Window dimensions | 400 × 620 |
| Theme | Mono · Light · Blue · Classic shell · Advanced |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

The three configuration icons gain tooltips on hover. At rest, none has an accessible name in the renderer accessibility tree.

## Expected behavior

Export, Import and Reset should expose their names before hover and whenever keyboard or assistive technology reaches them.

## Actual behavior

All three controls are focusable unnamed buttons at rest. Hover adds an accessible description for each. The adjacent Close settings button has a name at rest.

## User impact

Someone navigating a list of buttons cannot distinguish export from import or reset.

## Reproduction steps

1. Use the Classic interface by turning off Redesigned interface in Appearance.
2. At 400 × 620, open Settings and move the pointer into the body.
3. Inspect the title-bar buttons in the accessibility tree. Hover the export, import and reset icons in turn.

## Measurements

The three 24 × 24 px buttons start at x=227, 255 and 283 near y=52. Their names are empty. The hovered descriptions read Export config, Import config and Reset to defaults.

## Technical observations

CDP queried the AX node at each button center. The tooltip adds describedby on hover, while the button name remains empty. No configuration action was activated.

## Suggested correction

Give each icon button a stable accessible name using its existing action label.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-057-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-057-annotated.png) from R3-mode-classic-toolbar-rest.png.
- [Original](../evidence/screenshots/original/ISSUE-057-original-2.png) and [annotation](../evidence/screenshots/annotated/ISSUE-057-annotated-2.png) from R3-mode-classic-toolbar-295.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-057-closeup.png)
- [Recording](../evidence/videos/ISSUE-057-reproduction.mp4)
- [Measurement · mode-classic-toolbar-rest.json](../evidence/measurements/revalidation/mode-classic-toolbar-rest.json)
- [Measurement · mode-classic-toolbar-239.json](../evidence/measurements/revalidation/mode-classic-toolbar-239.json)
- [Measurement · mode-classic-toolbar-267.json](../evidence/measurements/revalidation/mode-classic-toolbar-267.json)
- [Measurement · mode-classic-toolbar-295.json](../evidence/measurements/revalidation/mode-classic-toolbar-295.json)

![ISSUE-057 annotation](../evidence/screenshots/annotated/ISSUE-057-annotated.png)
