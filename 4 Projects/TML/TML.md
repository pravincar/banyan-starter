---
type: project
cssclasses:
  - wide
billing_code: TML
client: "[[Tamarind Labs]]"
status: active
priority_weight: 1
aliases:
  - TML
  - Tamarind
  - Tamarind Labs
created: 2026-11-30
---
# TML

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

*Example project.*

**What it is:** fractional CTO for Tamarind Labs, a six-person team building a remote patient monitoring app. Two days a week.

**Deliverables:** the pilot readiness plan (for their first hospital pilot in February), the weekly engineering review, hiring help for a QA engineer.

**People:** [[Daniel Okafor]] (CTO and co-founder).

**Billing:** retainer tracked in hours, code `TML`.
