# Scientific charts

Each chart below is a `vega-lite` fence holding one Vega-Lite 6 specification
as strict JSON, with its data inline. MarkFolio draws it as a static vector
figure; nothing here loads a file or a URL. Open the preview beside this
source, then switch VS Code between a light and a dark theme: the text and
axes follow the page, and the data colours switch to the palette for that
scheme.

## Irregular x and y

Points sampled at uneven depths, some below zero. Explicit domains keep the
axes where the data puts them.

```vega-lite
{
  "description": "Point chart of moisture change by sampling depth",
  "title": "Moisture change by sampling depth",
  "width": 420,
  "height": 260,
  "data": {"values": [
    {"depth": 0.13, "change": 2.1},
    {"depth": 0.9, "change": -0.5},
    {"depth": 1.7, "change": 7.3},
    {"depth": 3.33, "change": 0.02},
    {"depth": 3.4, "change": 5.5},
    {"depth": 6.05, "change": -1.9},
    {"depth": 9.87, "change": 7.99}
  ]},
  "mark": "point",
  "encoding": {
    "x": {"field": "depth", "type": "quantitative", "title": "Depth (m)", "scale": {"domain": [0, 10], "nice": false}},
    "y": {"field": "change", "type": "quantitative", "title": "Change (%)", "scale": {"domain": [-2, 8], "nice": false}}
  }
}
```

## Asymmetric intervals

Each estimate has its own upper and lower error. `yError` is the upper
offset and `yError2` the lower one; as in Vega-Lite, both are signed, so the
lower offset is written as a negative number.

```vega-lite
{
  "description": "Estimates by dose with asymmetric error bars",
  "title": "Estimated effect by dose",
  "width": 420,
  "height": 260,
  "data": {"values": [
    {"dose": 1, "effect": 5, "upper": 2, "lower": -1},
    {"dose": 3, "effect": 2, "upper": 0.2, "lower": -0.5},
    {"dose": 4.5, "effect": 6, "upper": 0.5, "lower": -4},
    {"dose": 8, "effect": 3, "upper": 0.1, "lower": -2.5}
  ]},
  "encoding": {
    "x": {"field": "dose", "type": "quantitative", "title": "Dose (mg)", "scale": {"domain": [0, 10], "nice": false}}
  },
  "layer": [
    {
      "mark": {"type": "errorbar", "ticks": true},
      "encoding": {
        "y": {"field": "effect", "type": "quantitative", "title": "Effect", "scale": {"domain": [0, 8], "nice": false}},
        "yError": {"field": "upper"},
        "yError2": {"field": "lower"}
      }
    },
    {"mark": {"type": "point", "filled": true}, "encoding": {"y": {"field": "effect", "type": "quantitative"}}}
  ]
}
```

## Error band

A mean with a band from its lower to its upper bound, at uneven times.

```vega-lite
{
  "description": "Line of mean temperature over time with an uncertainty band",
  "title": "Mean temperature with its range",
  "width": 420,
  "height": 260,
  "data": {"values": [
    {"hour": 0, "mean": 3, "low": 2.6, "high": 3.9},
    {"hour": 1.2, "mean": 3.93, "low": 3.43, "high": 4.83},
    {"hour": 2.5, "mean": 3.6, "low": 3, "high": 4.5},
    {"hour": 4, "mean": 2.24, "low": 1.54, "high": 3.14},
    {"hour": 5.1, "mean": 2.07, "low": 1.27, "high": 2.97},
    {"hour": 7.7, "mean": 3.99, "low": 3.09, "high": 4.89},
    {"hour": 10, "mean": 2.46, "low": 1.46, "high": 3.36}
  ]},
  "encoding": {"x": {"field": "hour", "type": "quantitative", "title": "Time (h)"}},
  "layer": [
    {
      "mark": "errorband",
      "encoding": {
        "y": {"field": "low", "type": "quantitative", "title": "Temperature (°C)", "scale": {"domain": [0, 6], "nice": false}},
        "y2": {"field": "high"}
      }
    },
    {"mark": "line", "encoding": {"y": {"field": "mean", "type": "quantitative"}}}
  ]
}
```

