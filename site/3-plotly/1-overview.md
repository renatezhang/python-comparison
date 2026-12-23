---
title: 1. Plotly overview
short_title: 1. Overview
kernelspec:
  name: python3
  display_name: Python 3
downloads:
  - file: ../downloads/plotly-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/plotly-notebook.zip
    title: Notebook with all files (ZIP)
---

% The philosophy and the first chart on this page come from the notebooks.

Plotly draws **interactive charts in the web browser**. Tooltips, zoom and a clickable legend are part of every chart, without extra code. The next pages build the astronaut dashboard with it, first as [four separate views](./2-part1-static-dashboard.md), then with [linked views](./3-part2-linked-views.md).

:::{note} When to use Plotly
* **Good choice:** an interactive chart for a website or a colleague, saved as a single file; a quick look at your data in which single points can be identified.
* **Better alternatives:** [Matplotlib](../1-matplotlib/1-overview.md) or [Seaborn](../2-seaborn/1-overview.md) for figures in a paper; [Altair](../4-altair/1-overview.md) for charts that react to each other on a web page.
* All five libraries are compared in the [overview](../0-general-comparison/1-overview.md).
:::

## Strengths and limits

* **Strengths**
    * Interactive from the start: tooltips, zoom, a legend that hides groups, and a download button need no code.
    * Short code: common charts need one line.
    * The result is a web page (HTML) that works without Python and can be sent as a file.
* **Limits**
    * A selection in one chart does not update the others. This would need an additional package and running Python.
    * The web page contains all data, readable by anyone who opens it.
    * Saving pictures in print quality from Python needs an additional package.

:::{dropdown} Plotly's philosophy
```{embed} #plotly-philosophy
```
:::

## Getting started

Install the packages once, in a notebook cell:

```python
%pip install pandas plotly
```

A first chart takes two lines, one of them for loading Plotly. Here, `data` is a table with one row per mission and the columns `year`, `age` and `country`:

:::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from live_code import live_code
live_code("00_scatterplot.ipynb", ["first-look-plotly-scatter"], setup=["first-look-data"],
          title="First chart with Plotly: code to change and run", packages=["plotly"])
```
:::

:::{dropdown} Expected result (already plotted)
```{embed} #first-look-plotly-scatter
:remove-input: true
```
:::

Move the mouse over a point to see its values, drag in the chart to zoom in, and click a country in the legend to hide it. The same chart in the other libraries is on the page [Scatterplot and Histogram](../0-general-comparison/2-scatterplot.md).
