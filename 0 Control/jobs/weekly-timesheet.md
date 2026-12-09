---
type: job
job: weekly-timesheet
runner: manual (ask your agent "draft last week's timesheet"), or a weekly scheduled task
schedule: once a week, after the last working day
version: 1
---
# Job: weekly timesheet draft

Drafts the timesheet for a week using the `weekly-timesheet` skill (`6 Skills/Claude/weekly-timesheet/SKILL.md`). Its inputs:

| Evidence | Where it comes from |
|---|---|
| What you did with AI, per project, per day | `## Claude work log` / `## Codex work log` in daily notes ([[ai-work-log]]) |
| Hours you logged yourself | `## Work log` lines (`WFD: 1.5h – …`) or `hours_by_code` in daily notes (Home's **Log time** button writes these) |
| Meetings and who was there | `5 Knowledge/Meetings/` for the week, linked to project hubs |
| Billing codes | `billing_code` in each project hub, and the previous timesheets |

**Hours rule (default):** meetings count double (preparation plus follow-up), logged hours count as written, and the model estimates the rest from the work-log lines. You adjust. If you give totals ("WFD 20h, TML 12h this week"), they win and the draft fits the rows to them.

The draft lands in `1 Log/Timesheets/Wk YYYY-WW.md`. You review it; the job never finalises it.

## Unattended overrides (when run on a schedule)
- **Never ask or wait.** If a source is unavailable, proceed and put a `> [!warning] Draft` callout at the top listing what was missing.
- **No targets given:** estimate from the evidence; do not invent totals.
- **If the week note exists** and has rows you wrote, add missing days only. Never overwrite your hours.

## Steps
1. Work out the target week (the ISO week of the last working day just ended) and run the skill for it.
2. **Log.** Append `| <YYYY-MM-DD HH:MM> | weekly-timesheet | ok | Wk YYYY-WW, <total h> | missing: <sources> |` to `job-runs.md`.
3. **Commit.** Stage the week note and `job-runs.md`. Commit `timesheet: draft Wk YYYY-WW`.

## Changelog
- v1: first version in the starter.
