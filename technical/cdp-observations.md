# CDP observations & methodology

**Build 0.23.6+1294** · [Later-build CDP and native inspection](revalidation/environment.md). The observations below cover build 0.23.6+1219.

## Availability

- At the start, Hermes was running **without** a debugging port. With the user's approval, the same installed bundle was quit and relaunched with `--remote-debugging-port=9222 --remote-debugging-address=127.0.0.1`. No files were modified.
- `http://127.0.0.1:9222/json` exposed one page target: `file:///…/Hermes.app/Contents/Resources/app.asar.unpacked/dist/index.html#/` (hash router).
- The websocket connection needed `suppress_origin` (Electron rejects foreign Origin headers).

## Capabilities used

| Domain / method | Used for |
|---|---|
| `Runtime.evaluate` | DOM geometry (`getBoundingClientRect`), computed styles, scroll metrics, route changes via `location.hash`, `window.resizeTo` for real native window resizing, and running the detector script `audit.js` |
| `Page.captureScreenshot` | All renderer screenshots (PNG, 1×). It does not include native window chrome (traffic lights, menus) |
| `Input.dispatchMouseEvent` | Hover, click, right-click and wheel on real coordinates (popovers, menus, dialogs, bubble click, card hover) |
| `Input.dispatchKeyEvent` | Tab traversal, Escape, Enter, ⌘K, Shift+Enter |
| `Input.insertText` | Composer drafts and the two approved prompts |
| Console / Runtime / Network events | Background logger → `technical/console-log.jsonl` (console warnings and errors, exceptions, failed requests, HTTP ≥ 400) |

**Not supported:** `Browser.getWindowForTarget` / `Browser.setWindowBounds` returned "method not found" in this Electron build, so `window.resizeTo` was used instead (it resizes the real BrowserWindow).
**Deliberately not used:** `Emulation.setDeviceMetricsOverride`. Viewport tests used real window sizes so native constraints (min 400×620, max height 960) were respected and recorded. CSS overrides and DOM edits were never used to "fix" anything.

## Native macOS automation (complements CDP)

- Computer-use `app_screenshot`, `app_list_windows`, `app_menu` and `app_click` were used for native window bounds, traffic lights, menu-bar menus, full screen, the minimum window and the NSOpenPanel. Full-screen control was taken briefly for menus and full screen, then released.
- `screencapture -l` failed (the shell has no Screen Recording permission). An `osascript` System Events query hung (-1712) and was abandoned. Native captures are JPGs (`NATIVE-*`, `BASE-00`).

## Automated detectors (`tools/audit.js`, run on every capture)

| Detector | Rule |
|---|---|
| beyond-viewport-x | element's right edge > viewport width |
| truncated-ellipsis / clipped-no-ellipsis / clipped-vertical | scrollWidth > clientWidth (+1) with or without `text-overflow: ellipsis`; scrollHeight > clientHeight |
| small-target | interactive element < 24×24 CSS px (WCAG 2.5.8) |
| no-accessible-name | interactive element without textContent, aria-label, title or aria-labelledby |
| h-scroll | document scrollWidth > viewport |
| low-contrast | WCAG ratio < 4.5 (< 3 for large text). Colours are normalised through canvas (handles oklab/color()), and alpha is composited over the ancestor background stack |
| tiny-text | font-size < 11px |

Detector output is a lead, not a verdict. Every filed finding was checked visually in the screenshot. Totals include off-screen (below the fold) content, as noted in the matrix.

## Key raw measurements

| What | Value |
|---|---|
| Nav collapse breakpoint | 200px wide at ≥ 640px window width, 0px at ≤ 639px |
| Chat list breakpoint | visible ≥ 1024px, hidden ≤ 1023px |
| Native window min / max | 400×620 / height ≤ 960 (work area), full screen 1920×1080 |
| Composer max height | 288px |
| Clamped user bubble | max-height 92px, fade mask, cursor pointer |
| Tool label | 107px of 153px (max-width 70% of a fit-content parent) |
| Model name in picker | 67px of 163px |
| Jump pill | 108×32, z-index 20, overlaps a code block by 6.9px (1526×820 + sidebar) |
| Settings fixed header | 191px (23% of 820, 31% of 620) |
| Command palette | 544×366, list max-height 320px, 62 items, scrollHeight 2205px |
| Code block overflow | clientWidth 882 vs scrollWidth 1848 |
| Quick Entry input | clientWidth 191 vs scrollWidth 249 |

## Console & network (session log)

- 102 × "resource was preloaded using link preload but not used within a few seconds": `Oswald-*.ttf` and `MonaSans-*.ttf`, repeating about once a minute.
- 2 × "A preload … is found, but is not used because the request credentials mode does not match". The font `<link rel=preload>` lacks `crossorigin`, so each font is fetched twice. This is a minor performance and hygiene issue and not visual, so it is not filed as a UI defect.
- 1 × "Blocked aria-hidden on an element because its descendant retained focus" (accessibility, see OBS-09).
- No uncaught exceptions, failed requests or HTTP ≥ 400 responses were recorded while the logger ran (10:37–11:34 local time; the last entry is at 11:07:50).

## Restoration

- Background logger stopped at 11:34. Window returned to 1526×820 at (0,30), which matches the persisted `window-state.json`, and the route returned to `#/`.
- Hermes quit through the normal Apple-event quit, then relaunched with `open -a /Applications/Hermes.app`. The new process has no debugging flags and port 9222 is closed. The main window was confirmed at 1526×820.
- `~/.hermes/ui-preferences.json` matches the pre-audit backup except for the internal `revision` counter (57 → 59), which the approved Light→Dark toggle incremented.
