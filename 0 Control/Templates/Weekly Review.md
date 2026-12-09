---
type: weekly
cssclasses:
  - wide
week: {{date:GGGG-[W]WW}}
---
# Week {{date:WW}}

## Outcomes

## Lessons (one line each)

## Proposed atomic notes (accept / reject)

## Decisions to look back on

## Rings this week
```dataviewjs
const t = (await dv.io.load("0 Control/Banyan/Rings.md")) ?? "";
const wk = String(dv.current().week ?? "");
const rows = (t.split(/^## Rings\s*$/m)[1] ?? "").split("\n").filter(l => /^- \d{4}-\d\d-\d\d/.test(l)).filter(l => dv.date(l.slice(2, 12)).toFormat("kkkk-'W'WW") === wk);
rows.length ? dv.paragraph(rows.join("\n")) : dv.paragraph("*No new rings this week. The tree is resting.*");
```
