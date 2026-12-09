---
type: job
job: meeting-triage
runner: step 3 of `daily-chain`
schedule: via daily-chain
version: 5
---
# Job: meeting-action triage (local)

Turns action items in newly filed meeting notes into task notes in `3 Tasks/`. The owner's own actions become `status: open`. Other people's actions become `status: waiting` with `waiting_on`. Every task is created with `review: true`, so it shows under **To review** on Home and stays out of the morning ranking until the owner approves it by deleting the `review` line (or sets `status: dropped`). It also keeps existing open tasks current: when a new meeting discusses one, it appends a dated update to that task instead of creating a duplicate, and flags the task with `close_candidate` when the meeting says the work is finished (the owner closes or dismisses it from **Candidates to close** on Home). [[task-reconcile]] does the same from daily-note work logs. It runs right after `meeting-import` in [[daily-chain]], morning and evening.

The scheduled task's prompt only says "read and follow this file". Improve the job by editing this file (see `0 Control/jobs/job-refine.md`), never the task prompt.

## Context
- Work from the vault root. Read `AGENTS.md` and `0 Control/Config.md` first and obey them. The owner is Config's `owner`.
- State: `0 Control/connectors/triage/state.json` (`floor_date`, `triaged_source_ids`, `last_run`).

## Hard rules
- Read `5 Knowledge/Meetings/`, plus, for context only (step 2b): `5 Knowledge/People/`, `5 Knowledge/Orgs/` and project hubs under `4 Projects/` (a hub is the note named after its folder). Never read a `private_folders` path from Config. Never open transcripts (see the README for why, and for how to turn that on).
- Context helps you read the meeting; it is never a source of tasks. Every task must come from something the meeting note says.
- Write only: new files in `3 Tasks/`, the `## Updates` section and `close_candidate` property of existing open or waiting tasks (step 4b), `state.json`, a row in `0 Control/reports/job-runs.md` and in `0 Control/reports/token-usage.md`, and one line in `0 Control/Agent Learnings.md` if you learn something new.
- Never edit a meeting note. In an existing task, only append bullets under its `## Updates` heading (create the heading at the end of the note if missing; treat an older `## Meeting updates` heading as the same section) and set `close_candidate` as step 4b says. Never change any other frontmatter, the title, checkbox or other sections, and never touch tasks with `status: done` or `dropped`. Never `git add -A`, stash, rebase, reset or checkout.
- Use a small model's judgement level: extract what the summary says. Do not invent owners, dates or tasks.

## Steps
1. **Select meetings.** List `5 Knowledge/Meetings/*.md` with frontmatter `date` after `floor_date`, and whose `source_id` is not in `triaged_source_ids`.  Skip notes whose summary is empty. If none are left, log `ok | 0 meetings` and go to step 6.
2. **Dedupe.** Collect the `source:` wikilinks of existing `3 Tasks/*.md`. If a meeting already has tasks linked to it, add its id to the triaged list and skip it.
   - **Gemini twins.** A `source: gemini` note with `duplicate_of: "[[X]]"` and the Granola note `X` are the same meeting. Triage the pair once:
     - Extract from the **Gemini** note's `## Next steps`. Its `**Owner**` labels name people correctly, and Granola's often don't.
     - Set the tasks' `source:` to the Gemini note.
     - Add both `source_id`s to the triaged list.
     - If either note of the pair already has tasks, skip the pair.
2b. **Load context.** For each meeting left after step 2, build a short context pack before reading its actions:
   - **Projects.** For each entry in the meeting's `project:` list, read the hub's frontmatter (`aliases`, `client`, `status`) and its prose (skip dataview and base blocks). Also list the titles of that project's `open` and `waiting` tasks in `3 Tasks/` (you need them again in step 4a).
   - **People.** For each `attendees:` entry and each `[[Person]]` linked in the meeting body, read that note in `5 Knowledge/People/`: frontmatter (`aliases`, `org`, `role`, `groups`) and the first paragraph. Read the person's `org` note in `5 Knowledge/Orgs/` the same way.
   - **Budget.** Keep the pack under about 3,000 words per meeting. If it is larger, keep frontmatter only for people and orgs, and drop hub prose before task titles.
   - **Missing notes.** If a linked person, org or hub has no note, carry on without it and count it for the log. Never create or edit context notes.
3. **Extract.** For each meeting, read its action items or next steps (sections like "Action items", "Next steps", "To do", or lines naming an owner and a verb), then the summary and decisions, with the context pack beside you. Each concrete, doable action becomes one task:
   - **Owner is the owner, "I", "we" (when the owner leads), or unnamed and clearly the owner's.** Use `status: open` and an empty `waiting_on:`.
   - **Owner is someone else.** Use `status: waiting` and `waiting_on: <their name as written>`.
   - **Skip** vague intentions ("think about", "stay in touch") unless they name a concrete deliverable. Also skip duplicates within the same meeting.
   - **How to read the meeting with context:**
     - *Who.* Resolve first names, nicknames, "she", "their team" and misheard names (for example "Mira" for Meera, or "Renfield" for Wrenfield) against the people pack and its `aliases`. Use the person's note name for `waiting_on`. If two people could match, use the name as written and do not guess.
     - *Whose action.* Treat "we" as the owner's only when the owner leads that work. When the doer is someone at a client or partner org, the task is `waiting` on that person, not the owner's.
     - *Commitments, not talk.* A task needs a commitment: "I'll", "will send", an agreed request, a date. Skip options that were discussed, ideas, offers nobody took up, and things already done during the meeting.
     - *Name the real thing.* Use the project pack to name the deliverable ("Draft section 3 of the Wrenfield threat model", not "Draft the section"), and add one clause of context from the pack when it explains why the task matters.
     - *Already tracked.* If the action matches an open or waiting task title in the pack, it is an update for step 4b, not a new task.
