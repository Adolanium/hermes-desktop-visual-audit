# Design-system observations

**Build 0.23.6+1294** · [Later-build measurements and findings](../REPORT.md). The observations below cover build 0.23.6+1219.

These come from computed styles of the running app. They describe how the system behaves; where something is a matter of taste rather than a defect, it is labelled as such.

## Theming

- Theme state lives on `<html>`: `data-hermes-theme="mono"`, `data-hermes-mode="dark|light"`, `data-global-nav-collapsed`, with inline CSS custom properties for the palette.
- Accent (default "Blue"): primary fill `rgb(0,0,242)`; custom focus ring `2px solid rgb(133,133,255)`.
- Dark text ramp: primary `rgb(234,234,234)`, secondary ≈ 64% alpha, tertiary/footnote ≈ 32% alpha. The 32% step fails WCAG at 10.4px (2.57:1 dark, 2.30:1 light).
- Light mode reuses the same alpha ramp on white. Link-style secondary text (#9a9a9a) reaches only 2.79:1.

## Typography

| Role | Font | Observed sizes |
|---|---|---|
| Brand, page titles | Oswald (condensed display) | brand 20px / 24px line-height |
| UI / body | Mona Sans | 14px body (chat 14px / 22.4px), 13px, 12px secondary |
| Small meta | Mona Sans | 10px (model prices), 10.24px (shortcut group labels), 10.4px (plugin authors, footnotes): below an 11px floor |
| Code | monospace stack | inline and block code |
| Markdown H2 in chat | Mona Sans 600 | 16.1px (only 1.15× body; see ISSUE-025) |

## Sizing & spacing tokens seen

- Global nav width 200px; nav items 176×32; traffic-light inset 56px (kept in full screen).
- Control heights in use: 16, 18, 20, 24, 28, 32, 34, 36 and 44px. That is too many steps for one scale; dialogs alone use 24, 28, 36 and 44.
- Composer max height 288px; command palette 544px wide; dialog widths 448 / 544 / 640 (sheet).
- Menu rows 32px / 14px, but the context-menu submenu items are 24px / 12px.

## Component variant drift (defects filed)

| Component | Variants observed | Issue |
|---|---|---|
| Segmented control | 3 selected styles on one page | ISSUE-012 |
| Dialog shell + footer buttons | centred 448px (44px buttons), centred 544px (24px), right sheet 640px (36px) | ISSUE-013 |
| Page header | title y≈30 with subtitle; Library without subtitle; Settings at y≈111 | ISSUE-022, ISSUE-011 |
| Primary create CTA | solid (Routines) vs outlined (Agents) | ISSUE-022 |
| Focus indicator | custom 2px ring vs Chromium default 1px auto ring | ISSUE-019 |
| Menu item size | 14/32 vs 12/24 | ISSUE-017 |
| Navigation naming and icons | nav vs command palette mismatch | ISSUE-015 |

## Recommendations (not defects)

- Define one control-height scale (e.g. 24 / 32 / 40) and map each Button size to it.
- Add a minimum UI font size of 11–12px and a secondary-text token that passes 4.5:1 in both modes.
- Generate the nav, the command palette and menu-bar items from a single navigation config.
- Treat the page header as a component with a reserved subtitle slot.
