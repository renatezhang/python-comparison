---
title: "2. Part 1: Static dashboard"
kernelspec:
  name: python3
  display_name: Python 3
downloads:
  - file: ../downloads/bokeh-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/bokeh-notebook.zip
    title: Notebook with all files (ZIP)
---

% The code on this page, and most of the text about it, comes from notebooks/05_bokeh.ipynb.
% Edit the notebook for these parts, not this page.

This page builds the four views of the astronaut dashboard: the data is prepared, each view gets its own drawing function, and the views are then combined into one figure. The page has the same title and structure in every chapter, so the code can be compared tab by tab, for example with [Plotly](../3-plotly/2-part1-static-dashboard.md), the closest relative of Bokeh. Despite the title, the dashboard is not static: every chart reacts to the mouse, but the charts are not connected yet.

:::{hint} What is special about Bokeh
:class: dropdown
```{embed} #bokeh-static-comparison
```
:::

::::{div}
:class: wide

```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from live_code import expected_result, live_code
STYLE = ["bokeh-imports", "bokeh-data", "bokeh-figure"]
VIEWS = [*STYLE, "bokeh-scatter", "bokeh-line", "bokeh-stacking", "bokeh-bar", "bokeh-hist", "bokeh-layout"]
expected_result("05_bokeh.ipynb", ["bokeh-static-dashboard"], setup=VIEWS, packages=["bokeh"])
```

*The four views drawn with Bokeh. Move the mouse over a point to see its details. Drag in a chart to move it, or choose a zoom tool in the toolbar on the right; the last icon goes back to the start.*
::::

:::{note} How to read the code
```{embed} #bokeh-how-to-read-code
```
:::

## Preparing the data

The data is loaded and cleaned once, before any chart is drawn. All drawing functions below use the resulting table `df`.

:::{dropdown} Coding tips
```{embed} #bokeh-data-intro
```
:::

::::{div}
:class: wide

:::{dropdown} Show code
**Import the packages and load the data**

```{embed} #bokeh-imports
:remove-output: true
```

**Clean the data and set the shared colours**

```{embed} #bokeh-data
:remove-output: true
```

**An empty chart in the shared style**

```{embed} #bokeh-figure
:remove-output: true
```
:::

::::

## Drawing functions

```{embed} #bokeh-drawing-intro
```

::::::{div}
:class: wide

:::::{tab-set}

::::{tab-item} Scatter plot
:::{dropdown} Coding tips
```{embed} #bokeh-scatter-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code call the function and draw the chart.

```{code-cell} python
:tags: [remove-input]
live_code("05_bokeh.ipynb", ["bokeh-scatter", "bokeh-scatter-result"],
          setup=STYLE, title="Scatter plot: code to change and run",
          packages=["bokeh"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("05_bokeh.ipynb", ["bokeh-scatter-result"], setup=VIEWS, packages=["bokeh"])
```
:::
::::

::::{tab-item} Line chart
:::{dropdown} Coding tips
```{embed} #bokeh-line-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code call the function and draw the chart.

```{code-cell} python
:tags: [remove-input]
live_code("05_bokeh.ipynb", ["bokeh-line", "bokeh-line-result"],
          setup=STYLE, title="Line chart: code to change and run",
          packages=["bokeh"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("05_bokeh.ipynb", ["bokeh-line-result"], setup=VIEWS, packages=["bokeh"])
```
:::
::::

::::{tab-item} Bar chart
:::{dropdown} Coding tips
```{embed} #bokeh-bar-intro
```
:::

:::{dropdown} Run code
:open:
The first function is also used by the histogram. The last lines of the code call `draw_bar` and draw the chart.

```{code-cell} python
:tags: [remove-input]
live_code("05_bokeh.ipynb", ["bokeh-stacking", "bokeh-bar", "bokeh-bar-result"],
          setup=STYLE, title="Bar chart: code to change and run",
          packages=["bokeh"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("05_bokeh.ipynb", ["bokeh-bar-result"], setup=VIEWS, packages=["bokeh"])
```
:::
::::

::::{tab-item} Histogram
:::{dropdown} Coding tips
```{embed} #bokeh-hist-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code call the function and draw the chart. The function that counts the missions (`stacked_counts`) is in the tab *Bar chart*.

```{code-cell} python
:tags: [remove-input]
live_code("05_bokeh.ipynb", ["bokeh-hist", "bokeh-hist-result"],
          setup=[*STYLE, "bokeh-stacking"], title="Histogram: code to change and run",
          packages=["bokeh"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("05_bokeh.ipynb", ["bokeh-hist-result"], setup=VIEWS, packages=["bokeh"])
```
:::
::::

::::{tab-item} Title, legends, layout
:::{dropdown} Coding tips
```{embed} #bokeh-layout-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code draw the legends. `arrange` puts them together with the charts; it is used below, in *Putting it together*.

```{code-cell} python
:tags: [remove-input]
live_code("05_bokeh.ipynb", ["bokeh-layout", "bokeh-layout-result"],
          setup=STYLE, title="Title, legends, layout: code to change and run",
          packages=["bokeh"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("05_bokeh.ipynb", ["bokeh-layout-result"], setup=VIEWS, packages=["bokeh"])
```
:::
::::

:::::

::::::

## Putting it together

```{embed} #bokeh-static-intro
```

::::{div}
:class: wide

:::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
live_code("05_bokeh.ipynb", ["bokeh-static-dashboard"], setup=VIEWS,
          title="The whole dashboard: code to change and run", packages=["bokeh"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("05_bokeh.ipynb", ["bokeh-static-dashboard"], setup=VIEWS, packages=["bokeh"])
```
:::

:::{hint} Limits of the separate views
:class: dropdown
```{embed} #bokeh-static-limits
```
:::

::::