4a. **Match open tasks.** Before writing, list `3 Tasks/*.md` with `status: open` or `waiting`. For each meeting, a task is *relevant* when it shares a project with the meeting (or both have none) **and** the meeting's summary, decisions, next steps or details clearly discuss that task's subject (same deliverable, system or person-plus-topic; not just the same project). When unsure, it is not relevant.
   - If an extracted action is the same work as a relevant task, do **not** create a new file; record it as an update to that task instead.
4b. **Update relevant tasks.** For each relevant task, append under `## Updates`:

   ```markdown
   - <meeting date> [[<meeting filename without .md>]]: <one or two sentences: what was said, decided or newly assigned about this task>
   ```

   - If the meeting says the work is finished, blocked, re-scoped, or has a new date, say so in the bullet and start it with `**Possibly done:**`, `**Blocked:**`, `**Re-scoped:**` or `**New date <YYYY-MM-DD>:**`. Do not change `status`, `due` or `scheduled` yourself: the owner approves those (AGENTS rule 6).
   - **Possibly done** also sets `close_candidate: <meeting date>` in the task's frontmatter (add it after `score:` if missing). That puts the task under **Candidates to close** in the brief and on Home. The owner closes it there or dismisses it by deleting the property.
   - Idempotence: skip a task if its `## Updates` (or older `## Meeting updates`) already links this meeting. A dismissed candidate therefore stays dismissed until a new meeting says it is done.
   - Record each updated task path for the log and commit.
4c. **Write new tasks.** One file per remaining task: `3 Tasks/<meeting date> <Short imperative title>.md`. Keep the title at 90 characters or less, and strip `: / \ ? * " < > | [ ] #`. If the file exists, add ` (2)`. Content, exactly:

   ```markdown
   ---
   type: task
   status: open
   priority: normal
   importance: 2
   due:
   scheduled:
   projects:
     - "[[CODE]]"
   waiting_on:
   effort_h:
   score:
   source: "[[<meeting filename without .md>]]"
   review: true
   dateCreated: <meeting date>
   ---

   # <Title>

   <one or two sentences of context from the summary>
   ```

   - **Projects:** copy the meeting's `project:` list. Use `projects: []` if the meeting has none.
   - **Due:** set `due:` (YYYY-MM-DD) only when the summary states a date or a day you can resolve from the meeting date ("by Friday"). Otherwise leave it blank.
   - **Importance:** use `importance: 3` only when the summary marks the action urgent or critical.
5. **State.** Add each processed meeting's `source_id` to `triaged_source_ids`, including meetings that yielded no tasks. Set `last_run` to now.
6. **Check.** Run `python3 "0 Control/checkers/vault_check.py"`. Fix problems only in files you created in this run. Then run `python3 "0 Control/jobs/morning_brief.py"` so the new tasks are scored. The brief rewrites today's `## Today` section and the task scores, which is expected.
7. **Log.** Append `| <YYYY-MM-DD HH:MM> | meeting-triage | ok | <M> meetings, <O> open, <W> waiting, <U> updated | <notes, including missing context notes, e.g. 2 people with no note> |` to `job-runs.md`. If any meeting was read, also append `| <today> | meeting-triage | <model> | n/a | n/a |` to `token-usage.md`.
8. **Commit.** If `.git/index.lock` exists, skip the commit and note it. Otherwise `git add` exactly the new task files, the tasks you appended to in 4b (only if they had no uncommitted changes before this run; otherwise leave them unstaged and note it), `state.json`, `job-runs.md` and `token-usage.md` (plus `Agent Learnings.md` if you changed it). Do not stage tasks that `morning_brief.py` re-scored. Commit `triage: <O> tasks, <W> waiting, <U> updated from <M> meetings`. Do not push: `git-sync` pushes.
9. **Notify** only if your scheduler supports it and tasks were created or updated: "Triage: <O+W> new meeting actions to review on Home, <U> open tasks updated."

## Failure
On any failure: append `| <YYYY-MM-DD HH:MM> | meeting-triage | FAILED | - | <exact error> |` to `job-runs.md`, and stop.

## Changelog
- v5: step 2b loads a context pack (project hubs, open task titles, people and org notes) before extraction, and step 3 says how to use it: resolve names, decide owners, keep only commitments, name the real deliverable. Transcripts stay closed.
- v4: updates go under `## Updates` (shared with [[task-reconcile]]); **Possibly done** also sets `close_candidate`, which feeds **Candidates to close** on Home and in the brief.
- v3: open or waiting tasks discussed in a new meeting get a dated update instead of a duplicate task.
- v2: Gemini twins are triaged once, from the Gemini note.
- v1: first version.
