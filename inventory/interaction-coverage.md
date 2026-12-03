# Interaction coverage

**Build 0.23.6+1294** · [Open the current record](current-interactions.md). The original inventory below covers build 0.23.6+1219.

72 distinct interaction states were exercised and captured.

| # | Area | State | Evidence |
|---|---|---|---|
| 1 | Composer | Empty + focused | [CMP-01-empty-focused.png](../evidence/screenshots/original/CMP-01-empty-focused.png) |
| 2 | Composer | Single line | [CMP-02-single-line.png](../evidence/screenshots/original/CMP-02-single-line.png) |
| 3 | Composer | 8 lines (growth) | [CMP-03-multiline-8.png](../evidence/screenshots/original/CMP-03-multiline-8.png) |
| 4 | Composer | 30 lines (max-height 288px) | [CMP-04-multiline-30.png](../evidence/screenshots/original/CMP-04-multiline-30.png) |
| 5 | Composer | Long unbroken string (wraps) | [CMP-05-long-unbroken.png](../evidence/screenshots/original/CMP-05-long-unbroken.png) |
| 6 | Composer | Long draft after window shrink | [RSZ-composer30lines-800x600.png](../evidence/screenshots/original/RSZ-composer30lines-800x600.png) |
| 7 | Composer | Draft ready to send | [SEND-01-composed.png](../evidence/screenshots/original/SEND-01-composed.png) |
| 8 | Conversation | Streaming response in progress | [VID-REF-streaming-response.mp4](../evidence/videos/VID-REF-streaming-response.mp4) |
| 9 | Conversation | Response complete | [SEND-05-after-complete.png](../evidence/screenshots/original/SEND-05-after-complete.png) |
| 10 | Conversation | Code block hover (Copy button) | [SEND-06-codeblock-hover-full.png](../evidence/screenshots/original/SEND-06-codeblock-hover-full.png) |
| 11 | Conversation | User message hover actions | [SCR-Chat-user-msg-hover.png](../evidence/screenshots/original/SCR-Chat-user-msg-hover.png) |
| 12 | Conversation | Assistant message hover actions | [SCR-Chat-assistant-msg-hover.png](../evidence/screenshots/original/SCR-Chat-assistant-msg-hover.png) |
| 13 | Conversation | Tool card expanded | [SCR-Chat-toolcard-expanded.png](../evidence/screenshots/original/SCR-Chat-toolcard-expanded.png) |
| 14 | Conversation | Clamped user bubble hover | [PANE-right-user-bubble-hover.png](../evidence/screenshots/original/PANE-right-user-bubble-hover.png) |
| 15 | Conversation | Clamped bubble click → edit mode | [PANE-right-user-bubble-clicked.png](../evidence/screenshots/original/PANE-right-user-bubble-clicked.png) |
| 16 | Conversation | Edit cancelled with Escape | [PANE-right-after-escape.png](../evidence/screenshots/original/PANE-right-after-escape.png) |
| 17 | Conversation | Right sidebar open | [PANE-right-sidebar-open.png](../evidence/screenshots/original/PANE-right-sidebar-open.png) |
| 18 | Conversation | Jump pill visible (scrolled up) | [ISS-jump-pill-over-table-1024x700.png](../evidence/screenshots/original/ISS-jump-pill-over-table-1024x700.png) |
| 19 | Conversation | Link hover | [ISS-link-hover.png](../evidence/screenshots/original/ISS-link-hover.png) |
| 20 | Conversation | Resize during streaming | [VID-ISSUE-007-streaming-resize-jump-pill-overlap.mp4](../evidence/videos/VID-ISSUE-007-streaming-resize-jump-pill-overlap.mp4) |
| 21 | Chat list | Row "…" actions menu | [POP-chat-row-actions.png](../evidence/screenshots/original/POP-chat-row-actions.png) |
| 22 | Chat list | Row right-click context menu | [POP-chat-row-contextmenu.png](../evidence/screenshots/original/POP-chat-row-contextmenu.png) |
| 23 | Chat list | Filters menu | [SCR-Chats-filters-menu.png](../evidence/screenshots/original/SCR-Chats-filters-menu.png) |
| 24 | Chat list | Search open | [SCR-Chats-search-open.png](../evidence/screenshots/original/SCR-Chats-search-open.png) |
| 25 | Chat list | Drawer below 1024px (click "Chats") | [RSZ-900x800-after-click-Chats.png](../evidence/screenshots/original/RSZ-900x800-after-click-Chats.png) |
| 26 | Global | Command palette (⌘K) | [SCR-CommandPalette.png](../evidence/screenshots/original/SCR-CommandPalette.png) |
| 27 | Global | Sidebar search button | [POP-global-search.png](../evidence/screenshots/original/POP-global-search.png) |
| 28 | Global | Notifications popover | [POP-notifications.png](../evidence/screenshots/original/POP-notifications.png) |
| 29 | Global | Settings menu | [SCR-Settings-menu-1526x820.png](../evidence/screenshots/original/SCR-Settings-menu-1526x820.png) |
| 30 | Composer menus | Model picker | [POP-composer-Model.png](../evidence/screenshots/original/POP-composer-Model.png) |
| 31 | Composer menus | Approval mode | [POP-composer-Approval.png](../evidence/screenshots/original/POP-composer-Approval.png) |
| 32 | Composer menus | Effort | [POP-composer-Effort.png](../evidence/screenshots/original/POP-composer-Effort.png) |
| 33 | Composer menus | Add context (+) | [POP-composer-Add.png](../evidence/screenshots/original/POP-composer-Add.png) |
| 34 | Composer menus | Voice | [POP-composer-Voice.png](../evidence/screenshots/original/POP-composer-Voice.png) |
| 35 | Composer menus | Workspace | [POP-composer-Workspace.png](../evidence/screenshots/original/POP-composer-Workspace.png) |
| 36 | Dialogs | New agent | [DLG-new-agent.png](../evidence/screenshots/original/DLG-new-agent.png) |
| 37 | Dialogs | Add MCP server | [DLG-add-mcp.png](../evidence/screenshots/original/DLG-add-mcp.png) |
| 38 | Dialogs | New routine (side sheet) | [DLG-new-routine.png](../evidence/screenshots/original/DLG-new-routine.png) |
| 39 | Dialogs | Connections filters | [DLG-connections-filters.png](../evidence/screenshots/original/DLG-connections-filters.png) |
| 40 | Dialogs | Import agent (native NSOpenPanel, cancelled) | [NATIVE-import-agent-open-panel-fullscreen.jpg](../evidence/screenshots/original/NATIVE-import-agent-open-panel-fullscreen.jpg) |
| 41 | Agents | Card hover (card area) | [ISS-agents-card-hover-left.png](../evidence/screenshots/original/ISS-agents-card-hover-left.png) |
| 42 | Agents | Panel hover (dead right half) | [ISS-agents-card-hover-right.png](../evidence/screenshots/original/ISS-agents-card-hover-right.png) |
| 43 | Keyboard | Tab focus traversal (13 stops sampled) | [KBD-tab-01.png](../evidence/screenshots/original/KBD-tab-01.png) |
| 44 | Settings | Appearance › Advanced expanded | [SCR-Settings-Appearance-Advanced-1.png](../evidence/screenshots/original/SCR-Settings-Appearance-Advanced-1.png) |
| 45 | Settings | Settings scrolled under fixed header | [ISS-settings-sticky-header-1100x620.png](../evidence/screenshots/original/ISS-settings-sticky-header-1100x620.png) |
| 46 | Theme | Light mode (10 screens) | [LIGHT-home.png](../evidence/screenshots/original/LIGHT-home.png) |
| 47 | Theme | Light → Dark switch | [VID-REF-theme-switch-light-to-dark.mp4](../evidence/videos/VID-REF-theme-switch-light-to-dark.mp4) |
| 48 | Window | macOS full screen | [FS-fullscreen-connections.png](../evidence/screenshots/original/FS-fullscreen-connections.png) |
| 49 | Window | Minimum window 400×620 | [RSZ-minimum-window-home.png](../evidence/screenshots/original/RSZ-minimum-window-home.png) |
| 50 | Native | Menu bar menus (Hermes, View, Help + File/Edit/Window listed) | [NATIVE-menu-View.jpg](../evidence/screenshots/original/NATIVE-menu-View.jpg) |
| 51 | Composer | Single dimmed frame 0.5s after opening (OBS-15) | [S2-composer-dimmed-after-open.png](../evidence/screenshots/original/S2-composer-dimmed-after-open.png) |
| 52 | Composer | Opening a chat, 15 fps recording | [VID-OBS-15-composer-open-from-home.mp4](../evidence/videos/VID-OBS-15-composer-open-from-home.mp4) |
| 53 | Composer | Attachments dropped (image chip + text paths) | [S2-attach-dropped.png](../evidence/screenshots/original/S2-attach-dropped.png) |
| 54 | Composer | Attachment chip hover | [S2-attach-chip-hover.png](../evidence/screenshots/original/S2-attach-chip-hover.png) |
| 55 | Composer | Voice menu | [S2-voice-after-click.png](../evidence/screenshots/original/S2-voice-after-click.png) |
| 56 | Composer | Live voice conversation (ended immediately) | [S2-voice-conversation-start.png](../evidence/screenshots/original/S2-voice-conversation-start.png) |
| 57 | Conversation | Tool card running (shell) | [S2-send-approval-t3s.png](../evidence/screenshots/original/S2-send-approval-t3s.png) |
| 58 | Conversation | Tool card collapsed / hover | [S2-toolcard-hover.png](../evidence/screenshots/original/S2-toolcard-hover.png) |
| 59 | Conversation | Tool card expanded (file preview) | [S2-toolcard-expanded.png](../evidence/screenshots/original/S2-toolcard-expanded.png) |
| 60 | Conversation | Send while scrolled up | [S2-send-readfile-t8s.png](../evidence/screenshots/original/S2-send-readfile-t8s.png) |
| 61 | Empty states | Search with no results (4 pages) | [S2-empty-search-connections.png](../evidence/screenshots/original/S2-empty-search-connections.png) |
| 62 | Offline | Renderer offline emulation | [S2-offline-chats.png](../evidence/screenshots/original/S2-offline-chats.png) |
| 63 | Tooltips | Systematic tooltip survey | [S2-messaging-iconlink-tooltip.png](../evidence/screenshots/original/S2-messaging-iconlink-tooltip.png) |
| 64 | Window | New window | [S2-new-window.png](../evidence/screenshots/original/S2-new-window.png) |
| 65 | Theme | Classic Hermes theme (4 screens) | [S2-theme-classic-hermes-home.png](../evidence/screenshots/original/S2-theme-classic-hermes-home.png) |
| 66 | Theme | Violet accent (3 screens) | [S2-accent-violet-home.png](../evidence/screenshots/original/S2-accent-violet-home.png) |
| 67 | Display | Text size Large / Small | [S2-text-large-chat.png](../evidence/screenshots/original/S2-text-large-chat.png) |
| 68 | Display | Compact spacing | [S2-compact-home.png](../evidence/screenshots/original/S2-compact-home.png) |
| 69 | Dialogs | Onboarding step 2 | [S2-onboarding-step2.png](../evidence/screenshots/original/S2-onboarding-step2.png) |
| 70 | Dialogs | Install plugin from Git | [S2-install-from-git-dialog.png](../evidence/screenshots/original/S2-install-from-git-dialog.png) |
| 71 | Dialogs | What's new (update) | [S2-whats-new.png](../evidence/screenshots/original/S2-whats-new.png) |
| 72 | Toasts | Update ready toast | [S2-check-updates-t4s.png](../evidence/screenshots/original/S2-check-updates-t4s.png) |

Safety: no chat was deleted, archived, renamed or restored. No connector, plugin or account action was taken. Only two test prompts were sent (approved), with no tools. Edit mode was cancelled with Escape (message count verified unchanged in state.db). The native open panel was cancelled.