# ISSUE-054 · The daily token chart compresses a missing calendar day without marking the gap

| Field | Value |
|---|---|
| Severity | P2 |
| Category | Other |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Command Center › Usage › Daily tokens |
| Application version | 0.23.6+1294 |
| Window dimensions | 1526 × 820 |
| Theme | Mono · Dark · Blue |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

The chart gives every recorded date an equal-width bar and labels only its endpoints. A skipped date takes up no space, so elapsed time is distorted.

## Expected behavior

Daily positions should preserve calendar spacing or each plotted bar should identify its date on a categorical axis.

## Actual behavior

November 28 and November 30 are adjacent. Their centers are the same distance apart as November 30 and December 1.

## User impact

The largest bar can be attributed to the wrong day when the reader follows the date axis.

## Reproduction steps

1. Open Command Center › Usage with activity on nonconsecutive days.
2. Inspect the endpoints and compare adjacent bar dates.
3. Switch between 7d and 30d with the same activity range.

## Measurements

The five bar start positions are 646, 799.8, 953.6, 1107.4 and 1261.2 px. Their dates are Nov 28, Nov 30, Dec 1, Dec 2 and Dec 3.

## Technical observations

The native title on each rendered bar supplies its date and totals. The UI provides no indication of whether Nov 29 is zero or missing data.

## Suggested correction

Use calendar-day buckets, represent missing data explicitly, or label each categorical bar.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-054-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-054-annotated.png) from R3-usage-missing-day.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-054-closeup.png)
- [Measurement · usage-missing-day.json](../evidence/measurements/revalidation/usage-missing-day.json)
- [Measurement · usage-week.json](../evidence/measurements/revalidation/usage-week.json)

![ISSUE-054 annotation](../evidence/screenshots/annotated/ISSUE-054-annotated.png)
