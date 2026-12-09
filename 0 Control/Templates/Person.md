---
type: person
cssclasses:
  - wide
aliases: []
org:
role:
groups: []        # client, prospect, mentor, team, family, friend
cadence_days:
last_contact:
ask_about: []
---
# {{title}}

## Meetings
```dataview
LIST FROM "5 Knowledge/Meetings" WHERE contains(attendees, this.file.link) SORT date DESC LIMIT 15
```
