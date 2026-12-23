---
title: "2. Part 1: Static dashboard"
kernelspec:
  name: python3
  display_name: Python 3
downloads:
  - file: ../downloads/matplotlib-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/matplotlib-notebook.zip
    title: Notebook with all files (ZIP)
---

% The code on this page, and most of the text about it, comes from notebooks/01_matplotlib.ipynb.
% Edit the notebook for these parts, not this page.

This page builds the astronaut dashboard as a static figure: the data is prepared, each of the four views gets its own drawing function, and the views are then combined into one figure. The drawing code can be changed and run on the page.

:::{figure} #matplotlib-static-dashboard
:label: fig-matplotlib-static
:remove-input: true
The four views drawn with Matplotlib. The figure is a picture.
:::

:::{note} How to read the code
```{embed} #matplotlib-how-to-read-code
```
:::

## Preparing the data

The data is loaded and cleaned once, before any chart is drawn. All drawing functions below use the resulting table `df`.

:::{dropdown} Coding tips
```{embed} #matplotlib-data-intro
```
:::

::::{div}
:class: wide

:::{dropdown} Show code
**Import the packages and load the data**

```{embed} #matplotlib-imports
:remove-output: true
```

**Clean the data and set the shared style**

```{embed} #matplotlib-data
:remove-output: true
```
:::

::::

## Drawing functions

```{embed} #matplotlib-drawing-intro
```

::::::{div}
:class: wide

:::::{tab-set}

::::{tab-item} Scatter plot
:::{dropdown} Coding tips
```{embed} #matplotlib-scatter-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code call the function and draw the chart.

```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from live_code import expected_result, live_code
live_code("01_matplotlib.ipynb", ["matplotlib-scatter", "matplotlib-scatter-result"],
          setup=["matplotlib-imports", "matplotlib-data"], title="Scatter plot: code to change and run")
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("01_matplotlib.ipynb", ["matplotlib-scatter", "matplotlib-scatter-result"],
                setup=["matplotlib-imports", "matplotlib-data"])
```
:::
::::

::::{tab-item} Line chart
:::{dropdown} Coding tips
```{embed} #matplotlib-line-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code call the function and draw the chart.

```{code-cell} python
:tags: [remove-input]
live_code("01_matplotlib.ipynb", ["matplotlib-line", "matplotlib-line-result"],
          setup=["matplotlib-imports", "matplotlib-data"], title="Line chart: code to change and run")
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("01_matplotlib.ipynb", ["matplotlib-line", "matplotlib-line-result"],
                setup=["matplotlib-imports", "matplotlib-data"])
```
:::
::::

::::{tab-item} Bar chart
:::{dropdown} Coding tips
```{embed} #matplotlib-bar-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code call the function and draw the chart.

```{code-cell} python
:tags: [remove-input]
live_code("01_matplotlib.ipynb", ["matplotlib-bar", "matplotlib-bar-result"],
          setup=["matplotlib-imports", "matplotlib-data"], title="Bar chart: code to change and run")
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("01_matplotlib.ipynb", ["matplotlib-bar", "matplotlib-bar-result"],
                setup=["matplotlib-imports", "matplotlib-data"])
```
:::
::::

::::{tab-item} Histogram
:::{dropdown} Coding tips
```{embed} #matplotlib-hist-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code call the function and draw the chart.

```{code-cell} python
:tags: [remove-input]
live_code("01_matplotlib.ipynb", ["matplotlib-hist", "matplotlib-hist-result"],
          setup=["matplotlib-imports", "matplotlib-data"], title="Histogram: code to change and run")
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("01_matplotlib.ipynb", ["matplotlib-hist", "matplotlib-hist-result"],
                setup=["matplotlib-imports", "matplotlib-data"])
```
:::
::::

::::{tab-item} Title, legends, layout
:::{dropdown} Coding tips
```{embed} #matplotlib-layout-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code call the functions and draw the empty layout.

```{code-cell} python
:tags: [remove-input]
live_code("01_matplotlib.ipynb", ["matplotlib-layout", "matplotlib-layout-result"],
          setup=["matplotlib-imports", "matplotlib-data"], title="Title, legends, layout: code to change and run")
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("01_matplotlib.ipynb", ["matplotlib-layout", "matplotlib-layout-result"],
                setup=["matplotlib-imports", "matplotlib-data"])
```
:::
::::

:::::

::::::

## Putting it together

```{embed} #matplotlib-static-intro
```

:::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
live_code("01_matplotlib.ipynb", ["matplotlib-static-dashboard"],
          setup=["matplotlib-imports", "matplotlib-data", "matplotlib-scatter", "matplotlib-line",
                 "matplotlib-bar", "matplotlib-hist", "matplotlib-layout"],
          title="The whole dashboard: code to change and run")
```
:::

:::{dropdown} Expected result (already plotted)
```{embed} #matplotlib-static-dashboard
:remove-input: true
```
:::

:::{hint} Limits of the static dashboard
:class: dropdown
```{embed} #matplotlib-static-limits
```
:::
