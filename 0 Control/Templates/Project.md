---
type: project
cssclasses:
  - wide
billing_code:
client:
status: active
priority_weight: 1
aliases: []
created: {{date:YYYY-MM-DD}}
---
# {{title}}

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
