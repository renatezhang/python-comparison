---
title: "3. Part 2: Linked views"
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

This page connects the four views: a selection in one of them updates the others. It shows what the linked dashboard can do and builds it in six steps. The code can be changed and run on the page; it then draws a picture instead of opening the interactive window.

:::{caution} Why there is no interactive dashboard on this page
**Matplotlib cannot save an interactive chart as a web page (HTML).** Its interaction works only while Python is running, so a website can show only a picture or a recording. This is a main weakness of Matplotlib. Altair, in comparison, shows the same linked dashboard directly on a web page, without Python (see [Dashboard Preview](../0-choosing-a-library/3-dashboard.md)).
:::

:::{dropdown} How to open the interactive dashboard
1. Download the [notebook with all files (ZIP)](../downloads/matplotlib-notebook.zip) and unzip it. Keep the folders together, because the notebook needs the folders `common` and `data`. `README.txt` explains how to install the packages.
2. Open `notebooks/01_matplotlib.ipynb` in Jupyter on your own computer (not in Google Colab) and run all cells from the top to Step 6 of Part 2.
3. The dashboard opens in a **separate window**. If you do not see it, look behind the browser, in the taskbar (Windows) or in the Dock (Mac).
:::

% The video is a smaller copy of matplotlib-demo.mov (mp4 plays in every browser).

::::{div}
:class: wide

```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from embed_dashboard import show_video
show_video("matplotlib-demo.mp4", title="Screen recording of the linked dashboard")
```

*Screen recording of the linked dashboard in its own window (44 seconds, no sound).*
::::


## What you can do in the linked dashboard

% Every picture is drawn from the example blocks in site/examples; crop shows only a part of it.

:::::::{div}
:class: wide

::::::{dropdown} Preview: six cards, one per step
```{embed} #matplotlib-linked-interactions
```

:::::{grid} 1 2 3 3

::::{card}
| Selection | Remembered |
|---|---|
| Nationality | U.S.S.R/Russia |
| Occupation | commander |
| Rectangle, sex, age | none |

```{embed} #matplotlib-interaction-memory
```
::::

::::{card}
```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from live_code import expected_result, live_code
PART_1 = ["matplotlib-imports", "matplotlib-data", "matplotlib-scatter", "matplotlib-line",
          "matplotlib-bar", "matplotlib-hist", "matplotlib-layout"]
STEPS = [f"matplotlib-step{number}" for number in range(1, 7)]
expected_result("01_matplotlib.ipynb", ["matplotlib-linked-example"], setup=PART_1, before=STEPS,
                crop=(0, 0.085, 0.535, 0.543))
```

```{embed} #matplotlib-interaction-brushing
```
::::

::::{card}
```{code-cell} python
:tags: [remove-input]
expected_result("01_matplotlib.ipynb", ["matplotlib-step4-example"], setup=PART_1, before=STEPS,
                crop=(0, 0.543, 0.535, 1))
```

```{embed} #matplotlib-interaction-click
```
::::

::::{card}
```{code-cell} python
:tags: [remove-input]
expected_result("01_matplotlib.ipynb", ["matplotlib-linked-example"], setup=PART_1, before=STEPS,
                crop=(0, 0, 1, 1))
```

```{embed} #matplotlib-interaction-linked
```
::::

::::{card}
```{code-cell} python
:tags: [remove-input]
expected_result("01_matplotlib.ipynb", ["matplotlib-step5-example"], setup=PART_1, before=STEPS,
                crop=(0, 0.085, 0.535, 0.543))
```

```{embed} #matplotlib-interaction-tooltip
```
::::

::::{card}
```{code-cell} python
:tags: [remove-input]
expected_result("01_matplotlib.ipynb", ["matplotlib-step6-example"], setup=PART_1, before=STEPS,
                crop=(0.6, 0.035, 1, 0.38))
```

```{embed} #matplotlib-interaction-reset
```
::::

:::::

::::::

:::::::

## The code in six steps

```{embed} #matplotlib-linked-intro
```
```{embed} #matplotlib-linked-code-intro
```

:::{note} How to read the code
On this page, the last lines of each code box (blue) replace the mouse: they make a selection in code, and the result is a picture. Change these lines and press Run to see another selection.
```{embed} #matplotlib-how-to-read-code
```

* `# [example]` marks the lines that make a selection.
:::

::::::{div}
:class: wide

:::::{tab-set}

::::{tab-item} 1. Selection state
:::{dropdown} Coding tips
```{embed} #matplotlib-step1-intro
```
:::

:::{dropdown} Run code
:open:
`%matplotlib tk` opens the window in the notebook; this page ignores it. The last lines select missions in code, and the line chart, bar chart and histogram show them. The scatter plot does not react yet; this follows in Step 4.

