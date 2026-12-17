# Chart diagnostics

These charts are written to produce a diagnostic. Each section says what to
expect in the preview and in the Problems panel, and how to fix it. They
demonstrate the rules; they are not starter content.

## A zero on a log axis

Two rows have a concentration of zero or less, which a log scale cannot
place. They are left out of the drawing and of the axis's domain, so the other
seven points still show, and one `MD-RENDER-CHART-NONFINITE` warning counts
them: "2 rows or marks were left out". Correct or remove those rows, or use a
linear scale.

```vega-lite
{
  "description": "Point chart of response by concentration on log axes, two rows at zero or below",
  "width": 420,
  "height": 260,
  "data": {"values": [
    {"concentration": 0.01, "response": 1},
    {"concentration": 0.05, "response": 30},
    {"concentration": 0.3, "response": 400},
    {"concentration": 2, "response": 9000},
    {"concentration": 17, "response": 20000},
    {"concentration": 140, "response": 350000},
    {"concentration": 1000, "response": 1000000},
    {"concentration": 0, "response": 10},
    {"concentration": -3, "response": 100}
  ]},
  "mark": "point",
  "encoding": {
    "x": {"field": "concentration", "type": "quantitative", "scale": {"type": "log"}},
    "y": {"field": "response", "type": "quantitative", "scale": {"type": "log"}}
  }
}
```

## A lower error written as a positive number

`yError2` is a signed offset: the interval's lower end is the value plus
`yError2`. The second row gives `0.5` where it means `-0.5`, so its interval
lies wholly above its value. The chart is drawn as written, with one
`MD-RENDER-CHART-INTERVAL` warning naming the value's field and its error
fields. Make the lower offset negative.

```vega-lite
{
  "description": "Estimates with error bars, one lower error given with the wrong sign",
  "width": 420,
  "height": 260,
  "data": {"values": [
    {"dose": 1, "effect": 5, "upper": 2, "lower": -1},
    {"dose": 3, "effect": 2, "upper": 1, "lower": 0.5},
    {"dose": 8, "effect": 3, "upper": 0.1, "lower": -2.5}
  ]},
  "mark": {"type": "errorbar", "ticks": true},
  "encoding": {
    "x": {"field": "dose", "type": "quantitative"},
    "y": {"field": "effect", "type": "quantitative"},
    "yError": {"field": "upper"},
    "yError2": {"field": "lower"}
  }
}
```

## Data from the web

A chart reads data written in its spec or a local file beside the document
([data from files](data-files.md)), never a web address. This one names a CSV
file by its URL, so it is refused with `MD-RENDER-CHART-DATA-URL`: the preview
shows a card with the message, the hint and the source instead of a chart.
Save the file in the `data` folder and write `"url": "data/yield.csv"`, or copy
the rows into `"data": {"values": [...]}` as JSON objects, to draw it.

```vega-lite
{
  "description": "Point chart of yield by rainfall from a CSV file on the web",
  "data": {"url": "https://example.org/data/yield.csv"},
  "mark": "point",
  "encoding": {
    "x": {"field": "rainfall", "type": "quantitative"},
    "y": {"field": "yield", "type": "quantitative"}
  }
}
```

## Empty result

A filter removes every row. `MD-RENDER-CHART-EMPTY` reports the empty figure;
axes can still be drawn.

```vega-lite
{"description": "An intentionally empty filtered chart", "data": {"values": [{"x": 1, "y": 2}]}, "transform": [{"filter": "datum.x > 10"}], "mark": "point", "encoding": {"x": {"field": "x", "type": "quantitative", "scale": {"domain": [0, 10]}}, "y": {"field": "y", "type": "quantitative", "scale": {"domain": [0, 10]}}}}
```

## Interactive property

Selections are outside the static subset. This chart is refused with
`MD-RENDER-CHART-UNSUPPORTED-PROPERTY`, naming `$.params[0].select`.
Tooltip metadata is accepted but is not interactive in a static drawing.

```vega-lite
{"data": {"values": [{"x": 1}]}, "params": [{"name": "brush", "select": "interval"}], "mark": "point", "encoding": {"x": {"field": "x", "type": "quantitative"}}}
```

## Invalid JSON

The trailing comma deliberately produces `MD-RENDER-CHART-INVALID-JSON`.
The error identifies its position inside the fence.

```vega-lite
{"data": {"values": [{"x": 1}]}, "mark": "point",}
```

## Blocked navigation

A link on a mark is refused with `MD-SECURITY-CHART-BLOCKED` even if its
destination uses HTTPS. Static charts do not navigate or load remote images.

```vega-lite
{"data": {"values": [{"x": 1}]}, "mark": {"type": "point", "href": "https://example.com/"}, "encoding": {"x": {"field": "x", "type": "quantitative"}}}
```

Version mismatches use `MD-RENDER-CHART-VERSION`, compilation failures use
`MD-RENDER-CHART-COMPILE`, and resource budgets use `MD-LIMIT-CHART-*`.
Those depend on the schema, backend or host budget rather than ordinary data.
