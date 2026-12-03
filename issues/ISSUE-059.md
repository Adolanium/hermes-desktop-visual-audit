# ISSUE-059 · Keyboard focus leaves Classic Settings and moves behind its backdrop

| Field | Value |
|---|---|
| Severity | P2 |
| Category | Accessibility |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Classic Settings › keyboard navigation |
| Application version | 0.23.6+1294 |
| Window dimensions | 400 × 620 |
| Theme | Mono · Light · Blue · Classic shell · Advanced |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

Classic Settings visually covers the chat. Tabbing through the settings controls moves focus into the covered chat tab strip and footer.

## Expected behavior

Keep keyboard focus in Settings and its search control until the user closes the overlay.

## Actual behavior

After the Settings search control, Tab focused Scroll tabs left behind the backdrop. A separate run reached the underlying chat tab, new-session button, backend, workspace, approval mode and version.

## User impact

The visible focus indicator is lost and keyboard actions can target the wrong part of the app.

## Reproduction steps

1. Open an existing chat in Classic with Advanced enabled and resize to 400 × 620.
2. Open Settings using its gear and repeatedly press Tab without closing Settings.
3. Continue past the floating Settings search. Inspect which control has focus and whether its center is covered.

## Measurements

The first confirmed background focus target was a 24 × 24 px chat tab-strip button at (122, 5). Its center hit the overlay. A separate 24-key sequence also reached seven covered background controls.

## Technical observations

The test used real Tab events and read document.activeElement and elementFromPoint. No dialog or aria-modal element was present in the observed open Settings state.

## Suggested correction

Use dialog semantics, make the covered application inert, and wrap focus across Settings and its search control.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-059-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-059-annotated.png) from R3-mode-classic-focus-escape.png.
- [Original](../evidence/screenshots/original/ISSUE-059-original-2.png) and [annotation](../evidence/screenshots/annotated/ISSUE-059-annotated-2.png) from R3-mode-classic-tab-9.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-059-closeup.png)
- [Recording](../evidence/videos/ISSUE-059-reproduction.mp4)
- [Measurement · mode-classic-focus-escape.json](../evidence/measurements/revalidation/mode-classic-focus-escape.json)
- [Measurement · mode-classic-focus-path.json](../evidence/measurements/revalidation/mode-classic-focus-path.json)
- [Measurement · mode-classic-tab-9.json](../evidence/measurements/revalidation/mode-classic-tab-9.json)

![ISSUE-059 annotation](../evidence/screenshots/annotated/ISSUE-059-annotated.png)
