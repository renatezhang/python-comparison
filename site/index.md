---
title: Python Libraries for Data Visualization
short_title: Home
downloads:
  - file: ./downloads/general-comparison-slides.pdf
    title: Slides (PDF)
---

This website compares five Python only libraries for data visualization: **Matplotlib**, **Seaborn**, **Plotly**, **Altair** and **Bokeh**. It shows what each library is used for and what can be achieved with it, helping you choose the library that suits your task. We focus on Python only features, most features can be achieved with additional work-arounds, which we set pointers to. 


## Five philosophies

::::::{grid} 2 3 5 5
:class: wide philosophies

::::{card}
[![Matplotlib](images/logo-matplotlib.png)](https://matplotlib.org)

{span .philosophy}`Exact pictures for papers`

[*"make easy things easy and hard things possible"*](https://matplotlib.org/1.5.3/)
::::

::::{card}
[![Seaborn](images/logo-seaborn.png)](https://seaborn.pydata.org)

{span .philosophy}`Statistical charts from a table`

[*"a high-level interface to matplotlib"*](https://doi.org/10.21105/joss.03021)
::::

::::{card}
[![Plotly](images/logo-plotly.png)](https://plotly.com/python/)

{span .philosophy}`Interactive charts in one step`

[*"a terse, consistent, high-level API for creating figures"*](https://plotly.com/python/plotly-express/)
::::

::::{card}
[![Vega-Altair](images/logo-altair.png)](https://altair-viz.github.io)

{span .philosophy}`Describing a chart, including its interaction`

[*"a declarative statistical visualization library"*](https://doi.org/10.21105/joss.01057)
::::

::::{card}
[![Bokeh](images/logo-bokeh.png)](https://bokeh.org)

{span .philosophy}`Interactive charts and apps in the browser`

[*"interactive graphics, ranging from simple plots to complex dashboards"*](https://docs.bokeh.org)
::::

::::::

## In a nutshell

:::{hint} Conclusion
* **A figure for a report or paper:** [Matplotlib](./1-matplotlib/1-overview.md) (full control) or [Seaborn](./2-seaborn/1-overview.md) (quick statistical charts)
* **A single interactive chart on a website:** [Plotly](./3-plotly/1-overview.md)
* **Several linked charts, in Python only, published as a simple web page:** [Altair](./4-altair/1-overview.md)
* **A custom interactive application, with a running Python server:** [Bokeh](./5-bokeh/1-overview.md)
:::