# ISSUE-049 · New Agent and Add MCP dialogs lose three quarters of their surface below 640 px

| Field | Value |
|---|---|
| Severity | P1 |
| Category | Responsive |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Agents › New agent · Connections › Add MCP server |
| Application version | 0.23.6+1294 |
| Window dimensions | 400 × 620; transition tested at 640 and 639 × 620 |
| Theme | Mono · Dark · Blue |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

The compact layout expands the dialog to the viewport size, then shifts it upward and left by half its dimensions. Its title and form fields leave the window.

## Expected behavior

The entire sheet should be reachable at the supported minimum window size.

## Actual behavior

At 400 × 620, only its lower-right 200 × 310 px quadrant is visible in the upper-left corner.

## User impact

A user cannot see or operate the ordinary creation form with the pointer.

## Reproduction steps

1. Open Agents and select New agent.
2. With the dialog open, resize the window from 640 to 639 px wide.
3. Repeat in Connections with Add MCP server. Use Escape to cancel.

## Measurements

At 640 × 620 the New Agent dialog is at (96, 46.5) and measures 448 × 527. At 639 × 620 its origin is (−319.5, −310) and at 400 × 620 it is (−200, −310).

## Technical observations

The compact fixed dialog sets top and left to zero while retaining translate: −50% −50%. The independently styled New Routine sheet stays inside the viewport. A later disposable session reproduced left-edge clipping on the administrator-password dialog at 400 × 620. Send and Cancel each started at x = −176 px.

## Suggested correction

Clear the centering translation when the sheet switches to edge anchoring. Keep the form body scrollable and the footer reachable.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-049-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-049-annotated.png) from R3-dialog-clipping-confirmed.png.
- [Original](../evidence/screenshots/original/ISSUE-049-original-2.png) and [annotation](../evidence/screenshots/annotated/ISSUE-049-annotated-2.png) from R3-add-mcp-min.png.
- [Original](../evidence/screenshots/original/ISSUE-049-original-3.png) and [annotation](../evidence/screenshots/annotated/ISSUE-049-annotated-3.png) from R3-review-password-compact.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-049-closeup.png)
- [Recording](../evidence/videos/ISSUE-049-reproduction.mp4)
- [Measurement · dialog-clipping-confirmed.json](../evidence/measurements/revalidation/dialog-clipping-confirmed.json)
- [Measurement · add-mcp-min.json](../evidence/measurements/revalidation/add-mcp-min.json)
- [Measurement · review-password-compact.json](../evidence/measurements/revalidation/review-password-compact.json)

![ISSUE-049 annotation](../evidence/screenshots/annotated/ISSUE-049-annotated.png)
