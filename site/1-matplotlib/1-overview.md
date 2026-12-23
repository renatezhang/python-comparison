---
title: 1. Matplotlib overview
short_title: 1. Overview
kernelspec:
  name: python3
  display_name: Python 3
downloads:
  - file: ../downloads/matplotlib-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/matplotlib-notebook.zip
    title: Notebook with all files (ZIP)
---

% The text on this page comes from the slides, the philosophy and the first chart from the notebooks.

Matplotlib is the foundation of plotting in Python and the standard choice for **exact pictures for papers**. 

The next pages build the astronaut dashboard with it, first as a [static figure](./2-part1-static-dashboard.md), then with [linked views](./3-part2-linked-views.md).

:::{dropdown} Matplotlib's philosophy
```{embed} #matplotlib-philosophy
```
:::

:::{note} When to use Matplotlib
* **Good choice:** a figure for a report or a paper, especially when you need full control over its look.
* **Better alternatives:** [Seaborn](https://seaborn.pydata.org/) for quick statistical charts; Plotly, Altair or Bokeh for interactive charts on a website.
* All five libraries are compared in the [overview](../0-choosing-a-library/1-overview.md).
:::

## Strengths and limits

:::{tip} 👍 **Strengths**
:icon: false
  * Widely used for figures in scientific papers.
  * Full control over every line, label and colour.
  * Saves images in print quality (PNG, SVG, PDF).
:::

:::{danger} 👎 **Limits**
:icon: false
  * Interaction is possible, but every part of it must be programmed by hand (about 250 lines for the linked dashboard).
:::



## Getting started

Install the packages once, in a notebook cell:

```python
%pip install pandas matplotlib
```

A first chart takes five lines. Here, `data` is a table with one row per mission and the columns `year`, `age` and `country`:

:::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from live_code import live_code
live_code("00_scatterplot.ipynb", ["first-look-matplotlib-scatter"], setup=["first-look-data"],
          title="First chart with Matplotlib: code to change and run")
```
:::

:::{dropdown} Expected result (already plotted)
```{embed} #first-look-matplotlib-scatter
:remove-input: true
```
:::

The same chart in the other libraries is on the page [Scatterplot and Histogram](../0-choosing-a-library/2-scatterplot.md).
