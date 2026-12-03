# Untested areas

These areas were **not** inspected, or only partly. Nothing here is claimed as verified.

| Area | Reason |
|---|---|
| Connections › Messaging tab | Not opened (could start platform connection flows). |
| Plugins & skills › Skills tab and skill detail | Not opened in detail; only the Plugins tab was audited. |
| Plugin install / Connect / OAuth flows | Not triggered: they would change accounts or install software. |
| Memory graph, spawn tree, terminal, file browser/preview, diff/review UI | Not reached; no tool runs that change anything were allowed. |
| Attachments and drag-and-drop | Not tested (would need real files dropped into chats). |
| Voice recording / dictation / wake word | Not tested: needs microphone permission and an OpenAI key. |
| Tool approval prompts and tool-run error states | Not triggered; the test prompts asked for no tools. |
| Toasts, network-offline and error states | Not deliberately triggered. |
| Tooltips | Seen opportunistically, not audited systematically. |
| Multi-window ("New window") and Quick Entry window | Not opened; Quick Entry is a global-shortcut window. |
| Interface "Advanced"/Simple mode, classic interface, other themes and accents, text size Small/Large, Compact spacing | Not toggled: these are persistent settings and only Light/Dark was approved. |
| Retina / HiDPI rendering | The only display is 1×; hairlines and icon crispness at 2× not verified. |
| Second monitor, Stage Manager, Split View | Not available or not tested. |
| Account & Plan purchase flows, Uninstall, Check for updates | Deliberately not clicked (paid / destructive). |
| Onboarding ("Run onboarding again") | Not run (would change state). |
| Windows and Linux | Not run. No visual verification on those platforms is claimed. |