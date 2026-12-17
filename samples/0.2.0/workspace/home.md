---
title: Team project desk
tags:
  - sample
---

# Team project desk

Our next releases are [[projects/atlas|Atlas]] and [[projects/beacon|Beacon]].
[[projects/compass|Compass]] is complete.

The team is [[people/dana|Dana]] and [[people/eli|Eli]]. Dana's alias is [[D]].

## Open projects

The native view reads project notes, omits completed work and sorts by filename.

```view
from: pages
where: file.inFolder("projects") && status != "done"
select:
  - file.name
  - status
  - owner
sort:
  - file.name asc
layout: table
```

## The same projects as cards

This Bases-style block uses `filters`, `views` and `order`. Its cards show the
same project names, statuses and owners as the table above.

```base
filters: file.inFolder("projects") && status != "done"
views:
  - type: cards
    name: Open projects
    order:
      - file.name
      - status
      - owner
    sort:
      - property: file.name
        direction: ASC
```

## Follow the details

- Jump to [[projects/atlas#Launch plan|Atlas's launch plan]].
- Jump to [[projects/atlas#^launch-decision|the launch decision]].
- Read the [workspace instructions](README.md).

## An embed reference

The following is an embed reference to Atlas's launch plan. MarkFolio recognizes
and indexes it, but does not expand it into this page's content.

![[projects/atlas#Launch plan]]
