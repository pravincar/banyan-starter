---
type: control
---
# Job Feedback

Tell the automation jobs what to do better. Add one line per point, naming the job. The nightly `job-refine` run reads open lines, turns them into proposed edits in `0 Control/reports/job-refine-YYYY-MM-DD.md`, then ticks the line and links the report.

Jobs: `daily-chain`, `git-sync`, `meeting-import`, `meeting-triage`, `morning-brief`, `ai-work-log`, `task-reconcile`, `weekly-timesheet`, `job-refine`, or `all`.

Format: `- [ ] YYYY-MM-DD job-name: what was wrong or what you want`

## Open
- [ ] 2026-12-07 meeting-triage: "Mira" in the Wrenfield meeting is Meera Kulkarni; it got this right from her aliases. Keep doing that, and say in the task body when a name was resolved from an alias. (Example feedback line: delete it when you start.)

## Processed
