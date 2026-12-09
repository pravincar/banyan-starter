---
type: control
cssclasses:
  - wide
  - chartroom
---
# Letters to future me

`BUTTON[new-letter]`

```meta-bind-button
id: new-letter
label: Write a letter
style: primary
hidden: true
actions:
  - type: command
    command: quickadd:choice:3f6b1c2e-1a4d-4c1e-9b7a-0c1d2e3f4a05
```

## Ready to open
```dataview
TABLE WITHOUT ID file.link AS Letter, written AS Written, opens_on AS "Opens on"
FROM "5 Knowledge/Letters"
WHERE type = "letter" AND status = "sealed" AND opens_on AND opens_on <= date(today)
SORT opens_on ASC
```

## Still sealed
```dataview
TABLE WITHOUT ID written AS Written, opens_on AS "Opens on"
FROM "5 Knowledge/Letters"
WHERE type = "letter" AND status = "sealed" AND (!opens_on OR opens_on > date(today))
SORT opens_on ASC
```

## Opened
```dataview
TABLE WITHOUT ID file.link AS Letter, written AS Written, opens_on AS "Opened on"
FROM "5 Knowledge/Letters"
WHERE type = "letter" AND status = "opened"
SORT opens_on DESC
```
