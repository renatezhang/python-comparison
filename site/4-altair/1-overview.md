---
title: 1. Altair overview
short_title: 1. Overview
kernelspec:
  name: python3
  display_name: Python 3
downloads:
  - file: ../downloads/altair-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/altair-notebook.zip
    title: Notebook with all files (ZIP)
---

% The philosophy and the first chart on this page come from the notebooks.

In Altair (full name: Vega-Altair), charts are **described instead of drawn**: the code states which data is shown, with which marks, and which charts react to each other. 

The next pages build the astronaut dashboard with it, first as [four separate views](./2-part1-static-dashboard.md), then with [linked views](./3-part2-linked-views.md).

:::{dropdown} Altair's philosophy
```{embed} #altair-philosophy
```
:::

:::{note} When to use Altair
* **Good choice:** several charts that react to each other on a simple web page, written in Python only; exploring how groups in your data relate to each other.
* **Better alternatives:** [Matplotlib](../1-matplotlib/1-overview.md) or [Seaborn](../2-seaborn/1-overview.md) for full control over a figure in a paper; [Plotly](../3-plotly/1-overview.md) for a single interactive chart or for large tables.
* All five libraries are compared in the [overview](../0-choosing-a-library/1-overview.md).
:::

## Strengths and limits

:::{tip} 👍 **Strengths**
:icon: false
  * A selection in one chart updates the others, also on a web page and without Python. None of the other four libraries can do this for the complete dashboard.
  * Short code: the interaction is part of the chart description, and no code has to react to the mouse.
  * Altair counts, groups and stacks the data itself.
:::

:::{danger} 👎 **Limits**
:icon: false
  * Only the interactions that Altair offers are possible, and the layout can be controlled less than in Plotly or Bokeh.
  * Slow with large data: tables of more than 5,000 rows are refused until a setting is changed.
  * The web page contains all data, readable by anyone who opens it.
:::

## Getting started

Install the packages once, in a notebook cell:

```python
%pip install pandas altair
```

A first chart is a single statement after loading Altair. Here, `data` is a table with one row per mission and the columns `year`, `age` and `country`:

:::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from live_code import live_code
live_code("00_scatterplot.ipynb", ["first-look-altair-scatter"], setup=["first-look-data"],
          title="First chart with Altair: code to change and run", packages=["altair"])
```
:::

:::{dropdown} Expected result (already plotted)
```{embed} #first-look-altair-scatter
:remove-input: true
```
:::

The same chart in the other libraries is on the page Scatterplot and Histogram.