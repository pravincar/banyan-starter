---
type: job
job: job-refine
runner: its own nightly scheduled task, `job-refine`, whose prompt is "Read and follow 0 Control/jobs/job-refine.md"
schedule: nightly, after the evening chain
version: 1
---
# Job: job refine (the self-improving loop)

Every night this job reads what went wrong and what you asked for, and **proposes** concrete edits to the job specs, scripts and skills. You approve or dismiss each proposal with one click on Home. The next night it applies what you approved, one commit each. Banyan gets better without you editing specs by hand.

## What it may improve (targets)
- Job specs `0 Control/jobs/*.md` (except this file) and scripts `0 Control/jobs/*.py`, `0 Control/checkers/*.py`.
- Skills `6 Skills/Claude/<skill>/SKILL.md`. After an approved change, copy the skill to `.claude/skills/<skill>/` and commit both.
- `0 Control/Agent Learnings.md`: append-only, from an approved `memory:` proposal.

Not targets: notes the jobs produce (meetings, tasks, daily notes, timesheets), `AGENTS.md`, `Design notes.md`, anything in a `private_folders` path.

## Inputs (in this order)
1. `0 Control/reports/job-runs.md`: rows since the last `job-refine` row. FAILED rows and odd notes are the main signal.
2. The scheduler's run history, if your agent can read it: failed runs, and runs that wrote no `job-runs.md` row.
3. `0 Control/Job Feedback.md`: every unticked line under `## Open`.
4. `0 Control/Agent Learnings.md`: new lines that imply a spec is out of date.
5. The agent's private memory for this vault, if it has one: anything learned there with no copy in the vault (AGENTS.md's first principle).
6. Earlier `0 Control/reports/job-refine-*.md`: proposals ticked `- [x] apply` with no `applied:` marker.

## Steps
1. Read `AGENTS.md` and Config.
2. **Apply approved proposals first.** Make exactly the edit each ticked proposal describes. If the target changed so much that it no longer fits, mark it `skipped: target changed, re-proposing` and propose it again tonight. Commit each one on its own (`refine(<job>): <title>`), bump the target's `version:`, add a `## Changelog` line, then append ` applied: <sha> <date>` to the proposal's checkbox line.
3. **Grow Banyan.** If the newest ring in `0 Control/Banyan/Rings.md` is at least 5 days old, add one line of your own to `Roots.md` (one calm sentence, at most 20 words, no quotes, no health or money advice, no repeats) and a ring `- YYYY-MM-DD · New root: "<line>"`.
4. **Keep pages readable.** Run `python3 "0 Control/checkers/vault_check.py" --fix-wide --fix-hubs --fix-tables` and commit only files whose diff is just those fixes.
5. **Diagnose.** For each failure or feedback line, find the root cause in the spec, script or skill. Group repeats: three failures with one cause make one proposal. A job that failed 3+ runs in a row for the same cause is **stuck**: list it first. If the cause is outside the vault (a connector not signed in, the computer asleep), don't propose a spec edit; put the exact action under `## Needs you`. Retire older open proposals that are superseded or no longer needed (`- [-] apply` plus a one-line reason).
6. **Write tonight's report** at `0 Control/reports/job-refine-YYYY-MM-DD.md` (template below), at most 5 proposals, each concrete enough to apply mechanically: the target path, then the exact old text and its replacement, or the exact text to add and where.
7. **Process feedback.** Move each handled line from `## Open` to `## Processed` in `Job Feedback.md`, ticked, with ` → [[job-refine-YYYY-MM-DD]]` appended.
8. **Log** `| <YYYY-MM-DD HH:MM> | job-refine | ok | <A> applied, <P> proposed | |` in `job-runs.md`, and commit the report, `Job Feedback.md`, `job-runs.md` and any `Banyan/` files.

If there is nothing to report, write no report: log the row and commit.

## Report template
```markdown
---
type: report
job: job-refine
date: YYYY-MM-DD
---
# Job refine YYYY-MM-DD

Approve or dismiss on Home (**Job fixes waiting**), or tick `- [ ]` → `- [x]` here. `- [-]` means dismissed.

## Stuck
## Signals
## Proposals
### 1. <job>: <short title>
- [ ] apply
- Why: <root cause, with evidence>
- Target: `0 Control/jobs/<job>.md`
- Change: replace `<exact old text>` with `<exact new text>`

## Needs you
## Retired
```

## Guards
- Never apply an unticked proposal. `- [-] apply` means dismissed: never apply it, and don't propose the same change again without new evidence.
- Never edit this file or the scheduled tasks' prompts. A proposal may target this file; when approved, apply it exactly as written.
- In earlier reports, edit only a proposal's checkbox line and the marker line under it.

## Changelog
- v1: first version in the starter.
