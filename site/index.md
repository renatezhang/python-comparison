---
title: Python Libraries for Data Visualization
short_title: Home
downloads:
  - file: ./downloads/general-comparison-slides.pdf
    title: Slides (PDF)
---

This website compares five Python only libraries for data visualization: **Matplotlib**, **Seaborn**, **Plotly**, **Altair** and **Bokeh**. It shows what each library is used for and what can be achieved with it, helping you choose the library that suits your task. We focus on Python only features, most features can be achieved with additional work-arounds, which we set pointers to. 

:::{important} Context for your personal LLM
:class: dropdown 
Do you want to ask something with your own personal AI? [Download this ZIP file](./downloads/python-dataviz-llm-context.zip) for context in your prompt.

* **What it contains:** the text and the code of this course, prepared for an AI assistant, and short code for your own data.
* **How to use it:** unzip it, attach `all-in-one.md` to a new chat, and copy the starting text from `README.txt`.
* **You decide how the AI helps:** with complete code, step by step, or only with explanations.
* **Private data:** do not paste confidential data into an AI assistant. Column names and invented rows are usually enough.
:::

## Five philosophies

::::::{grid} 2 3 5 5
:class: wide philosophies

::::{card}
[![Matplotlib](images/logo-matplotlib.png)](./1-matplotlib/1-overview.md)

{span .philosophy}`Exact pictures for papers`

["make easy things easy and hard things possible"](https://matplotlib.org/1.5.3/)

[*visit matplotlib*](https://matplotlib.org)

::::

::::{card}
[![Seaborn](images/logo-seaborn.png)](./2-seaborn/1-overview.md)

{span .philosophy}`Statistical charts from a table`

[*"a high-level interface to matplotlib"*](https://doi.org/10.21105/joss.03021)

[*visit seaborn*](https://seaborn.pydata.org)

::::

::::{card}
[![Plotly](images/logo-plotly.png)](./3-plotly/1-overview.md)

{span .philosophy}`Interactive charts in one step`

[*"a terse, consistent, high-level API for creating figures"*](https://plotly.com/python/plotly-express/)

[*visit plotly*](https://plotly.com/python/)
::::

::::{card}
[![Vega-Altair](images/logo-altair.png)](./4-altair/1-overview.md)

{span .philosophy}`Describing a chart, including its interaction`

[*"a declarative statistical visualization library"*](https://doi.org/10.21105/joss.01057)

[*visit vega-altair*](https://altair-viz.github.io)
::::


::::{card}
[![Bokeh](images/logo-bokeh.png)](./5-bokeh/1-overview.md)

{span .philosophy}`Interactive charts and apps in the browser`

[*"interactive visualizations for modern web browsers"*](https://docs.bokeh.org)

[*visit bokeh*](https://bokeh.org)

::::

::::::

## In a nutshell

:::{hint} Conclusion
* **A figure for a report or paper:** [Matplotlib](./1-matplotlib/1-overview.md) (full control) or [Seaborn](./2-seaborn/1-overview.md) (quick statistical charts)
* **A single interactive chart on a website:** [Plotly](./3-plotly/1-overview.md)
* **Several linked charts, in Python only, published as a simple web page:** [Altair](./4-altair/1-overview.md)
* **A custom interactive application, with a running Python server:** [Bokeh](./5-bokeh/1-overview.md)
:::

