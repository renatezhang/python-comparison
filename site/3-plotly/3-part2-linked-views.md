---
title: "3. Part 2: Linked views"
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

This page connects the four views as far as Plotly allows. It shows what the dashboard can do and builds it in six steps. The dashboard works directly on this page, and the code can be changed and run.

:::{caution} A selection in one chart does not update the others
**Plotly links the views only in part.** A click in the legend changes several charts, but a rectangle in the scatter plot does not: the other charts would have to be counted again, which Plotly cannot do on its own. This needs an additional package and running Python, or JavaScript. It is the main weakness of Plotly. Altair, in comparison, shows the completely linked dashboard on a web page, without Python (see [Dashboard Preview](../0-general-comparison/3-dashboard.md)).
:::

:::{note} Try the dashboard
* **Drag** in the scatter plot to draw a rectangle; a **double-click** in the chart removes it.
* **Click** a nationality in the legend to hide it; **double-click** it to show only this group.
* **Point** at a mission to see its details.
* **Reset** brings everything back.
:::

:::{dropdown} How to open the dashboard in the notebook
1. Download the [notebook with all files (ZIP)](../downloads/plotly-notebook.zip) and unzip it. Keep the folders together, because the notebook needs the folders `common` and `data`. `README.txt` explains how to install the packages.
2. Open `notebooks/03_plotly.ipynb` in Jupyter and run all cells from the top to Step 6 of Part 2.
3. The dashboard appears **inside the notebook**, below the last cell of Step 6. No separate window is needed.
:::

% The dashboard is apps/03_plotly_dashboard.html, saved by the "Sharing" cell of the notebook.

::::{div}
:class: wide

```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from embed_dashboard import show_dashboard
show_dashboard("03_plotly_dashboard.html", title="Interactive dashboard built with Plotly", width=1264, height=880)
```

*The dashboard built with Plotly. It runs in your browser, without Python.*
::::


## What you can do in the linked dashboard

% The pictures (images/plotly-card-*.png) are screenshots of the dashboard. Make them again after changing its
% colours or layout; HANDOVER.md explains what each one shows.

:::::::{div}
:class: wide

::::::{dropdown} Preview: six cards, one per step
```{embed} #plotly-linked-interactions
```

:::::{grid} 1 2 3 3

::::{card}
| Selection | Remembered |
|---|---|
| Rectangle | in the figure |
| Nationality, sex | in the figure |
| Occupation, age | only with an extra package |

```{embed} #plotly-interaction-memory
```
::::

::::{card}
```{image} ../images/plotly-card-brushing.png
:alt: Scatter plot with a selection rectangle; the points outside it are grey
:width: 100%
```

```{embed} #plotly-interaction-brushing
```
::::

::::{card}
```{image} ../images/plotly-card-click.png
:alt: Legend and scatter plot; only the missions of U.S.S.R/Russia are shown
:width: 100%
```

```{embed} #plotly-interaction-click
```
::::

::::{card}
```{image} ../images/plotly-card-linked.png
:alt: Dashboard with a rectangle in the scatter plot and the group U.S.S.R/Russia hidden in three charts
:width: 100%
```

```{embed} #plotly-interaction-linked
```
::::

::::{card}
```{image} ../images/plotly-card-tooltip.png
:alt: Scatter plot with a tooltip for one mission
:width: 100%
```

```{embed} #plotly-interaction-tooltip
```
::::

::::{card}
```{image} ../images/plotly-card-reset.png
:alt: Reset button above the line chart
:width: 100%
```

```{embed} #plotly-interaction-reset
```
::::

:::::

::::::

:::::::

## The code in six steps

```{embed} #plotly-linked-intro
```
```{embed} #plotly-linked-scope
```
```{embed} #plotly-linked-code-intro
```

:::{note} How to read the code
On this page, the last lines of each code box (blue) make a selection in code, so that the dashboard starts with it. Change these lines and press Run to see another selection. Unlike on the Matplotlib and Seaborn pages, the result also reacts to the mouse.
```{embed} #plotly-how-to-read-code
```

```{embed} #plotly-how-to-read-example
```
:::

::::::{div}
:class: wide

```{code-cell} python
:tags: [remove-input, remove-output]
from live_code import expected_result, live_code
PART_1 = ["plotly-imports", "plotly-data", "plotly-scatter", "plotly-line", "plotly-stacking",
          "plotly-bar", "plotly-hist", "plotly-layout", "plotly-static-dashboard"]
STEPS = ["plotly-step1", "plotly-step2", "plotly-step3", "plotly-step6"]  # Steps 4 and 5 need no code
```

:::::{tab-set}

