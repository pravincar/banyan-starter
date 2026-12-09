---
type: report
cssclasses:
  - wide
---
# Job runs

One row per scheduled-job run, appended by each job. Times are in the `timezone` from Config. `job-refine` reads this to find failures, and Home's chain-status panel reads it to show the last run. The rows below are example data.

| When | Job | Status | Counts | Notes |
|---|---|---|---|---|
| 2026-12-08 07:31 | git-sync | ok | pushed 0, pulled 0 | example row |
| 2026-12-08 07:33 | meeting-import | ok | granola 1 filed/0 private; gemini 0; drop 0 | example row |
| 2026-12-08 07:35 | meeting-triage | ok | 1 meetings, 1 open, 2 waiting, 1 updated | context: 3 people, 1 org, 1 hub; 0 missing notes |
| 2026-12-08 07:35 | morning-brief | ok | today=2 soon=0 waiting=1 review=3 | example row |
| 2026-12-08 07:38 | ai-work-log | ok | 2 days logged | sources: B (Claude Code); example row |
| 2026-12-08 07:39 | task-reconcile | ok | 2 days, 0 updated, 0 close candidates | example row |
| 2026-12-08 07:39 | daily-chain | ok | morning: 6/6 | example row |
