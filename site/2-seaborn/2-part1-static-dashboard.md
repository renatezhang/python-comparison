---
title: "2. Part 1: Static dashboard"
kernelspec:
  name: python3
  display_name: Python 3
downloads:
  - file: ../downloads/seaborn-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/seaborn-notebook.zip
    title: Notebook with all files (ZIP)
---

% The code on this page, and most of the text about it, comes from notebooks/02_seaborn.ipynb.
% Edit the notebook for these parts, not this page.

This page builds the astronaut dashboard as a static figure: the data is prepared, each of the four views gets its own drawing function, and the views are then combined into one figure. The structure is the same as in the [Matplotlib chapter](../1-matplotlib/2-part1-static-dashboard.md), so the code can be compared tab by tab. It can be changed and run on the page.

:::{hint} What Seaborn changes compared with Matplotlib
:class: dropdown
```{embed} #seaborn-static-comparison
```
:::

:::{figure} #seaborn-static-dashboard
:label: fig-seaborn-static
:remove-input: true
The four views drawn with Seaborn. The figure is a picture.
:::

:::{note} How to read the code
```{embed} #seaborn-how-to-read-code
```
:::

## Preparing the data

The data is loaded and cleaned once, before any chart is drawn. All drawing functions below use the resulting table `df`.

:::{dropdown} Coding tips
```{embed} #seaborn-data-intro
```
:::

::::{div}
:class: wide

:::{dropdown} Show code
**Import the packages and load the data**

```{embed} #seaborn-imports
:remove-output: true
```

**Clean the data and set the shared style**

```{embed} #seaborn-data
:remove-output: true
```
:::

::::

## Drawing functions

```{embed} #seaborn-drawing-intro
```

::::::{div}
:class: wide

:::::{tab-set}

::::{tab-item} Scatter plot
:::{dropdown} Coding tips
```{embed} #seaborn-scatter-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code call the function and draw the chart.

```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from live_code import expected_result, live_code
live_code("02_seaborn.ipynb", ["seaborn-scatter", "seaborn-scatter-result"],
          setup=["seaborn-imports", "seaborn-data"], title="Scatter plot: code to change and run",
          packages=["matplotlib", "seaborn"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("02_seaborn.ipynb", ["seaborn-scatter", "seaborn-scatter-result"],
                setup=["seaborn-imports", "seaborn-data"], packages=["matplotlib", "seaborn"])
```
:::
::::

::::{tab-item} Line chart
:::{dropdown} Coding tips
```{embed} #seaborn-line-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code call the function and draw the chart.

```{code-cell} python
:tags: [remove-input]
live_code("02_seaborn.ipynb", ["seaborn-line", "seaborn-line-result"],
          setup=["seaborn-imports", "seaborn-data"], title="Line chart: code to change and run",
          packages=["matplotlib", "seaborn"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("02_seaborn.ipynb", ["seaborn-line", "seaborn-line-result"],
                setup=["seaborn-imports", "seaborn-data"], packages=["matplotlib", "seaborn"])
```
:::
::::

::::{tab-item} Bar chart
:::{dropdown} Coding tips
```{embed} #seaborn-bar-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code call the function and draw the chart.

```{code-cell} python
:tags: [remove-input]
live_code("02_seaborn.ipynb", ["seaborn-bar", "seaborn-bar-result"],
          setup=["seaborn-imports", "seaborn-data"], title="Bar chart: code to change and run",
          packages=["matplotlib", "seaborn"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("02_seaborn.ipynb", ["seaborn-bar", "seaborn-bar-result"],
                setup=["seaborn-imports", "seaborn-data"], packages=["matplotlib", "seaborn"])
```
:::
::::

::::{tab-item} Histogram
:::{dropdown} Coding tips
```{embed} #seaborn-hist-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code call the function and draw the chart.

```{code-cell} python
:tags: [remove-input]
live_code("02_seaborn.ipynb", ["seaborn-hist", "seaborn-hist-result"],
          setup=["seaborn-imports", "seaborn-data"], title="Histogram: code to change and run",
          packages=["matplotlib", "seaborn"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("02_seaborn.ipynb", ["seaborn-hist", "seaborn-hist-result"],
                setup=["seaborn-imports", "seaborn-data"], packages=["matplotlib", "seaborn"])
```
:::
::::

::::{tab-item} Title, legends, layout
:::{dropdown} Coding tips
```{embed} #seaborn-layout-intro
```
:::

:::{dropdown} Run code
:open:
The last lines of the code call the functions and draw the empty layout.

```{code-cell} python
:tags: [remove-input]
live_code("02_seaborn.ipynb", ["seaborn-layout", "seaborn-layout-result"],
          setup=["seaborn-imports", "seaborn-data"], title="Title, legends, layout: code to change and run",
          packages=["matplotlib", "seaborn"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("02_seaborn.ipynb", ["seaborn-layout", "seaborn-layout-result"],
                setup=["seaborn-imports", "seaborn-data"], packages=["matplotlib", "seaborn"])
```
:::
::::

:::::

::::::

## Putting it together

```{embed} #seaborn-static-intro
```

:::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
live_code("02_seaborn.ipynb", ["seaborn-static-dashboard"],
          setup=["seaborn-imports", "seaborn-data", "seaborn-scatter", "seaborn-line",
                 "seaborn-bar", "seaborn-hist", "seaborn-layout"],
          title="The whole dashboard: code to change and run",
          packages=["matplotlib", "seaborn"])
```
:::

:::{dropdown} Expected result (already plotted)
```{embed} #seaborn-static-dashboard
:remove-input: true
```
:::

:::{hint} Limits of the static dashboard
:class: dropdown
```{embed} #seaborn-static-limits
```
:::
