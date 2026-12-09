---
type: project
cssclasses:
  - wide
billing_code:
client:
status: active
priority_weight: 1
kind: maintenance
aliases:
  - Banyan
  - vault maintenance
created: 2026-11-30
---
# Banyan

```dataviewjs
if (app.vault.getAbstractFileByPath("0 Control/Banyan/views/tree.js")) await dv.view("0 Control/Banyan/views/tree", { small: true })
```

**Status** `INPUT[inlineSelect(option(active), option(paused), option(closed)):status]` · **Priority weight** `INPUT[inlineSelect(option(1), option(2), option(3)):priority_weight]`

## Open tasks
```dataview
TABLE WITHOUT ID file.link AS Task, status, due, scheduled
FROM "3 Tasks"
WHERE contains(projects, this.file.link) AND status != "done"
SORT due ASC
```

## Meetings
```dataview
TABLE WITHOUT ID file.link AS Meeting, date, duration_min AS "Min"
FROM "5 Knowledge/Meetings"
WHERE contains(project, this.file.link)
SORT date DESC
```

## Notes

Banyan is this vault. This project covers its upkeep: job specs, templates, plugins and cleanup. `kind: maintenance` keeps its tasks off your daily note and in their own folded section at the bottom of Home. It is not billed.
