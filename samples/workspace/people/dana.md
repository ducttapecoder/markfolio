---
title: Dana
type: person
aliases:
  - D
tags:
  - team
---

# Dana

Dana owns [[projects/atlas|Atlas]] and completed [[projects/compass|Compass]].
The alias in this note's frontmatter lets the link `[[D]]` reach this page.

## Focus

Clear introductions, examples that readers can copy, and a short path to the
first successful preview.

Return to [[home|the team desk]].

## My projects

`this` is Dana's page here; comparing a link property with it selects her projects.
The project schema also follows `related("owner")`; the person schema counts
`backlinks("owner", "project")` as `formula.project_count`.

```view
from: pages
where: file.inFolder("projects") && owner == this
select: [file.name, status, formula.owner_name]
sort: [file.name asc]
layout: list
```

```view
from: pages
where: file.inFolder("people") && file.name == this.file.name
select: [file.name, formula.project_count]
layout: table
```
