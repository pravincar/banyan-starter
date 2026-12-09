---
type: control
cssclasses:
  - wide
  - chartroom
  - banyan
---
# Banyan

```dataviewjs
if (app.vault.getAbstractFileByPath("0 Control/Banyan/views/tree.js")) await dv.view("0 Control/Banyan/views/tree")
```

`BUTTON[log-time, new-task, log-learning, new-decision, new-letter]`

```dataviewjs
await dv.view("0 Control/Banyan/views/chain-status")
```

```dataviewjs
await dv.view("0 Control/Banyan/views/proposals")
```

```meta-bind-button
id: log-time
label: Log time
style: primary
hidden: true
actions:
  - type: command
    command: quickadd:choice:3f6b1c2e-1a4d-4c1e-9b7a-0c1d2e3f4a01
```
```meta-bind-button
id: new-task
label: New task
style: default
hidden: true
actions:
  - type: command
    command: quickadd:choice:3f6b1c2e-1a4d-4c1e-9b7a-0c1d2e3f4a02
```
```meta-bind-button
id: log-learning
label: Log learning
style: default
hidden: true
actions:
  - type: command
    command: quickadd:choice:3f6b1c2e-1a4d-4c1e-9b7a-0c1d2e3f4a03
```
```meta-bind-button
id: new-decision
label: Decision
style: default
hidden: true
actions:
  - type: command
    command: quickadd:choice:3f6b1c2e-1a4d-4c1e-9b7a-0c1d2e3f4a04
```
```meta-bind-button
id: new-letter
label: Letter to future me
style: default
hidden: true
actions:
  - type: command
    command: quickadd:choice:3f6b1c2e-1a4d-4c1e-9b7a-0c1d2e3f4a05
```

## Tasks
Edit right in the tables: click a cell to change it. **Status:** `open` · `in-progress` · `waiting` · `done` · `dropped` · `stale`. **Disposition / notes:** one line on what you decided. **Review:** untick to accept a meeting action into your lists.

### Candidates to close
Meetings or work logs say these are finished; the evidence is under `## Updates` in each task. Set **Status** to `done` to close, or clear **Done per evidence** to dismiss.
![[0 Control/Tasks.base#Candidates to close]]

### Today
![[0 Control/Tasks.base#Today]]

### Coming up (7 days)
![[0 Control/Tasks.base#Coming up]]

### Waiting on others
![[0 Control/Tasks.base#Waiting on others]]

### To review (meeting actions, last 30 days)
![[0 Control/Tasks.base#To review]]

> [!tip] Cleanup
> Open [[0 Control/Tasks.base|Tasks]] for **All open**, **Stale (cleanup)** and **Done this week**.

Vault maintenance tasks (projects whose hub has `kind: maintenance`, e.g. [[4 Projects/Banyan/Banyan|Banyan]]) are kept out of the lists above and out of daily notes. They sit at the bottom of this page.

## At a glance

> [!meet] Today's schedule (roadmap)
> Coming soon: a job that pulls your calendars into today's daily note, so this panel shows the day's meetings with prep links. See `ROADMAP.md`.

> [!meet] Today's meetings
> ```dataview
> TABLE WITHOUT ID file.link AS Meeting, start AS Start, project AS Project
> FROM "5 Knowledge/Meetings"
> WHERE date = date(today)
> SORT start ASC
> ```


> [!week] Hours by client this week
> ```dataviewjs
> const start = dv.date("today").startOf("week");
> const days = dv.pages('"1 Log/Daily"').where(p => p.date && dv.date(p.date) >= start);
> const tot = {};
> const add = (k, v) => { if (!isNaN(v)) tot[k] = (tot[k] ?? 0) + v; };
> for (const d of days) {
>   const fm = Object.entries(d.hours_by_code ?? {});
>   if (fm.length) { for (const [k, v] of fm) add(k, Number(v)); continue; }
>   const text = await dv.io.load(d.file.path);
>   const sec = (text.split(/^## Work log\s*$/m)[1] ?? "").split(/^## /m)[0];
>   for (const m of sec.matchAll(/^\s*-?\s*([A-Za-z][\w-]*):\s*(\d+(?:\.\d+)?)\s*h?\s*[–-]/gm)) add(m[1].toUpperCase(), Number(m[2]));
> }
> const rows = Object.entries(tot).sort((a, b) => b[1] - a[1]);
> rows.length ? dv.table(["Code", "Hours"], rows) : dv.paragraph("No hours logged yet this week. The roots are resting. Use **Log time** above.");
> ```


> [!look] Decisions to look back on · Letters arriving
> [[0 Control/Decision Log|Decision log]] · [[0 Control/Letters|Letters]]
>
> ```dataview
> LIST FROM "5 Knowledge/Decisions" OR "5 Knowledge/Letters"
> WHERE (look_back_on AND look_back_on <= date(today) AND !outcome) OR (opens_on AND opens_on <= date(today) AND status = "sealed")
> ```


> [!banyan] Grove
> [[0 Control/Banyan/Rings|Rings]] · [[0 Control/Banyan/Roots|Roots]] · [[4 Projects/Banyan/Banyan|Banyan upkeep]]

## Vault maintenance
Upkeep for Banyan itself. Do it periodically or when something is broken, not as daily work.

> [!banyan]- Maintenance tasks (open)
> ![[0 Control/Tasks.base#Maintenance]]
