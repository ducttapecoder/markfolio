# Decay measurements

Activity of the sample over ten seconds, from [the measurements](data/decay.csv).
The same data is plotted twice, by two programs in two languages, each run by
its own VS Code task.

## Python

![Activity against time, plotted with matplotlib](figures/decay-python.png)

Made by [decay.py](analysis/decay.py) through the task
`figure: decay (Python)`.

## R

![Activity against time, an illustrative plot in ggplot2's style](figures/decay-r.png)

Made by [decay.R](analysis/decay.R) through the task `figure: decay (R)`. The
image shipped here is illustrative: it was drawn with matplotlib in ggplot2's
style, not by running `decay.R`. Rebuild Figure replaces it with what `decay.R`
draws with ggplot2.

The activity halves about every 2.3 seconds in both plots, as it should: the
figures differ only in style.

## Direct-write SVG

![Decay summary: activity falls from 1000 to 50 counts per second over ten seconds](figures/decay-summary.svg)

[summary.py](analysis/summary.py) uses only Python's standard library. Run
**MarkFolio: Run Figure Task** with the cursor in this image to write the SVG
directly. Its descriptor has no staging path: Managed Rebuild accepts PNGs only.

## Stored notebook output

[decay.ipynb](analysis/decay.ipynb) contains one code cell and a stored PNG of
the Python plot. Open the notebook, return here and run **MarkFolio: Insert
Notebook Figure…** to import that output beside this document. No kernel run is
needed. The new descriptor records the cell source digest and the PNG digest;
**Open Figure Source** can find the cell after the notebook is closed and reopened.
