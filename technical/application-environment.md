# Application environment

**Build 0.23.6+1294** · [Later-build environment](revalidation/environment.md). The observations below cover build 0.23.6+1219.

- **app**: Hermes Agent Desktop ("Hermes")
- **version**: 0.23.6+1219 (Settings › About & Updates; update channel "Every commit"; "You're running the latest version")
- **build**: Source checkout used by the installer reports git describe canary.20261203T070141Z-v0.23.6-3-g9394b567fd (read-only, not modified)
- **bundle**: ~/.hermes/hermes-agent/apps/desktop/release/mac-arm64/Hermes.app (bundle id com.nousresearch.hermes, CFBundleShortVersionString 0.0.0)
- **launcher**: /Applications/Hermes.app is a setup/launcher bundle (Hermes-Setup, com.nousresearch.hermes.setup, 0.0.1) that starts the bundle above
- **runtime**: Electron 44.10.2, Chromium 152.0.7977.169 (user agent via CDP)
- **os**: macOS 27.2.1 (build 26B131), Apple Silicon (arm64)
- **display**: Single display 1920×1080 at 120 Hz, scale factor 1× (no Retina/HiDPI available) 2× rendering checked via CDP device-scale emulation only (S2-hidpi2x-*), not on a physical Retina display.
- **launch**: Relaunched (with user approval) with --remote-debugging-port=9222 --remote-debugging-address=127.0.0.1. No files modified. Session 2: relaunched again with the same flags (approved); normal relaunch at the end.
- **theme**: Mono theme, Dark mode, blue accent (default). Light mode temporarily enabled with approval and restored. Session 2 (approved, all restored): classic interface, Advanced interface mode, Classic Hermes theme, Violet accent, text size Small/Large, Compact spacing.
- **window**: Baseline window 1526×820 (outer), renderer viewport 1526×820. Native minimum 400×620. Max height clamped to 960 by the display work area (menu bar + Dock).

Restoration: after the audit the app was quit and relaunched normally (no debugging flags). `~/.hermes/ui-preferences.json` theme keys were verified identical to the pre-audit backup. The only data added is the approved test chat "Reply with a H2 heading" (2 prompts in session 1, 2 read-only prompts in session 2). Session 2 restoration details are in [session-2-restoration.md](session-2-restoration.md).