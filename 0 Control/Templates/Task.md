---
type: task
cssclasses:
  - wide
status: open
priority: normal
importance: 2
due: {{VDATE:Due date,YYYY-MM-DD|optional}}
scheduled:
projects:
  - "{{FILE:4 Projects|link|optional}}"
waiting_on:
effort_h:
score:
source:
dateCreated: {{DATE:YYYY-MM-DD}}
---
# {{VALUE:Task}}

**Status** `INPUT[inlineSelect(option(open), option(in-progress), option(waiting), option(done), option(dropped), option(stale)):status]` · **Importance** `INPUT[inlineSelect(option(1), option(2), option(3)):importance]` · **Due** `INPUT[datePicker:due]` · **Scheduled** `INPUT[datePicker:scheduled]` · **Waiting on** `INPUT[text:waiting_on]`

**Projects** `INPUT[inlineListSuggester(optionQuery("4 Projects"), useLinks(partial)):projects]`

## Notes

## Key files
<!-- Link deliverables and latest outputs here; update when a file changes. -->
