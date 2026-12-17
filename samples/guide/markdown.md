# Write a Markdown document

Open [the starter](../getting-started.md) beside its MarkFolio
preview. The examples below are complete Markdown files; follow a link to see
both the source and the result rather than copying a picture of the output.

## Text, lists and tables

Open [basics.md](../markdown/basics.md). Compare emphasis, strong
text, strikethrough, links, images, line breaks and code with their source. Tables align columns
using their delimiter row. Task markers become checkboxes in the preview; in
MarkFolio, clicking one updates the source as one undoable edit.

Use the table commands from the editor's context menu to format a table or add
and move rows and columns. Formatting changes the spacing around cells and
keeps their text. The complete command list is on the extension's page in the
Extensions view ("Commands").
Practise the editing commands on [authoring.md](../markdown/authoring.md),
and compare preview themes and a local stylesheet in
[themes and CSS](../markdown/themes-and-css.md). Both write to the file or the
folder's settings, so run **MarkFolio: Copy Samples to Folder…** first and work
in the copy; the installed copy is read-only.

## Headings, contents and notes

Open [structure.md](../markdown/structure.md). Follow the contents
links and compare automatic heading anchors with an explicit heading ID. The
Markdown Outline in the Explorer follows the current heading and lets you jump
through the document.

Footnotes connect a reference with its definition; MarkFolio offers hover and
keyboard-focus previews. Copy the reference and definition together. Inline
footnotes and definition lists are also shown in the feature samples, but other
renderers may accept different forms.

## Callouts and containers

Open [callouts.md](../markdown/callouts.md) to compare GitHub alerts,
Obsidian titles and folding, and Quarto-style callouts. Generic fenced
containers group content without requiring it to be a warning or a note.
Classes and attributes are sanitized; assigning a class does not grant a
document permission to load a stylesheet.

Universal accepts the implemented forms together. A flavor resolves syntax
with competing meanings, and a compatibility target reports forms another
renderer handles differently. See [compatibility](compatibility.md) before
publishing a document elsewhere.

## Metadata and HTML

Compare [YAML metadata](../markdown/metadata-yaml.md) and
[TOML metadata](../markdown/metadata-toml.md). Frontmatter goes at the
start of its own document; the `title` is used for the preview tab. Workspace
properties can also be edited through the Properties view when a workspace is
open.

Allowed inline and block HTML is sanitized before rendering. Use Markdown for
ordinary content and keep HTML simple. The
[restricted HTML example](../diagnostics/restricted-html.md)
explains removals and expected warnings. Scripts, event handlers and unsafe
resource references are not a way to add behavior to a document.

## Figures from plotting tools

A figure is an ordinary image: have your plotting tool save an SVG or PNG to a
stable path in the workspace, and reference it with image Markdown. The tool
and the language do not matter; the preview reads only the file.

The [figures sample](../figures/README.md) shows each step with real
files. [measurements.md](../figures/measurements.md) links
`figures/decay-python.png`, drawn by
[analysis/decay.py](../figures/analysis/decay.py) with matplotlib:
it creates the output's folder, then calls `savefig` with the path its task
passes. [analysis/decay.R](../figures/analysis/decay.R) does the
same for `figures/decay-r.png` with ggplot2's `ggsave`. Viewing these figures
runs nothing; only the tasks below run the programs.

To insert a saved file, paste it into the Markdown editor (dropping a file from
the Explorer or the system should work the same way but is not yet checked):
VS Code's built-in Markdown support writes the image link, and copies a file
from outside the workspace in beside the document. Save an untitled document
before pasting a figure, so the link has a folder to be relative to.

When the tool writes the file again under the same name, the open preview
shows the new figure in Screen, Document and Deck without an edit to the
Markdown; a write still in progress may show the image outlined as not loaded
until the tool finishes. A preview watches at most 1024 local images. Past
that, or where VS Code reports no file changes (some network or remote file
systems, and on Linux a
folder created inside another new folder in one step, as `mkdir -p
out/figures` or `os.makedirs` can make; VS Code may report no events for
such a folder, observed for minutes), run
**MarkFolio: Refresh Preview Files** after regenerating a figure.

