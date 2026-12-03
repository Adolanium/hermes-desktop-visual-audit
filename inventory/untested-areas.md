# Untested areas

**Build 0.23.6+1294** · [Open the current record](current-limitations.md). The original inventory below covers build 0.23.6+1219.

These areas were **not** inspected, or only partly. Nothing here is claimed as verified.

| Area | Reason |
|---|---|
| Tool approval prompt UI | Smart mode auto-ran the harmless test command (OBS-10); changing the approval mode was not approved. |
| Plugin "Install" button, Connect/OAuth beyond the first sheet, Update now | First screens only, per approval. Plugin Install appears to be one-click, so it was not pressed. |
| Purchase flows and Uninstall | Deliberately not clicked (paid / destructive). |
| Microphone permission prompt | Access was already granted, so no prompt appeared (OBS-11). |
| Quick Entry window | Needs a global shortcut (⌘⇧Space); the system-key permission request timed out. |
| Memory graph, spawn tree, terminal pane, file browser, diff/review UI | Not reached; only read-only tool runs were allowed. |
| Real drag-over feedback for attachments | Drops were synthesised via CDP; the native drag-over highlight is not verified. |
| Network-offline at OS level and gateway error states | Only renderer offline emulation was used. |
| Physical Retina / HiDPI display, second monitor, Stage Manager, Split View | Not available. 2× was emulated only. |
| Windows and Linux | Not run. No visual verification on those platforms is claimed. |