::::{tab-item} 1. Selection state
:::{dropdown} Coding tips
```{embed} #plotly-step1-intro
```
:::

:::{dropdown} Run code
:open:
The last lines hide the U.S. missions in code. The figure stores this setting. Clicks on the legend do not work yet; they follow in Step 3.

```{code-cell} python
:tags: [remove-input]
live_code("03_plotly.ipynb", ["plotly-step1", "plotly-step1-example"],
          setup=PART_1, before=STEPS[:0], title="Step 1: code to change and run", packages=["plotly"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("03_plotly.ipynb", ["plotly-step1", "plotly-step1-example"],
                setup=PART_1, before=STEPS[:0], packages=["plotly"])
```
:::
::::

::::{tab-item} 2. Rectangle
:::{dropdown} Coding tips
```{embed} #plotly-step2-intro
```
:::

:::{dropdown} Run code
:open:
The last lines draw a rectangle in code. Drag inside it to move it, or drag elsewhere to draw a new one.

```{code-cell} python
:tags: [remove-input]
live_code("03_plotly.ipynb", ["plotly-step2", "plotly-step2-example"],
          setup=PART_1, before=STEPS[:1], title="Step 2: code to change and run", packages=["plotly"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("03_plotly.ipynb", ["plotly-step2", "plotly-step2-example"],
                setup=PART_1, before=STEPS[:1], packages=["plotly"])
```
:::
::::

::::{tab-item} 3. Clicks
:::{dropdown} Coding tips
```{embed} #plotly-step3-intro
```
:::

:::{dropdown} Run code
:open:
Click a nationality in the legend. The last lines change what a click does: it shows only this group instead of hiding it.

```{code-cell} python
:tags: [remove-input]
live_code("03_plotly.ipynb", ["plotly-step3", "plotly-step3-example"],
          setup=PART_1, before=STEPS[:2], title="Step 3: code to change and run", packages=["plotly"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("03_plotly.ipynb", ["plotly-step3", "plotly-step3-example"],
                setup=PART_1, before=STEPS[:2], packages=["plotly"])
```
:::
::::

::::{tab-item} 4. Updating
:::{dropdown} Coding tips
```{embed} #plotly-step4-intro
```
:::

:::{dropdown} Run code
:open:
This step has no code of its own. The last lines select missions in two ways, which shows what follows: the hidden group changes three charts, the rectangle only the scatter plot.

```{code-cell} python
:tags: [remove-input]
live_code("03_plotly.ipynb", ["plotly-step4-example"],
          setup=PART_1, before=STEPS[:3], title="Step 4: code to change and run", packages=["plotly"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("03_plotly.ipynb", ["plotly-step4-example"],
                setup=PART_1, before=STEPS[:3], packages=["plotly"])
```
:::
::::

::::{tab-item} 5. Tooltips
:::{dropdown} Coding tips
```{embed} #plotly-step5-intro
```
:::

:::{dropdown} Run code
:open:
This step has no code of its own. The last lines replace the text of the tooltips; move the mouse over a point to see it.

```{code-cell} python
:tags: [remove-input]
live_code("03_plotly.ipynb", ["plotly-step5-example"],
          setup=PART_1, before=STEPS[:3], title="Step 5: code to change and run", packages=["plotly"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("03_plotly.ipynb", ["plotly-step5-example"],
                setup=PART_1, before=STEPS[:3], packages=["plotly"])
```
:::
::::

::::{tab-item} 6. Reset
:::{dropdown} Coding tips
```{embed} #plotly-step6-intro
```
:::

:::{dropdown} Run code
:open:
The dashboard starts with a selection. Press its Reset button to remove it.

```{code-cell} python
:tags: [remove-input]
live_code("03_plotly.ipynb", ["plotly-step6", "plotly-step6-example"],
          setup=PART_1, before=STEPS[:3], title="Step 6: code to change and run", packages=["plotly"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("03_plotly.ipynb", ["plotly-step6", "plotly-step6-example"],
                setup=PART_1, before=STEPS[:3], packages=["plotly"])
```
:::
::::

:::::

::::::

## Putting it together

```{embed} #plotly-linked-example-intro
```

::::{div}
:class: wide

:::{dropdown} Run code
:open:
The six steps run unseen before this code.

```{code-cell} python
:tags: [remove-input]
live_code("03_plotly.ipynb", ["plotly-linked-example"],
          setup=PART_1, before=STEPS, title="Selections in the whole dashboard: code to change and run",
          packages=["plotly"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("03_plotly.ipynb", ["plotly-linked-example"], setup=PART_1, before=STEPS, packages=["plotly"])
```
:::

:::{hint} Limits of the linked dashboard
:class: dropdown
```{embed} #plotly-linked-limits
```
:::

::::
