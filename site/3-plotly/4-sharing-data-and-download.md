---
title: 4. Sharing, data and download
downloads:
  - file: ../downloads/plotly-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/plotly-notebook.zip
    title: Notebook with all files (ZIP)
---

% Everything about using the finished chart is written on this page; notebooks/03_plotly.ipynb has only
% a short version.

A finished chart usually leaves the notebook. This page explains how to share a Plotly chart, what happens to the data in it, how it handles large tables, and how readers can download it.

## Sharing outside the notebook

* **As a web page:** `fig.write_html("dashboard.html")` saves the chart with all its interactions in one file.
    * The simplest way, and the main strength of Plotly: the file works without Python. Open it with a double-click, send it by e-mail, or upload it to any web space.
    * The file is about 5 MB, because it contains Plotly's browser part (plotly.js), and works offline.
    * With `include_plotlyjs="cdn"`, the file is much smaller (the dashboard: about 0.1 MB), but it needs an internet connection.
* **On a notebook website** (such as this one): the chart stays interactive.
    * In another web page, the HTML file can be shown in a frame (`iframe`).
* **As an image:** the camera icon above the chart saves a PNG. Saving images from Python (`fig.write_image`) needs an additional package, `kaleido`, and the browser Chrome on the same computer.
* **Publishing completely linked views:** would need code that runs after every selection.
    * In Python, this is possible with Plotly's web framework **Dash**, on your own server that runs Python all the time. Without IT support, this is not realistic.
    * Inside Jupyter, `FigureWidget` with the additional package `anywidget` can do it, but only while Python is running.
    * For linked charts on a simple web page, Altair is the better choice (see [Dashboard](../0-general-comparison/3-dashboard.md)).

Why some charts need a server and others do not is explained in the [overview](#making-vs-sharing).

## Where the data is and large data

* **Private data:** the HTML file contains the data of the chart, readable by anyone who opens the page source.
    * This includes the tooltips: the dashboard file holds the name, age and duration of every mission.
    * To keep data private, share a picture (PNG), or a chart of summarised data such as counts or averages.
* **Large data:** suited for tables of up to about 100,000 rows; the web page is a few MB and opens in about a second.
    * **Up to 1 million rows:** still works, if the graphics card draws the points. Plotly Express chooses this by itself for large tables; with Graph Objects, use `go.Scattergl` instead of `go.Scatter`.
    * A file with a million points has about 37 MB, which readers must download first.
    * **Above that:** summarise the data first, for example as a histogram in two dimensions (`px.density_heatmap`).

## Rendering and download

* **Rendering:** the reader's browser draws the chart, usually as a vector image (SVG), which stays sharp at any zoom. Points drawn by the graphics card are a raster image; the [overview](#exporting-plots) compares the two.
* **Download:** readers click the camera icon, which appears above the chart when the mouse is over it.
    * It saves a PNG. The author of the chart can change this to SVG for print quality: `fig.show(config={"toImageButtonOptions": {"format": "svg"}})`. `write_html` accepts the same setting.
