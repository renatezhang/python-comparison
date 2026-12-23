---
title: 3. Dashboard Preview
kernelspec:
  name: python3
  display_name: Python 3
downloads:
  - file: ../downloads/general-comparison-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/general-comparison-notebook.zip
    title: Notebook with all files (ZIP)
---

The same dashboard was built in all five libraries: four linked views of the astronaut data, with a selection rectangle, tooltips and a Reset button. The differences between the five versions therefore come from the library alone, not from the data or the design.

:::::{grid} 1 2 5 5
:class: line-counts

::::{card}
```{image} ../images/logo-matplotlib.png
:alt: Matplotlib
:height: 32px
:align: center
```

{span .worst .big-number}`~400 lines`
::::

::::{card}
```{image} ../images/logo-seaborn.png
:alt: Seaborn
:height: 32px
:align: center
```

{span .big-number}`~395 lines`
::::

::::{card}
```{image} ../images/logo-plotly.png
:alt: Plotly
:height: 32px
:align: center
```

{span .best .big-number}`~175 lines`
::::

::::{card}
```{image} ../images/logo-altair.png
:alt: Vega-Altair
:height: 32px
:align: center
```

{span .big-number}`~235 lines`
::::

::::{card}
```{image} ../images/logo-bokeh.png
:alt: Bokeh
:height: 32px
:align: center
```

{span .big-number}`~310 lines`
::::

:::::

::::::{div}
:class: wide

:::{note} These dashboards run without a Python server
The dashboard in the tabs show only what each library can do on a web page **without running Python**. This is not always the complete dashboard with linked views from the notebook:

* **Matplotlib and Seaborn:** static pictures (Part 1). 
* **Plotly and Bokeh:** interactive charts, but a selection in one chart does not update the others (Part 1).
* **Altair:** the complete dashboard with linked views, because it needs no server (Part 2).
:::

:::{dropdown} Try the dashboard 
Only for Plotly, Altair and Bokeh:
* **Drag** in the scatter plot to draw a rectangle. Drag it between the points to move it; a **click** outside it removes it.
* **Click** a nationality, a sex, a line, an occupation or an age group to select it; a second click deselects it. Several choices can be combined.
* **Point** at a mission to see its details.
* **Reset** removes all selections.
:::

:::::{tab-set}

::::{tab-item} Matplotlib
```{image} ../images/dashboard-matplotlib.svg
:alt: Dashboard built with Matplotlib, enlarged
:width: 100%
```

:::{hint} Conclusion
:class: dropdown
* **Code:** about 400 lines, the most of the five; about 250 of them are for the linked views.
* **Linked views:** complete, but written by hand. Own code finds out what was clicked and redraws the other charts when the mouse button is released.
* **Built in:** the selection rectangle and the Reset button. Tooltips and the median cross are written by hand.
* **Sharing:** only as a picture, as shown here. The interactive version opens in a separate window and needs Python on the same computer.
:::
::::

::::{tab-item} Seaborn
```{image} ../images/dashboard-seaborn.svg
:alt: Dashboard built with Seaborn, enlarged
:width: 100%
```

:::{hint} Conclusion
:class: dropdown
* **Code:** about 395 lines, almost as many as Matplotlib. Seaborn counts and stacks the missions itself, which shortens only the drawing of the charts.
* **Linked views:** the same code as in Matplotlib, because Seaborn has no interaction of its own.
* **Sharing:** only as a picture, as shown here; the same limits as Matplotlib.
:::
::::

::::{tab-item} Plotly
```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from embed_dashboard import show_dashboard
show_dashboard("03_plotly_dashboard.html", title="Interactive dashboard built with Plotly", width=1264, height=880)
```

:::{hint} Conclusion
:class: dropdown
* **Code:** about 175 lines, the fewest of the five; the interactions need only about 25 lines of options.
* **Linked views:** limited.
    * A click on a nationality in the legend hides this group in the scatter plot, the bar chart and the histogram.
    * The selection rectangle changes only the scatter plot; updating the other charts needs an additional package and running Python, or JavaScript.
* **Built in:** tooltips, zoom, the selection rectangle, legend clicks and the Reset button.
* **Sharing:** one HTML file with all interactions shown here; no Python needed.
:::
::::

::::{tab-item} Altair
```{code-cell} python
:tags: [remove-input]
show_dashboard("04_altair_dashboard.html", title="Interactive dashboard built with Vega-Altair", width=1190, height=830)
```

:::{hint} Conclusion
:class: dropdown
* **Code:** about 235 lines. The linked views are described as part of the charts and need no separate code for updating them.
* **Linked views:** complete; all charts update while the rectangle is being drawn.
* **Workarounds:** the legend and the Reset button are drawn as marks, because Altair's own legend does not fit these selections. The layout offers less control than Matplotlib.
* **Sharing:** one HTML file with the complete dashboard, as shown here; no Python needed. Altair is the only one of the five libraries for which this is possible.
:::
::::

::::{tab-item} Bokeh
```{code-cell} python
:tags: [remove-input]
show_dashboard("05_bokeh_dashboard.html", title="Interactive dashboard built with Bokeh", width=1230, height=810)
```

:::{hint} Conclusion
:class: dropdown
* **Code:** about 310 lines; about 150 of them are for the linked views.
* **Linked views:** complete, but Python recalculates the other charts after every change, which needs a running Bokeh server.
    * Bokeh can highlight the same data points in several charts without a server. This dashboard needs one because its counts are recalculated after every selection.
* **Built in:** tooltips, zoom, a movable selection rectangle and a Reset button.
* **Sharing:** one HTML file with tooltips and zoom, as shown here. The selection rectangle, the linked views and the Reset button need a server that runs Python continuously.
:::
::::

:::::

::::::

## Comparison

:::{div}
:class: equal-columns

| | Matplotlib | Seaborn | Plotly | Altair | Bokeh |
|---|---|---|---|---|---|
| **Lines of code (whole notebook)** | {span .worst}`~400` | ~395 | {span .best}`~175` | ~235 | ~310 |
| **Code for the linked charts** | {span .worst}`~250` | as Matplotlib | {span .worst}`~25 options; full linking needs an extra package` | {span .best}`none extra` | ~150 |
| **Stacked bars** | {span .by-hand}`by hand` | {span .built-in}`built in` | {span .built-in}`built in` | {span .built-in}`built in` | {span .built-in}`built in` |
| **Selection rectangle** | {span .built-in}`built in` | {span .built-in}`built in` | {span .built-in}`built in` | {span .built-in}`built in` | {span .built-in}`built in` |
| **Other charts follow the selection** | {span .by-hand}`by hand` | {span .by-hand}`by hand` | {span .no}`extra package needed` | {span .built-in}`built in` | {span .by-hand}`by hand` |
| **Tooltips** | {span .by-hand}`by hand` | {span .by-hand}`by hand` | {span .built-in}`built in` | {span .built-in}`built in` | {span .built-in}`built in` |
| **Reset button** | {span .built-in}`built in` | {span .built-in}`built in` | {span .built-in}`built in` | {span .by-hand}`drawn by hand` | {span .built-in}`built in` |

:::


Each library chapter builds this dashboard step by step, starting with [Matplotlib](../1-matplotlib/1-overview.md). Once you know the steps, the [code comparison](../6-comparison/2-code-comparison.md) shows the code of two libraries side by side, for each view and each step.
