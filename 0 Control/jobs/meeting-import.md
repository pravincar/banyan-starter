---
type: job
job: meeting-import
runner: step 2 of `daily-chain`
schedule: via daily-chain
version: 1
---
# Job: meeting import

Step 2 of [[daily-chain]]. Files new meetings into `5 Knowledge/Meetings/`, one note per meeting, from up to three sources. Use whichever you have; a missing source is skipped, not a failure.

| Source | Needs | What it files |
|---|---|---|
| **A. Granola** | the Granola connector (MCP) in your agent | Granola's AI summary and your private notes |
| **B. Gemini notes** | a Google Drive connector | Google Meet "Notes by Gemini" docs |
| **C. Drop folder** | nothing | any transcript file you drop into `2 Inbox/Transcripts/`: exports from Muesli, Otter, Zoom, Teams, Fireflies, a phone recorder, or a pasted text file |

Every meeting note links its **project** (by hub aliases) and its **attendees** (by person-note aliases). That linking is what lets [[meeting-triage]] read the right context later, and what makes each person and project page list its meetings automatically.

## Hard rules
- Write only to `5 Knowledge/Meetings/`, `5 Knowledge/Transcripts/`, `7 Personal/Private/` (private meetings), `0 Control/connectors/{granola,gemini,drop}/state.json`, and one row each in `reports/job-runs.md` and `reports/token-usage.md`.
- Never edit or delete an existing meeting note. Never create tasks (that is triage's job).
- **Private check.** Health, money, family-private or purely social meetings with no work content go to `7 Personal/Private/` instead, are recorded in the source's `excluded_source_ids` with a one-line reason, and are never read again by any job. When in doubt, treat it as private.

## Note format
File name: `YYYY-MM-DD HHMM <Title>.md` (start time in the Config timezone, 24-hour; replace `: / \ ? * " < > |` in the title). Use `0 Control/Templates/Meeting.md`. Frontmatter:

```yaml
---
type: meeting
cssclasses:
  - wide
date: YYYY-MM-DD
start: "HH:MM"
duration_min:
project:
  - "[[HUB]]"
attendees:
  - "[[Person Note Name]]"
source: granola | gemini | drop
source_id: <id from the source, or the dropped file name>
transcript: "[[<transcript note name>]]"   # empty when there is none
---
```

- **project:** read `aliases:` from every project hub (a note named after its folder, at any depth under `4 Projects/`). A meeting belongs to a project when an alias appears in its title, summary, or the source's folder names. Match whole words; short all-caps codes match case-sensitively. Link the hub by its folder name. A meeting may belong to two projects. Do not guess beyond aliases.
- **attendees:** for each participant other than the owner, look for a person note in `5 Knowledge/People/` whose name or `aliases` match. Link it if found; otherwise write the name as plain text. Never create person notes here.

## Steps
1. **Granola (A).** Find the Granola tools (`search_meetings`, `get_meetings`; their names have a server prefix). Read `connectors/granola/state.json`. Search from `last_meeting_at` minus 2 days. Skip meetings already filed (by `source_id` or by note name), meetings in the future, and meetings updated in the last 20 minutes (still running). Fetch in batches of 5. Write each meeting with Granola's summary verbatim under `## Summary` (private notes first, under `## Private notes`). If the summary is empty and the meeting is under 48 hours old, defer it to the next run. Update `ingested_source_ids` and `last_meeting_at`.
2. **Gemini (B).** Search Drive for Google Docs titled like "Notes by Gemini" modified since `connectors/gemini/state.json` → `last_run`. Read each doc. If a Granola note for the same meeting exists (same date, start within 15 minutes, similar title), still file the Gemini note but add `duplicate_of: "[[<Granola note>]]"`: Gemini's named owners are often better, and triage reads the pair once. Update state.
3. **Drop folder (C).** For each file in `2 Inbox/Transcripts/` (`.md`, `.txt`, `.vtt`, `.srt`, `.docx`; skip `README.md`):
   - Move it to `5 Knowledge/Transcripts/<date> <HHMM> <Title> – transcript.md` (convert to Markdown; add `type: transcript` frontmatter). Take date, time and title from the file's content or name; if there is no time, use `0000`.
   - Write a meeting note that summarises it: `## Summary` (what was discussed, in short bullets), `## Decisions`, and `## Action items` written as `- **Owner**: action (by <date> if stated)`. Use the people and project notes (see triage step 2b) to spell names right. Quote nothing you cannot find in the transcript.
   - Record the file name in `connectors/drop/state.json` → `ingested_source_ids`.
4. **Check.** Run `python3 "0 Control/checkers/vault_check.py"` and confirm no problem in a note you wrote.
5. **Log.** Append `| <YYYY-MM-DD HH:MM> | meeting-import | <ok|PARTIAL|FAILED> | granola <n> filed/<p> private; gemini <n> (<t> twins); drop <n> | <notes> |`. PARTIAL when one source failed; FAILED when all available sources failed. If a model read any meeting, add a row to `token-usage.md`.
6. **Commit.** Stage exactly the new meeting and transcript files, the moved drop files, the state files, `job-runs.md` and `token-usage.md`. Commit `ingest: meetings, <g> Granola, <m> Gemini, <d> dropped`.

## Changelog
- v1: first version in the starter. Merges the original's Granola and Gemini procedures, and adds the drop folder (C) so any transcript tool works.
