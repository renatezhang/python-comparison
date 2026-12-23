---
title: 1. Seaborn overview
short_title: 1. Overview
kernelspec:
  name: python3
  display_name: Python 3
downloads:
  - file: ../downloads/seaborn-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/seaborn-notebook.zip
    title: Notebook with all files (ZIP)
---

% The philosophy and the first chart on this page come from the notebooks.

Seaborn draws **statistical charts from a table** with very little code. It is built on top of Matplotlib. The next pages build the astronaut dashboard with it, first as a [static figure](./2-part1-static-dashboard.md), then with [linked views](./3-part2-linked-views.md).

:::{note} When to use Seaborn
* **Good choice:** a quick look at your data, or a statistical chart for a report or a paper: groups in different colours, distributions, averages with error bars.
* **Better alternatives:** [Matplotlib](../1-matplotlib/1-overview.md) for full control over every detail; Plotly, Altair or Bokeh for interactive charts on a website.
* All five libraries are compared in the [overview](../0-general-comparison/1-overview.md).
:::

## Strengths and limits

* **Strengths**
    * Short code: one line can group, count, colour and label the data.
    * Statistical charts are built in, for example distributions and averages with error bars.
    * The result is a Matplotlib figure: every detail can still be changed, and it can be saved in print quality (PNG, SVG, PDF).
* **Limits**
    * No interaction of its own: the linked dashboard needs the same code as in Matplotlib (about 250 lines).
    * Changing its default look often needs Matplotlib as well.
    * Slow with very large tables (about 7 seconds for a million points).

:::{dropdown} Seaborn's philosophy
```{embed} #seaborn-philosophy
```
:::

## Getting started

Install the packages once, in a notebook cell. Matplotlib is installed together with Seaborn:

```python
%pip install pandas seaborn
```

A first chart takes two lines, one of them for loading Seaborn. Here, `data` is a table with one row per mission and the columns `year`, `age` and `country`:

:::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from live_code import live_code
live_code("00_scatterplot.ipynb", ["first-look-seaborn-scatter"], setup=["first-look-data"],
          title="First chart with Seaborn: code to change and run", packages=["matplotlib", "seaborn"])
```
:::

:::{dropdown} Expected result (already plotted)
```{embed} #first-look-seaborn-scatter
:remove-input: true
```
:::

The colours, the legend and the axis labels come from the table; in Matplotlib, each of them needs its own line of code. The same chart in the other libraries is on the page [Scatterplot and Histogram](../0-general-comparison/2-scatterplot.md).
