---
title: 1. Bokeh overview
short_title: 1. Overview
kernelspec:
  name: python3
  display_name: Python 3
downloads:
  - file: ../downloads/bokeh-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/bokeh-notebook.zip
    title: Notebook with all files (ZIP)
---

% The philosophy and the first chart on this page come from the notebooks.

Bokeh is a set of building blocks for **interactive charts and applications in the web browser**. Charts, tools for selecting, and buttons are put together piece by piece, and Python can react to every click. The next pages build the astronaut dashboard with it, first as [four separate views](./2-part1-static-dashboard.md), then with [linked views](./3-part2-linked-views.md).

:::{note} When to use Bokeh
* **Good choice:** a custom interactive application in which Python calculates something new after every click, for your own work or for a group that has a server; an interactive chart that needs an exact layout.
* **Better alternatives:** [Plotly](../3-plotly/1-overview.md) for a single interactive chart with little code; [Altair](../4-altair/1-overview.md) for linked charts on a simple web page; [Matplotlib](../1-matplotlib/1-overview.md) or [Seaborn](../2-seaborn/1-overview.md) for figures in a paper.
* All five libraries are compared in the [overview](../0-general-comparison/1-overview.md).
:::

## Strengths and limits

* **Strengths**
    * The most building blocks for interaction: a rectangle that can be moved, clicks, tooltips, buttons, sliders and menus.
    * Linked charts are written in Python only, and they follow the mouse without a noticeable delay.
    * Exact control over sizes and positions.
    * A chart can be saved as a web page (HTML) that works without Python, with tooltips and zoom.
* **Limits**
    * Charts that are recalculated after a selection need running Python, a so-called Bokeh server. They cannot be saved as a web page.
    * More code than Plotly or Altair: there are no ready-made statistical charts, and own code decides what a click means (about 150 lines for the linked dashboard).
    * The web page contains all data, readable by anyone who opens it.

:::{dropdown} Bokeh's philosophy
```{embed} #bokeh-philosophy
```
:::

## Getting started

Install the packages once, in a notebook cell:

```python
%pip install pandas bokeh
```

A first chart takes a few lines: an empty chart is created and then filled with one layer of points per country. Here, `data` is a table with one row per mission and the columns `year`, `age` and `country`:

:::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from live_code import live_code
live_code("00_scatterplot.ipynb", ["first-look-bokeh-scatter"], setup=["first-look-data"],
          title="First chart with Bokeh: code to change and run", packages=["bokeh"])
```
:::

:::{dropdown} Expected result (already plotted)
```{embed} #first-look-bokeh-scatter
:remove-input: true
```
:::

Drag in the chart to move it, and use the toolbar next to it to zoom, to go back to the start and to save a picture. Tooltips are not switched on by default; the next page adds them. The same chart in the other libraries is on the page [Scatterplot and Histogram](../0-general-comparison/2-scatterplot.md).
