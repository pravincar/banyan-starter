---
type: job
job: daily-chain
runner: one scheduled task, `daily-chain`, whose prompt is "Read and follow 0 Control/jobs/daily-chain.md"
schedule: the `chain_times` in 0 Control/Config.md, every day
version: 1
---
# Job: daily chain

Runs the daily jobs **one after another, in a fixed order**, in a single session, at each of the `chain_times` in [[Config]] (by default morning and evening). One task instead of many, because separate tasks all fire at once when the computer wakes, in no order, and race for git.

If the computer is asleep at a slot, the scheduler runs it when it next wakes. Running it twice in a day is safe: every step is idempotent.

Improve the chain by editing this file or the step specs (see [[job-refine]]), never the task prompt.

## Context
- Work from the vault root. Read `AGENTS.md` and `0 Control/Config.md` first and obey them.
- **Morning run** = a run that started before 14:00 in the Config `timezone`; **evening run** = 14:00 or later. Use the run's own start time (the scheduler's run record if you can read it, otherwise the current time).

## Steps (in this order)
For each step, read its spec and follow it in full: its hard rules, its own `job-runs.md` row and its own commit. Finish a step completely before starting the next.

1. **Git sync**: [[git-sync]]. Pulls and pushes, so every later step starts from the latest notes.
2. **Meeting import**: [[meeting-import]]. Files new meetings from Granola, Gemini notes and the `2 Inbox/Transcripts/` drop folder.
3. **Meeting triage**: [[meeting-triage]]. Reads each new meeting with its people and project notes, and turns commitments into review tasks or updates to existing tasks.
4. **Morning brief**: [[morning-brief]]. Ranks tasks and rewrites `## Today` in today's daily note. The evening run refreshes it.
5. **AI work log**: [[ai-work-log]]. Logs what you did with Claude (and Codex/ChatGPT where available) per project, up to now.
6. **Task reconcile**: [[task-reconcile]]. Reads the work logs and flags tasks the evidence says are finished, then re-runs the brief so **Candidates to close** is current.

Want another step, such as a calendar pull? See `CONTRIBUTING.md`: write its spec, add it here, add its name to `STEPS` in `0 Control/Banyan/views/chain-status.js`, and add its row to the map in `AGENTS.md`.

## Chain overrides (these win over the step specs)
- **One step failing does not stop the chain.** Where a step's spec says "stop", stop that step only: write its FAILED row, then go on. Exception: if step 1 finds merge conflicts or `git status` cannot run, stop the whole chain.
- **Only step 1 pushes.** Other steps commit locally; their commits reach the remote at the start of the next run.
- **Unavailable tool** (for example the Granola connector is not connected): that step logs FAILED with the reason and the chain moves on.
- **Timestamps.** Every `<YYYY-MM-DD HH:MM>` in a `job-runs.md` row comes from running `TZ=<Config timezone> date '+%Y-%m-%d %H:%M'` right before writing the row. Never estimate.
- **Notifications.** No per-step notifications. At the end, send one (if your scheduler supports push notifications): `Banyan (<morning|evening>): <n> ok, <n> failed · <n> today, <n> to review`. Name failed steps.

## Log
After the last step, append `| <YYYY-MM-DD HH:MM> | daily-chain | <ok|partial|FAILED> | <morning|evening>: <steps ok>/<steps run> | <failed steps, anything odd> |` to `0 Control/reports/job-runs.md`. Commit it with `jobs: daily-chain log`.

## Changelog
- v1: first version in the starter. Order: git sync → meeting import → meeting triage → morning brief → AI work log → task reconcile.
