---
title: "3. Part 2: Linked views"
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

This page connects the four views: a selection in one of them updates the others. It shows what the linked dashboard can do and builds it in six steps. The code can be changed and run on the page; the result shows a selection that is written in code.

:::{caution} The linked dashboard does not work on this page
**With Bokeh, linked views that are counted again need a running Python.** After every selection, Python recalculates the charts, on a so-called Bokeh server. A website such as this one has no such server, so it can show only a recording and charts with a fixed selection. This is the main weakness of Bokeh. 
:::

:::{dropdown} How to open the interactive dashboard
1. Download the [notebook with all files (ZIP)](../downloads/bokeh-notebook.zip) and unzip it. Keep the folders together, because the notebook needs the folders `common` and `data`. `README.txt` explains how to install the packages.
2. Open `notebooks/05_bokeh.ipynb` in Jupyter on your own computer (not in Google Colab) and run all cells from the top to Step 6 of Part 2. An internet connection is needed.
3. The dashboard appears **inside the notebook**, below the last cell of Step 6. No separate window is needed. It works as long as the notebook is running.
:::

% The video shows the dashboard of the notebook, operated by a script (bokeh-demo.mp4).

::::{div}
:class: wide

```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from embed_dashboard import show_video
show_video("bokeh-demo.mp4", title="Screen recording of the linked dashboard")
```

*Screen recording of the linked dashboard (38 seconds, no sound). All charts change while the rectangle is being drawn and moved.*
::::


## What you can do in the linked dashboard

% The pictures (images/bokeh-card-*.png) are screenshots of the example blocks (site/examples). Make them again after changing the
% colours or the layout; HANDOVER.md explains what each one shows.

:::::::{div}
:class: wide

::::::{dropdown} Preview: six cards, one per step
```{embed} #bokeh-linked-interactions
```

:::::{grid} 1 2 3 3

::::{card}
| Selection | Remembered |
|---|---|
| Nationality | U.S.S.R/Russia |
| Occupation | commander |
| Rectangle, sex, age | none |

```{embed} #bokeh-interaction-memory
```
::::

::::{card}
```{image} ../images/bokeh-card-brushing.png
:alt: Scatter plot with a selection rectangle and a black cross at the median; the points outside it are grey
:width: 100%
```

```{embed} #bokeh-interaction-brushing
```
::::

::::{card}
```{image} ../images/bokeh-card-click.png
:alt: Bar chart in which only the Russian commanders are coloured; the label says 138 / 313
:width: 100%
```

```{embed} #bokeh-interaction-click
```
::::

::::{card}
```{image} ../images/bokeh-card-linked.png
:alt: Dashboard with a rectangle in the scatter plot; the other three charts show the selected missions in colour and all missions in grey
:width: 100%
```

```{embed} #bokeh-interaction-linked
```
::::

::::{card}
```{image} ../images/bokeh-card-tooltip.png
:alt: Scatter plot with a tooltip for one mission
:width: 100%
```

```{embed} #bokeh-interaction-tooltip
```
::::

::::{card}
```{image} ../images/bokeh-card-reset.png
:alt: Reset button above the line chart
:width: 100%
```

```{embed} #bokeh-interaction-reset
```
::::

:::::

::::::

:::::::

## The code in six steps

```{embed} #bokeh-linked-intro
```
```{embed} #bokeh-linked-code-intro
```

:::{note} How to read the code
On this page, the last lines of each code box (blue) replace the mouse: they make a selection in code. Change these lines and press Run to see another selection. In the result, tooltips work; the rectangle, the clicks and the Reset button need the notebook.
```{embed} #bokeh-how-to-read-code
```

* `# [example]` marks the lines that make a selection.
:::

::::::{div}
:class: wide

```{code-cell} python
:tags: [remove-input, remove-output]
from live_code import expected_result, live_code
PART_1 = ["bokeh-imports", "bokeh-data", "bokeh-figure", "bokeh-scatter", "bokeh-line", "bokeh-stacking",
          "bokeh-bar", "bokeh-hist", "bokeh-layout", "bokeh-static-dashboard"]
STEPS = ["bokeh-step1", "bokeh-step2", "bokeh-step3", "bokeh-step4", "bokeh-step6"]  # Step 5 needs no code
```

:::::{tab-set}

::::{tab-item} 1. Selection state
:::{dropdown} Coding tips
```{embed} #bokeh-step1-intro
```
:::

:::{dropdown} Run code
:open:
The last lines select missions in code, and the bar chart and the histogram show them. The scatter plot and the line chart do not react yet; this follows in Step 4.

```{code-cell} python
:tags: [remove-input]
live_code("05_bokeh.ipynb", ["bokeh-step1", "bokeh-step1-example"],
          setup=PART_1, before=STEPS[:0], title="Step 1: code to change and run", packages=["bokeh"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("05_bokeh.ipynb", ["bokeh-step1", "bokeh-step1-example"],
                setup=PART_1, before=STEPS[:0], packages=["bokeh"])
```
:::
::::

