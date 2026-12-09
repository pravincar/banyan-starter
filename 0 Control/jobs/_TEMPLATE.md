---
type: job
job: your-job-name
runner: step <n> of `daily-chain`, or its own scheduled task whose prompt is "Read and follow 0 Control/jobs/your-job-name.md"
schedule: via daily-chain | nightly | weekly | manual
requires: [none]   # connectors or tools this job needs, e.g. [google-calendar], [granola], [shell]
version: 1
---
# Job: <plain-English name>

<Two or three sentences: what this job does, for whom, and why it exists. Name the note or section it produces.>

Improve this job by editing this file (see [[job-refine]]), never the task prompt.

## Hard rules
- Write only to: <exact folders, files or sections this job owns>. Add the same list to the map in `AGENTS.md`.
- Never read a `private_folders` path from `0 Control/Config.md`.
- <Anything the job must never do, e.g. "never send email", "never change a task's status".>

## Steps
1. **Before.** `git status --porcelain -- <paths you will write>`. Keep the list: those files have the owner's own edits.
2. **<Do the work>.** <Numbered, concrete steps. Name exact files, headings and frontmatter keys. Say what to do when a tool is missing.>
3. **Check.** Run `python3 "0 Control/checkers/vault_check.py"` and fix problems only in files you wrote.
4. **Log.** Append `| <YYYY-MM-DD HH:MM> | your-job-name | ok | <counts> | <notes> |` to `0 Control/reports/job-runs.md` (time from the system clock in the Config timezone).
5. **Commit.** Stage exactly the files you wrote (not on the step-1 list) and `job-runs.md`. Commit `<job-name>: <summary>`.

## Failure
Append `| <YYYY-MM-DD HH:MM> | your-job-name | FAILED | - | <exact error> |` to `job-runs.md` and stop.

## Changelog
- v1 (YYYY-MM-DD): first version.
