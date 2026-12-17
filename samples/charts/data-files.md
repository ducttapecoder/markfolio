# Charts from data files

A chart can read its rows from a CSV, TSV or JSON file beside the document
instead of holding them inline. Each fence below names a file in the
`data` folder with `"data": {"url": ...}`, a path relative to this
document, as an image's is. Edit a file and the preview draws the chart again;
an export reads the files too and writes only the drawings. To edit one, run
**MarkFolio: Copy Samples to Folder…** first; the installed copy is read-only.

The file must lie inside the folders the document may show images from, be
UTF-8 text, and stay within the data limits (8 MiB a file, 20,000 rows a
chart by default). The
[math and diagrams guide](../guide/math-and-diagrams.md#charts-vega-lite)
gives the rules; [chart-diagnostics.md](chart-diagnostics.md#data-from-the-web)
shows what happens to a `url` that is not a local path.

## Monthly rainfall from a CSV file

[`data/rainfall.csv`](data/rainfall.csv) has a header row and one row per
month. Its cells are text until the chart reads them: `mm` is encoded as
`quantitative`, so it is read as a number.

```vega-lite
{
  "description": "Bar chart of monthly rainfall from a CSV file",
  "title": "Monthly rainfall at the north station",
  "data": {"url": "data/rainfall.csv"},
  "width": 420,
  "height": 220,
  "mark": "bar",
  "encoding": {
    "x": {"field": "month", "type": "nominal", "sort": null, "title": "Month"},
    "y": {"field": "mm", "type": "quantitative", "title": "Rainfall (mm)"}
  }
}
```

## Growth curves from a JSON file

[`data/growth.json`](data/growth.json) keeps its rows under `results.rows`,
beside other fields; `format.property` names the array to read.

```vega-lite
{
  "description": "Line chart of optical density over time for three strains, from a JSON file",
  "title": "Growth of three strains",
  "data": {"url": "data/growth.json", "format": {"property": "results.rows"}},
  "width": 420,
  "height": 220,
  "mark": {"type": "line", "point": true},
  "encoding": {
    "x": {"field": "hours", "type": "quantitative", "title": "Time (h)"},
    "y": {"field": "od", "type": "quantitative", "title": "OD600"},
    "color": {"field": "strain", "type": "nominal", "title": "Strain"}
  }
}
```

## Daily visits from a TSV file with explicit types

[`data/visits.tsv`](data/visits.tsv) is tab-separated. `format.parse` types
its fields itself: `day` as a date (read as UTC, so the axis is the same on
every machine) and `visits` as a number.

```vega-lite
{
  "description": "Area chart of daily visits from a TSV file",
  "title": "Visits per day",
  "data": {"url": "data/visits.tsv", "format": {"parse": {"day": "date", "visits": "number"}}},
  "width": 420,
  "height": 200,
  "mark": {"type": "area", "line": true},
  "encoding": {
    "x": {"field": "day", "type": "temporal", "timeUnit": "yearmonthdate", "axis": {"format": "%b %d"}, "title": "Day"},
    "y": {"field": "visits", "type": "quantitative", "title": "Visits"}
  }
}
```
