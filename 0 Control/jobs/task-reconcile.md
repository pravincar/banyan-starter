---
type: job
job: task-reconcile
runner: step 6 of `daily-chain`
schedule: via daily-chain
version: 1
---
# Job: task reconcile

Step 6 of [[daily-chain]]. Meetings are not the only evidence that work moved: your work logs are too. This job reads the work-log lines in recent daily notes and, for each open or waiting task they clearly concern, appends a dated update. When a line shows the task finished, it flags the task as a **close candidate**. It never closes anything itself.

State: `0 Control/connectors/reconcile/state.json` (`last_scanned_date`, `last_run`).

## Hard rules
- In a task, only append bullets under `## Updates` and set `close_candidate`. Never change `status`, dates, the title or other sections.
- Never touch tasks with `status: done`, `dropped` or `stale`.

## Steps
0. **Before.** `git status --porcelain -- "3 Tasks" "1 Log/Daily"`. Keep the list (the owner's edits).
1. **Window.** Daily notes from `last_scanned_date − 1 day` to today. The extra day catches lines that `ai-work-log` finalised after the last run. If no note in the window has work-log lines, log `ok | 0 lines` and go to step 5.
2. **Candidates.** List `3 Tasks/*.md` with `status` `open`, `in-progress` or `waiting`. For each, note its title, first paragraph, `projects` and `waiting_on`.
3. **Match.** For each work-log line (`## Work log`, `## Claude work log`, `## Codex work log`, `## ChatGPT work log`), find the tasks it is clearly about: same deliverable, system, or person plus topic, and a matching project when the line has a code prefix (`WFD:`). Most lines match nothing. For a `waiting` task, "finished" means the other person delivered.
4. **Update.** For each match, append under `## Updates` (create the heading at the end if missing):

   ```markdown
   - <log date> [[<YYYY-MM-DD>]] (<section>): <one sentence on what was done that bears on this task>
   ```

   - Finished → start the text with `**Possibly done:**` and set `close_candidate: <log date>` in the frontmatter.
   - Blocked, re-scoped or moved → start with `**Blocked:**`, `**Re-scoped:**` or `**New date <YYYY-MM-DD>:**`. Do not change dates yourself.
   - **Idempotence:** skip a match when an existing bullet for this daily note and section already describes the same line.
   - **Dismissals stick:** if the owner deleted `close_candidate`, the same evidence never re-flags the task; only new evidence can.
5. **State.** Set `last_scanned_date` to today and `last_run` to now.
6. **Brief.** Run `python3 "0 Control/jobs/morning_brief.py"` so `## Today` lists the new candidates.
7. **Log.** Append `| <YYYY-MM-DD HH:MM> | task-reconcile | ok | <D> days, <U> updated, <C> close candidates | <notes> |`.
8. **Commit.** Stage the tasks you updated and today's daily note (each only if not on the step-0 list), `state.json` and `job-runs.md`. Commit `reconcile: <U> tasks updated, <C> close candidates`.

## Failure
Append `| <YYYY-MM-DD HH:MM> | task-reconcile | FAILED | - | <exact error> |` to `job-runs.md` and stop.

## Changelog
- v1: first version in the starter.
