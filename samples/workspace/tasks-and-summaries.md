---
title: Tasks and summaries
---

# Tasks and summaries

Open this note in the sample workspace after the index is ready. Unlike pages,
task rows expose `text` and `state`; page properties such as `status` remain
available too. Only tasks under `projects/` appear here.

## Open tasks

```view
from: tasks
where: state == "open" && file.inFolder("projects")
select: [text, state, file.name]
sort: [file.name asc, text asc]
layout: list
```

## Effort by status

Atlas is 5 days, Beacon 3 and Compass 2. Each group contains one project,
so its count is 1 and its estimated effort is 5, 2 or 3 days respectively.
The standalone base shows these groups in an explicit status order instead.

```view
from: pages
where: file.inFolder("projects")
select: [file.name, status, estimate, formula.open_summary]
groupBy: status
aggregate:
  - count()
  - expr: sum(estimate)
    as: Estimated days
summaries:
  estimate: Sum
sort: [file.name asc]
layout: table
```