SVG figures pass through a sanitizer: an SVG is shown as an image, never as
script, and an export embeds it only if the sanitizer's SVG image rules keep
all of it; otherwise it uses a PNG drawn from the SVG, and a Word export always
stores such a PNG beside the SVG for readers without SVG support. Both need a
browser for the export. Save a PNG directly when the figure must look the same
everywhere. Copying a plot from a tool's plot pane and pasting the image data
has not been qualified and may not work; saving to a file is the supported
route.

### Source and data links

A figure can record where it comes from in a small file beside it, named after
the image, such as the sample's
[decay-summary.svg.figure.json](../figures/figures/decay-summary.svg.figure.json)
beside `decay-summary.svg`. With the cursor in the image's
Markdown, **MarkFolio: Open Figure Source** opens the script or notebook that
makes it (at the recorded line) and **Open Figure Data** its input files, from
the editor's context menu (**Figure**) or the Command Palette. **Configure
Figure…** writes the file for you from a few pickers (it needs a trusted
workspace); you can also write it by hand. Paths are relative to the figure's
folder: that descriptor names `../analysis/summary.py` at line 33 as its
source and `../data/decay.csv` as its data. The PNG figures' descriptors, such
as [decay-python.png.figure.json](../figures/figures/decay-python.png.figure.json),
also name an environment file, the task and a staging file.

The file is optional and never changes how the figure renders or exports.
MarkFolio opens only the files it names, inside the workspace, and does not
search for a file that was moved: run Configure Figure again to point at its
new place. Configure Figure can also name the VS Code task that makes the
figure; nothing runs until you ask for it.

To try it, open the copy's `figures` folder as a trusted folder (run
**MarkFolio: Copy Samples to Folder…** first; the installed copy is read-only)
and open [measurements.md](../figures/measurements.md). Put the cursor in the
direct-write SVG's image and run **MarkFolio: Configure Figure…**: the pickers
offer the recorded source, data and task, and keeping each one writes
`decay-summary.svg.figure.json` again with the same paths. Press Escape at any
picker to leave the descriptor as it was; delete the copy to undo a write.

### Run a figure's task

MarkFolio runs plotting programs only through tasks you define in
`.vscode/tasks.json`, unchanged: the task's command, environment and working
folder are yours, and its output stays in the task's terminal. MarkFolio does
not look for Python, R or any other runtime and installs nothing; install the
language and its plotting packages yourself (for example `pip install
matplotlib`, or `install.packages("ggplot2")` in R) so the task runs from a
terminal first. Both commands below need a trusted workspace, ask once per
window before a task's first run, and start from the cursor in the image:

- **Run Figure Task** runs the task and returns. The task writes the figure
  wherever it likes, normally over the image itself, and the preview shows the
  new file as for any rewrite. Nothing is checked or kept: if the task fails
  halfway, the image is whatever the task left.
- **Rebuild Figure** (a PNG figure only) runs the task and waits for it. The
  task writes its PNG to a staging file instead of the figure, under
  `.markfolio/figure-staging/` of its workspace folder, as the descriptor's
  `producer.staging` names it (Configure Figure suggests the path). When the
  task exits with code 0, MarkFolio waits 2 seconds, reads the staging file,
  checks that it is a complete PNG within the size limits (16 MiB, 40 million
  pixels) and only then replaces the figure and records the published file's
  digest in the descriptor (`output`). A non-zero exit, no staging file, a
  damaged PNG or a figure changed meanwhile by another program publishes
  nothing: the figure and its descriptor stay as they were, and the staging
  file is left for you to inspect. An SVG figure stays an ordinary image: use
  Run Figure Task for it. A rebuild times out after 10 minutes
  (`markfolio.figures.taskTimeout`).
