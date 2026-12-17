# Time, generated data and statistical transforms

These static figures keep all data inline. Dates without an offset are read
as UTC; time units and axes use UTC on every machine.

## UTC area chart

```vega-lite {#fig-visits .wide}
{
  "description": "Area chart of visits by UTC day",
  "data": {"values": [{"day": "2026-11-01T00:00:00", "visits": 3}, {"day": "2026-11-02T00:00:00", "visits": 7}, {"day": "2026-11-03T00:00:00", "visits": 5}]},
  "mark": "area",
  "encoding": {
    "x": {"field": "day", "type": "temporal", "timeUnit": "yearmonthdate", "axis": {"format": "%b %d"}},
    "y": {"field": "visits", "type": "quantitative"}
  }
}
```

The fence gives this figure the ID `fig-visits` and class `wide`.

## Regression and smooth fit

```vega-lite
{
  "description": "Measured response with regression and loess fits",
  "data": {"values": [{"x": 1, "y": 2}, {"x": 2, "y": 3.2}, {"x": 3, "y": 2.9}, {"x": 4, "y": 4.5}, {"x": 5, "y": 5.1}]},
  "encoding": {"x": {"field": "x", "type": "quantitative"}, "y": {"field": "y", "type": "quantitative"}},
  "layer": [
    {"mark": "point"},
    {"transform": [{"regression": "y", "on": "x"}], "mark": {"type": "line", "color": "#b24b34"}},
    {"transform": [{"loess": "y", "on": "x", "bandwidth": 0.8}], "mark": {"type": "line", "strokeDash": [4, 3]}}
  ]
}
```

## Density

```vega-lite
{
  "description": "Density of observed response values",
  "data": {"values": [{"value": 1}, {"value": 2}, {"value": 2.2}, {"value": 3}, {"value": 4}]},
  "transform": [{"density": "value", "extent": [0, 5], "as": ["response", "density"]}],
  "mark": "area",
  "encoding": {"x": {"field": "response", "type": "quantitative"}, "y": {"field": "density", "type": "quantitative"}}
}
```

## Fold, calculate and filter

```vega-lite
{
  "description": "Folded estimates for two teams",
  "data": {"values": [{"phase": "Draft", "alpha": 2, "beta": 3}, {"phase": "Review", "alpha": 1, "beta": 2}]},
  "transform": [{"fold": ["alpha", "beta"], "as": ["team", "hours"]}, {"calculate": "datum.hours * 60", "as": "minutes"}, {"filter": "datum.minutes > 0"}],
  "mark": "bar",
  "encoding": {"x": {"field": "phase", "type": "nominal"}, "y": {"field": "minutes", "type": "quantitative"}, "color": {"field": "team", "type": "nominal"}}
}
```

## Generated sequence and reference rule

```vega-lite
{
  "description": "Generated sine curve with a zero reference rule",
  "layer": [
    {"data": {"sequence": {"start": 0, "stop": 6.3, "step": 0.1, "as": "x"}}, "transform": [{"calculate": "sin(datum.x)", "as": "y"}], "mark": "line", "encoding": {"x": {"field": "x", "type": "quantitative"}, "y": {"field": "y", "type": "quantitative"}}},
    {"data": {"values": [{"zero": 0}]}, "mark": {"type": "rule", "strokeDash": [3, 3]}, "encoding": {"y": {"field": "zero", "type": "quantitative"}}}
  ]
}
```

## Arc marks

```vega-lite
{
  "description": "Donut chart of review outcomes",
  "data": {"values": [{"outcome": "Ready", "count": 7}, {"outcome": "Revise", "count": 3}]},
  "mark": {"type": "arc", "innerRadius": 60},
  "encoding": {"theta": {"field": "count", "type": "quantitative"}, "color": {"field": "outcome", "type": "nominal"}}
}
```
