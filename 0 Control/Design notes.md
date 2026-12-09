---
type: control
cssclasses:
  - wide
---
# Design notes

Structural decisions and why they were made. Read before changing structure; add a line when you make a new decision.

## Foundations

| Decision | Choice | Why |
|---|---|---|
| Format | Plain Markdown in Obsidian, frontmatter for structure | Any agent can read and write it; nothing is locked in an app. |
| Layout | Numbered decks `0`–`9` | Stable order in every file browser; agents learn one map (`AGENTS.md`). |
| Snapshots | Git, local first; a private remote is optional | Every job commit can be rolled back. If the vault sits in Google Drive or iCloud, keep `.git` outside it (`git --git-dir=... --work-tree=.`): sync tools and git fight over the index. |
| Private notes | `private_folders` in Config, git-ignored, never read by a job | Health, money and family notes never reach a model or a server. |
| Settings | One `Config.md` read by every job, script and view | Forks can pull new job versions without merge conflicts. |

## Tasks
- One note per real task in `3 Tasks/`, identified by `type: task`. Quick to-dos can stay as checkboxes in the daily note.
- Your actions are `status: open`; other people's are `status: waiting` with `waiting_on`. Why: chasing others is a different job from doing.
- New tasks from meetings arrive with `review: true` and stay out of the ranking until you accept them. Why: one bad extraction should cost a click, not your trust.
- Jobs never change `status`. They append dated bullets under `## Updates` and set `close_candidate` when evidence says a task is finished; you close it on Home.
- **Score (rules, no AI):** due proximity × project `priority_weight` × `importance` + an age bonus; `priority: urgent` adds 10. Why rules: a ranking you can predict is a ranking you trust.
- Upkeep for the vault itself lives under a hub with `kind: maintenance` and never appears on the daily note.

## Meetings and context
- Meeting notes link projects and people in frontmatter rather than living in project folders, so a meeting can belong to two projects and every hub and person page lists its meetings automatically.
- Triage reads the summary, plus the people, org and project notes for that meeting, not the raw transcript. Why: summaries are cleaner and cheaper, and the context notes fix names and vague nouns better than more transcript does.

## Time and timesheets
- Evidence: hand-logged `## Work log` lines, AI work-log lines, meetings, closed tasks.
- Default hours rule: meetings count double (preparation plus follow-up); the model estimates the rest; you adjust. Your stated totals always win.

## Automation
- One `daily-chain` task runs the jobs in a fixed order, morning and evening. Why: separate tasks fired together when the computer woke and raced for git.
- Every job logs one row per run; the nightly `job-refine` turns failures and your feedback into proposals you approve on Home.
- Only `git-sync` pushes.
