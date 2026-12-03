# Screen inventory

**Build 0.23.6+1294** · [Open the current record](current-screens.md). The original inventory below covers build 0.23.6+1219.

26 distinct screens/pages were opened and inspected in the running app. Overlays, popovers and dialogs are listed in interaction-coverage.md.

| # | Screen | Route | Representative evidence | Coverage |
|---|---|---|---|---|
| 1 | Chats — home / new chat | `#/` | [BASE-02-chats-home.png](../evidence/screenshots/original/BASE-02-chats-home.png) | Inspected at all 7 matrix sizes, light + dark |
| 2 | Chat conversation (transcript) | `#/local-…` | [SCR-Chat-existing-top.png](../evidence/screenshots/original/SCR-Chat-existing-top.png) | Existing chat + new test chat; streaming; tool cards; markdown |
| 3 | Agents | `#/profiles` | [SCR-Agents-1526x820.png](../evidence/screenshots/original/SCR-Agents-1526x820.png) | All matrix sizes, light + dark, keyboard traversal |
| 4 | Agent settings (Hermes · Default) | `#/profiles/…` | [SCR-Settings-Agent_settings.png](../evidence/screenshots/original/SCR-Settings-Agent_settings.png) | All matrix sizes, light + dark |
| 5 | Connections — Apps tab | `#/connections` | [SCR-Connections-1526x820.png](../evidence/screenshots/original/SCR-Connections-1526x820.png) | All matrix sizes, light + dark, filters dialog, Add MCP dialog |
| 6 | Plugins & skills — Plugins tab | `#/capabilities` | [SCR-Plugins_skills-1526x820.png](../evidence/screenshots/original/SCR-Plugins_skills-1526x820.png) | All matrix sizes, light + dark |
| 7 | Library | `#/artifacts` | [SCR-Library-1526x820.png](../evidence/screenshots/original/SCR-Library-1526x820.png) | All matrix sizes, light + dark (empty state only) |
| 8 | Routines | `#/cron` | [SCR-Routines-1526x820.png](../evidence/screenshots/original/SCR-Routines-1526x820.png) | All matrix sizes, light + dark, New routine sheet |
| 9 | Settings › Appearance (+ Advanced, 7 scroll positions) | `#/settings?tab=config&section=appearance` | [SCR-Settings-Appearance-1526x820.png](../evidence/screenshots/original/SCR-Settings-Appearance-1526x820.png) | All matrix sizes, light + dark |
| 10 | Settings › Account & Plan | `#/settings?tab=billing` | [SCR-Settings-Account_Plan.png](../evidence/screenshots/original/SCR-Settings-Account_Plan.png) | Dark + light |
| 11 | Settings › Notifications | `#/settings?tab=notifications` | [SCR-Settings-Notifications.png](../evidence/screenshots/original/SCR-Settings-Notifications.png) | Dark |
| 12 | Settings › Keyboard Shortcuts | `#/settings?tab=keybinds` | [SCR-Settings-Keyboard_Shortcuts.png](../evidence/screenshots/original/SCR-Settings-Keyboard_Shortcuts.png) | Dark |
| 13 | Settings › Machines | `#/settings?tab=gateway` | [SCR-Settings-Machines.png](../evidence/screenshots/original/SCR-Settings-Machines.png) | Dark |
| 14 | Settings › Chats & History | `#/settings?tab=sessions` | [SCR-Settings-Chats_History.png](../evidence/screenshots/original/SCR-Settings-Chats_History.png) | Dark |
| 15 | Settings › Archived chats view | `#/settings?tab=sessions (archive)` | [SCR-Settings-archive-view.png](../evidence/screenshots/original/SCR-Settings-archive-view.png) | Dark (viewed only; nothing restored or deleted) |
| 16 | Settings › About & Updates | `#/settings?tab=about` | [SCR-Settings-About_Updates.png](../evidence/screenshots/original/SCR-Settings-About_Updates.png) | Dark. Session 2: Check for updates + What's new opened (Update now / Uninstall NOT clicked) |
| 17 | Settings › Advanced (Desktop & startup) | `#/settings?tab=config&section=advanced` | [SCR-Settings-Advanced.png](../evidence/screenshots/original/SCR-Settings-Advanced.png) | Dark |
| 18 | Settings › System | `agent settings route` | [SCR-Settings-System.png](../evidence/screenshots/original/SCR-Settings-System.png) | Dark |
| 19 | Connections › Messaging (Telegram, Email, platform list) | `#/connections?tab=messaging` | [S2-messaging-tab.png](../evidence/screenshots/original/S2-messaging-tab.png) | Dark; Email page guard-redacted (account host) |
| 20 | Plugins & skills › Skills + skill detail | `#/capabilities?tab=skills` | [S2-skills-tab.png](../evidence/screenshots/original/S2-skills-tab.png) | Dark; list, detail, scrolled docs |
| 21 | Classic interface (Redesigned off): main, chat, messaging, inbox, settings modal | `classic shell` | [S2-classic-main.png](../evidence/screenshots/original/S2-classic-main.png) | Dark; toggled and restored |
| 22 | Advanced interface mode: chat with tab strip, right sidebar, status bar | `#/…` | [S2-advanced-chat.png](../evidence/screenshots/original/S2-advanced-chat.png) | Dark; toggled and restored to Simple |
| 23 | Onboarding re-run dialog (2 steps) | `modal` | [S2-onboarding-t3s.png](../evidence/screenshots/original/S2-onboarding-t3s.png) | Dark; stepped through, nothing changed (Finish setup) |
| 24 | Plugin install first screens: detail pane, Install from Git dialog, Updates filter | `#/capabilities?tab=plugins` | [S2-install-from-git-dialog.png](../evidence/screenshots/original/S2-install-from-git-dialog.png) | Cancelled; Install buttons NOT clicked (one-click install) |
| 25 | Connect first screen (Notion sheet) | `#/connections` | [S2-connect-notion-sheet.png](../evidence/screenshots/original/S2-connect-notion-sheet.png) | Closed; Connect/OAuth NOT clicked |
| 26 | Update check + What's new dialog | `#/settings?tab=about&page=updates` | [S2-whats-new.png](../evidence/screenshots/original/S2-whats-new.png) | Closed with ×; Update now NOT clicked |