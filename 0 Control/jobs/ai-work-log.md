---
type: job
job: ai-work-log
runner: step 5 of `daily-chain`
schedule: via daily-chain
version: 1
---
# Job: AI work log

Step 5 of [[daily-chain]]. Runs the `ai-work-log` skill unattended: it reads what you did with Claude (and Codex or ChatGPT, where the tools allow) and writes **one timesheet-style line per project per day** into the daily note, under `## Claude work log` (or `## Codex work log`, `## ChatGPT work log`).

This is the raw material for timesheets. [[weekly-timesheet]] turns a week of these lines, your meetings and your `## Work log` hours into a billable table.

It covers the 7 days ending today. Today is written as a *partial* block and replaced by later runs; the first run after the day ends makes it final.

## Unattended overrides (these win over the skill)
- Nobody is watching. Never ask a question or wait for confirmation. Never do a "redo".
- **History sources.** Use Claude Code transcripts (`~/.claude/projects/*/*.jsonl`) always. Use the past-chats tools (`recent_chats`, `conversation_search`) if your agent has them. Use the Codex/ChatGPT history tools if they exist. There is no "ask the owner" source here.
- **No source for a day:** leave that day untouched. Never write "No activity" for a day you could not check. Say which sources were available in the log notes.
- **Never read** chats or sessions whose project path or title points into a `private_folders` path from Config, and never log them.
- **Daily notes only.** Write only under the work-log headings in `1 Log/Daily/`. Never touch other sections.

## Steps
1. **Before.** `git status --porcelain -- "1 Log/Daily"`. Keep the list: those daily notes have the owner's edits.
2. Follow `6 Skills/Claude/ai-work-log/SKILL.md` for the default range.
3. **Log.** Append `| <YYYY-MM-DD HH:MM> | ai-work-log | ok | <n> days logged | sources: <list>; <notes> |` to `job-runs.md`, and a row to `token-usage.md`.
4. **Commit.** Stage the daily notes you changed that were not on the step-1 list, plus `job-runs.md` and `token-usage.md`. Commit `worklog: AI work for <dates>` (add `(today partial)` when today was written).

## Failure
Append `| <YYYY-MM-DD HH:MM> | ai-work-log | FAILED | - | <exact error> |` to `job-runs.md` and stop.

## Changelog
- v1: first version in the starter.