```{code-cell} python
:tags: [remove-input]
live_code("01_matplotlib.ipynb", ["matplotlib-step1", "matplotlib-step1-example"],
          setup=PART_1, before=STEPS[:0], title="Step 1: code to change and run")
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("01_matplotlib.ipynb", ["matplotlib-step1", "matplotlib-step1-example"],
                setup=PART_1, before=STEPS[:0])
```
:::
::::

::::{tab-item} 2. Rectangle, cross
:::{dropdown} Coding tips
```{embed} #matplotlib-step2-intro
```
:::

:::{dropdown} Run code
:open:
The last lines draw a rectangle in code. The black cross marks the median year and the median duration of the missions inside it. The other three charts are still empty; they follow in Step 4.

```{code-cell} python
:tags: [remove-input]
live_code("01_matplotlib.ipynb", ["matplotlib-step2", "matplotlib-step2-example"],
          setup=PART_1, before=STEPS[:1], title="Step 2: code to change and run")
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("01_matplotlib.ipynb", ["matplotlib-step2", "matplotlib-step2-example"],
                setup=PART_1, before=STEPS[:1])
```
:::
::::

::::{tab-item} 3. Clicks
:::{dropdown} Coding tips
```{embed} #matplotlib-step3-intro
```
:::

:::{dropdown} Run code
:open:
The last lines place the mouse in code (black ×) and print which bar lies under it. Only the bar chart is drawn.

```{code-cell} python
:tags: [remove-input]
live_code("01_matplotlib.ipynb", ["matplotlib-step3", "matplotlib-step3-example"],
          setup=PART_1, before=STEPS[:2], title="Step 3: code to change and run")
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("01_matplotlib.ipynb", ["matplotlib-step3", "matplotlib-step3-example"],
                setup=PART_1, before=STEPS[:2])
```
:::
::::

::::{tab-item} 4. Updating
:::{dropdown} Coding tips
```{embed} #matplotlib-step4-intro
```
:::

:::{dropdown} Run code
:open:
The last lines make the same selection as in Step 1. Now `update` also fades the scatter plot. The legends follow in Step 6.

```{code-cell} python
:tags: [remove-input]
live_code("01_matplotlib.ipynb", ["matplotlib-step4", "matplotlib-step4-example"],
          setup=PART_1, before=STEPS[:3], title="Step 4: code to change and run")
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("01_matplotlib.ipynb", ["matplotlib-step4", "matplotlib-step4-example"],
                setup=PART_1, before=STEPS[:3])
```
:::
::::

::::{tab-item} 5. Tooltips
:::{dropdown} Coding tips
```{embed} #matplotlib-step5-intro
```
:::

:::{dropdown} Run code
:open:
The last lines place the mouse in code on the longest mission, and its tooltip appears.

```{code-cell} python
:tags: [remove-input]
live_code("01_matplotlib.ipynb", ["matplotlib-step5", "matplotlib-step5-example"],
          setup=PART_1, before=STEPS[:4], title="Step 5: code to change and run")
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("01_matplotlib.ipynb", ["matplotlib-step5", "matplotlib-step5-example"],
                setup=PART_1, before=STEPS[:4])
```
:::
::::

::::{tab-item} 6. Reset, window
:::{dropdown} Coding tips
```{embed} #matplotlib-step6-intro
```
:::

:::{dropdown} Run code
:open:
The last lines select one nationality group and then remove the selection, as the Reset button does. On this page, `plt.show()` draws a picture instead of opening the window.

```{code-cell} python
:tags: [remove-input]
live_code("01_matplotlib.ipynb", ["matplotlib-step6", "matplotlib-step6-example"],
          setup=PART_1, before=STEPS[:5], title="Step 6: code to change and run")
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("01_matplotlib.ipynb", ["matplotlib-step6", "matplotlib-step6-example"],
                setup=PART_1, before=STEPS[:5])
```
:::
::::

:::::

::::::

## Putting it together

With all six steps in place, a few lines answer the question from Part 1: *which occupations and ages belong to the long station missions?* A line that starts with `#` is switched off; remove the `#` to add this selection.

:::{dropdown} Run code
:open:
The six steps run unseen before this code.

```{code-cell} python
:tags: [remove-input]
live_code("01_matplotlib.ipynb", ["matplotlib-linked-example"],
          setup=PART_1, before=STEPS, title="Selections in the whole dashboard: code to change and run")
```
:::

:::{dropdown} Expected result (already plotted)
```{code-cell} python
:tags: [remove-input]
expected_result("01_matplotlib.ipynb", ["matplotlib-linked-example"], setup=PART_1, before=STEPS)
```
:::

:::{hint} Limits of the linked dashboard
:class: dropdown
```{embed} #matplotlib-linked-limits
```
:::
