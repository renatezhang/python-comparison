---
title: 4. Sharing, data and download
downloads:
  - file: ../downloads/bokeh-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/bokeh-notebook.zip
    title: Notebook with all files (ZIP)
---

% Everything about using the finished chart is written on this page; notebooks/05_bokeh.ipynb has only
% a short version.

A finished chart usually leaves the notebook. This page explains how to share a Bokeh chart, what happens to the data in it, how it handles large tables, and how readers can download it.

## Sharing outside the notebook

* **As a web page:** `save(chart, filename="dashboard.html", resources=CDN, title="My chart")` saves the chart in one file (`from bokeh.resources import CDN`).
    * Tooltips, zoom and pan work without Python. Open the file with a double-click, send it by e-mail, or upload it to any web space.
    * The file is small (the dashboard: about 0.1 MB), but it needs an internet connection, because it loads Bokeh's browser part (BokehJS).
    * With `resources=INLINE`, BokehJS is part of the file. It then works offline and is about 1.7 MB larger.
* **On a notebook website** (such as this one): the chart stays interactive.
    * In another web page, the HTML file can be shown in a frame (`iframe`).
* **As an image:** the save icon in the toolbar saves a PNG. Saving images from Python (`export_png`) needs an additional package, Selenium or Playwright, and a browser that it can control.
* **Linked highlighting** (the same points marked in several charts): works in the HTML file, if the charts share one data source.
* **Publishing completely linked views:** charts that are counted again after a selection, as in the [dashboard](./3-part2-linked-views.md), need Python for every selection.
    * The command `bokeh serve` starts a Bokeh server that shows the dashboard to several readers. It must run all the time on your own server. Without IT support, this is not realistic.
    * For linked charts on a simple web page, [Altair](../4-altair/3-part2-linked-views.md) is the better choice.

Why some charts need a server and others do not is explained in the [overview](#making-vs-sharing).

## Where the data is and large data

* **Private data:** the HTML file contains the data of the chart, readable by anyone who opens the page source.
    * This includes the tooltips: the dashboard file holds the name, age and duration of every mission.
    * A Bokeh server sends only what the charts show. In this dashboard, this is still every mission, because each point carries its tooltip.
    * To keep data private, share a picture (PNG), or a chart of summarised data such as counts or averages.
* **Large data:** suited for tables of up to about 100,000 rows; the web page is a few MB and opens in about a second.
    * **Up to 1 million rows:** still works, if the graphics card draws the points: `figure(output_backend="webgl")`.
    * A file with a million points has about 28 MB, which readers must download first.
    * **Above that:** summarise the data first, for example with counts, averages or a histogram.

## Rendering and download

* **Rendering:** the reader's browser draws the chart as a raster image (on a *canvas*). It is drawn again after every zoom inside the chart, so it stays sharp there; the [overview](#exporting-plots) compares raster and vector images.
* **Download:** readers click the save icon in the toolbar next to the chart.
    * It saves a PNG. The author of the chart can change this to SVG for print quality: `figure(output_backend="svg")`.
    * Without the toolbar (`toolbar_location=None`), readers have no save icon.
