---
title: 4. Sharing and summary
downloads:
  - file: ../../notebooks/01_matplotlib.ipynb
    title: Full notebook with the code
---

% "Sharing", the table and the conclusion come from notebooks/01_matplotlib.ipynb;
% "Practical points" is written on this page.

## Sharing outside the notebook

```{embed} #matplotlib-sharing
```

## Practical points

* **Private data:** a standard image (PNG) contains only pixels, which is the safest choice. Print-quality images (SVG, PDF) contain the position of every point.
* **Large data:** any table size works, as long as a picture is enough.
    * A million points took under a second; the image stays small, because its size does not depend on the number of points.
    * Dense charts can turn into a single blot of colour. Use smaller, more transparent points, or summarise the data first, for example as a density chart.
* **Download:** readers save the chart like any other picture (right-click, *Save image*).

## Summary

```{embed} #matplotlib-summary
```

:::{hint} Conclusion
:class: dropdown
```{embed} #matplotlib-conclusion
```
:::
