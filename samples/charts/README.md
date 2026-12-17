# Explore charts

Open [scientific-charts.md](scientific-charts.md) and run **MarkFolio: Open
Preview to the Side**. Each section is one `vega-lite` fence: a Vega-Lite 6
specification in strict JSON with its data inline, drawn as a static vector
figure. Start with
[irregular x and y](scientific-charts.md#irregular-x-and-y),
[asymmetric intervals](scientific-charts.md#asymmetric-intervals) or
[several series](scientific-charts.md#several-series), then copy one complete
fence into your own document.

| Chart | What to look for |
| --- | --- |
| [Irregular x and y](scientific-charts.md#irregular-x-and-y) | Points at uneven positions, with explicit axis domains |
| [Asymmetric intervals](scientific-charts.md#asymmetric-intervals) | Error bars from signed `yError` and `yError2` offsets |
| [Error band](scientific-charts.md#error-band) | A line inside a band from a lower to an upper field |
| [Log axes](scientific-charts.md#log-axes) | Both axes logarithmic over six orders of magnitude |
| [Heatmap](scientific-charts.md#heatmap-with-a-continuous-legend) | The sequential ramp and a gradient legend |
| [Distribution](scientific-charts.md#distribution-and-box-plot) | A histogram beside a box plot |
| [Facets](scientific-charts.md#facets) | One small chart per category |
| [Long labels](scientific-charts.md#long-labels) | Category names cut with an ellipsis at a fixed width |
| [Several series](scientific-charts.md#several-series) | The categorical palette, a legend, lines joined in `x` order |

## What to expect

[Time and transforms](transforms-and-time.md) adds UTC temporal axes,
regression, loess, density, fold/calculate/filter, generated sequences, area,
arc and reference-rule marks, plus fence ID/class attributes.

[Data from files](data-files.md) draws charts from a CSV, a JSON and a TSV
file in the `data` folder beside it: `"data": {"url": "data/rainfall.csv"}`.
To see a redraw, run **MarkFolio: Copy Samples to Folder…** first (the
installed copy is read-only) and open the copy's `charts/data-files.md`
beside its preview. In `data/rainfall.csv`, change February's
`52` to `90` and save: the rainfall chart is drawn again with a taller February
bar. Undo and save to restore it. Rename the file and the chart shows its
source card with `MD-RENDER-CHART-DATA-MISSING`; rename it back and the chart
returns.

The chart's text and axes take the page's text colour, and its data colours
follow the light or dark theme. Use the chart's buttons to copy its source or
reveal it in the editor. HTML, PDF and deck exports draw the same figure.
Word draws it as a picture when the export has a browser; without one, Word
shows the chart's source as code with a warning.

[chart-diagnostics.md](chart-diagnostics.md) holds deliberate problems: a
zero on a log axis, a lower error written with the wrong sign and data named
by a web address. Each section says which warning or error to expect and how to fix
it.

The [math and diagrams guide](../guide/math-and-diagrams.md#charts-vega-lite)
describes what a chart may contain, its limits and its diagnostics.
