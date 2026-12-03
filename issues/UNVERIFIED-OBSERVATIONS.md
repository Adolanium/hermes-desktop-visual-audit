# Unverified observations (not filed as defects)

These were noticed during the audit but could not be confirmed as defects, or may be intended behaviour. They are listed so nothing is silently dropped.

## OBS-01: Agent group count does not match visible chat rows

The chat list shows "Hermes · 2 chats" with one visible chat, later "3 chats" with two visible. Three chats are archived, so the count may include archived/background sessions. Expected behaviour is unclear, so it is not filed as a defect.

Evidence: [BASE-01-full-window-1526x820.png](../evidence/screenshots/original/BASE-01-full-window-1526x820.png), [SEND-03-response-top.png](../evidence/screenshots/original/SEND-03-response-top.png), [SCR-Settings-archive-view.png](../evidence/screenshots/original/SCR-Settings-archive-view.png)

## OBS-02: Brand wordmark text box is 3px shorter than its content

"Hermes Agent" (Oswald 20px, line-height 24px, overflow hidden) has scrollHeight 27px vs 24px. The descender of "g" looks intact at 4× zoom, so there is no visible impact.

Evidence: [BASE-03-global-nav.png](../evidence/screenshots/original/BASE-03-global-nav.png)

## OBS-03: Composer appeared dimmed in one capture (see OBS-15)

One capture (SEND-04) showed the composer greyed. Session 2 caught it again, but video re-tests could not show a lasting dim. See OBS-15.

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

## OBS-10: Smart approval mode ran an rm command without asking

The approval-prompt test asked for "rm" of a file that did not exist. In Smart mode Hermes ran it immediately, so the approval UI never appeared. This is policy, not a visual defect. The approval prompt itself remains untested, because changing the approval mode was outside the approved changes.

Evidence: [S2-send-approval-t3s.png](../evidence/screenshots/original/S2-send-approval-t3s.png), [S2-send-approval-t15s.png](../evidence/screenshots/original/S2-send-approval-t15s.png)

## OBS-11: Microphone access was already granted

"Start voice conversation" went straight into a live voice session ("Say stop to end the voice chat", Mute / End controls), so macOS had already granted Hermes microphone access and no permission prompt appeared. The session was ended within seconds and nothing was sent.

Evidence: [S2-voice-conversation-start.png](../evidence/screenshots/original/S2-voice-conversation-start.png), [S2-voice-conversation-ended.png](../evidence/screenshots/original/S2-voice-conversation-ended.png)

## OBS-12: No offline indicator (renderer-only emulation)

With Network.emulateNetworkConditions offline, pages kept showing cached content and no offline banner appeared. Emulation only affects the renderer (the local gateway socket was untouched), so this is noted, not filed.

Evidence: [S2-offline-chats.png](../evidence/screenshots/original/S2-offline-chats.png), [S2-offline-connections.png](../evidence/screenshots/original/S2-offline-connections.png), [S2-offline-after-10s.png](../evidence/screenshots/original/S2-offline-after-10s.png)

## OBS-13: Verified non-defects

Tooltips exist on every icon-only button surveyed. "New window" opens a second window cascaded by 32px. 2× device-scale emulation renders cleanly, with raster images at ≥2×. Text size Small/Large scales only chat and composer (as its label says). Compact spacing affects only the chat list.

Evidence: [S2-new-window.png](../evidence/screenshots/original/S2-new-window.png), [S2-hidpi2x-home.png](../evidence/screenshots/original/S2-hidpi2x-home.png), [S2-text-large-chat.png](../evidence/screenshots/original/S2-text-large-chat.png), [S2-compact-home.png](../evidence/screenshots/original/S2-compact-home.png)

## OBS-14: Chat group count still differs from visible rows

Advanced and Simple modes both show "Hermes · 3 chats" with two visible rows (see OBS-01). Unchanged.

Evidence: [S2-advanced-chat.png](../evidence/screenshots/original/S2-advanced-chat.png)

## OBS-15: Composer dim after opening a chat: withdrawn as ISSUE-031 after a video re-test

Session 2 filed ISSUE-031 (P2), saying the composer looked disabled for ~5 s after a chat opens. The evidence was one dimmed capture 0.5 s after opening and one normal capture at ~5.4 s. "~5 s" was only the gap between those two samples, and the "typing while dimmed" capture was actually at full brightness. Three 15 fps recordings after a fresh launch (open from home, open then type, switch chats) show the composer at full brightness ~0.2 s after it appears, with no multi-second dim. A brief dim may still happen in some state (it was caught twice in session 2), but its duration is unproven, so it is no longer filed as an issue.

Evidence: [S2-composer-dimmed-after-open.png](../evidence/screenshots/original/S2-composer-dimmed-after-open.png), [S2-composer-after-8s.png](../evidence/screenshots/original/S2-composer-after-8s.png), [VID-OBS-15-composer-open-from-home.mp4](../evidence/videos/VID-OBS-15-composer-open-from-home.mp4), [VID-OBS-15-composer-open-then-type.mp4](../evidence/videos/VID-OBS-15-composer-open-then-type.mp4), [VID-OBS-15-composer-switch-chats.mp4](../evidence/videos/VID-OBS-15-composer-switch-chats.mp4)

## OBS-07: Two settings buttons measured at 2.13:1 contrast

"Use theme font" and "Use default" (Settings › Appearance › Advanced, 12px) measure 2.13:1. They may be in a disabled state (opacity 0.64), which WCAG exempts, so this is not filed.

Evidence: [MTX-Standard-1280x800-settings-appearance.json](../evidence/measurements/MTX-Standard-1280x800-settings-appearance.json)

## OBS-08: Agent settings container extends 17px beyond the viewport

On Agent settings at every matrix size, a 1056px-wide div extends 17px past the right edge of the viewport. No horizontal scrollbar or visible clipping appeared (the scroll container clips it), so the impact is unknown.

Evidence: [MTX-Standard-1280x800-agent-settings.json](../evidence/measurements/MTX-Standard-1280x800-agent-settings.json)

## OBS-09: aria-hidden applied while a descendant keeps focus

Chromium logged "Blocked aria-hidden on an element because its descendant retained focus" once (11:00:37) during the popover/dialog tests. Which component triggered it was not isolated. It suggests an overlay sets aria-hidden on the app root before moving focus.

Evidence: [console-log.jsonl](../technical/console-log.jsonl)