- **Rebuild Figure to New File…** is Rebuild Figure that leaves the figure
  alone: it asks for a new file name beside it (`decay-1.png`, then
  `decay-2.png`, …), publishes the task's PNG there without ever replacing a
  file, gives the new image a descriptor that labels it a snapshot of the
  original (the same source, data and environment, no task), and points the
  image's link at the new file. Undo puts the old link back; both images stay.

A task used by Rebuild Figure must keep three promises, which MarkFolio cannot
check: it writes only the staging file (never the figure itself), it finishes
every write, those of programs it starts included, before it exits, and it
writes nothing after that. A program that saves its plot in one call and then
exits keeps them; one that leaves a background process writing does not, and
should stay a Run Figure Task.

When MarkFolio cannot tell whether the task is still writing (the rebuild was
cancelled or timed out, the process ended without an exit code, the task was
started again during the run, or VS Code was reloaded mid-run), it leaves the
staging file *quarantined*: both commands refuse every figure made by that
task, and every figure sharing its staging file or image, until you run
**MarkFolio: Recover Figure Staging…**. While VS Code still lists the task as
running, recovery is refused and offers **Terminate Task**. Once the task and
anything it started have stopped, confirm: MarkFolio checks the staging file is
not changing for 2 seconds, deletes it and clears the quarantine. Recovery never
touches the figure. A `process` task whose program is not installed ends without
an exit code and is quarantined like a stopped one; a `shell` task reports a
failed exit instead.

Keep the staging files out of version control by adding this line to your
`.gitignore` (MarkFolio does not edit it):

```text
.markfolio/figure-staging/
```

The [figures sample](../figures/README.md) has one Python and one R
figure with their tasks and descriptors, ready to open as a workspace folder.

### Insert a notebook figure

**MarkFolio: Insert Notebook Figure…** copies a plot that a notebook open in
VS Code already shows into your document as an image file. Put the cursor
where the figure goes in a Markdown file (not untitled) and run the command from the
Command Palette or the editor's context menu (**Figure**). Choose the notebook
(skipped when only one is open), then the output: every stored output of every
cell is listed, one row each, and only an output holding a PNG image can be
imported; the other rows say why (SVG, JPEG, HTML, widgets and text are not
imported). The cells selected in the notebook only order the list.

- **What it copies.** The PNG the notebook stores for that output, as it is
  when you choose it. Nothing runs: no kernel, cell, script, HTML or widget,
  and the notebook is not changed. Running the cell again later does not change
  the imported file; import again to take the new plot.
- **Where it lands.** In the folder VS Code's `markdown.copyFiles.destination`
  setting gives the document, as for a pasted image (by default beside the
  document); a setting MarkFolio cannot read asks you for the folder instead.
  The name box suggests `<notebook>-cell<n>.png`; a name already taken gets
  `-1`, `-2` and so on, and an existing file is never replaced.
- **What it records.** A descriptor beside the image
  (`<image>.figure.json`) labels it a notebook snapshot: the notebook's path,
  the cell's position and a digest of its source, and the PNG's digest. An
  untitled notebook has no path, so the figure's source is known only until
  the notebook is closed; save the notebook first to find the cell later.
- **Back to the cell.** **Open Figure Source** on an imported figure selects
  its cell while the notebook stays open. Once the notebook was closed, it
  opens it again and looks for the cell by its source text: one match is
  selected, several are offered with the imported position first, and none
  leaves the notebook open with no cell selected. A cell is never chosen by its
  position alone.
- The command works in Restricted Mode, since it runs nothing. Undo removes the
  inserted Markdown only; the image and its descriptor stay. The imported
  figure is an ordinary PNG: it exports to HTML, PDF and Word like any other
  image, with the notebook closed.

## Add rich content or connected notes

Continue with [math, diagrams and code](math-and-diagrams.md), or open the
[workspace walkthrough](workspace.md) for wikilinks, tags, Backlinks and views.
The [export walkthrough](export.md) shows how the same document becomes HTML,
PDF or Word and how headings can form a deck.
