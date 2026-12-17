---
title: A small project update
author: Example team
---

# A small project update

We are turning a rough idea into a ==clear plan==. The first milestone is
**ready to review**, and a short note is enough to show the whole team. :tada:

> [!TIP]
> Edit a copy made with **MarkFolio: Copy Samples to Folder…** beside its preview.
> Change a task, a number or a diagram label and see how the document responds.

## Progress

- [x] Agree on the goal
- [x] Draft the plan
- [ ] Review the estimate

| Task | Estimate | Owner |
| --- | ---: | --- |
| Draft | 2 hours | Dana |
| Review | 1 hour | Eli |

The total estimate is $2 + 1 = 3$ hours.[^estimate]

## From idea to delivery

```mermaid
flowchart LR
  A[Idea] --> B[Draft]
  B --> C[Review]
  C --> D[Deliver]
```

## A small calculation

```ts
const estimates = [2, 1];
const total = estimates.reduce((hours, next) => hours + next, 0);
```

Continue with [everyday Markdown](markdown/basics.md), or follow the
[export walkthrough](export/README.md).

[^estimate]: An example estimate, with a footnote you can follow and return from.
