---
title: Quarterly delivery note
author: Cedar team
lang: en
export:
  profile: base-light
  cover: none
---

# Quarterly delivery note {#summary}

The Cedar team is preparing a small release. This report combines the progress
summary, a calculation and the next actions in one document.

## Progress {#progress}

| Work item | Complete | Total |
| --- | ---: | ---: |
| Writing | 6 | 8 |
| Review | 3 | 4 |
| Release checks | 1 | 2 |

The writing completion rate is $\frac{6}{8} = 75\%$.

> [!NOTE]
> The release date follows the review. Completing a draft does not complete
> its review.

## Next actions {#actions}

- [x] Agree the scope.
- [ ] Review the remaining drafts.
- [ ] Confirm the release checks.

The next review will use the [progress table](#progress) and record one owner
for each remaining action.[^review]

## A small calculation {#calculation}

The overall completion rate uses the totals, rather than the average of the
three percentages:

$$
\frac{6 + 3 + 1}{8 + 4 + 2} = \frac{10}{14} \approx 71.4\%
$$

```ts
const completed = [6, 3, 1];
const total = [8, 4, 2];
const sum = (values: number[]) => values.reduce((a, b) => a + b, 0);
const completion = sum(completed) / sum(total);
```

::: notes
Presenter reminder: ask who owns each remaining review before confirming
the release date. This paragraph is included only in presenter exports.
:::

[^review]: The review checks both the wording and the examples.