::::{tab-item} 2. Rectangle, cross
:::{dropdown} Coding tips
```{embed} #bokeh-step2-intro
```
:::

:::{dropdown} Run code
:open:
The last lines draw a rectangle in code. The black cross marks the median year and the median duration of the missions inside it. The colours and the other three charts do not change yet; they follow in Step 4.

```{code-cell} python
:tags: [remove-input]
live_code("05_bokeh.ipynb", ["bokeh-step2", "bokeh-step2-example"],
          setup=PART_1, before=STEPS[:1], title="Step 2: code to change and run", packages=["bokeh"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("05_bokeh.ipynb", ["bokeh-step2", "bokeh-step2-example"],
                setup=PART_1, before=STEPS[:1], packages=["bokeh"])
```
:::
::::

::::{tab-item} 3. Clicks
:::{dropdown} Coding tips
```{embed} #bokeh-step3-intro
```
:::

:::{dropdown} Run code
:open:
The last lines place the mouse in code (black ×) and print which bar lies under it. Only the bar chart is drawn.

```{code-cell} python
:tags: [remove-input]
live_code("05_bokeh.ipynb", ["bokeh-step3", "bokeh-step3-example"],
          setup=PART_1, before=STEPS[:2], title="Step 3: code to change and run", packages=["bokeh"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("05_bokeh.ipynb", ["bokeh-step3", "bokeh-step3-example"],
                setup=PART_1, before=STEPS[:2], packages=["bokeh"])
```
:::
::::

::::{tab-item} 4. Updating
:::{dropdown} Coding tips
```{embed} #bokeh-step4-intro
```
:::

:::{dropdown} Run code
:open:
The last lines make the same selection as in Step 1. Now all four charts and the legend follow.

```{code-cell} python
:tags: [remove-input]
live_code("05_bokeh.ipynb", ["bokeh-step4", "bokeh-step4-example"],
          setup=PART_1, before=STEPS[:3], title="Step 4: code to change and run", packages=["bokeh"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("05_bokeh.ipynb", ["bokeh-step4", "bokeh-step4-example"],
                setup=PART_1, before=STEPS[:3], packages=["bokeh"])
```
:::
::::

::::{tab-item} 5. Tooltips
:::{dropdown} Coding tips
```{embed} #bokeh-step5-intro
```
:::

:::{dropdown} Run code
:open:
This step has no code of its own. The last lines draw the scatter plot with another text in the tooltips; move the mouse over a point to see it.

```{code-cell} python
:tags: [remove-input]
live_code("05_bokeh.ipynb", ["bokeh-step5-example"],
          setup=PART_1, before=STEPS[:4], title="Step 5: code to change and run", packages=["bokeh"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("05_bokeh.ipynb", ["bokeh-step5-example"],
                setup=PART_1, before=STEPS[:4], packages=["bokeh"])
```
:::
::::

::::{tab-item} 6. Reset, server
:::{dropdown} Coding tips
```{embed} #bokeh-step6-intro
```
:::

:::{dropdown} Run code
:open:
The last lines select one nationality group and then remove the selection, as the Reset button does.

```{code-cell} python
:tags: [remove-input]
live_code("05_bokeh.ipynb", ["bokeh-step6", "bokeh-step6-example"],
          setup=PART_1, before=STEPS[:4], title="Step 6: code to change and run", packages=["bokeh"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("05_bokeh.ipynb", ["bokeh-step6", "bokeh-step6-example"],
                setup=PART_1, before=STEPS[:4], packages=["bokeh"])
```
:::

:::{dropdown} Starting the server (only in the notebook)
```{embed} #bokeh-linked-server
```

```{embed} #bokeh-linked-dashboard-intro
```

```{embed} #bokeh-linked-dashboard
:remove-output: true
```
:::
::::

:::::

::::::

## Putting it together

With all six steps in place, a few lines answer the question from Part 1: *which occupations and ages belong to the long station missions?* A line that starts with `#` is switched off; remove the `#` to add this selection.

::::{div}
:class: wide

:::{dropdown} Run code
:open:
The six steps run unseen before this code.

```{code-cell} python
:tags: [remove-input]
live_code("05_bokeh.ipynb", ["bokeh-linked-example"],
          setup=PART_1, before=STEPS, title="Selections in the whole dashboard: code to change and run",
          packages=["bokeh"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("05_bokeh.ipynb", ["bokeh-linked-example"], setup=PART_1, before=STEPS, packages=["bokeh"])
```
:::

:::{hint} Limits of the linked dashboard
:class: dropdown
```{embed} #bokeh-linked-limits
```
:::

::::
