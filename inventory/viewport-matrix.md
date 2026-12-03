# Viewport matrix

**Build 0.23.6+1294** · [Open the current record](current-viewports.md). The original inventory below covers build 0.23.6+1219.

16 viewport configurations were tested, plus a 54-frame width sweep from 1526px down to 400px (video VID-ISSUE-001).

| Profile | Requested | Actual (renderer) | Note | Evidence |
|---|---|---|---|---|
| Compact | 800×600 | 800×620 | Height clamped up to native minimum 620 | MTX-Compact-800x600-* |
| Small | 1024×700 | 1024×700 | — | MTX-Small-1024x700-* |
| Standard | 1280×800 | 1280×800 | — | MTX-Standard-1280x800-* |
| Large | 1440×900 | 1440×900 | — | MTX-Large-1440x900-* |
| Wide | 1680×1050 | 1680×960 | Height clamped to display work area (1080 − menu bar − Dock) | MTX-Wide-1680x1050-* |
| Ultrawide | 1920×1080 | 1920×960 | Height clamped; full 1920×1080 only reachable in full screen | MTX-Ultrawide-1920x1080-* |
| Tall | 1100×1200 | 1100×960 | Height clamped (display is only 1080px tall) | MTX-Tall-1100x1200-* |
| Baseline | — | 1526×820 | Window size the app opened at | BASE-*, SCR-*, POP-*, DLG-* |
| Minimum | 300×300 | 400×620 | Native minimum | RSZ-minimum-window-home.png |
| Mid-compact | 900×800 | 900×800 | Chat list breakpoint check | RSZ-900x800-* |
| Settings tall | 1100×820 | 1100×820 | Fixed header share | ISS-settings-sticky-header-1100x820.png |
| Settings short | 1100×620 | 1100×620 | Fixed header share | ISS-settings-sticky-header-1100x620.png |
| Full screen | — | 1920×1080 | macOS native full screen | FS-*, NATIVE-fullscreen.jpg |
| Left-half tile | 960×960 | 960×960 | Window › Move & Resize (below 1024 chat-list breakpoint) | S2-tile-left-half-* |
| Quarter tile | ~960×520 | 960×620 | Clamped by 620px minimum height (ISSUE-038) | S2-tile-quarter-960x620.png |
| 2× emulated | 1526×820 @2× | 3052×1640 px | CDP deviceScaleFactor 2 (emulation, not a Retina panel) | S2-hidpi2x-* |

## Matrix results (automated detector counts per screen)

Each matrix profile was captured on 9 screens (63 captures). Counts come from `tools/audit.js` (see technical/cdp-observations.md). Low-contrast and tiny-text counts include content below the fold.

