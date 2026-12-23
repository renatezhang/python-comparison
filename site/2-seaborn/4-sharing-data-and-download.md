---
title: 4. Sharing, data and download
downloads:
  - file: ../downloads/seaborn-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/seaborn-notebook.zip
    title: Notebook with all files (ZIP)
---

% Everything about using the finished chart is written on this page; notebooks/02_seaborn.ipynb has only
% a short version.

A finished chart usually leaves the notebook. This page explains how to share a Seaborn chart, what happens to the data in it, how it handles large tables, and how readers can download it. Seaborn produces Matplotlib figures, so most points are the same as for [Matplotlib](../1-matplotlib/4-sharing-data-and-download.md); the main difference is the speed with large tables.

## Sharing outside the notebook

* **As an image:** `fig.savefig("dashboard.png")`, or SVG and PDF for print quality.
    * The simplest and most robust way: works on any website, in reports and in slides.
    * If the chart was drawn without a variable `fig`, `plt.savefig("chart.png")` saves it (after `import matplotlib.pyplot as plt`, in the same cell as the chart).
* **On a notebook website** (such as this one): the chart appears as an image.
* **Interactive:** only on your own computer, while Python runs.
    * Part 2 opens in a separate window. Matplotlib's browser backend, **WebAgg** (`matplotlib.use("webagg")`), would show the same figure in a browser tab instead, also only on your own computer.
    * Like Matplotlib, Seaborn cannot save an interactive figure as a standalone web page.
* **Publishing the interactive dashboard:** would need your own server that runs Python all the time.
    * WebAgg shows one shared figure: every visitor would see the selections of the others.
    * Without IT support, this is not realistic. For an interactive chart on the web, use a browser-based library: Altair builds this dashboard as a single HTML file (see [Dashboard](../0-choosing-a-library/3-dashboard.md)).

Why some charts need a server and others do not is explained in the [overview](#making-vs-sharing).

## Where the data is and large data

* **Private data:** a standard image (PNG) contains only pixels, which is the safest choice. Print-quality images (SVG, PDF) contain the position of every point.
* **Large data:** suited for tables of up to about 100,000 rows.
    * Above that, drawing gets slow: a million points took about 7 seconds, compared with under a second in Matplotlib, because Seaborn prepares the data first.
    * The image stays small, because its size does not depend on the number of points.
    * Dense charts can turn into a single blot of colour. Seaborn can summarise the data instead, for example as a histogram in two dimensions (`sns.histplot` with `x` and `y`).

## Rendering and download

* **Rendering:** Python draws the chart on your computer, with Matplotlib. The result is a raster image (PNG) or a vector image (SVG, PDF), which stays sharp at any zoom; the [overview](#exporting-plots) compares the two.
* **Download:** readers save the chart like any other picture (right-click, *Save image*).
