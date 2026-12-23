---
title: "3. Part 2: Linked views"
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

This page connects the four views: a selection in one of them updates the others. It shows what the linked dashboard can do and builds it in six steps. The dashboard works directly on this page, and the code can be changed and run.

:::{tip} The complete linked dashboard works on this page
**Altair is the only one of the five libraries whose complete dashboard works as a web page without Python.** The browser recalculates all charts after every selection, because the links between them are part of the chart description. This is the main strength of Altair.
:::

:::{note} Try the dashboard
* **Drag** in the scatter plot to draw a rectangle. Drag it between the points to move it; a **click** outside it removes it.
* **Click** a nationality, a sex, a line, an occupation or an age group to select it; a second click deselects it. Several choices can be combined.
* **Point** at a mission to see its details.
* **Reset** removes all selections.
:::

:::{dropdown} How to open the dashboard in the notebook
1. Download the [notebook with all files (ZIP)](../downloads/altair-notebook.zip) and unzip it. Keep the folders together, because the notebook needs the folders `common` and `data`. `README.txt` explains how to install the packages.
2. Open `notebooks/04_altair.ipynb` in Jupyter and run all cells from the top to Step 6 of Part 2.
3. The dashboard appears **inside the notebook**, below the last cell of Step 6. No separate window is needed.
:::

% The dashboard is apps/04_altair_dashboard.html, saved by the "Sharing" cell of the notebook.

::::{div}
:class: wide

```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from embed_dashboard import show_dashboard
show_dashboard("04_altair_dashboard.html", title="Interactive dashboard built with Altair", width=1190, height=830)
```

*The dashboard built with Altair. It runs in your browser, without Python.*
::::

:::{caution} Only the interactions that Altair offers are possible
**Altair describes interaction with a fixed set of building blocks.** What is not among them needs a workaround or JavaScript. In this dashboard, the legends and the Reset button are drawn by hand, and the rectangle cannot be moved by a point inside it. Large tables are the second weakness: the browser recalculates everything itself, which becomes slow (see [Sharing, data and download](./4-sharing-data-and-download.md)).
:::

## What you can do in the linked dashboard

% The pictures (images/altair-card-*.png) are screenshots of the dashboard. Make them again after changing its
% colours or layout; HANDOVER.md explains what each one shows.

:::::::{div}
:class: wide

::::::{dropdown} Preview: six cards, one per step
```{embed} #altair-linked-interactions
```

:::::{grid} 1 2 3 3

::::{card}
| Selection | Remembered |
|---|---|
| Rectangle | in the browser |
| Nationality, sex | in the browser |
| Occupation, age | in the browser |

```{embed} #altair-interaction-memory
```
::::

::::{card}
```{image} ../images/altair-card-brushing.png
:alt: Scatter plot with a selection rectangle and a black median cross; the points outside it are grey
:width: 100%
```

```{embed} #altair-interaction-brushing
```
::::

::::{card}
```{image} ../images/altair-card-click.png
:alt: Legend, scatter plot and bar chart; U.S.S.R/Russia and the commanders are selected
:width: 100%
```

```{embed} #altair-interaction-click
```
::::

::::{card}
```{image} ../images/altair-card-linked.png
:alt: Dashboard with a rectangle in the scatter plot and U.S.S.R/Russia selected; all four charts show the selected part in front of all missions
:width: 100%
```

```{embed} #altair-interaction-linked
```
::::

::::{card}
```{image} ../images/altair-card-tooltip.png
:alt: Scatter plot with a tooltip for one mission
:width: 100%
```

```{embed} #altair-interaction-tooltip
```
::::

::::{card}
```{image} ../images/altair-card-reset.png
:alt: Reset button above the line chart
:width: 100%
```

```{embed} #altair-interaction-reset
```
::::

:::::

::::::

:::::::

## The code in six steps

```{embed} #altair-linked-intro
```
```{embed} #altair-linked-scope
```
```{embed} #altair-linked-code-intro
```

:::{note} How to read the code
On this page, the last lines of each code box (blue) make a selection in code, so that the dashboard starts with it. Change these lines and press Run to see another selection. Unlike on the Matplotlib and Seaborn pages, the result also reacts to the mouse.
```{embed} #altair-how-to-read-code
```

```{embed} #altair-how-to-read-example
```
:::

::::::{div}
:class: wide

```{code-cell} python
:tags: [remove-input, remove-output]
from live_code import expected_result, live_code
PART_1 = ["altair-imports", "altair-data", "altair-helpers", "altair-scatter", "altair-line",
          "altair-bar", "altair-hist", "altair-layout", "altair-static-dashboard"]
STEPS = ["altair-step1", "altair-step2", "altair-step3", "altair-step6"]  # Steps 4 and 5 need no code
```

