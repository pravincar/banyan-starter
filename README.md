# Banyan 🌳: a chief of staff you grow yourself

Banyan is an Obsidian vault of plain Markdown files, plus a set of AI jobs that run on your own computer on a schedule. Every morning and evening it:

- 🎙️ files your meetings (Granola, Google Meet's Gemini notes, or any transcript file you drop in a folder)
- ✅ turns what people committed to into tasks: yours, and the ones you're waiting on
- 🔁 updates existing tasks instead of duplicating them, and flags the ones that look done
- ☀️ writes a ranked brief at the top of today's note
- ⏱️ logs what you did with Claude (and Codex/ChatGPT) per client, which becomes your **weekly timesheet**
- 🔧 every night, proposes fixes to its own job specs; you tick the ones you want

It was built by a consultant for their own work and shared as a starter (see [Credits](#credits)). The vault you are looking at is filled with **made-up example data** (a consultant called Sam, two fictional clients) so you can see every piece working before you add your own.

**Why "Banyan"?** The name is a tribute to the great banyan trees on the IIT Madras campus in Chennai. A banyan never stops growing: it drops aerial roots from its branches, and the ones that reach the ground thicken into new trunks, until one tree shelters a whole grove. This vault is meant to grow the same way, a little at a time, each improvement becoming something the next one can stand on.

> **The fastest way in:** open this folder in Claude Code (or Codex, or any agent that can read files) and say:
> *"Read AGENTS.md and README.md, then interview me about my clients, my meeting tools and my day, and adapt this vault to me."*
> Everything here is written as plain-English specs precisely so an AI can read it and customise it.

---

## Two rules that make it work

1. **The vault is the memory.** Every lesson, preference and rule lives in a file here, never only in one AI's private memory. Switch from Claude to Codex tomorrow and nothing is lost: the new agent reads `AGENTS.md` and carries on.
2. **AI proposes, you approve.** Scripts rank your tasks (no AI in the ranking). AI extracts tasks and suggests closures, and every new task lands in a **To review** pile until you accept it. Nothing is ever sent on your behalf.

---

## Common questions

### How do AI sessions become timesheets?

This is the feature that pays for the rest. Three layers:

1. **Work log lines, written for you.** The [`ai-work-log`](0%20Control/jobs/ai-work-log.md) job reads your Claude Code sessions (`~/.claude/projects/*.jsonl`), your claude.ai/Desktop chats (if your agent has the past-chats tools), and Codex/ChatGPT history (if available). It writes one timesheet-style line per project per day into your daily note. See [`1 Log/Daily/2026-12-04`](1%20Log/Daily/2026-12-04.md):
   ```
   ## Claude work log
   - TML: Outlined the pilot readiness plan's sections ... and drafted the data-flow section.
   - WFD: Built the threat model skeleton (assets, trust boundaries, STRIDE table headers) ...
   ```
   It matches chats to clients using each project's `aliases` and the people notes, so "Meera's hazard list" lands on Wrenfield's code.
2. **Your own hours, one tap.** Home's **Log time** button adds `WFD: 2 h – what you did` under `## Work log`. Home sums them per client for the week.
3. **The weekly draft.** Ask your agent to "draft last week's timesheet" (the [`weekly-timesheet`](6%20Skills/Claude/weekly-timesheet/SKILL.md) skill). It reads the week's work logs, hours and meetings, counts meetings double for prep and follow-up, and writes a table like [`Wk 2026-49`](1%20Log/Timesheets/Wk%202026-49.md). Give it totals ("WFD 20, TML 19") and it fits the rows to them.

You review; it never finalises. Most weeks the descriptions need a word or two changed and that's it.

### Why not just keep transcripts in each project folder and ask the AI for the to-dos?

That works, and Banyan supports the same habit: drop any transcript file into [`2 Inbox/Transcripts/`](2%20Inbox/Transcripts/README.md) and the next run files it (see the [Tamarind example](5%20Knowledge/Meetings/2026-12-03%201600%20Tamarind%20weekly%20engineering%20review.md), which came from a recorder-app export). Three differences:

- **Meetings link to projects; they don't live inside them.** A meeting note says `project: [[WFD]]` in its frontmatter, so one meeting can belong to two projects, and every project and person page lists its meetings automatically.
- **It runs without you asking.** "Look at yesterday's meetings" happens at 07:30 whether you remember or not.
- **It remembers what already exists.** Before creating a task it checks your open tasks, so a meeting that discusses an existing task adds a dated update to it (and flags it if it sounds finished) instead of creating a duplicate. See [this task](3%20Tasks/2026-11-30%20Confirm%20the%20SBOM%20format%20with%20Ravi.md).

Triage reads the meeting **summary**, not the raw transcript: summaries are cleaner, cheaper, and the notetaker has already done the "what was decided" pass. Transcripts sit in `5 Knowledge/Transcripts/` for when you ask. If you want triage to check the transcript when a summary is unclear about an owner, change rule 5 in `AGENTS.md` and step 3 of `meeting-triage.md`.

### How do you get good tasks out of meetings?

Two things helped far more than a better prompt:

**1. Give the AI context, not just the transcript.** Every person, company and project you meet has its own short note: who they are, their role, the nicknames and misspellings your notetaker uses (`aliases`), what the project's deliverables are actually called. Before triage reads a meeting, it loads those notes ([`meeting-triage`](0%20Control/jobs/meeting-triage.md), step 2b). Here is what that looks like on the example data. Compare the raw summary of the [Wrenfield meeting](5%20Knowledge/Meetings/2026-12-07%201100%20Wrenfield%20risk%20file%20review.md) with the tasks triage is designed to produce from it (the example tasks were written by hand to show the target; run triage on a fresh copy to see your agent do it):

| The summary said | The task says | Because |
|---|---|---|
| "Mira from Renfield will send…" | waiting on **Meera Kulkarni** | `Mira` is an alias on [her note](5%20Knowledge/People/Meera%20Kulkarni.md), `Renfield` on the [org note](5%20Knowledge/Orgs/Wrenfield%20Diagnostics.md) |
| "Sam to draft section 3" | **Draft section 3 of the Wrenfield threat model** | the [WFD hub](4%20Projects/WFD/WFD.md) says section 3 is the threat model |
| "Ravi confirmed CycloneDX" | an update on an *existing* task, flagged **possibly done** | triage checked open tasks first |
| "Think about pen testing vendors" | *(no task)* | no commitment, no deliverable |

The more you write down about people and projects, the better every job gets.

**2. Say the actions out loud at the end of the call.** "So: I'll draft section 3 by Friday, Meera sends the hazard list Wednesday." Notetakers catch a spoken recap far better than commitments scattered through 45 minutes.

Plus the plumbing: every extracted task waits in **To review** (one click to accept or drop), your actions and other people's are kept apart (`open` vs `waiting`), and vague intentions are skipped.

---

## What's in the box

| Folder | What lives there |
|---|---|
| `0 Control/` | [Home](0%20Control/Home.md) (the dashboard), [Config](0%20Control/Config.md), [jobs](0%20Control/jobs/) (specs and scripts), templates, the checker, reports |
| `1 Log/` | daily notes, weekly timesheets |
| `2 Inbox/` | raw captures; `Transcripts/` is the drop folder |
| `3 Tasks/` | one note per real task |
| `4 Projects/` | one hub per client or project, with `billing_code`, `aliases`, `priority_weight` |
| `5 Knowledge/` | People, Orgs, Meetings, Transcripts, Decisions, Letters |
| `6 Skills/` | reusable AI skills (copied into `.claude/skills/`) and human playbooks |
| `7 Personal/` | yours only; private subfolders are git-ignored and off-limits to every job |

**The jobs** (all in `0 Control/jobs/`):

| Job | When | Does |
|---|---|---|
| `daily-chain` | morning and evening | runs the six steps below, in order |
| `git-sync` | step 1 | pulls, checks nothing private leaves, pushes |
| `meeting-import` | step 2 | files meetings from Granola, Gemini notes, the drop folder |
| `meeting-triage` | step 3 | context-aware task extraction, updates and close flags |
| `morning-brief` | step 4 | rules-only ranking; writes `## Today` |
| `ai-work-log` | step 5 | per-project lines from your AI sessions |
| `task-reconcile` | step 6 | flags tasks your work logs say are done |
| `weekly-timesheet` | on request | drafts the week's timesheet |
| `job-refine` | nightly | proposes fixes to all of the above |

And a small joy: the **banyan tree** on Home grows a new aerial root every time the system improves itself, every fourth root lands and becomes a pillar, and each daily note carries a one-line proverb.

---

## Setup (about 30 minutes)

1. **Get it.** Clone or download this repo. Open the folder as a vault in [Obsidian](https://obsidian.md).
2. **Plugins.** Settings → Community plugins → turn on, then install and enable: **Dataview** (enable JavaScript queries), **Meta Bind**, **QuickAdd**, **Homepage**. Settings → Appearance → CSS snippets: enable `wide`, `banyan`, `chartroom`. Home opens on start.
3. **An agent that can run on a schedule.** Any of: the Claude desktop app (scheduled tasks), Claude Code, or Codex. It needs to read and write files in this folder and run `python3`.
4. **Connect a meeting source** in your agent, if you have one: Granola (MCP connector) or Google Drive (for Gemini notes). No connector? Use the drop folder.
5. **Schedule two tasks:**
   - `daily-chain`, at your two `chain_times`, prompt: *Read and follow `0 Control/jobs/daily-chain.md`.*
   - `job-refine`, nightly after the evening chain, prompt: *Read and follow `0 Control/jobs/job-refine.md`.*
6. **Expect a red banner at first.** Home's chain-status panel says "no run since the … slot" and the weekly hours panel is empty until `daily-chain` has run on your machine. The example rows are from December 2026.
7. **Optional:** make the folder a private GitHub repo so `git-sync` backs it up. Check `.gitignore` first.

Python 3.9+ is the only dependency for the scripts.

## Make it yours

1. **Config.** Set `owner`, `timezone`, `chain_times`, `planted` in [`0 Control/Config.md`](0%20Control/Config.md).
2. **Delete the examples:** the notes marked *Example* in `3 Tasks/`, `4 Projects/WFD` and `TML`, `5 Knowledge/` (People, Orgs, Meetings, Transcripts), `1 Log/Daily/`, `1 Log/Timesheets/`, and the example rows in `0 Control/reports/job-runs.md`. Keep `4 Projects/Banyan`.
3. **Add your projects:** one folder per client in `4 Projects/` with a hub note of the same name (use the Project template). Give it a `billing_code`, every nickname people use in `aliases`, and three plain lines on what the work is and what the deliverables are called.
4. **Add the people you meet most** in `5 Knowledge/People/` (Person template), with the misspellings your notetaker produces in `aliases`.
5. **Write your North Star**: what matters this quarter, in one screen.
6. **Run the chain once by hand** and watch `0 Control/reports/job-runs.md`.

Or skip all of that and let your agent interview you (see the top of this page).

---

## Build on it, ask for things

- **What's next:** [ROADMAP.md](ROADMAP.md), including multi-calendar pull and a "today's schedule" panel on Home.
- **Ask for a job or report a broken one:** open a GitHub issue (there are templates).
- **Add your own job:** [CONTRIBUTING.md](CONTRIBUTING.md) explains the anatomy of a job and how to send it back.
- **Pull later updates without conflicts:** your settings live in `Config.md`, and jobs read them from there, so new versions of `0 Control/jobs/` drop in cleanly.

## Credits

- **Bikki Sha**: the initial concept of an AI-maintained Obsidian vault.
- **Pravin Carvalho**: enhanced it into its current form (the jobs, the self-improving loop, context-aware triage, AI timesheets and the Banyan dashboard).

## Licence

MIT. See [LICENSE](LICENSE).
