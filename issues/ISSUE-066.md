# ISSUE-066 · Last turn attributes pre-existing changes to a reply-only turn

| Field | Value |
|---|---|
| Severity | P2 |
| Category | Content |
| Platform scope | SHARED · renderer behavior, tested on macOS only |
| Affected screen | Review · Last turn scope |
| Application version | 0.23.6+1294 |
| Window dimensions | 1526 × 820 |
| Theme | Mono · Dark · Green |
| Frequency | State-dependent; observed on the installed macOS build |

## Description

Last turn displays a working-tree edit that was already visible before the user sent the message.

## Expected behavior

The scope should show the changes attributable to the selected turn, or name the comparison it actually represents.

## Actual behavior

The local model returned one text reply and requested no tools. Last turn still listed requirements.txt and showed the exact +1/−2 change captured before the turn.

## User impact

Someone checking what an agent changed can mistake their own uncommitted work for the agent’s result.

## Reproduction steps

1. Modify requirements.txt before the turn and inspect its Uncommitted diff.
2. Send a text-only prompt to the fixture and let it finish without tool calls.
3. Select Last turn and reopen requirements.txt.

## Measurements

The pre-turn and post-turn file contents, SHA-256 and modification time matched. The file contained the marker garden-marked-before-this-turn in both captures. The turn receipt contains one reply and zero tool calls.

## Technical observations

The working directory was the same ordinary Git fixture in both captures. The test establishes what the scope displayed for this controlled turn.

## Suggested correction

Track a working-tree baseline at turn start or narrow the scope to changes associated with that turn.

## Evidence

- [Original](../evidence/screenshots/original/ISSUE-066-original.png) and [annotation](../evidence/screenshots/annotated/ISSUE-066-annotated.png) from R3-review-lastturn-after.png.
- [Original](../evidence/screenshots/original/ISSUE-066-original-2.png) and [annotation](../evidence/screenshots/annotated/ISSUE-066-annotated-2.png) from R3-review-lastturn-before.png.
- [Close-up](../evidence/screenshots/closeups/ISSUE-066-closeup.png)
- [Recording](../evidence/videos/ISSUE-066-reproduction.mp4)
- [Measurement · review-lastturn-before.json](../evidence/measurements/revalidation/review-lastturn-before.json)
- [Measurement · review-lastturn-after.json](../evidence/measurements/revalidation/review-lastturn-after.json)

![ISSUE-066 annotation](../evidence/screenshots/annotated/ISSUE-066-annotated.png)
