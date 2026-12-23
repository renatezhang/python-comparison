---
title: "2. Part 1: Static dashboard"
kernelspec:
  name: python3
  display_name: Python 3
downloads:
  - file: ../downloads/plotly-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/plotly-notebook.zip
    title: Notebook with all files (ZIP)
---

% The code on this page, and most of the text about it, comes from notebooks/03_plotly.ipynb.
% Edit the notebook for these parts, not this page.

This page builds the four views of the astronaut dashboard: the data is prepared, each view gets its own drawing function, and the views are then combined into one figure. Despite the title, the figure is not static: every chart reacts to the mouse, but the charts are not connected yet.

::::{div}
:class: wide

```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from live_code import expected_result, live_code
VIEWS = ["plotly-imports", "plotly-data", "plotly-scatter", "plotly-line",
         "plotly-stacking", "plotly-bar", "plotly-hist", "plotly-layout"]
expected_result("03_plotly.ipynb", ["plotly-static-dashboard"], setup=VIEWS, packages=["plotly"])
```

*The four views drawn with Plotly. Move the mouse over a point to see its details, or drag in a chart to zoom in; a double-click zooms out again.*
::::

:::{note} How to read the code
```{embed} #plotly-how-to-read-code
```
:::

## Preparing the data

The data is loaded and cleaned once, before any chart is drawn. All drawing functions below use the resulting table `df`.

:::{dropdown} Coding tips
```{embed} #plotly-data-intro
```
:::

::::{div}
:class: wide

:::{dropdown} Show code
**Import the packages and load the data**

```{embed} #plotly-imports
:remove-output: true
```

**Clean the data and set the shared style**

```{embed} #plotly-data
:remove-output: true
```
:::

::::

## Drawing functions

```{embed} #plotly-drawing-intro
```

::::::{div}
:class: wide

:::::{tab-set}

::::{tab-item} Scatter plot
:::{dropdown} Coding tips
```{embed} #plotly-scatter-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code call the function and draw the chart.

```{code-cell} python
:tags: [remove-input]
live_code("03_plotly.ipynb", ["plotly-scatter", "plotly-scatter-result"],
          setup=["plotly-imports", "plotly-data"], title="Scatter plot: code to change and run",
          packages=["plotly"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("03_plotly.ipynb", ["plotly-scatter", "plotly-scatter-result"],
                setup=["plotly-imports", "plotly-data"], packages=["plotly"], width=1000)
```
:::
::::

::::{tab-item} Line chart
:::{dropdown} Coding tips
```{embed} #plotly-line-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code call the function and draw the chart.

```{code-cell} python
:tags: [remove-input]
live_code("03_plotly.ipynb", ["plotly-line", "plotly-line-result"],
          setup=["plotly-imports", "plotly-data"], title="Line chart: code to change and run",
          packages=["plotly"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("03_plotly.ipynb", ["plotly-line", "plotly-line-result"],
                setup=["plotly-imports", "plotly-data"], packages=["plotly"], width=1000)
```
:::
::::

::::{tab-item} Bar chart
:::{dropdown} Coding tips
```{embed} #plotly-bar-intro
```
:::

:::{dropdown} Run code
:open:
The first three functions are also used by the histogram. The last lines of the code call `draw_bar` and draw the chart.

```{code-cell} python
:tags: [remove-input]
live_code("03_plotly.ipynb", ["plotly-stacking", "plotly-bar", "plotly-bar-result"],
          setup=["plotly-imports", "plotly-data"], title="Bar chart: code to change and run",
          packages=["plotly"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("03_plotly.ipynb", ["plotly-stacking", "plotly-bar", "plotly-bar-result"],
                setup=["plotly-imports", "plotly-data"], packages=["plotly"], width=1000)
```
:::
::::

::::{tab-item} Histogram
:::{dropdown} Coding tips
```{embed} #plotly-hist-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code call the function and draw the chart. The functions for the stacked bars (`stacked_counts` and `add_stacked_bars`) are in the tab *Bar chart*.

```{code-cell} python
:tags: [remove-input]
live_code("03_plotly.ipynb", ["plotly-hist", "plotly-hist-result"],
          setup=["plotly-imports", "plotly-data", "plotly-stacking"], title="Histogram: code to change and run",
          packages=["plotly"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("03_plotly.ipynb", ["plotly-hist", "plotly-hist-result"],
                setup=["plotly-imports", "plotly-data", "plotly-stacking"], packages=["plotly"], width=1000)
```
:::
::::

::::{tab-item} Title, legends, layout
:::{dropdown} Coding tips
```{embed} #plotly-layout-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code call the functions and draw the empty layout.

```{code-cell} python
:tags: [remove-input]
live_code("03_plotly.ipynb", ["plotly-layout", "plotly-layout-result"],
          setup=["plotly-imports", "plotly-data"], title="Title, legends, layout: code to change and run",
          packages=["plotly"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("03_plotly.ipynb", ["plotly-layout-result"], setup=VIEWS, packages=["plotly"])
```
:::
::::

:::::

::::::

## Putting it together

```{embed} #plotly-static-intro
```

::::{div}
:class: wide

:::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
live_code("03_plotly.ipynb", ["plotly-static-dashboard"], setup=VIEWS,
          title="The whole dashboard: code to change and run", packages=["plotly"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("03_plotly.ipynb", ["plotly-static-dashboard"], setup=VIEWS, packages=["plotly"])
```
:::

:::{hint} Limits of the separate views
:class: dropdown
```{embed} #plotly-static-limits
```
:::

::::
