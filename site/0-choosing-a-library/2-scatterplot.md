---
title: 2. Scatterplot and Histogram
kernelspec:
  name: python3
  display_name: Python 3
downloads:
  - file: ../downloads/general-comparison-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/general-comparison-notebook.zip
    title: Notebook with all files (ZIP)
---

% All text, code and charts on this page come from notebooks/00_scatterplot.ipynb.
% Edit the notebook, not this page; this page only arranges its parts.


```{embed} #first-look-intro
```
::::{note} Requirements for the plots
:class: dropdown
```{embed} #first-look-intro-rules
```
::::
```{embed} #first-look-intro-figure
```

## Data

::::{note} What is the data?
:class: dropdown
```{embed} #first-look-data-intro
```
::::

::::{dropdown} Show code
```{embed} #first-look-data
```
::::

## Scatter plot

::::::{tab-set}
:class: col-page-right

:::::{tab-item} Matplotlib
::::{dropdown} Coding Tips
```{embed} #first-look-matplotlib-scatter-intro
```
::::

::::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from live_code import live_code
live_code("00_scatterplot.ipynb", ["first-look-matplotlib-scatter"], setup=["first-look-data"],
          title="Matplotlib, scatter plot: code to change and run")
```
::::

::::{dropdown} Expected result (already plotted)
```{embed} #first-look-matplotlib-scatter
:remove-input: true
```
::::

::::{hint} Conclusion
:class: dropdown
```{embed} #first-look-matplotlib-scatter-notes
```
::::
:::::

:::::{tab-item} Seaborn
::::{dropdown} Coding Tips
```{embed} #first-look-seaborn-scatter-intro
```
::::

::::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
live_code("00_scatterplot.ipynb", ["first-look-seaborn-scatter"], setup=["first-look-data"],
          title="Seaborn, scatter plot: code to change and run", packages=["matplotlib", "seaborn"])
```
::::

::::{dropdown} Expected result (already plotted)
```{embed} #first-look-seaborn-scatter
:remove-input: true
```
::::
::::{hint} Conclusion
:class: dropdown
```{embed} #first-look-seaborn-scatter-notes
```
::::
:::::

:::::{tab-item} Plotly
::::{dropdown} Coding Tips
```{embed} #first-look-plotly-scatter-intro
```
::::

::::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
live_code("00_scatterplot.ipynb", ["first-look-plotly-scatter"], setup=["first-look-data"],
          title="Plotly, scatter plot: code to change and run", packages=["plotly"])
```
::::

::::{dropdown} Expected result (already plotted)
```{embed} #first-look-plotly-scatter
:remove-input: true
```
::::

::::{hint} Conclusion
:class: dropdown
```{embed} #first-look-plotly-scatter-notes
```
::::
:::::

:::::{tab-item} Altair
::::{dropdown} Coding Tips
```{embed} #first-look-altair-scatter-intro
```
::::

::::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
live_code("00_scatterplot.ipynb", ["first-look-altair-scatter"], setup=["first-look-data"],
          title="Altair, scatter plot: code to change and run", packages=["altair"])
```
::::

::::{dropdown} Expected result (already plotted)
```{embed} #first-look-altair-scatter
:remove-input: true
```
::::

::::{hint} Conclusion
:class: dropdown
```{embed} #first-look-altair-scatter-notes
```
::::
:::::

:::::{tab-item} Bokeh
::::{dropdown} Coding Tips
```{embed} #first-look-bokeh-scatter-intro
```
::::

::::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
live_code("00_scatterplot.ipynb", ["first-look-bokeh-scatter"], setup=["first-look-data"],
          title="Bokeh, scatter plot: code to change and run", packages=["bokeh"])
```
::::

::::{dropdown} Expected result (already plotted)
```{embed} #first-look-bokeh-scatter
:remove-input: true
```
::::

::::{hint} Conclusion
:class: dropdown
```{embed} #first-look-bokeh-scatter-notes
```
::::
:::::

::::::

## With histograms

::::::{tab-set}
:class: col-page-right

:::::{tab-item} Matplotlib
::::{dropdown} Coding Tips
```{embed} #first-look-matplotlib-histograms-intro
```
::::

::::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
live_code("00_scatterplot.ipynb", ["first-look-matplotlib-histograms"], setup=["first-look-data", "first-look-matplotlib-scatter"],
          title="Matplotlib, with histograms: code to change and run")
```
::::

::::{dropdown} Expected result (already plotted)
```{embed} #first-look-matplotlib-histograms
:remove-input: true
```
::::

::::{hint} Conclusion
:class: dropdown
```{embed} #first-look-matplotlib-histograms-notes
```
::::
:::::

:::::{tab-item} Seaborn
::::{dropdown} Coding Tips
```{embed} #first-look-seaborn-histograms-intro
```
::::

::::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
live_code("00_scatterplot.ipynb", ["first-look-seaborn-histograms"], setup=["first-look-data", "first-look-seaborn-scatter"],
          title="Seaborn, with histograms: code to change and run", packages=["matplotlib", "seaborn"])
```
::::

::::{dropdown} Expected result (already plotted)
```{embed} #first-look-seaborn-histograms
:remove-input: true
```
::::

::::{hint} Conclusion
:class: dropdown
```{embed} #first-look-seaborn-histograms-notes
```
::::
:::::

:::::{tab-item} Plotly
::::{dropdown} Coding Tips
```{embed} #first-look-plotly-histograms-intro
```
::::

::::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
live_code("00_scatterplot.ipynb", ["first-look-plotly-histograms"], setup=["first-look-data", "first-look-plotly-scatter"],
          title="Plotly, with histograms: code to change and run", packages=["plotly"])
```
::::

::::{dropdown} Expected result (already plotted)
```{embed} #first-look-plotly-histograms
:remove-input: true
```
::::

::::{hint} Conclusion
:class: dropdown
```{embed} #first-look-plotly-histograms-notes
```
::::
:::::

:::::{tab-item} Altair
::::{dropdown} Coding Tips
```{embed} #first-look-altair-histograms-intro
```
::::

::::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
live_code("00_scatterplot.ipynb", ["first-look-altair-histograms"], setup=["first-look-data", "first-look-altair-scatter"],
          title="Altair, with histograms: code to change and run", packages=["altair"])
```
::::

::::{dropdown} Expected result (already plotted)
```{embed} #first-look-altair-histograms
:remove-input: true
```
::::

::::{hint} Conclusion
:class: dropdown
```{embed} #first-look-altair-histograms-notes
```
::::
:::::

:::::{tab-item} Bokeh
::::{dropdown} Coding Tips
```{embed} #first-look-bokeh-histograms-intro
```
::::

::::{dropdown} Run code
:open:
```{code-cell} python
:tags: [remove-input]
live_code("00_scatterplot.ipynb", ["first-look-bokeh-histograms"], setup=["first-look-data", "first-look-bokeh-scatter"],
          title="Bokeh, with histograms: code to change and run", packages=["bokeh"])
```
::::

::::{dropdown} Expected result (already plotted)
```{embed} #first-look-bokeh-histograms
:remove-input: true
```
::::

::::{hint} Conclusion
:class: dropdown
```{embed} #first-look-bokeh-histograms-notes
```
::::
:::::

::::::

## Comparison

```{embed} #first-look-comparison
```
::::{hint} Conclusion
:class: dropdown
```{embed} #first-look-comparison-conclusion
```
::::

```{embed} #first-look-comparison-next
```