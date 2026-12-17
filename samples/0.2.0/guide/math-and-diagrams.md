# Math, diagrams and code

Open [the starter](../getting-started.md) in MarkFolio to see a small
equation, Mermaid diagram and code block together. The galleries below expand
those examples without requiring you to assemble a document from fragments,
and the [chart samples](#charts-vega-lite) add Vega-Lite charts.

## Math

Use the [math index](../math/README.md) to start with
[inline dollars](../math/syntax.md#syntax-inline-dollar),
[display blocks](../math/syntax.md#syntax-display-block)
and [fenced math](../math/syntax.md#syntax-fenced).
The same gallery shows GitHub's dollar-backtick form and formulas inside lists,
tables and other Markdown constructs.

For TeX notation, browse
[fractions, roots and scripts](../math/base-tex.md#base-fractions-roots-scripts),
[arrays](../math/base-tex.md#base-arrays) and
[large operators](../math/base-tex.md#base-big-operators-and-functions).
MathJax 4 typesets the equations; a Word export uses editable equations where
conversion succeeds.

The package gallery includes advanced examples.
[Chemistry](../math/packages.md#mhchem)
uses `mhchem`, which is on by default. The
[HTML-related TeX commands](../math/trusted-commands.md#html)
have a page of their own because they depend on the host's math permissions. VS Code grants them in a trusted
workspace; in Restricted Mode they are off, and those commands no longer apply
their class, style or id. Read a warning or source fallback with that case's explanation.

Definitions made by `newcommand` can affect later formulas in the same document.
Copy the definitions with the expressions that use them, and preview the whole
document when checking the result.

## Mermaid

Start at the [diagram index](../mermaid/README.md), then try
[flowcharts](../mermaid/diagrams.md#flowchart-decisions-and-subgraphs)
and [local node styling](../mermaid/styling.md#style-flowchart-node).
The gallery explains each diagram before its fence and includes normal/styled
pairs where a comparison helps.

The diagram follows the preview theme. Use its focus view for a wide diagram
and its toolbar to copy source, download SVG or save PNG. In exports a browser
draws static diagrams; without one, document exports retain the source.

A diagram whose layout takes longer than
`markfolio.preview.diagrams.layoutTimeout` (15 seconds by default) is abandoned
and shows `MD-LIMIT-MERMAID-LAYOUT-TIMEOUT` with a **Retry** button, while the
other diagrams still render. Raise the setting for a very large diagram, then
choose **Retry**; **Reset Setting** from its gear in Settings restores it.

Local Mermaid `style` and `classDef` declarations can be used under the normal
strict policy. Mermaid frontmatter configuration and init directives are
different: an untrusted host ignores them and reports
`MD-SECURITY-MERMAID-CONFIG-IGNORED`. Only the host can permit author
configuration, and host-owned security and theme choices still apply. See the
[configuration comparison](../mermaid/styling.md#style-config-palette)
for the intended difference.

The [Mermaid fallbacks](../diagnostics/mermaid-fallbacks.md)
deliberately demonstrate invalid syntax, an unbundled diagram type, a blocked
resource and theme requests the host overrides, and explain each outcome; a
gallery diagram that needs a PNG fallback says so in its case. The gallery
does not promise every diagram type has identical preview, PDF and Word layout.

## Charts (Vega-Lite)

Open the [chart index](../charts/README.md) and
[scientific-charts.md](../charts/scientific-charts.md) beside its
preview. A fence whose info string is `vega-lite` holds one
[Vega-Lite 6](https://vega.github.io/vega-lite/) specification, and MarkFolio
draws it as a static vector figure. Start with the point chart in
[irregular x and y](../charts/scientific-charts.md#irregular-x-and-y):
copy its whole fence into your own document to begin a chart of your own.

The body is strict JSON, as the Vega-Lite editor exports it: no comments,
trailing commas or repeated keys. Only the lower-case word `vega-lite` makes a
chart; `vl`, `Vega-Lite` and an indented block stay code. An attribute block
after the word (`{#fig-depth .wide}`) decorates the chart's element; the size,
data and styling come from the spec. The `description`, else the `title`, is
the name a screen reader announces, so give one.

**What a chart may contain.** MarkFolio draws a subset of Vega-Lite: the
common marks (`point`, `line`, `bar`, `area`, `rect`, `rule`, `text`, `tick`,
`arc` and more), the composite `errorbar`, `errorband` and `boxplot`, the
usual transforms (`aggregate`, `bin`, `filter`, `calculate`, `fold`,
`density`, `regression`, `loess` and others), layers, facets, concatenation
and `repeat`, and styling through `config`. A property outside the supported
subset refuses the whole chart with
`MD-RENDER-CHART-UNSUPPORTED-PROPERTY`, which names the property by its JSON
path; nothing is dropped silently. Charts are static: selections, bindings,
tooltips and links are not drawn, and a spec cannot set a font family.

**Data inline or from a file.** Write the rows as `"data": {"values": [...]}`,
one JSON object per row, generate them with `sequence`, or name a local data
file with `"data": {"url": "data/rainfall.csv"}`
([data from files](../charts/data-files.md); the
[chart index](../charts/README.md#what-to-expect) has an edit to try
and how to undo it):

- The `url` is a path relative to the document, as an image's is: `data/rainfall.csv`
  and `../shared/runs.json` work. A web address, a `file:` URL, a path starting
  with `/`, a drive letter, a backslash, `?` or `#` is refused with
  `MD-RENDER-CHART-DATA-URL`, and so is a file outside the folders the
  document may show images from (`MD-SECURITY-PATH-OUTSIDE-ROOT`).
- The file is UTF-8 CSV, TSV or JSON, and its name must end in `.csv`, `.tsv`
  or `.json` (any case) even when `format.type` is given; another name is
  refused with `MD-RENDER-CHART-DATA` before anything is read, and so is a
  name that is a link to a file named otherwise. `format.type`, when given,
  chooses how the file is read; otherwise its extension does. A JSON file holds
  an array of rows, or an object whose `format.property` names one
  (`"format": {"property": "results.rows"}`).
- CSV and TSV cells are text until the chart reads them: a field the encoding
  reads as `quantitative` or `temporal` is parsed as a number or a date, and
  `"format": {"parse": {"mm": "number"}}` types a field yourself.
- A missing file is `MD-RENDER-CHART-DATA-MISSING`; the chart is drawn once it
  exists. A file that is not UTF-8, or whose CSV or JSON is malformed, is
  `MD-RENDER-CHART-DATA` with the file's line and column.
- The VS Code preview watches each data file, as it watches images, also in
  Restricted Mode: rewriting the file draws the chart again. Where VS Code
  reports no change, run **MarkFolio: Refresh Preview Files**.
- An untitled document has no folder, so its charts that name files show their
  source with `MD-RENDER-CHART-DATA-UNAVAILABLE`; save it first.

CSV text written in `values` is refused with `MD-RENDER-CHART-DATA`: put it in
a file. A file's rows count toward the chart's row limit with its inline rows.

**The same figure everywhere.** A chart has no local time zone: dates and
time units are read and drawn as UTC on every machine, a date-time string
without an offset is read as UTC, and numbers are formatted in `en-US` unless
the spec's `config.locale` says otherwise. `random()` is seeded, so a jittered
chart is the same at every render. `now()` is refused, since the clock has no
fixed value. Without a `width` and `height`, a chart is 480 by 300 pixels (the
Vega-Lite editor uses 200 by 200); a wider chart scales down to fit its
column and never scales up. `"container"` sizes are refused.

**Light and dark.** Text, axes and legends take the page's text colour, so the
chart reads on either theme. Data colours come from an eight-colour palette
safe for colour-blind readers and a sequential ramp, each with a light and a
dark set; the preview draws the set of the current theme, and switching
themes draws the charts again. Colours your spec gives are drawn as given.

**Limits.** Each chart has a budget, and a document's charts share one. Past
a budget, the chart shows its source card with an `MD-LIMIT-CHART-*`
diagnostic; nothing is drawn in part.

| Limit | Default |
| --- | --- |
| Spec length | 1 MiB |
| Nesting of arrays and objects | 64 levels |
| Data rows, before and after transforms (a data file's included) | 20,000 |
| One data file | 8 MiB |
| A document's data files | 32 MiB in all, 100 files |
| Drawn items, axes and labels included | 25,000 |
| One chart's drawing | 8 MiB, 5 seconds, 256 MB of memory (VS Code and exports) |
| Charts in a document | 100 |
| A document's drawings | 32 MiB in all (12 MiB in the VS Code preview), 15 seconds in all |

The memory limit holds in the VS Code preview and in every export.

To stay within them, aggregate or bin the data before inlining it, or split
the chart or the document.

**The statistical rules.** The meaning is Vega-Lite's, and MarkFolio reports
what Vega-Lite would otherwise hide:

- `xError2` and `yError2` are signed lower offsets: the interval's lower end
  is the value plus `yError2`, so write a lower error as a negative number
  ([asymmetric intervals](../charts/scientific-charts.md#asymmetric-intervals)).
  An interval that does not contain its value is drawn as written with one
  `MD-RENDER-CHART-INTERVAL` warning.
- Lines and areas join their points in `x` order, whatever the order of the
  rows ([several series](../charts/scientific-charts.md#several-series));
  an `order` channel joins them in the order of another field.
- A position that is not a finite number (a `null`, text that did not parse,
  or zero or less on a log scale) is left out: the point is not drawn, a line
  breaks there, and the axis's domain ignores it, so one zero does not cost the
  whole figure. One `MD-RENDER-CHART-NONFINITE` warning counts the rows left
  out ([a zero on a log axis](../charts/chart-diagnostics.md#a-zero-on-a-log-axis)).
- A chart whose filters leave no row is drawn with its axes alone and
  `MD-RENDER-CHART-EMPTY`.

**Diagnostics.** A chart that cannot be drawn shows a card with the message,
a hint and the source, and the Problems panel has the same entry. The common
ones:

| Code | What to do |
| --- | --- |
| `MD-RENDER-CHART-INVALID-JSON` | Fix the JSON at the line and column given |
| `MD-RENDER-CHART-UNSUPPORTED-PROPERTY` | Remove or change the property named by its JSON path |
| `MD-RENDER-CHART-DATA-URL` | Write `data.url` as a path relative to the document, or inline the rows as `"values"` |
| `MD-RENDER-CHART-DATA` | Write `values` as a JSON array of objects; fix the data file at the line and column given |
| `MD-RENDER-CHART-DATA-MISSING` | Create the file, or correct `data.url` |
| `MD-RENDER-CHART-DATA-UNAVAILABLE` | Save the document in a local folder and open it in the MarkFolio preview or export it |
| `MD-RENDER-CHART-VERSION` | Set `$schema` to the Vega-Lite 6 schema, or remove it |
| `MD-RENDER-CHART-COMPILE` | Fix the spec as Vega-Lite's message says; check each field an expression reads |
| `MD-RENDER-CHART-NONFINITE`, `-INTERVAL`, `-EMPTY` | Check the rows the warning counts; the chart is drawn |
| `MD-SECURITY-CHART-BLOCKED` | Remove the link, image or URL: a chart cannot load or link to anything |
| `MD-RENDER-CHART-UNAVAILABLE` | This host cannot draw charts; open the document in the MarkFolio preview or export it |

[chart-diagnostics.md](../charts/chart-diagnostics.md) contains diagnostic examples
with their fixes.

**Exports.** HTML, PDF and deck exports draw the same vector chart with real,
selectable text, the chart font embedded once. PDF and Word documents use the
light set of colours; an HTML export and a deck use their profile's scheme.
Word gets an SVG picture with a PNG copy for older readers, drawn by the
export's browser; without one, Word shows the chart's source as code. An
export reads a chart's data files as the preview does and writes only the
drawing, never the data; the export's manifest lists each file read. Use the
chart's buttons in the preview to copy its source or reveal it in the editor.

## Highlighted code

Open the [code gallery](../code/README.md) and
[highlighting sample](../code/highlighting.md). A fence's language
name selects highlighting; an unknown name keeps a readable code block.
MarkFolio's 105-language catalog includes common aliases, and its colors follow
the editor's theme. Code fences display source; they do not execute it.

Use the [compatibility guide](compatibility.md) when a destination supports a
different math or Mermaid fence form, and the [export guide](export.md) for
browser prerequisites and format differences.
