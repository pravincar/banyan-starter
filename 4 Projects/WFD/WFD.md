---
type: project
cssclasses:
  - wide
billing_code: WFD
client: "[[Wrenfield Diagnostics]]"
status: active
priority_weight: 2
aliases:
  - WFD
  - Wrenfield
  - Wrenfield Diagnostics
  - the Wrenfield audit
created: 2026-11-30
---
# WFD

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

*Example project. This prose is what agents read as context, so keep it to a few plain lines and keep it current.*

**What it is:** software risk management and cybersecurity documentation for Wrenfield Diagnostics' handheld glucose reader (the "GR-2"), ahead of their FDA 510(k) submission in Q1 2027.

**Deliverables and what people call them:**
- Software Risk File, also "the SRF" or "the risk file": hazard analysis plus software risk controls.
- Threat model, also "the TM" or "section 3": the cybersecurity section of the SRF.
- SBOM: the software bill of materials for the reader firmware and the companion app.

**People:** [[Meera Kulkarni]] (Head of Quality, my main contact, approves the SRF) and [[Ravi Iyer]] (firmware lead, owns the SBOM).

**Billing:** hourly, code `WFD`. Weekly status note to Meera on Fridays.
