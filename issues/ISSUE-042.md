# ISSUE-042: "What's new" lists raw commit messages (chore/refactor/perf prefixes, internal plan IDs), and the update toast floats above the modal backdrop

| Field | Value |
|---|---|
| Severity | **P3** |
| Category | Content |
| Platform scope | SHARED |
| Affected screen | Settings › About & Updates › "What's new" dialog |
| Application version | 0.23.6+1219 (desktop bundle CFBundleShortVersion 0.0.0, Electron 44.10.2 / Chromium 152.0.7977.169) |
| Window dimensions | 1526×820 |
| Theme / appearance | Dark · "Mono" theme, Blue accent (default) |
| Frequency | Whenever an update is available on the "Every commit" channel |

## Description

The update dialog lists entries such as "chore(models): drop delisted ids…", "refactor(cli): … load_config() (plan C1.2, CFG-03)" and "perf(projects): place sessions that share a cwd once per tree pass". They are developer commit subjects, not user-facing release notes. The "Update ready" toast in the bottom-right stays at full brightness above the dialog backdrop (z-index 200).

## Expected behavior

User-facing notes (or commit subjects filtered and rewritten). Toasts sit under the modal backdrop or are hidden while a modal is open.

## Actual behavior

3 of 5 visible entries use Conventional-Commit prefixes; one cites internal plan IDs.

## Why this is a problem

Release notes are the main way users judge an update; jargon erodes trust. The toast competes with the dialog.

## Reproduction steps

1. Settings › About & Updates › Check for updates (only checks).
2. Click "What's new".

## Measurements

Toast z-index 200 (above dialog overlay).

## Technical observations

Changelog generated from git log subjects.

## Suggested correction

Map commits to curated notes (or at least strip prefixes and IDs); lower toast z-index below the modal overlay.

## Evidence

- Original: [ISSUE-042-original.png](../evidence/screenshots/original/ISSUE-042-original.png) (copy of `S2-whats-new.png`)
- Annotated: [ISSUE-042-annotated.png](../evidence/screenshots/annotated/ISSUE-042-annotated.png)
- Measurements: [S2-whats-new.json](../evidence/measurements/S2-whats-new.json)

![annotated](../evidence/screenshots/annotated/ISSUE-042-annotated.png)

> Platform note: this comes from renderer code (layout, CSS or markdown), so it is expected on Windows and Linux too. It was **only verified on macOS**.
