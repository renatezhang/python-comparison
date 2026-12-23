---
title: 4. Code comparison
kernelspec:
  name: python3
  display_name: Python 3
downloads:
  - file: ../downloads/general-comparison-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/general-comparison-notebook.zip
    title: Notebook with all files (ZIP)
---

% Code, coding tips and charts on this page come from the notebooks 01 to 05 (see site/tools/compare_code.py).
% Edit the notebooks, not this page.

This page shows the code of two libraries side by side, for the same view or the same step of the dashboard. Choose a view or a step first, then one library for each side.

:::{note} How to read the comparison
* `# [by hand]` marks work that at least one other library does by itself.
* `# [built in]` marks what the library provides.
* **Lines of code** are counted without empty lines and comments.
* **Not shown:** the preparation of the data and small shared functions, which the *Part 1* page of each library explains.
* **Results in Part 2:** the dashboard starts with an example selection. The selections differ between the libraries, because each notebook has its own examples.
* **Sharing a comparison:** the web address of this page changes with your choice, so it can be copied as a link.
:::

::::{div}
:class: wide

```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from compare_code import compare_code
compare_code("scatter", left="matplotlib", right="plotly")
```

::::

To change and run the code, open the chapter of a library:

* **Part 1, separate views:** [Matplotlib](../1-matplotlib/2-part1-static-dashboard.md), [Seaborn](../2-seaborn/2-part1-static-dashboard.md), [Plotly](../3-plotly/2-part1-static-dashboard.md), [Altair](../4-altair/2-part1-static-dashboard.md), [Bokeh](../5-bokeh/2-part1-static-dashboard.md)
* **Part 2, linked views:** [Matplotlib](../1-matplotlib/3-part2-linked-views.md), [Seaborn](../2-seaborn/3-part2-linked-views.md), [Plotly](../3-plotly/3-part2-linked-views.md), [Altair](../4-altair/3-part2-linked-views.md), [Bokeh](../5-bokeh/3-part2-linked-views.md)
