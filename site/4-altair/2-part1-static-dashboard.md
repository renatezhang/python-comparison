---
title: "2. Part 1: Static dashboard"
kernelspec:
  name: python3
  display_name: Python 3
downloads:
  - file: ../downloads/altair-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/altair-notebook.zip
    title: Notebook with all files (ZIP)
---

% The code on this page, and most of the text about it, comes from notebooks/04_altair.ipynb.
% Edit the notebook for these parts, not this page.

This page builds the four views of the astronaut dashboard: the data is prepared, each view gets its own drawing function, and the views are then combined into one figure. Despite the title, the figure is not static: every chart reacts to the mouse, but the charts are not connected yet.

::::{div}
:class: wide

```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from live_code import expected_result, live_code
VIEWS = ["altair-imports", "altair-data", "altair-helpers", "altair-scatter", "altair-line",
         "altair-bar", "altair-hist", "altair-layout"]
expected_result("04_altair.ipynb", ["altair-static-dashboard"], setup=VIEWS, packages=["altair"])
```

*The four views described with Altair. Move the mouse over a point to see its details. Drag in a chart to move it, or hold the shift key and turn the mouse wheel to zoom in; a double-click brings back the original view.*
::::

:::{note} How to read the code
```{embed} #altair-how-to-read-code
```
:::

## Preparing the data

The data is loaded and cleaned once, before any chart is drawn. All drawing functions below use the resulting table `df`.

:::{dropdown} Coding tips
```{embed} #altair-data-intro
```
:::

::::{div}
:class: wide

:::{dropdown} Show code
**Import the packages and load the data**

```{embed} #altair-imports
:remove-output: true
```

**Clean the data and set the shared style**

```{embed} #altair-data
:remove-output: true
```
:::

::::

## Helper functions

A few short functions are used in every tab below. They make it possible to use the same drawing functions again in [Part 2](./3-part2-linked-views.md).

:::{dropdown} Coding tips
```{embed} #altair-helpers-intro
```
:::

::::{div}
:class: wide

:::{dropdown} Show code
```{embed} #altair-helpers
:remove-output: true
```
:::

::::

## Drawing functions

```{embed} #altair-drawing-intro
```

::::::{div}
:class: wide

:::::{tab-set}

::::{tab-item} Scatter plot
:::{dropdown} Coding tips
```{embed} #altair-scatter-intro
```
:::

:::{dropdown} Run code
:open:
The last line of the code calls the function and shows the chart.

```{code-cell} python
:tags: [remove-input]
live_code("04_altair.ipynb", ["altair-scatter", "altair-scatter-result"],
          setup=["altair-imports", "altair-data", "altair-helpers"], title="Scatter plot: code to change and run",
          packages=["altair"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("04_altair.ipynb", ["altair-scatter", "altair-scatter-result"],
                setup=["altair-imports", "altair-data", "altair-helpers"], packages=["altair"])
```
:::
::::

::::{tab-item} Line chart
:::{dropdown} Coding tips
```{embed} #altair-line-intro
```
:::

:::{dropdown} Run code
:open:
The last line of the code calls the function and shows the chart.

```{code-cell} python
:tags: [remove-input]
live_code("04_altair.ipynb", ["altair-line", "altair-line-result"],
          setup=["altair-imports", "altair-data", "altair-helpers"], title="Line chart: code to change and run",
          packages=["altair"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("04_altair.ipynb", ["altair-line", "altair-line-result"],
                setup=["altair-imports", "altair-data", "altair-helpers"], packages=["altair"])
```
:::
::::

::::{tab-item} Bar chart
:::{dropdown} Coding tips
```{embed} #altair-bar-intro
```
:::

:::{dropdown} Run code
:open:
The last line of the code calls the function `draw_bar` and shows the chart.

```{code-cell} python
:tags: [remove-input]
live_code("04_altair.ipynb", ["altair-bar", "altair-bar-result"],
          setup=["altair-imports", "altair-data", "altair-helpers"], title="Bar chart: code to change and run",
          packages=["altair"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("04_altair.ipynb", ["altair-bar", "altair-bar-result"],
                setup=["altair-imports", "altair-data", "altair-helpers"], packages=["altair"])
```
:::
::::

::::{tab-item} Histogram
:::{dropdown} Coding tips
```{embed} #altair-hist-intro
```
:::

:::{dropdown} Run code
:open:
The last line of the code calls the function and shows the chart.

```{code-cell} python
:tags: [remove-input]
live_code("04_altair.ipynb", ["altair-hist", "altair-hist-result"],
          setup=["altair-imports", "altair-data", "altair-helpers"], title="Histogram: code to change and run",
          packages=["altair"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("04_altair.ipynb", ["altair-hist", "altair-hist-result"],
                setup=["altair-imports", "altair-data", "altair-helpers"], packages=["altair"])
```
:::
::::

::::{tab-item} Title, legends, layout
:::{dropdown} Coding tips
```{embed} #altair-layout-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code show the legends and the empty layout.

```{code-cell} python
:tags: [remove-input]
live_code("04_altair.ipynb", ["altair-layout", "altair-layout-result"],
          setup=["altair-imports", "altair-data", "altair-helpers"], title="Title, legends, layout: code to change and run",
          packages=["altair"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("04_altair.ipynb", ["altair-layout-result"], setup=VIEWS, packages=["altair"])
```
:::
::::

:::::

::::::

## Putting it together

```{embed} #altair-static-intro
```

::::{div}
:class: wide

:::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
live_code("04_altair.ipynb", ["altair-static-dashboard"], setup=VIEWS,
          title="The whole dashboard: code to change and run", packages=["altair"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("04_altair.ipynb", ["altair-static-dashboard"], setup=VIEWS, packages=["altair"])
```
:::

:::{hint} Limits of the separate views
:class: dropdown
```{embed} #altair-static-limits
```
:::

::::
