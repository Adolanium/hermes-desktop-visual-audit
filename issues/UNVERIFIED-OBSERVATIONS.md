# Unverified observations (not filed as defects)

These were noticed during the audit but could not be confirmed as defects, or may be intended behaviour. They are listed so nothing is silently dropped.

## OBS-01: Agent group count does not match visible chat rows

The chat list shows "Hermes · 2 chats" with one visible chat, later "3 chats" with two visible. Three chats are archived, so the count may include archived/background sessions. Expected behaviour is unclear, so it is not filed as a defect.

Evidence: [BASE-01-full-window-1526x820.png](../evidence/screenshots/original/BASE-01-full-window-1526x820.png), [SEND-03-response-top.png](../evidence/screenshots/original/SEND-03-response-top.png), [SCR-Settings-archive-view.png](../evidence/screenshots/original/SCR-Settings-archive-view.png)

## OBS-02: Brand wordmark text box is 3px shorter than its content

"Hermes Agent" (Oswald 20px, line-height 24px, overflow hidden) has scrollHeight 27px vs 24px. The descender of "g" looks intact at 4× zoom, so there is no visible impact.

Evidence: [BASE-03-global-nav.png](../evidence/screenshots/original/BASE-03-global-nav.png)

## OBS-03: Composer appeared dimmed in one capture after programmatic scroll

One capture (SEND-04) shows the composer greyed; repeated captures and computed styles (opacity 1, no filter) did not reproduce it. Probably a transition caught mid-way.

Evidence: [SEND-04-second-response-top.png](../evidence/screenshots/original/SEND-04-second-response-top.png), [SEND-05-after-complete.png](../evidence/screenshots/original/SEND-05-after-complete.png)

## OBS-04: Jump-pill counter decreases while new content streams

During one streamed response the pill read "3 messages", then "2 messages", then "1 message" as more content arrived. Could be intentional (counting unread blocks), so it is not filed.

Evidence: [VID-ISSUE-007-streaming-resize-jump-pill-overlap.mp4](../evidence/videos/VID-ISSUE-007-streaming-resize-jump-pill-overlap.mp4)

## OBS-05: First Light-mode capture reported near-white text in off-screen Settings rows

The detector flagged 112 low-contrast items about 1.8s after switching to Light, all in off-screen content-visibility regions; a settled capture showed 3. Not visible, not filed.

Evidence: [LIGHT-settings-appearance.png](../evidence/screenshots/original/LIGHT-settings-appearance.png), [LIGHT-settings-appearance-settled.png](../evidence/screenshots/original/LIGHT-settings-appearance-settled.png)

## OBS-06: Native open panel reported off-Space by the window server

"Import agent…" opened an NSOpenPanel that background automation reported at y=880/off-Space, but a full-screen capture showed it correctly centred over the window. Not a defect.

Evidence: [NATIVE-import-agent-open-panel-fullscreen.jpg](../evidence/screenshots/original/NATIVE-import-agent-open-panel-fullscreen.jpg)

## OBS-07: Two settings buttons measured at 2.13:1 contrast

"Use theme font" and "Use default" (Settings › Appearance › Advanced, 12px) measure 2.13:1. They may be in a disabled state (opacity 0.64), which WCAG exempts, so this is not filed.

Evidence: [MTX-Standard-1280x800-settings-appearance.json](../evidence/measurements/MTX-Standard-1280x800-settings-appearance.json)

## OBS-08: Agent settings container extends 17px beyond the viewport

On Agent settings at every matrix size, a 1056px-wide div extends 17px past the right edge of the viewport. No horizontal scrollbar or visible clipping appeared (the scroll container clips it), so the impact is unknown.

Evidence: [MTX-Standard-1280x800-agent-settings.json](../evidence/measurements/MTX-Standard-1280x800-agent-settings.json)

## OBS-09: aria-hidden applied while a descendant keeps focus

Chromium logged "Blocked aria-hidden on an element because its descendant retained focus" once (11:00:37) during the popover/dialog tests. Which component triggered it was not isolated. It suggests an overlay sets aria-hidden on the app root before moving focus.

Evidence: [console-log.jsonl](../technical/console-log.jsonl)
