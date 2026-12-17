---
title: Cedar evidence brief
subtitle: Rich figures, a Markdown cover and section notes
author: Cedar team
date: 2026-11-23
lang: en
export:
  profile: dark-brief
  cover: { source: cover.md }
  footnotes: { placement: section, sectionLevel: 1 }
---

# Evidence {#evidence}

[[_TOC_]]

The ==review evidence== is ready :tada:.[^source]

Completion
: The number of checked items divided by the number of planned items.

```mermaid {scale=0.8 width=0.75}
flowchart LR
  accTitle: Evidence review
  accDescr: Collect measurements, review the evidence and approve the release.
  Collect --> Review --> Approve
```

```vega-lite {#fig-checks .wide}
{"width":360,"height":180,"config":{"axis":{"labelFontSize":14,"titleFontSize":14}},"data":{"values":[{"step":"Writing","done":6},{"step":"Review","done":3},{"step":"Release","done":1}]},"mark":"bar","encoding":{"x":{"field":"step","type":"nominal","title":"Review stage","axis":{"labelAngle":0}},"y":{"field":"done","type":"quantitative","title":"Checks completed"}}}
```

::: {.panel}
The workflow and the chart are embedded as static graphics in exports.
:::

# Decision {#decision}

The same source supports the decision.[^source] A short extra note stays
inline in the source.^[Review is still required before publication.]

::: {.callout-tip}
## Keep the assumptions visible

Use the totals rather than averaging the percentages.
:::

$$
\begin{aligned}
c &= 6 + 3 + 1 \\
n &= 8 + 4 + 2 \\
\frac{c}{n} &= \frac{10}{14}
\end{aligned}
$$

$$
r(c,n) = \begin{cases}c/n & n > 0 \\ 0 & n = 0\end{cases}
$$

::: notes
Presenter reminder: confirm the review owner before distributing the brief.
:::

[^source]: Invented counts from the Cedar sample review; this note is referenced in both sections.
