---
name: weekly-timesheet
description: Generate or update the owner's weekly timesheet in the Obsidian vault from daily-note work logs, AI work logs, meeting notes and any hour targets they give. Use when asked to create, draft, refine, summarise or correct a weekly timesheet, or "how many hours did I spend on <client> this week".
---

# Weekly timesheet

Create or refine `1 Log/Timesheets/Wk YYYY-WW.md` (ISO week). The owner's explicit hour targets are the source of truth; everything else is evidence for the descriptions and the split.

## 1. Snapshot first
Commit the current state of the week note (if it exists and has edits) so the owner can roll back. Then edit, and commit the timesheet separately. Never stage unrelated files.

## 2. Find or create the week note
Use the existing note if present. Otherwise create it from `0 Control/Templates/Timesheet.md` so it has `type: timesheet`.

## 3. Gather evidence (for each working day of the week)
- **Logged hours:** the daily note's `## Work log` lines (`CODE: 1.5h – what was done`) and its `hours_by_code` frontmatter.
- **AI work:** `## Claude work log`, `## Codex work log`, `## ChatGPT work log` in the daily note. One line per project per day, no hours.
- **Meetings:** notes in `5 Knowledge/Meetings/` dated that day, with their `project:` links and `duration_min` where known.
- **Tasks closed:** tasks with `status: done` whose `## Updates` mention that day.
- **Codes:** `billing_code` from each project hub; the previous two timesheets for naming and tone.
- If the owner connected a calendar, use it to confirm meetings and spot days off. If a source you expected is unreachable, say which and what may be missing.

## 4. Allocate hours
- If the owner gave totals per code, match them exactly (or "around" if they said so).
- Otherwise: logged hours count as written; meetings count **double** (preparation plus follow-up) unless the owner's notes say otherwise; estimate the rest from the AI work-log lines and closed tasks, conservatively.
- Keep a normal day within the owner's usual range (default 8 to 10 billable hours). Flag, don't invent, a weekday with no evidence.
- A day is unavailable only if the owner says so or the calendar marks them out of office.
- Never bill `Personal` lines.

## 5. Write descriptions
- Past tense, specific, about what the owner personally did: reviewed, drafted, aligned, analysed, documented, shared.
- One or two concrete items per row; split long rows into two short sentences.
- Turn meetings into owner-level work ("Reviewed the risk file with Wrenfield's quality lead and agreed the hazard-list update"). Don't overclaim implementation where the owner reviewed or supervised.
- No filler ("worked on various items"), no invented meetings or deliverables.

## 6. Format

```markdown
## Entries

| Date | Project | Hours | Description |
|---|---|---:|---|

## Summary

| Project | Hours |
|---|---:|
| **Total** | **0** |
```

Also set the frontmatter: `week: YYYY-WW`, `total_h`, `by_code: {CODE: hours}`, `status: draft`.

## 7. Validate
Re-read the note. Row totals equal the summary; the summary equals any targets; each day is in range; every code exists as a hub `billing_code` or in earlier timesheets. Then commit only the week note.