:::::{tab-set}

::::{tab-item} 1. Selection state
:::{dropdown} Coding tips
```{embed} #altair-step1-intro
```
:::

:::{dropdown} Run code
:open:
The last lines select the U.S. missions in code. Clicks on a nationality in the legend already work, but a second click does not deselect it. Deselecting and the Reset button follow in the next steps.

```{code-cell} python
:tags: [remove-input]
live_code("04_altair.ipynb", ["altair-step1", "altair-step1-example"],
          setup=PART_1, before=STEPS[:0], title="Step 1: code to change and run", packages=["altair"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("04_altair.ipynb", ["altair-step1", "altair-step1-example"],
                setup=PART_1, before=STEPS[:0], packages=["altair"])
```
:::
::::

::::{tab-item} 2. Rectangle
:::{dropdown} Coding tips
```{embed} #altair-step2-intro
```
:::

:::{dropdown} Run code
:open:
The last lines draw a rectangle in code. Drag it between the points to move it, or drag elsewhere to draw a new one. All four charts follow.

```{code-cell} python
:tags: [remove-input]
live_code("04_altair.ipynb", ["altair-step2", "altair-step2-example"],
          setup=PART_1, before=STEPS[:1], title="Step 2: code to change and run", packages=["altair"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("04_altair.ipynb", ["altair-step2", "altair-step2-example"],
                setup=PART_1, before=STEPS[:1], packages=["altair"])
```
:::
::::

::::{tab-item} 3. Clicks
:::{dropdown} Coding tips
```{embed} #altair-step3-intro
```
:::

:::{dropdown} Run code
:open:
The last lines select two occupations in code. Click a nationality in the legend or a row of the bar chart to change the selection. Lines and age groups cannot be clicked yet.

```{code-cell} python
:tags: [remove-input]
live_code("04_altair.ipynb", ["altair-step3", "altair-step3-example"],
          setup=PART_1, before=STEPS[:2], title="Step 3: code to change and run", packages=["altair"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("04_altair.ipynb", ["altair-step3", "altair-step3-example"],
                setup=PART_1, before=STEPS[:2], packages=["altair"])
```
:::
::::

::::{tab-item} 4. Updating
:::{dropdown} Coding tips
```{embed} #altair-step4-intro
```
:::

:::{dropdown} Run code
:open:
This step has no code of its own. The last lines select missions in two ways, and all four charts show only the missions that fit both.

```{code-cell} python
:tags: [remove-input]
live_code("04_altair.ipynb", ["altair-step4-example"],
          setup=PART_1, before=STEPS[:3], title="Step 4: code to change and run", packages=["altair"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("04_altair.ipynb", ["altair-step4-example"],
                setup=PART_1, before=STEPS[:3], packages=["altair"])
```
:::
::::

::::{tab-item} 5. Tooltips
:::{dropdown} Coding tips
```{embed} #altair-step5-intro
```
:::

:::{dropdown} Run code
:open:
This step has no code of its own. The last lines shorten the tooltips; move the mouse over a point to see them.

```{code-cell} python
:tags: [remove-input]
live_code("04_altair.ipynb", ["altair-step5-example"],
          setup=PART_1, before=STEPS[:3], title="Step 5: code to change and run", packages=["altair"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("04_altair.ipynb", ["altair-step5-example"],
                setup=PART_1, before=STEPS[:3], packages=["altair"])
```
:::
::::

::::{tab-item} 6. Reset
:::{dropdown} Coding tips
```{embed} #altair-step6-intro
```
:::

:::{dropdown} Run code
:open:
The dashboard starts with three selections. Press its Reset button to remove them.

```{code-cell} python
:tags: [remove-input]
live_code("04_altair.ipynb", ["altair-step6", "altair-step6-example"],
          setup=PART_1, before=STEPS[:3], title="Step 6: code to change and run", packages=["altair"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("04_altair.ipynb", ["altair-step6", "altair-step6-example"],
                setup=PART_1, before=STEPS[:3], packages=["altair"])
```
:::
::::

:::::

::::::

## Putting it together

```{embed} #altair-linked-example-intro
```

::::{div}
:class: wide

:::{dropdown} Run code
:open:
The six steps run unseen before this code.

```{code-cell} python
:tags: [remove-input]
live_code("04_altair.ipynb", ["altair-linked-example"],
          setup=PART_1, before=STEPS, title="Selections in the whole dashboard: code to change and run",
          packages=["altair"])
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("04_altair.ipynb", ["altair-linked-example"], setup=PART_1, before=STEPS, packages=["altair"])
```
:::

:::{hint} Limits of the linked dashboard
:class: dropdown
```{embed} #altair-linked-limits
```
:::

::::
