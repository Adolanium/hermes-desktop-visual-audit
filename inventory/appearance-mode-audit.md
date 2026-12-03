# Light, Classic and Advanced mode audit

**Hermes Desktop 0.23.6+1294 · macOS 27.2.1 · 3 December 2026**

The follow-up confirmed eight earlier findings and filed four new P2 issues. At the end of the two passes, the report accounted for 53 confirmed issues. This pass added 81 original renderer captures, 16 annotations, four issue close-ups and four recordings to the existing Desktop report.

## Four new findings

| Issue | What happened | Evidence |
|---|---|---|
| [ISSUE-057](../issues/ISSUE-057.md) | Three Classic Settings buttons have empty accessibility names. Hover describes Export config, Import config and Reset to defaults. The neighboring Close settings button has a name at rest. | [Resting accessibility tree](../evidence/measurements/revalidation/mode-classic-toolbar-rest.json) · [Hover recording](../evidence/videos/ISSUE-057-reproduction.mp4) |
| [ISSUE-058](../issues/ISSUE-058.md) | The Classic status bar clips about 55 px from its build button at 400 px wide. The build number and trailing indicator disappear. | [Annotated comparison](../evidence/screenshots/annotated/ISSUE-058-annotated.png) · [Resize recording](../evidence/videos/ISSUE-058-reproduction.mp4) |
| [ISSUE-059](../issues/ISSUE-059.md) | Tabbing past Classic Settings search moves focus to the covered chat tab strip while the overlay stays open. Another traversal reached the background footer. | [Focus trace](../evidence/measurements/revalidation/mode-classic-focus-escape.json) · [Keyboard recording](../evidence/videos/ISSUE-059-reproduction.mp4) |
| [ISSUE-060](../issues/ISSUE-060.md) | The date labels on Memory Graph rings reached at most 1.73:1 visible pixel contrast in Light. The corresponding Dark crops reached 1.57:1 and 1.59:1. | [Light](../evidence/screenshots/annotated/ISSUE-060-annotated.png) · [Dark](../evidence/screenshots/annotated/ISSUE-060-annotated-2.png) · [Pixel measurements](../evidence/measurements/revalidation/mode-light-graph-ring-labels.json) |

## Eight earlier findings reproduced

| Issue | Current-build result |
|---|---|
| [ISSUE-018](../issues/ISSUE-018.md) | The Light plugin links measured 2.80:1, the billing warning 2.84:1, and the catalog footnote 2.30:1 in Light and 2.57:1 in Dark. Model prices used 10 px text. |
| [ISSUE-032](../issues/ISSUE-032.md) | The Slack glyph measured 1.34:1 against its Dark tile. Matrix measured 1.08:1. |
| [ISSUE-035](../issues/ISSUE-035.md) | Apple Notes repeated the same introduction. A 185 px search suggestion was hard-clipped inside a 126 px input. |
| [ISSUE-037](../issues/ISSUE-037.md) | Four searches produced three empty-state action treatments. Keyboard focus gave Plugins, Skills and Library a blue ring. The Connections field and its surrounding containers retained their resting styling. |
| [ISSUE-044](../issues/ISSUE-044.md) | Selecting Classic Hermes moved it from ninth to first. Mono moved from first to eleventh. [Current recording](../evidence/videos/ISSUE-044-mode-reproduction.mp4) |
| [ISSUE-045](../issues/ISSUE-045.md) | Classic Hermes applied its navy surfaces while the navigation badge and count retained the separate blue accent shown in the chat capture. |
| [ISSUE-046](../issues/ISSUE-046.md) | The Advanced chat tab hard-clipped a 159.2 px title into 144 px. Hover and accessibility metadata carried the full name. |
| [ISSUE-048](../issues/ISSUE-048.md) | In the full-width Classic Settings sidebar, Passwords & Logins and Keyboard Shortcuts exceeded their 114 px label boxes. The compact layout instead provides a section menu. |

## What was exercised

Appearance, shell and interface mode are independent controls in this build. The tests used the actual Light and Dark settings in Mono, selected Classic Hermes in the theme grid, opened the Classic shell by switching off Redesigned interface, and switched interface mode between Simple and Advanced. The Advanced tests covered chat tabs, the View menu and layout editor. Classic tests covered chat, its footer, the compact section menu, Settings search, and the General, Theme, Typography and Window & layout pages. The configured accent remained Blue. [Light appearance](../evidence/screenshots/original/R3-mode-light-appearance.png) · [Classic theme](../evidence/screenshots/original/R3-mode-theme-grid-classic.png) · [Classic Settings](../evidence/screenshots/original/R3-mode-classic-settings-wide.png) · [Advanced layout editor](../evidence/screenshots/original/R3-mode-layout-wide.png)

At the end of this pass, the three partially reproduced findings concerned native menus, the update toast/card combination, and sending while scrolled up. The update-available changelog, file drop and onboarding also awaited live retesting. The subsequent follow-up exercised all six. [Follow-up results](remaining-issue-validation.md) [Full validation ledger](existing-issue-validation.md)

Hermes returned to Mono Dark with Blue accent, the redesigned shell and Simple interface mode. It reopened normally at 1526 × 820 with the debugging port closed. Preferences, configuration and saved window state matched their pre-pass SHA-256 hashes. [Verified controls](../evidence/measurements/revalidation/mode-restored-controls.json) · [Post-relaunch check](../technical/revalidation/mode-restoration-check.json)
