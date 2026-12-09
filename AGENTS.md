# AGENTS.md

Instructions for any AI agent (Claude, Claude Code, Codex, scheduled runs) working in this vault. The owner's name, timezone and schedule are in `0 Control/Config.md`; "the owner" below means that person. Keep this file short; read linked notes only when the task needs them.

## First principle: the vault is the memory
Everything an agent learns lives in this vault, never only in one agent's private memory (Claude memory files, ChatGPT memory, a chat transcript). The test: if the owner wiped their AI setup or moved to a new tool, a fresh agent that reads this file and follows its links must work just as well.

When you learn something, file it before you finish, in the place that fits it:

| What you learned | Where it goes |
|---|---|
| A rule every agent must follow | `AGENTS.md` → Rules (keep it short) |
| A gotcha, tool quirk or the owner's working preference | `0 Control/Agent Learnings.md`, one dated line |
| A workflow done the same way 3+ times | a skill in `6 Skills/Claude/` (copied to `.claude/skills/`), or a playbook in `6 Skills/Playbooks/` |
| How a scheduled job should behave | its spec, `0 Control/jobs/<job>.md` |
| A mistake a script can catch | `0 Control/checkers/vault_check.py`, so it cannot recur |
| A note's shape or layout | the template in `0 Control/Templates/` |
| A structural decision | `0 Control/Design notes.md` or `Decision Log.md` |
| Something to do or decide | a task in `3 Tasks/`, or `0 Control/Job Feedback.md` for job fixes |
| A fact about a person, company or project | their note in `5 Knowledge/People`, `Orgs` or the project hub |

Write it so a stranger could act on it: what to do, why, and where it applies.

## Read on demand
- [[0 Control/Config]]: owner, timezone, chain times, private folders.
- [[0 Control/Design notes]]: every structural decision and its reason. Read before changing structure.
- [[0 Control/North Star]]: what is active right now.
- [[0 Control/Agent Learnings]]: lessons from earlier runs.

## Map

| Deck | Holds | Writers |
|---|---|---|
| `0 Control/` | config, Home, design notes, templates, `jobs/` (job specs and scripts), checkers, connectors (state), reports, Job Feedback | the owner; each job writes its own `connectors/<job>/state.json` and one row per run in `reports/job-runs.md`; `job-refine` applies only proposals the owner ticked and may grow `Banyan/Roots.md` and `Rings.md` |
| `1 Log/` | `Daily/YYYY-MM-DD`, `Weekly/`, `Timesheets/Wk YYYY-WW` | `morning-brief` (the `## Today` section), `ai-work-log` (the AI work log sections), `weekly-timesheet` (draft week notes), the owner |
| `2 Inbox/` | raw captures; `Transcripts/` is the drop folder for any transcript file | the owner, ingest jobs |
| `3 Tasks/` | one note per real task (`type: task`) | `meeting-triage` (new tasks, `## Updates`, `close_candidate`), `task-reconcile` (`## Updates`, `close_candidate`), the owner |
| `4 Projects/**/<Name>/<Name>.md` | project hubs with `billing_code`, `aliases`, `priority_weight`; a hub is the note named after its folder, at any depth | the owner |
| `5 Knowledge/` | People, Orgs, Meetings, Transcripts, Decisions, Letters, Atomic | `meeting-import` (Meetings, Transcripts), the owner |
| `6 Skills/` | `Claude/` skill sources, `Playbooks/` | the owner |
| `7 Personal/` | anything private | the owner only |
| `8 Attachments/`, `9 Archive/` | pasted files; retired notes | the owner |

When you add a job, add its row here (see `CONTRIBUTING.md`).

## Jobs
Jobs run on the owner's computer as scheduled tasks (Claude desktop, Claude Code or Codex). The daily jobs run in order inside one task, `daily-chain` (spec `0 Control/jobs/daily-chain.md`), at the `chain_times` in Config; only `job-refine` runs on its own, nightly. Each task's prompt only says "read and follow `0 Control/jobs/<job>.md`"; improve a job by editing its spec, never the task prompt. Every job appends a row to `0 Control/reports/job-runs.md`. The owner's feedback goes in `0 Control/Job Feedback.md`; `job-refine` turns failures and feedback into proposals the owner ticks.

## Rules
1. **Never read anything in a folder listed under `private_folders` in Config.** They are git-ignored and must stay off GitHub and out of model context.
2. Write only into the folders your job owns (table above). Never bulk-edit existing notes; create new notes or append under your own heading.
3. Every note has frontmatter with `type`. Use the templates in `0 Control/Templates/`. Every template, and every note with a table or a dataview/base block, also has `cssclasses: [wide]`. Put a blank line before every table. `vault_check.py --fix-wide --fix-tables` repairs both.
4. Projects are matched by the `aliases` in hub frontmatter. People are matched by the `aliases` in their person note. Never hardcode client or people lists in scripts.
5. Meeting transcripts live in `5 Knowledge/Transcripts/`. Read the meeting summary first and open a transcript only if the owner asks.
6. Rules rank tasks; AI extracts and proposes. The owner approves on Home. Jobs never change a task's `status` and never send anything on the owner's behalf.
7. Prefer the smallest model that does the job well for extraction.
8. Before committing, stage only the paths you wrote. Never `git add -A`, stash, reset or checkout: the working tree holds the owner's own edits.

## Banyan
The vault is called Banyan and is meant to grow quietly. See `0 Control/Banyan/Rings.md` for how. When you finish a maintenance task and the newest ring is 5+ days old, you may add one line to `Roots.md` (your own words, one sentence) and a ring `- YYYY-MM-DD · <what grew>` to `Rings.md`.

## Git
- Work on `main` in small, focused commits. Use a branch only for big restructures, and merge it once the owner approves.
- Only `git-sync` pushes from scheduled jobs; it runs first in the chain.