## Log axes

A dose-response curve over six orders of magnitude, both axes logarithmic.
Every value is above zero, so every point is drawn; the
[chart diagnostics](chart-diagnostics.md#a-zero-on-a-log-axis) sample shows
what happens to a zero.

```vega-lite
{
  "description": "Point chart of response by concentration on log axes",
  "title": "Response by concentration",
  "width": 420,
  "height": 260,
  "data": {"values": [
    {"concentration": 0.01, "response": 1},
    {"concentration": 0.05, "response": 30},
    {"concentration": 0.3, "response": 400},
    {"concentration": 2, "response": 9000},
    {"concentration": 17, "response": 20000},
    {"concentration": 140, "response": 350000},
    {"concentration": 1000, "response": 1000000}
  ]},
  "mark": "point",
  "encoding": {
    "x": {"field": "concentration", "type": "quantitative", "title": "Concentration (µM)", "scale": {"type": "log"}},
    "y": {"field": "response", "type": "quantitative", "title": "Response", "scale": {"type": "log"}}
  }
}
```

## Heatmap with a continuous legend

A quantitative colour takes the sequential ramp and draws a gradient legend.

```vega-lite
{
  "description": "Heatmap of expression by gene and sample",
  "title": "Relative expression",
  "data": {"values": [
    {"sample": "S1", "gene": "gapA", "level": 0}, {"sample": "S2", "gene": "gapA", "level": 0.21}, {"sample": "S3", "gene": "gapA", "level": 0.42}, {"sample": "S4", "gene": "gapA", "level": 0.63}, {"sample": "S5", "gene": "gapA", "level": 0.84},
    {"sample": "S1", "gene": "rpoB", "level": 0.05}, {"sample": "S2", "gene": "rpoB", "level": 0.26}, {"sample": "S3", "gene": "rpoB", "level": 0.47}, {"sample": "S4", "gene": "rpoB", "level": 0.68}, {"sample": "S5", "gene": "rpoB", "level": 0.89},
    {"sample": "S1", "gene": "recA", "level": 0.11}, {"sample": "S2", "gene": "recA", "level": 0.32}, {"sample": "S3", "gene": "recA", "level": 0.53}, {"sample": "S4", "gene": "recA", "level": 0.74}, {"sample": "S5", "gene": "recA", "level": 0.95},
    {"sample": "S1", "gene": "dnaK", "level": 0.16}, {"sample": "S2", "gene": "dnaK", "level": 0.37}, {"sample": "S3", "gene": "dnaK", "level": 0.58}, {"sample": "S4", "gene": "dnaK", "level": 0.79}, {"sample": "S5", "gene": "dnaK", "level": 1}
  ]},
  "mark": "rect",
  "encoding": {
    "x": {"field": "sample", "type": "ordinal", "title": "Sample"},
    "y": {"field": "gene", "type": "ordinal", "title": "Gene", "sort": null},
    "color": {"field": "level", "type": "quantitative", "title": "Level", "scale": {"domain": [0, 1]}}
  },
  "config": {"view": {"step": 40}}
}
```

## Distribution and box plot

A histogram of the measurements beside their box plot, the whiskers at the
minimum and maximum.

```vega-lite
{
  "description": "Histogram and box plot of reaction times",
  "title": "Reaction times",
  "data": {"values": [0.3, 0.7, 1.1, 1.2, 1.9, 2, 2.2, 2.5, 2.5, 2.9, 3, 3.1, 3.3, 3.5, 3.9, 4, 4.1, 4.4, 4.4, 4.5, 4.6, 4.9, 5, 5.2, 5.5, 5.8, 6.1, 6.4, 6.6, 7, 7.3, 7.9, 8.4, 9.1, 9.99, 10]},
  "hconcat": [
    {
      "width": 300,
      "height": 240,
      "mark": "bar",
      "encoding": {
        "x": {"field": "data", "type": "quantitative", "title": "Time (s)", "bin": {"extent": [0, 10], "step": 1}},
        "y": {"aggregate": "count", "type": "quantitative", "title": "Trials"}
      }
    },
    {
      "width": 80,
      "height": 240,
      "mark": {"type": "boxplot", "extent": "min-max"},
      "encoding": {"y": {"field": "data", "type": "quantitative", "title": "Time (s)"}}
    }
  ]
}
```

## Facets

One small chart per site, sharing their scales.

```vega-lite
{
  "description": "Point charts of yield by rainfall, one per site",
  "title": "Yield by rainfall at three sites",
  "data": {"values": [
    {"site": "North", "rainfall": 0.5, "yield": 1}, {"site": "North", "rainfall": 2.2, "yield": 4.4}, {"site": "North", "rainfall": 7.1, "yield": 2.5},
    {"site": "Valley", "rainfall": 0.6, "yield": 1}, {"site": "Valley", "rainfall": 2.3, "yield": 4.4}, {"site": "Valley", "rainfall": 7.2, "yield": 3.5},
    {"site": "Coast", "rainfall": 0.7, "yield": 1}, {"site": "Coast", "rainfall": 2.4, "yield": 4.4}, {"site": "Coast", "rainfall": 7.3, "yield": 4.5}
  ]},
  "facet": {"column": {"field": "site", "type": "nominal", "title": "Site", "sort": null}},
  "spec": {
    "width": 140,
    "height": 140,
    "mark": "point",
    "encoding": {
      "x": {"field": "rainfall", "type": "quantitative", "title": "Rainfall (mm)", "scale": {"domain": [0, 10], "nice": false}},
      "y": {"field": "yield", "type": "quantitative", "title": "Yield (t/ha)", "scale": {"domain": [0, 6], "nice": false}}
    }
  }
}
```

## Long labels

Category names longer than the axis allows are cut with an ellipsis at the
same place in the preview and in every export, since the chart font's own
widths lay them out.

```vega-lite
{
  "description": "Bar chart of participants by treatment arm",
  "title": "Participants by treatment arm",
  "width": 360,
  "data": {"values": [
    {"arm": "Treatment arm A: 10 mg/kg twice daily, randomised, double-blind, placebo-controlled", "n": 42},
    {"arm": "Placebo", "n": 17},
    {"arm": "Treatment arm B: 5 mg/kg once daily with a two-week titration period", "n": 25},
    {"arm": "Open-label extension for participants who completed either arm", "n": 33}
  ]},
  "mark": "bar",
  "encoding": {
    "y": {"field": "arm", "type": "nominal", "sort": null, "title": "Treatment arm"},
    "x": {"field": "n", "type": "quantitative", "title": "Participants"}
  }
}
```

## Several series

Three series in the categorical palette, with a legend. The rows are not in
`x` order (1.5 comes before 1.1), and each line still joins its points from
left to right, as Vega-Lite does; give an `order` channel to connect them in
another order.

```vega-lite
{
  "description": "Line chart of growth over time for three strains",
  "title": "Growth of three strains",
  "width": 420,
  "height": 260,
  "data": {"values": [
    {"strain": "alpha", "day": 0.2, "density": 1}, {"strain": "alpha", "day": 1.5, "density": 2}, {"strain": "alpha", "day": 1.1, "density": 1.5}, {"strain": "alpha", "day": 4.4, "density": 3}, {"strain": "alpha", "day": 9.3, "density": 5},
    {"strain": "beta", "day": 0.2, "density": 2}, {"strain": "beta", "day": 1.5, "density": 4}, {"strain": "beta", "day": 1.1, "density": 2.5}, {"strain": "beta", "day": 4.4, "density": 3.5}, {"strain": "beta", "day": 9.3, "density": 6},
    {"strain": "gamma", "day": 0.2, "density": 3}, {"strain": "gamma", "day": 1.5, "density": 6}, {"strain": "gamma", "day": 1.1, "density": 3.5}, {"strain": "gamma", "day": 4.4, "density": 4}, {"strain": "gamma", "day": 9.3, "density": 7}
  ]},
  "mark": {"type": "line", "point": true},
  "encoding": {
    "x": {"field": "day", "type": "quantitative", "title": "Day"},
    "y": {"field": "density", "type": "quantitative", "title": "Optical density"},
    "color": {"field": "strain", "type": "nominal", "title": "Strain"}
  }
}
```
