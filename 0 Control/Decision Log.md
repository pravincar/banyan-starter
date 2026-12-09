---
type: control
cssclasses:
  - wide
  - chartroom
---
# Decision log

`BUTTON[new-decision]`

```meta-bind-button
id: new-decision
label: New decision
style: primary
hidden: true
actions:
  - type: command
    command: quickadd:choice:3f6b1c2e-1a4d-4c1e-9b7a-0c1d2e3f4a04
```

## Due for look-back
```dataview
TABLE WITHOUT ID file.link AS Decision, date AS Decided, look_back_on AS "Look back", confidence AS Confidence
FROM "5 Knowledge/Decisions"
WHERE type = "decision" AND look_back_on AND look_back_on <= date(today) AND !outcome
SORT look_back_on ASC
```

## All decisions
```dataview
TABLE WITHOUT ID file.link AS Decision, date AS Decided, project AS Project, look_back_on AS "Look back", confidence AS Confidence, outcome AS Outcome
FROM "5 Knowledge/Decisions"
WHERE type = "decision"
SORT date DESC
```
