# Figures from plotting tools

Run **MarkFolio: Copy Samples to Folder…** first; the installed copy is read-only.

Open the copy's `figures` folder as the folder in VS Code: the descriptors name
the task's folder as this folder, the tasks are in its hidden `.vscode` folder,
and Rebuild Figure stages its output under `.markfolio/figure-staging/` here.
Rebuilding a figure rewrites its PNG and descriptor; deleting the copy undoes
that. Then open [measurements.md](measurements.md) and run **MarkFolio: Open
Preview to the Side**. The document shows two PNG figures of the same data,
each with its own program and task: one drawn by Python with matplotlib, one
that R draws with ggplot2 once you rebuild it (the one shipped here is
illustrative). Each figure has a descriptor beside it
(`figures/<image>.figure.json`) that names its source program, its data and the
VS Code task that makes it; the tasks are in `.vscode/tasks.json`.
It also includes a direct-write SVG and a notebook with a stored PNG output.

## Before you start

MarkFolio does not install plotting tools. Navigation needs nothing; running a
figure's task needs its language:

- the Python figure: Python 3 on the `PATH` as `python3` (`python` on Windows)
  with matplotlib, for example `pip install matplotlib`;
- the R figure: R with `Rscript` on the `PATH` and ggplot2, for example
  `install.packages("ggplot2")` in R.

Running a task needs a trusted workspace. The PNGs in `figures/` are
included so the document shows without running anything. `decay-python.png` is
what `decay.py` draws. `decay-r.png` is illustrative: it was drawn with
matplotlib in ggplot2's style, and `decay.R` was not run to make it. The first
rebuild of it replaces it with what `decay.R` draws with ggplot2 on your
machine.

## Try these features

Put the cursor in one of the document's images, then open the editor's context
menu and its **Figure** submenu, or run the commands from the Command Palette.
Step 1 only opens files and step 4 only writes a descriptor; neither runs a
program. Steps 2 and 3 run a program on your machine, after you confirm:

1. **MarkFolio: Open Figure Source** opens `decay.py` or `decay.R`, and **Open
   Figure Data** opens `decay.csv`. Both work in Restricted Mode.
2. **MarkFolio: Rebuild Figure** runs the figure's task once you confirm it. The
   task writes its PNG into `.markfolio/figure-staging/`; MarkFolio waits for it
   to finish, checks the PNG and only then replaces the figure, which the
   preview shows at once. The descriptor records the published file's digest
   (`output`). If the task fails, writes nothing or writes a damaged file, the
   figure stays as it was and the message says why.
3. On the **Direct-write SVG**, **MarkFolio: Run Figure Task** runs
   `analysis/summary.py`, which needs only Python's standard library and writes
   `figures/decay-summary.svg` directly. This command does not wait for or check
   the result. Its descriptor omits `producer.staging`; Managed Rebuild accepts
   PNGs only. Running either PNG task this way writes only its staging file,
   so those figures do not change.
4. **MarkFolio: Configure Figure…** walks through the source, data and task of
   an image and writes its descriptor; the
   [Markdown guide](../guide/markdown.md#source-and-data-links) has the
   exercise.

The PNG descriptors include line locators at `savefig` / `ggsave`, environment
dependency lists and the shipped bytes' actual SHA-256 digests. **Open Figure
Data** offers both data and environment files. MarkFolio only records these
lists; it does not install dependencies. They are examples, not environment locks.

## Keep the original, import a notebook, or recover a run

- **MarkFolio: Rebuild Figure to New File…** runs a PNG producer and publishes a
  fresh copy, updating this Markdown image link. Its new descriptor records a
  `figure-rebuild` snapshot; the original keeps its producer.
- Open [analysis/decay.ipynb](analysis/decay.ipynb), then return to
  `measurements.md` and run **MarkFolio: Insert Notebook Figure…**. Choose its
  stored PNG output; no execution or Python kernel is required to import it.
  VS Code needs a notebook provider, such as Jupyter, to open the file as a notebook.
  The published descriptor records a `notebook-output` snapshot, output digest
  and cell locator. Close the notebook and try **Open Figure Source** on the
  imported image to test finding the cell by its source digest.
- If a rebuild was interrupted and left staging state, run **MarkFolio: Recover
  Figure Staging…** and follow its inspection/discard choices before rebuilding
  again. Do not create a fake interrupted run in the source collection.
  `markfolio.figures.taskTimeout` controls how long a rebuild waits (600 seconds
  by default); a timeout publishes nothing.
- Editing a local image file refreshes its preview automatically. Run
  **MarkFolio: Refresh Preview Files** to request a refresh manually; navigation
  and refresh do not execute a producer.

The [Markdown guide](../guide/markdown.md#figures-from-plotting-tools)
explains what a figure's task must do and how to recover a rebuild that was
interrupted. The `.gitignore` here keeps the staging folder out of version
control, as the guide suggests for your own projects.
