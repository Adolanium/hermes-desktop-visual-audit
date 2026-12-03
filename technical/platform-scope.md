# Platform scope

**Build 0.23.6+1294** · [Later-build scope totals](../SUMMARY.md). The observations below cover build 0.23.6+1219.

All visual verification was done on **macOS 27.2.1 only** (1× display). Windows and Linux were not run, and no claim is made about how they render.

| Scope | Meaning | Count | Issues |
|---|---|---|---|
| SHARED | Caused by renderer code (React/CSS/markdown) that is the same on all platforms. Expected everywhere, verified on macOS only. | 43 | ISSUE-001, ISSUE-002, ISSUE-003, ISSUE-004, ISSUE-005, ISSUE-006, ISSUE-007, ISSUE-008, ISSUE-009, ISSUE-010, ISSUE-011, ISSUE-012, ISSUE-013, ISSUE-014, ISSUE-015, ISSUE-016, ISSUE-017, ISSUE-018, ISSUE-019, ISSUE-021, ISSUE-022, ISSUE-023, ISSUE-024, ISSUE-025, ISSUE-026, ISSUE-029, ISSUE-030, ISSUE-032, ISSUE-033, ISSUE-034, ISSUE-035, ISSUE-036, ISSUE-037, ISSUE-039, ISSUE-040, ISSUE-041, ISSUE-042, ISSUE-043, ISSUE-044, ISSUE-045, ISSUE-046, ISSUE-047, ISSUE-048 |
| MACOS | Depends on macOS behaviour: native menu bar, overlay scrollbars, full screen and traffic-light inset. | 4 | ISSUE-020, ISSUE-027, ISSUE-028, ISSUE-038 |
| WINDOWS | — (not tested) | 0 | — |
| LINUX | — (not tested) | 0 | — |
| UNKNOWN | — | 0 | — |

Notes on platform-sensitive items:

- ISSUE-027 (no scroll affordance on code blocks) is MACOS because macOS hides overlay scrollbars. Windows and many Linux setups show classic scrollbars, which would partly fix it.
- ISSUE-020: Windows and Linux use an in-window or no menu bar; the duplicate "Toggle Full Screen" comes from macOS's automatic menu item.
- ISSUE-028: the 56px traffic-light inset is macOS-specific (titleBarStyle hiddenInset).
- Font rendering, contrast and focus rings may look slightly different on Windows (ClearType/DirectWrite) and Linux (FreeType). Measured ratios come from CSS colours, so they should hold.