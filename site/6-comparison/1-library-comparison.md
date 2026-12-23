---
title: 1. Library comparison
short_title: 1. Library comparison
kernelspec:
  name: python3
  display_name: Python 3
downloads:
  - file: ../downloads/general-comparison-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/general-comparison-notebook.zip
    title: Notebook with all files (ZIP)
---

% The text on this page comes from the chapters and the notebooks (see site/tools/compare_pages.py).
% Edit the pages of the chapters or the notebooks, not this page.

This page shows the same page of two library chapters side by side. Choose a page first, then one library for each side.

:::{note} What can be compared
* **Overview:** when to use the library, strengths and limits, philosophy, installation and a first chart.
* **Sharing, data and download:** how to share a finished chart, where its data is, and how it handles large tables.
* **Summary:** the conclusion and all features of the dashboard, with their status in both libraries.
* **Part 1 and Part 2** consist mainly of code. They are compared on the page [Code comparison](./2-code-comparison.md).
:::

::::{div}
:class: wide

```{code-cell} python
:tags: [remove-input]
import sys; sys.path.append("../tools")
from compare_pages import compare_pages
compare_pages("overview", left="matplotlib", right="plotly")
```

::::
