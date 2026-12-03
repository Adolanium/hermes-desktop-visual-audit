# Hermes after the audit

The temporary debugging process quit normally. Launch Services reopened the same installed bundle with its ordinary launch arguments. The final main process command was the bundle executable alone. A separate TCP listener check returned no listener on port 9222. macOS Accessibility reported one Hermes window at (0, 30), sized 1526 × 820 px.

Before quitting the temporary launch, the route was Chats, the audit draft was empty, the session-only file browser setting was off, and the app was back in Mono Dark with Blue accent. The native file chooser had been cancelled. No audit message was sent.

After the normal relaunch, SHA-256 hashes for the following files matched the fingerprints collected before the live pass.

| File | SHA-256 before and after |
|---|---|
| ~/.hermes/ui-preferences.json | 7130ff101687f31a1cde4d7c7a60d2d1a35c57fe28dd62ed00e541942cb00707 |
| ~/.hermes/config.yaml | 7779d2f9f7dd22de84918f4190b0c55aeb0d0013f59e7d2f135a252d84a8f1bd |
| ~/Library/Application Support/Hermes/window-state.json | 7004e78406ae191026b6e83ae7ab1d9661f48cebd5cf371d7be343ff62d46698 |

The checks cover preferences, configuration and saved window state. The audit did not compare the entire application data directory byte for byte. [Before fingerprints](baseline-fingerprints.txt)

## After the appearance-mode follow-up

The app's own controls reported Mono, Dark, Blue selected, redesigned interface enabled, Simple selected and Advanced off. Chats was open at 1526 × 820 with an empty draft. Switching the shell had serialized an explicit true value for the previously implicit default and advanced the preferences revision. After quitting Hermes, the audit checked that this was the only preference-value difference, restored the original preference bytes, and reopened the installed app normally. The final window was at (0, 30), with no listener on port 9222. All three file hashes matched the pre-pass values. [Control-state measurement](../../evidence/measurements/revalidation/mode-restored-controls.json) · [Final hash comparison](mode-restoration-check.json)

## After the six-issue follow-up

The final launch used the installed executable with ordinary arguments. All three file hashes, 22 personal session IDs, 652 message rows and the personal attachment directory matched their baselines. The isolated test profile and its Finder window were removed, and the loopback provider and debugger were stopped. The update check refreshed the channel without changing the installed build. [Restoration receipt](remaining-restoration.json) · [Six rechecks](../../inventory/remaining-issue-validation.md)

## After the code-review pass

The installed app returned to its ordinary launch. The application archive, preferences, configuration and saved window state matched their pre-pass SHA-256 fingerprints. The personal session IDs, message rows and attachment directory matched. Both temporary workspaces, their indexes and the disposable Hermes profile were removed after checking for open file handles. The local model and debugger stopped listening. [Verified state](review-restoration.json) · [Before](review-before.json) · [After](review-after.json)