| Profile | Screen | Findings | Screenshot | Data |
|---|---|---|---|---|
| Compact | home | clipped-vertical 1 | [png](../evidence/screenshots/original/MTX-Compact-800x600-home.png) | [json](../evidence/measurements/MTX-Compact-800x600-home.json) |
| Compact | chat | clipped-no-ellipsis 1, clipped-vertical 1, small-target 6 | [png](../evidence/screenshots/original/MTX-Compact-800x600-chat.png) | [json](../evidence/measurements/MTX-Compact-800x600-chat.json) |
| Compact | agents | clipped-vertical 1, small-target 6 | [png](../evidence/screenshots/original/MTX-Compact-800x600-agents.png) | [json](../evidence/measurements/MTX-Compact-800x600-agents.json) |
| Compact | connections | clipped-no-ellipsis 4, clipped-vertical 1, small-target 15, truncated-ellipsis 9 | [png](../evidence/screenshots/original/MTX-Compact-800x600-connections.png) | [json](../evidence/measurements/MTX-Compact-800x600-connections.json) |
| Compact | plugins | clipped-no-ellipsis 8, clipped-vertical 1, low-contrast 1, small-target 50, tiny-text 27, truncated-ellipsis 16 | [png](../evidence/screenshots/original/MTX-Compact-800x600-plugins.png) | [json](../evidence/measurements/MTX-Compact-800x600-plugins.json) |
| Compact | library | clipped-vertical 1, small-target 10 | [png](../evidence/screenshots/original/MTX-Compact-800x600-library.png) | [json](../evidence/measurements/MTX-Compact-800x600-library.json) |
| Compact | routines | clipped-vertical 1, small-target 5 | [png](../evidence/screenshots/original/MTX-Compact-800x600-routines.png) | [json](../evidence/measurements/MTX-Compact-800x600-routines.json) |
| Compact | settings-appearance | clipped-vertical 1, low-contrast 2, small-target 29 | [png](../evidence/screenshots/original/MTX-Compact-800x600-settings-appearance.png) | [json](../evidence/measurements/MTX-Compact-800x600-settings-appearance.json) |
| Compact | agent-settings | beyond-viewport-x 1, clipped-vertical 1, small-target 12 | [png](../evidence/screenshots/original/MTX-Compact-800x600-agent-settings.png) | [json](../evidence/measurements/MTX-Compact-800x600-agent-settings.json) |
| Small | home | clipped-vertical 1, small-target 5 | [png](../evidence/screenshots/original/MTX-Small-1024x700-home.png) | [json](../evidence/measurements/MTX-Small-1024x700-home.json) |
| Small | chat | clipped-no-ellipsis 1, clipped-vertical 1, small-target 11 | [png](../evidence/screenshots/original/MTX-Small-1024x700-chat.png) | [json](../evidence/measurements/MTX-Small-1024x700-chat.json) |
| Small | agents | clipped-vertical 1, small-target 11 | [png](../evidence/screenshots/original/MTX-Small-1024x700-agents.png) | [json](../evidence/measurements/MTX-Small-1024x700-agents.json) |
| Small | connections | clipped-vertical 1, small-target 13 | [png](../evidence/screenshots/original/MTX-Small-1024x700-connections.png) | [json](../evidence/measurements/MTX-Small-1024x700-connections.json) |
| Small | plugins | clipped-vertical 1, low-contrast 1, small-target 48, tiny-text 27 | [png](../evidence/screenshots/original/MTX-Small-1024x700-plugins.png) | [json](../evidence/measurements/MTX-Small-1024x700-plugins.json) |
| Small | library | clipped-vertical 1, small-target 6 | [png](../evidence/screenshots/original/MTX-Small-1024x700-library.png) | [json](../evidence/measurements/MTX-Small-1024x700-library.json) |
| Small | routines | clipped-vertical 1, small-target 5 | [png](../evidence/screenshots/original/MTX-Small-1024x700-routines.png) | [json](../evidence/measurements/MTX-Small-1024x700-routines.json) |
| Small | settings-appearance | clipped-vertical 1, low-contrast 2, small-target 29 | [png](../evidence/screenshots/original/MTX-Small-1024x700-settings-appearance.png) | [json](../evidence/measurements/MTX-Small-1024x700-settings-appearance.json) |
| Small | agent-settings | beyond-viewport-x 1, clipped-vertical 1, small-target 12, truncated-ellipsis 1 | [png](../evidence/screenshots/original/MTX-Small-1024x700-agent-settings.png) | [json](../evidence/measurements/MTX-Small-1024x700-agent-settings.json) |
| Standard | home | clipped-vertical 1, small-target 5 | [png](../evidence/screenshots/original/MTX-Standard-1280x800-home.png) | [json](../evidence/measurements/MTX-Standard-1280x800-home.json) |
| Standard | chat | clipped-no-ellipsis 1, clipped-vertical 1, small-target 11 | [png](../evidence/screenshots/original/MTX-Standard-1280x800-chat.png) | [json](../evidence/measurements/MTX-Standard-1280x800-chat.json) |
| Standard | agents | clipped-vertical 1, small-target 11 | [png](../evidence/screenshots/original/MTX-Standard-1280x800-agents.png) | [json](../evidence/measurements/MTX-Standard-1280x800-agents.json) |
| Standard | connections | clipped-vertical 1, small-target 13 | [png](../evidence/screenshots/original/MTX-Standard-1280x800-connections.png) | [json](../evidence/measurements/MTX-Standard-1280x800-connections.json) |
| Standard | plugins | clipped-vertical 1, low-contrast 1, small-target 49, tiny-text 27 | [png](../evidence/screenshots/original/MTX-Standard-1280x800-plugins.png) | [json](../evidence/measurements/MTX-Standard-1280x800-plugins.json) |
| Standard | library | clipped-vertical 1, small-target 6 | [png](../evidence/screenshots/original/MTX-Standard-1280x800-library.png) | [json](../evidence/measurements/MTX-Standard-1280x800-library.json) |
| Standard | routines | clipped-vertical 1, small-target 5 | [png](../evidence/screenshots/original/MTX-Standard-1280x800-routines.png) | [json](../evidence/measurements/MTX-Standard-1280x800-routines.json) |
| Standard | settings-appearance | clipped-vertical 1, low-contrast 2, small-target 29 | [png](../evidence/screenshots/original/MTX-Standard-1280x800-settings-appearance.png) | [json](../evidence/measurements/MTX-Standard-1280x800-settings-appearance.json) |
| Standard | agent-settings | beyond-viewport-x 1, clipped-vertical 1, small-target 12 | [png](../evidence/screenshots/original/MTX-Standard-1280x800-agent-settings.png) | [json](../evidence/measurements/MTX-Standard-1280x800-agent-settings.json) |
| Large | home | clipped-vertical 1, small-target 5 | [png](../evidence/screenshots/original/MTX-Large-1440x900-home.png) | [json](../evidence/measurements/MTX-Large-1440x900-home.json) |
| Large | chat | clipped-no-ellipsis 1, clipped-vertical 1, small-target 11 | [png](../evidence/screenshots/original/MTX-Large-1440x900-chat.png) | [json](../evidence/measurements/MTX-Large-1440x900-chat.json) |
| Large | agents | clipped-vertical 1, small-target 11 | [png](../evidence/screenshots/original/MTX-Large-1440x900-agents.png) | [json](../evidence/measurements/MTX-Large-1440x900-agents.json) |
| Large | connections | clipped-vertical 1, small-target 13 | [png](../evidence/screenshots/original/MTX-Large-1440x900-connections.png) | [json](../evidence/measurements/MTX-Large-1440x900-connections.json) |
| Large | plugins | clipped-vertical 1, low-contrast 1, small-target 49, tiny-text 27 | [png](../evidence/screenshots/original/MTX-Large-1440x900-plugins.png) | [json](../evidence/measurements/MTX-Large-1440x900-plugins.json) |
| Large | library | clipped-vertical 1, small-target 6 | [png](../evidence/screenshots/original/MTX-Large-1440x900-library.png) | [json](../evidence/measurements/MTX-Large-1440x900-library.json) |
| Large | routines | clipped-vertical 1, small-target 5 | [png](../evidence/screenshots/original/MTX-Large-1440x900-routines.png) | [json](../evidence/measurements/MTX-Large-1440x900-routines.json) |
| Large | settings-appearance | clipped-vertical 1, low-contrast 2, small-target 29 | [png](../evidence/screenshots/original/MTX-Large-1440x900-settings-appearance.png) | [json](../evidence/measurements/MTX-Large-1440x900-settings-appearance.json) |
| Large | agent-settings | beyond-viewport-x 1, clipped-vertical 1, small-target 12 | [png](../evidence/screenshots/original/MTX-Large-1440x900-agent-settings.png) | [json](../evidence/measurements/MTX-Large-1440x900-agent-settings.json) |
| Wide | home | clipped-vertical 1, small-target 5 | [png](../evidence/screenshots/original/MTX-Wide-1680x1050-home.png) | [json](../evidence/measurements/MTX-Wide-1680x1050-home.json) |
| Wide | chat | clipped-no-ellipsis 1, clipped-vertical 1, small-target 11 | [png](../evidence/screenshots/original/MTX-Wide-1680x1050-chat.png) | [json](../evidence/measurements/MTX-Wide-1680x1050-chat.json) |
| Wide | agents | clipped-vertical 1, small-target 11 | [png](../evidence/screenshots/original/MTX-Wide-1680x1050-agents.png) | [json](../evidence/measurements/MTX-Wide-1680x1050-agents.json) |
| Wide | connections | clipped-vertical 1, small-target 13 | [png](../evidence/screenshots/original/MTX-Wide-1680x1050-connections.png) | [json](../evidence/measurements/MTX-Wide-1680x1050-connections.json) |
| Wide | plugins | clipped-vertical 1, low-contrast 1, small-target 49, tiny-text 27 | [png](../evidence/screenshots/original/MTX-Wide-1680x1050-plugins.png) | [json](../evidence/measurements/MTX-Wide-1680x1050-plugins.json) |
| Wide | library | clipped-vertical 1, small-target 6 | [png](../evidence/screenshots/original/MTX-Wide-1680x1050-library.png) | [json](../evidence/measurements/MTX-Wide-1680x1050-library.json) |
| Wide | routines | clipped-vertical 1, small-target 5 | [png](../evidence/screenshots/original/MTX-Wide-1680x1050-routines.png) | [json](../evidence/measurements/MTX-Wide-1680x1050-routines.json) |
| Wide | settings-appearance | clipped-vertical 1, low-contrast 2, small-target 29 | [png](../evidence/screenshots/original/MTX-Wide-1680x1050-settings-appearance.png) | [json](../evidence/measurements/MTX-Wide-1680x1050-settings-appearance.json) |
| Wide | agent-settings | beyond-viewport-x 1, clipped-vertical 1, small-target 12 | [png](../evidence/screenshots/original/MTX-Wide-1680x1050-agent-settings.png) | [json](../evidence/measurements/MTX-Wide-1680x1050-agent-settings.json) |
| Ultrawide | home | clipped-vertical 1, small-target 5 | [png](../evidence/screenshots/original/MTX-Ultrawide-1920x1080-home.png) | [json](../evidence/measurements/MTX-Ultrawide-1920x1080-home.json) |
| Ultrawide | chat | clipped-no-ellipsis 1, clipped-vertical 1, small-target 11 | [png](../evidence/screenshots/original/MTX-Ultrawide-1920x1080-chat.png) | [json](../evidence/measurements/MTX-Ultrawide-1920x1080-chat.json) |
| Ultrawide | agents | clipped-vertical 1, small-target 11 | [png](../evidence/screenshots/original/MTX-Ultrawide-1920x1080-agents.png) | [json](../evidence/measurements/MTX-Ultrawide-1920x1080-agents.json) |
| Ultrawide | connections | clipped-vertical 1, small-target 13 | [png](../evidence/screenshots/original/MTX-Ultrawide-1920x1080-connections.png) | [json](../evidence/measurements/MTX-Ultrawide-1920x1080-connections.json) |
| Ultrawide | plugins | clipped-vertical 1, low-contrast 1, small-target 49, tiny-text 27 | [png](../evidence/screenshots/original/MTX-Ultrawide-1920x1080-plugins.png) | [json](../evidence/measurements/MTX-Ultrawide-1920x1080-plugins.json) |
| Ultrawide | library | clipped-vertical 1, small-target 6 | [png](../evidence/screenshots/original/MTX-Ultrawide-1920x1080-library.png) | [json](../evidence/measurements/MTX-Ultrawide-1920x1080-library.json) |
| Ultrawide | routines | clipped-vertical 1, small-target 5 | [png](../evidence/screenshots/original/MTX-Ultrawide-1920x1080-routines.png) | [json](../evidence/measurements/MTX-Ultrawide-1920x1080-routines.json) |
| Ultrawide | settings-appearance | clipped-vertical 1, low-contrast 2, small-target 29 | [png](../evidence/screenshots/original/MTX-Ultrawide-1920x1080-settings-appearance.png) | [json](../evidence/measurements/MTX-Ultrawide-1920x1080-settings-appearance.json) |
| Ultrawide | agent-settings | beyond-viewport-x 1, clipped-vertical 1, small-target 12 | [png](../evidence/screenshots/original/MTX-Ultrawide-1920x1080-agent-settings.png) | [json](../evidence/measurements/MTX-Ultrawide-1920x1080-agent-settings.json) |
| Tall | home | clipped-vertical 1, small-target 5 | [png](../evidence/screenshots/original/MTX-Tall-1100x1200-home.png) | [json](../evidence/measurements/MTX-Tall-1100x1200-home.json) |
| Tall | chat | clipped-no-ellipsis 1, clipped-vertical 1, small-target 11 | [png](../evidence/screenshots/original/MTX-Tall-1100x1200-chat.png) | [json](../evidence/measurements/MTX-Tall-1100x1200-chat.json) |
| Tall | agents | clipped-vertical 1, small-target 11 | [png](../evidence/screenshots/original/MTX-Tall-1100x1200-agents.png) | [json](../evidence/measurements/MTX-Tall-1100x1200-agents.json) |
| Tall | connections | clipped-vertical 1, small-target 13 | [png](../evidence/screenshots/original/MTX-Tall-1100x1200-connections.png) | [json](../evidence/measurements/MTX-Tall-1100x1200-connections.json) |
| Tall | plugins | clipped-vertical 1, low-contrast 1, small-target 49, tiny-text 27 | [png](../evidence/screenshots/original/MTX-Tall-1100x1200-plugins.png) | [json](../evidence/measurements/MTX-Tall-1100x1200-plugins.json) |
| Tall | library | clipped-vertical 1, small-target 6 | [png](../evidence/screenshots/original/MTX-Tall-1100x1200-library.png) | [json](../evidence/measurements/MTX-Tall-1100x1200-library.json) |
| Tall | routines | clipped-vertical 1, small-target 5 | [png](../evidence/screenshots/original/MTX-Tall-1100x1200-routines.png) | [json](../evidence/measurements/MTX-Tall-1100x1200-routines.json) |
| Tall | settings-appearance | clipped-vertical 1, low-contrast 2, small-target 29 | [png](../evidence/screenshots/original/MTX-Tall-1100x1200-settings-appearance.png) | [json](../evidence/measurements/MTX-Tall-1100x1200-settings-appearance.json) |
| Tall | agent-settings | beyond-viewport-x 1, clipped-vertical 1, small-target 12, truncated-ellipsis 1 | [png](../evidence/screenshots/original/MTX-Tall-1100x1200-agent-settings.png) | [json](../evidence/measurements/MTX-Tall-1100x1200-agent-settings.json) |

## Breakpoints found

- **< 640px**: global navigation and chat list collapse to width 0 with no replacement (ISSUE-001).
- **< 1024px**: chat list panel hidden; opens as a drawer only by clicking "Chats" (ISSUE-008).
- Settings content and Agent settings collapse to a single column correctly at compact widths (checked, not a defect).
- Maximum window height is 960px on this display, so Wide, Ultrawide and Tall heights were clamped (recorded honestly above).