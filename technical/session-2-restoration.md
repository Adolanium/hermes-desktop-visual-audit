# Session 2: changes made and how they were restored

Every change below was approved by the user ("Toggle and restore display settings", "A few more cheap sends", "Run onboarding again", "Voice", "First screen only, then cancel").

| Change | Restored how | Verified |
|---|---|---|
| Relaunched Hermes with `--remote-debugging-port=9222` (127.0.0.1) | Quit and relaunched normally via `open -a /Applications/Hermes.app` | No `remote-debugging` argument; nothing listening on 9222 |
| Redesigned interface off (classic) | Toggled back on in classic Settings | `data-shell=portal`. The app stored the default explicitly (`hermes.desktop.agentShell.v1: true`); the key was removed after quitting |
| Interface mode Advanced | Set back to Simple | `hermes.desktop.interfaceMode.v1 = simple` |
| Theme Classic Hermes, accent Violet | Mono + Blue re-selected | `data-hermes-theme=mono`; ui-preferences values identical to baseline |
| Text size Small/Large, Compact spacing | Default / Comfortable re-selected | ui-preferences values identical to baseline |
| Onboarding re-run (Finish setup, no choices changed) | After quitting: removed the added `onboarding.step: model` line from `~/.hermes/config.yaml` and the added `hermes-onboarding-skipped-v1` key from `~/.hermes/ui-preferences.json` | config.yaml SHA-1 back to the baseline `e2ddb9ad…`; ui-preferences `values` identical to baseline (only the internal revision counter differs) |
| Test image dropped into the composer | Removed `~/Library/Application Support/Hermes/composer-images/test-image_6ee86d.png` (byte-identical to the test file) and the empty folder created at the same moment | Folder absent after relaunch |
| Two read-only chat prompts in the test chat (read Info.plist; `rm` of a file that did not exist) | Left in the test chat "Reply with a H2 heading" (approved test data) | Nothing written or deleted; the rm target never existed |
| Voice conversation started (mic already permitted) | Ended within seconds via End | No message sent |
| Update check, What's new, Install-from-Git dialog, Notion connect sheet, Updates filter | Closed / cancelled / filter cleared | No update, install, connection or purchase performed |

Not restored, by design: `~/.hermes/auth.json` changed at 13:15:53, after the app had quit, only in the Nous token refresh/expiry fields. The background gateway refreshed the login token routinely, and rolling it back would break sign-in. `secure-token-storage.json` and `honcho.json` are unchanged (SHA-1 compared, contents never read). Cache and state files (`channel_directory.json`, `gateway_state.json`, `provider_models_cache.json`) are rewritten by the app itself.

## Video recording pass (approved separately)

Hermes was relaunched with the debug port again to record ISSUE-040, ISSUE-044, ISSUE-047 and the OBS-15 re-tests. Frames are real CDP screenshots (~11–28 fps), each passed through the privacy guard before encoding, with an independent OCR check on every 4th frame (308 frames, 0 hits). Changes during recording were undone the same way as above: theme set back to Mono in the clip itself; onboarding's `onboarding.step` line and `hermes-onboarding-skipped-v1` key removed after quitting; the test draft cleared. One more read-only prompt ("Reply with just the word OK") was sent in the test chat for the ISSUE-047 clip. Hermes was then relaunched normally.

Credential files were never copied into the audit folder. Three were briefly copied to a private scratch backup and securely deleted at once; only their hashes were kept.