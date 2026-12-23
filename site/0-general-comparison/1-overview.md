---
title: 1. General and Feature Overview
short_title: 1. Overview
downloads:
  - file: ../downloads/general-comparison-slides.pdf
    title: Slides (PDF)
  - file: ../downloads/general-comparison-notebook.zip
    title: Notebook with all files (ZIP)
---

This page compares the five libraries in two tables: what each one is suited for, and how it handles data, sharing and export. The sections below the tables explain two of these points, sharing and exporting, in more detail.

Two terms in the tables describe how charts react to each other:

* **Linked highlighting:** the same data points are marked in several charts.
* **Cross-filtering:** the other charts are recalculated for the selection, for example a bar chart that counts only the selected points.

:::::{tab-set}

::::{tab-item} General overview
| | Matplotlib | Seaborn | Plotly | Altair | Bokeh |
|---|---|---|---|---|---|
| **Philosophy** | Exact pictures for papers | Statistical charts from a table | Interactive charts in one step | Describing a chart, including its interaction | Interactive charts and apps in the browser |
| **Linked views** | Yes, but only while Python is running on your own computer | Same as Matplotlib | Legend clicks everywhere; selections only with an extra package and running Python | Yes, everywhere, also in the HTML file | Linked highlighting everywhere; cross-filtering only while Python is running |
| **Single HTML file** | No, only an image | No, only an image | Yes, but only legend clicks are linked | Yes, with linked views | Yes, with linked highlighting only |
| **Strength** | Full control; high-quality pictures for print | Statistical charts with very little code | Hover details, zoom and download without extra code | Charts that react to each other in an HTML file, without a server | Most building blocks for interactive charts |
| **Weakness** | Not interactive on the web without a server | Adds nothing interactive | On the web, cross-filtering needs a server | Only the interactions it offers; slow with large data | On the web, cross-filtering needs a server |
::::

::::{tab-item} Feature overview
| | Matplotlib | Seaborn | Plotly | Altair | Bokeh |
|---|---|---|---|---|---|
| **Where the data is** | Standard image (PNG): only pixels; print-quality image (SVG): point positions | Same as Matplotlib | Inside the HTML file; anyone can read it out | Inside the HTML file; anyone can read it out | Inside the HTML file; anyone can read it out |
| **Large data (1 million points)** | Fast; the image stays small | Slow to create (about 7 s) | Fast with the right setting; file 37 MB | Slow (12 s to appear); file 72 MB | Fast with the right setting; file 28 MB |
| **[Sharing outside the notebook](#making-vs-sharing)** | As an image; interactive sharing would need your own Python server | Same as Matplotlib | Upload the HTML file or a notebook website; cross-filtering needs a Python server | Upload the HTML file or a notebook website | Upload the HTML file or a notebook website; cross-filtering needs a Python server |
| **[Exporting plots](#exporting-plots)** | PNG, SVG or PDF with one line of code | Same as Matplotlib | PNG or SVG with the camera icon | PNG or SVG from the "…" menu | PNG or SVG with the save icon |
::::

:::::

(making-vs-sharing)=
## Sharing outside the notebook

![Making a chart happens on your own computer; sharing it means that a server sends it to other computers](../images/making-vs-sharing.png)

* **Making a chart (your PC):** Python runs on your computer; everything works, including interaction computed by Python.
* **Sharing a chart (server → other PC):** the chart must be stored on a server that sends it to other computers.
    * **A file is enough** for pictures (Matplotlib, Seaborn) and HTML files (Plotly, Altair, Bokeh): any web space works, no Python needed.
    * **Python must keep running** for interaction computed in Python (linked views in Matplotlib and Seaborn, Bokeh cross-filtering, Plotly with Dash).

(exporting-plots)=
## Exporting plots

![A vector image (SVG, PDF) stays sharp when enlarged; a raster image (PNG, JPG) shows its pixels](../images/vector-vs-raster.png)

* **Raster (PNG, JPG):** a grid of pixels; the pixels show when enlarged. For screens and slides, and for charts with very many points. Prefer PNG; for print, save at high resolution (`dpi=300`).
* **Vector (SVG, PDF):** a description of the shapes; sharp at any size and editable. For papers and posters; large files with many points.
