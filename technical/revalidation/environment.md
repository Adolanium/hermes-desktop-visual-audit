# Later-build environment

The earlier audit's dashboard was written at 14:02 Jerusalem time on 3 December 2026. The installed Hermes bundle was built at 19:06 from commit `a789234d31af86de37fed4466cbcc6774ba0415b` on main. Its installer records a local bootstrap payload and does not supply a display version. The matching tag description is `canary.20261203T070141Z-v0.23.6-78-ga789234d31`. The earlier audit used `0.23.6+1219` and identified a commit three changes past the same tag.

| Item | Observed value |
|---|---|
| Bundle | `~/.hermes/hermes-agent/apps/desktop/release/mac-arm64/Hermes.app` |
| Identifier | com.nousresearch.hermes |
| Bundle short version | 0.0.0 |
| Electron framework | 44.10.2 |
| System | macOS 27.2.1 (26B131), Apple M4 |
| Display | 1920 × 1080 physical and logical, 120 Hz, one display |
| System appearance | Dark |
| Native window | Reopening the already-running application through Launch Services produced a 1526 × 820 window at (0, 30). The initial process had no onscreen application window. |
| Initial CDP availability | The main process had no TCP listening socket and no debugging argument. The loopback request to port 9222 returned connection refused. |
| Native accessibility | Direct AX queries for the window and menu bar both returned -25211. System Events timed out. |
| Native capture | Core Graphics reported no Screen Recording grant, and screencapture could not create an image from the Hermes window. |

## Live inspection after access recovered

Settings › About & Updates and the native About dialog identified the installed version as **0.23.6+1294**. The active settings were Mono, Dark, and Blue. A temporary light-system-preference emulation changed the renderer media query while Hermes stayed in Dark. The display reported a device pixel ratio of 1. [Renderer About](../../evidence/screenshots/original/R3-about.png) · [Native About](../../evidence/screenshots/original/R3-native-about.jpg) · [Appearance](../../evidence/screenshots/original/R3-appearance.png) · [Media-query measurement](../../evidence/measurements/revalidation/system-light-emulation.json)

The approved temporary restart exposed the installed renderer on loopback port 9222. CDP supplied real pointer and keyboard events, computed styles, DOM and AX trees, bounding boxes, caret and scroll geometry, renderer screenshots and a time-stamped sequence of renderer frames for each recording. Window bounds changed through the Electron browser window. The viewport matrix reports the size the application actually attained. Runtime exceptions, warning and error messages, and failed loads were sampled on ten routes. [Viewport matrix](../../inventory/current-viewports.md) · [Sampled events](sampled-events.json)

Native controls later became available. macOS Accessibility supplied the application menu trees, native full-screen state, quarter-tiling action and final window geometry. Per-window capture supplied native screenshots, including the About dialog and window chrome. The shell screencapture failure above describes the initial attempt. [Native menu observations](../../evidence/measurements/revalidation/native-menu-trees.json) · [Native window](../../evidence/screenshots/original/R3-native-main-window.jpg) · [Native quarter tile](../../evidence/screenshots/original/R3-native-quarter-tile.jpg) · [Restoration checks](restoration.md)

## Appearance-mode follow-up

The subsequent authorized pass switched the actual Light, Dark, Classic and Advanced controls in the installed app. It also compared the Classic Hermes theme with the Classic shell and checked their independent behavior. [Mode coverage and evidence](../../inventory/appearance-mode-audit.md)
