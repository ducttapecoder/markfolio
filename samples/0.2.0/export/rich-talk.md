---
title: A release in pictures
subtitle: Layouts, rich content and speaker notes
author: Cedar team
date: 2026-11-23
lang: en
export:
  profile: base-light
  slides:
    slideLevel: 2
    breaks: true
    diagrams: { scale: 0.8, textScale: 1 }
    notes: { handout: { layout: side-by-side } }
    perSlide:
      decision: { layout: content, fit: shrink }
---

# Release review {#review .slide-section}

## Progress at a glance {#picture .slide-picture}

![Completed and remaining work items for writing, review and release checks](media/review-progress.svg)

Writing and review are ahead of the final release checks.

## Evidence and decision {#comparison .slide-two-content}

### Evidence

- Ten of fourteen checks are complete.[^checks]
- The completion rate is $10/14 \approx 71\%$.

### Decision

> [!TIP]
> Release after the remaining review.

::: notes
Ask who owns the last four checks.[^speaker]
:::

## Three responsibilities {#owners .slide-columns}

Each owner has one next action.

### Writing

Finish the examples.

### Review

Check the results.

### Release

Publish the pack.

## The path to release {#process}

```mermaid {scale=0.8 width=0.75}
flowchart LR
  accTitle: Release workflow
  accDescr: Draft goes to review and then to release.
  Draft --> Review --> Release
```

## Checks completed {#chart}

```vega-lite
{"width":840,"height":430,"config":{"axis":{"labelFontSize":36,"titleFontSize":36}},"data":{"values":[{"step":"Writing","done":6},{"step":"Review","done":3},{"step":"Release","done":1}]},"mark":"bar","encoding":{"x":{"field":"step","type":"nominal","title":"Review stage","axis":{"labelAngle":0}},"y":{"field":"done","type":"quantitative","title":"Checks completed"}}}
```

## A repeatable decision {#decision .slide-shrink}

```ts
const ready = checks.every((check) => check.done);
```

$$
\text{completion} = \frac{\text{completed checks}}{\text{all checks}}
$$

Keep the evidence beside the decision.[^checks]

---

Confirm an owner for the remaining checks before publishing.

::: notes
This final slide begins at a thematic break. Set `export.slides.breaks` to
`false` to keep this paragraph on the preceding slide instead.
:::

[^checks]: Counts are invented for this sample.
[^speaker]: Presenter-only reminder: check the release owner's availability.
