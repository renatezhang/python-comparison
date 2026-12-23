---
title: 4. Sharing, data and download
downloads:
  - file: ../downloads/altair-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/altair-notebook.zip
    title: Notebook with all files (ZIP)
---

% Everything about using the finished chart is written on this page; notebooks/04_altair.ipynb has only
% a short version.

A finished chart usually leaves the notebook. This page explains how to share an Altair chart, what happens to the data in it, how it handles large tables, and how readers can download it.

## Sharing outside the notebook

* **As a web page:** `chart.save("dashboard.html")` saves the chart with all its interactions in one file, including the linked views.
    * The simplest way, and the main strength of Altair: the file works without Python and without a server. Open it with a double-click, send it by e-mail, or upload it to any web space.
    * The file is small (the dashboard: about 0.4 MB), but it loads Vega, the library that draws the chart, from the internet. Without an internet connection, the page stays empty.
    * `chart.save("dashboard.html", inline=True)` includes Vega in the file, which then works offline. This needs an additional package, `vl-convert-python`.
* **On a notebook website** (such as this one): the chart stays interactive, including the linked views.
    * In another web page, the HTML file can be shown in a frame (`iframe`).
* **As an image:** the menu "…" at the top right of the chart saves a PNG or an SVG. Saving images from Python (`chart.save("dashboard.svg")`) needs the same additional package, `vl-convert-python`.
* **What still needs a server:** calculations that only Python can do, for example a statistical model that is fitted again for every selection. For this, use [Bokeh](../0-general-comparison/3-dashboard.md) with a server that runs Python.

Why some charts need a server and others do not is explained in the [overview](#making-vs-sharing).

## Where the data is and large data

* **Private data:** the HTML file contains the data of the chart, readable by anyone who opens the page source or the menu "…" (*View Source*).
    * The whole table is included, not only the columns that are shown. Choose the columns before drawing, as the table `data` in the notebook does. The dashboard file still holds the name, age and duration of every mission.
    * To keep data private, share a picture (PNG), or a chart of data that was summarised in Python beforehand, such as counts or averages.
* **Large data:** suited for tables of up to about 100,000 rows.
    * **Above 5,000 rows:** Altair stops with an error, to protect the browser and to keep files small. `alt.data_transformers.disable_max_rows()` switches this limit off.
    * **Linked views:** the browser recalculates all charts during every movement of the mouse, so they become slow earlier than a single chart.
    * **1 million rows:** not recommended. A scatter plot takes about 12 seconds to appear, and the file has about 72 MB. For such tables, summarise the data first or use [Plotly](../3-plotly/4-sharing-data-and-download.md).

## Rendering and download

* **Rendering:** the reader's browser draws the chart as a vector image (SVG), which stays sharp at any zoom. The [overview](#exporting-plots) compares vector and raster images.
* **Download:** readers click the menu "…" at the top right of the chart and choose *Save as SVG* (for print) or *Save as PNG* (for slides).
    * The picture shows the chart as it is at this moment, including the current selection.
