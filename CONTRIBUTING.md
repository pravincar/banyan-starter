# Building on Banyan

Banyan grows by adding **jobs**. A job is a plain-English spec that any agent (Claude, Codex, whatever comes next) can read and follow. This page explains how to add one, how to ask for one, and how to send yours back.

## Anatomy of a job

| Piece | Where | Required |
|---|---|---|
| **Spec**: what it reads, what it may write, the steps, its log row, a changelog | `0 Control/jobs/<job>.md` (start from [`_TEMPLATE.md`](0%20Control/jobs/_TEMPLATE.md)) | yes |
| **Script**: for anything rule-based (sorting, scoring, file moves); no AI needed | `0 Control/jobs/<job>.py` | if useful |
| **Skill**: when the same workflow is also useful on request ("draft my timesheet") | `6 Skills/Claude/<skill>/SKILL.md`, copied to `.claude/skills/` | if useful |
| **State**: what it has already processed, so re-runs are safe | `0 Control/connectors/<job>/state.json` | if it ingests |
| **A place to run**: a step in [`daily-chain`](0%20Control/jobs/daily-chain.md), or its own scheduled task whose prompt is "Read and follow `0 Control/jobs/<job>.md`" | | yes |
| **Ownership**: a row in the map in [`AGENTS.md`](AGENTS.md) saying which folders or sections it writes | | yes |
| **Dashboard**: add its name to `STEPS` in `0 Control/Banyan/views/chain-status.js` if it is a chain step | | if in chain |

## Rules every job follows
1. **Own your output.** Write only to the folders, files or headings your spec names. Append; never rewrite other people's notes.
2. **Be idempotent.** Running twice must not duplicate anything. Keep a state file, or check what already exists.
3. **Log every run** as one row in `0 Control/reports/job-runs.md`, with the time from the system clock in the Config timezone. That row is how `job-refine` finds your failures.
4. **Propose, don't decide.** Tasks go to review; closures are flagged, not made; nothing is sent on the owner's behalf.
5. **Respect `private_folders`** from Config. Never read them.
6. **Read settings from `0 Control/Config.md`**, never hardcode a name, timezone or path. That is what lets others pull your job without editing it.
7. **Commit only what you wrote.** Never `git add -A`; the owner's own edits are in the working tree.

## Asking for a job
Open a GitHub issue with the **Job request** template: what you want to see each morning, which tools you use, and what the job may and may not touch. The clearer the "what done looks like", the faster it gets built, by a human or by an agent.

## Sending a job back
1. Fork, add your job following the anatomy above, and run it against the example data until `vault_check.py` is clean and the `job-runs.md` row looks right.
2. If your job needs example data to make sense, add notes marked *Example* in the body.
3. Open a pull request: what it does, what it needs connected, a sample of its output. Or just open a **Show your job** issue with a link to your spec, if you'd rather not do a PR.

## Updating your own vault from this repo
Your settings live in `Config.md`, your data lives outside `0 Control/jobs/`, and the jobs read settings at run time. So pulling a newer `0 Control/jobs/` folder is usually conflict-free. If you changed a spec yourself, keep your change in its `## Changelog` so you (or your agent) can re-apply it after an update.
