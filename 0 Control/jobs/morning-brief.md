---
type: job
job: morning-brief
runner: step 4 of `daily-chain` (and re-run by meeting-triage and task-reconcile)
schedule: via daily-chain
version: 1
---
# Job: morning brief

Step 4 of [[daily-chain]]. Runs `0 Control/jobs/morning_brief.py`, a plain Python script with **no AI**. Rules rank tasks; AI only extracts and proposes (AGENTS rule 6). The script:

1. **Marks stale tasks.** Meeting actions still waiting for review after 30 days, and undated open tasks older than 60 days, become `status: stale` and drop off Home. Set them back to `open` to revive one.
2. **Scores every open task:** due proximity × project `priority_weight` × `importance` + an age bonus, and +10 for `priority: urgent`. The score is written to the task's `score:`.
3. **Keeps upkeep apart.** Tasks of a project whose hub has `kind: maintenance` (like [[Banyan]]) get `maintenance: true` and stay off the daily note.
4. **Writes `## Today`** in `1 Log/Daily/YYYY-MM-DD.md` (creating the note from the template if needed): **Candidates to close** first, then today's tasks ranked by score, meetings today, coming up, and waiting on others.

## Hard rules
- The script writes `score`, `status` (stale only) and `maintenance` in `3 Tasks/`, and the `## Today` section of today's daily note. Nothing else.
- Stage only what the script changed and the owner was not already editing.

## Steps
1. **Before.** `git status --porcelain -- "3 Tasks" "1 Log/Daily"`. Keep that list: those files have the owner's own edits.
2. **Run.** `python3 "0 Control/jobs/morning_brief.py"`. Keep its last output line (the counts). Non-zero exit → **Failure**.
3. **Log.** Append `| <YYYY-MM-DD HH:MM> | morning-brief | ok | today=<n> soon=<n> waiting=<n> review=<n> | <newly staled, anything odd> |` to `0 Control/reports/job-runs.md`.
4. **Commit.** Stage today's daily note, `job-runs.md`, and the `3 Tasks/` files the script changed that were not on the step-1 list. Commit `brief: <YYYY-MM-DD>`.

## Failure
Append `| <YYYY-MM-DD HH:MM> | morning-brief | FAILED | - | <exact error> |` to `job-runs.md` and stop.

## Changelog
- v1: first version in the starter.
