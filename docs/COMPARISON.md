# Comparison: which library for putting your data online?

A comparison of five Python libraries for interactive charts, written for readers without coding experience.

The comparison is based on the same dashboard built in every library (`notebooks/01_matplotlib.ipynb` to `05_bokeh.ipynb`), a minimal scatter plot per library  and a test website built with Jupyter Book. 

**Versions used:** Python 3.15, Matplotlib 3.11.2, Seaborn 0.13.2, Plotly 7.1.0, Altair 6.3.0, Bokeh 3.10.1, Jupyter Book 2.1.7. **Not tested:** phones, real web servers, and use in VS Code beyond a few reported problems.

## A few terms

### Making a chart (on your computer)

* **Python:** a free programming language, widely used in science and business for working with data.
    * You write short instructions, such as "read this table" or "draw these points", and Python carries them out.
* **Library:** a ready-made add-on for Python that does one job, such as drawing charts.
    * The five libraries compared here are such add-ons: you install them once, and then a few lines of code draw a chart.
* **pandas:** the library that reads tables (for example a CSV file exported from Excel) into Python.
    * All examples use it to load the data.
* **Notebook:** a document that mixes text, code and charts (a file ending in `.ipynb`).
    * You write a few lines of code in a *cell* and run them; the chart appears below.

### Sharing a chart (on the web)

* **HTML file:** a web page saved as one file.
    * It opens in any browser by double-clicking, and it can be uploaded to a website.
* **JavaScript:** the programming language of web browsers.
    * Plotly, Altair and Bokeh turn your Python code into JavaScript, so the chart runs in the reader's browser, without Python.
    * Matplotlib and Seaborn instead produce a picture on your own computer.
* **Server:** a computer that keeps running a program.
    * Some charts stay interactive only while Python runs on a server; others need no server at all.

## Overview

### General
|  | Matplotlib | Seaborn | Plotly | Altair | Bokeh |
| :---- | :---- | :---- | :---- | :---- | :---- |
| **In one sentence** | The classic: draws pictures, everything else by hand | Matplotlib with shortcuts for statistical charts | Interactive web charts out of the box | Charts are described, not drawn | A toolbox for interactive web charts |
| **Linking written in** | Python, shown in a separate window (needs Python running) | Python (from Matplotlib) | Not included: only a selection within one chart, and legend entries that hide a group in all charts | Python, as part of the chart description | Python (needs a Bokeh server) |
| **Single HTML file** | no (image only) | no (image only) | yes, but only legend clicks are linked | yes, including linked charts | yes, with linked highlighting only |
| **Strength** | Full control; publication-quality images | Short code for statistical charts | Tooltips, zoom and download without extra code | Linked charts without a server | Most interactive building blocks |
| **Weakness** | No interaction on the web without Python running | Adds no interaction | Charts cannot filter each other without an extra package or a server (Dash) | Only the interactions its grammar provides; slow with large data | Recalculating the other charts after a selection needs a Bokeh server |


### Features
| | Matplotlib | Seaborn | Plotly | Altair | Bokeh |
|---|---|---|---|---|---|
| **Put online** | As an image; interactive only with a Python server | Same as Matplotlib | Single charts: upload the HTML file, or a Jupyter Book website; linked charts: only with a Python server (Dash) | Upload the HTML file, or a Jupyter Book website, also with linked charts | Single charts and linked highlighting: as Plotly; recalculated charts: only with a Bokeh server |
| **Phones and small screens** | Fixed image, shrinks with the page | Same as Matplotlib | Can resize with the page | Single charts can resize | Can resize with the page |
| **Where the data is** | Not in the image, only pixels | Same as Matplotlib | Inside the HTML file, readable | Inside the HTML file, readable | Inside the HTML file, readable |
| **Large data (1 million points)** | Fast; the image stays small | Slow to create (about 7 s) | Fast (graphics card); file 37 MB | Slow (12 s to draw); file 72 MB | Fast with WebGL; file 28 MB |
| **Rendering** | On your computer, as an image | Same as Matplotlib | In the reader's browser | In the reader's browser | In the reader's browser |
| **Download for the reader** | The image itself | Same as Matplotlib | Camera icon (PNG) | Menu "…" (PNG, SVG) | Save icon in the toolbar (PNG) |

**In a nutshell:**

* A figure for a report or paper: Matplotlib (full control) or Seaborn (quick statistical charts)  
* A single interactive chart on a website: Plotly  
* Several, linked charts, in Python only, published as a simple web page: Altair  
* A custom interactive application, running on a Python server: Bokeh

## Getting started (all libraries)

1. Install **JupyterLab Desktop** (free, for Windows, macOS and Linux). It brings Python and Jupyter in one installer. Alternatively, Anaconda contains the same and more.
2. Open JupyterLab Desktop, start a new notebook, and put your data file (for example `measurements.csv`, exported from Excel as CSV) in the same folder.
3. Install the library once, by running a cell with `%pip install` and the name, for example `%pip install pandas plotly`. Restart the notebook afterwards (menu *Kernel → Restart*).

The examples below all read a CSV file with one row per measurement. They use the columns `name`, `year`, `days` and `country` of the astronaut data; replace the file name and the column names with your own.

## Matplotlib

Version 3.11.2. The most widely used Python library for charts; most other libraries build on it or imitate it.

**1. Setting it up**

* `%pip install pandas matplotlib`
* Inside the notebook, a chart is a picture that does not react to the mouse.
* For interactive charts (zoom, selections): write `%matplotlib tk` in a cell before the chart. The chart then opens in a separate window; no extra package is needed.
    * The window may open behind the browser; look for it in the taskbar or the Dock.
    * This works only when Jupyter runs on your own computer, not in online services such as JupyterHub or Google Colab.

**2. Example: a scatter plot**

```python
import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("missions.csv")                 # your table: one row per mission

fig, ax = plt.subplots(figsize=(8, 5))
for country, rows in data.groupby("country"):     # one colour per group
    ax.scatter(rows["year"], rows["days"], label=country, alpha=0.6)
ax.set_yscale("log")                               # durations range from hours to a year
ax.set(xlabel="Year", ylabel="Duration in days")
ax.legend()
fig.savefig("scatter_matplotlib.png", dpi=150)     # an image file
```

* Each group gets its own colour through a loop; the result is an image file.
* There is no tooltip: Matplotlib draws pictures, and moving the mouse over a point shows nothing unless it is programmed (see `notebooks/01_matplotlib.ipynb`).

**3. Special features**

* Full control over every line, label and colour; the standard for figures in scientific papers.
* Saves images in print quality (PNG, SVG, PDF).
* Interaction is possible, but every part of it must be programmed by hand (about 250 lines for the linked dashboard).

**4. Bringing it online**

* **As an image:** save it (`savefig`) and put it on any website, in a report or in slides. The simplest and most robust way.
* **On a Jupyter Book website:** the notebook becomes a web page; the chart appears as an image. Tested: interactive Matplotlib charts also turn into static images.
* **Interactive:** only on your own computer, while Python runs. Sharing it would need your own server that runs Python all the time, which is not realistic without IT support. To share an interactive chart, use one of the browser-based libraries (Plotly, Altair or Bokeh).

**5. Large data, and where the data is**

* **Good for:** any table size, as long as a picture is enough.
    * A million points took under a second; the image stays small, because its size does not depend on the number of points.
* **Very large tables:** dense charts turn into a single blot of colour.
    * Use smaller, more transparent points, or summarise the data first (for example as a density chart).
* **Data:** the image contains only pixels, not your data. Readers cannot extract names or values; this is the safest choice for private data.

**6. Phones and small screens**

* The image has a fixed size and shrinks with the page; text and points become small on a phone.
* For phones, create a separate, simpler image (fewer panels, larger text).

**7. Rendering and download**

* Drawn on your computer, as a raster image (PNG) or a vector image (SVG, PDF, which stays sharp at any zoom).
* Readers download it like any picture (right-click, *Save image*).

## Seaborn

Version 0.13.2, on Matplotlib 3.11.2. A library for statistical charts that draws with Matplotlib.

**1. Setting it up**

* `%pip install pandas seaborn` (installs Matplotlib as well).

**2. Example: a scatter plot**

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.read_csv("missions.csv")

ax = sns.scatterplot(data=data, x="year", y="days", hue="country", alpha=0.6)
ax.set_yscale("log")
plt.savefig("scatter_seaborn.png", dpi=150)
```

* One line draws the chart: `hue="country"` colours the points by group and adds a legend.

**3. Special features**

* Short code for statistical charts: grouping, counting, stacking, averages with error bars, distributions.
* Attractive default styles and colour palettes.
* No interaction of its own: everything interactive comes from Matplotlib.

**4. Bringing it online**

* The same as Matplotlib: as an image, or on a Jupyter Book website as an image. Interactive only on your own computer, while Python runs; sharing it interactively would need your own server, which is not realistic without IT support.

**5. Large data, and where the data is**

* **Good for:** up to about 100,000 rows.
    * Above that, creating the chart gets slow (about 7 seconds for a million points), because Seaborn prepares the data first; Matplotlib is faster for very large tables.
* **Data:** as in Matplotlib, the image contains only pixels.

**6. Phones and small screens**

* The same as Matplotlib: a fixed image.

**7. Rendering and download**

* The same as Matplotlib: an image file (PNG, SVG, PDF), downloaded like any picture.

## Plotly

Version 7.1.0 (its browser part, plotly.js, 4.1.1). Interactive charts that are drawn in the web browser.

**1. Setting it up**

* `%pip install pandas plotly`

**2. Example: a scatter plot**

```python
import pandas as pd
import plotly.express as px

data = pd.read_csv("missions.csv")

fig = px.scatter(data, x="year", y="days", color="country", hover_name="name", log_y=True)
fig.write_html("scatter_plotly.html")              # a web page; fig.show() in a notebook
```

* One line creates an interactive chart: moving the mouse over a point shows its name and values, and the toolbar zooms, pans and saves the chart.
* `write_html` saves a web page that works on its own, also offline (about 5 MB, because the Plotly library is included).

**3. Special features**

* Interactive from the start: tooltips, zoom, pan and a download button need no extra code.
* `plotly.express` creates common charts in one line.
* Linking several charts (a selection in one filters the others) is not included.
    * The dashboard therefore shows only what Plotly does by itself: a rectangle that greys out the points outside it, and legend entries that hide a group in all four charts at once.
    * Recomputing the other charts would need an extra package (`FigureWidget` with `anywidget`, or Dash) and Python running all the time.
* Dash, a separate framework from the same company, builds web applications with Python on a server.

**4. Bringing it online**

* **One HTML file:** upload it to any web space (a university or company website, GitHub Pages) or send it by e-mail; no server and no Python needed.
* **Embedding:** put the file into another web page with an `iframe`.
* **On a Jupyter Book website:** tested; the chart stays fully interactive, including tooltips.
* **The dashboard:** saved as one HTML file, with all its interactions (rectangle, legend, Reset).
* **Fully linked charts:** cannot be saved as a file; they need a server that runs Python all the time (Dash), like the Matplotlib dashboard.

**5. Large data, and where the data is**

* **Good for:** up to about 100,000 rows; the web page is a few MB and opens in about a second.
* **100,000 to 1 million rows:** still works, because Plotly draws many points with the graphics card.
    * The file grows to about 37 MB for a million points, which readers must download first.
* **More than 1 million rows:** summarise the data first (counts, averages, bins) and chart the summary.
* **Data:** all data is inside the HTML file, readable by anyone who opens the page source.
    * Sharing the chart means sharing the data. For private data, share only summarised data, or use a server (Dash).

**6. Phones and small screens**

* Without a fixed `width` and `height`, a chart fills the width of the page and resizes with it.
* Tooltips depend on moving a mouse; touch screens were not tested. Layouts with several charts need their own design for phones.

**7. Rendering and download**

* Drawn by the reader's browser (as SVG, or with WebGL for many points).
* Readers download a PNG image with the camera icon in the toolbar.

## Altair

Version 6.3.0 (Vega-Lite 6.4.1 in the browser). Charts are *described* (which data, which marks, which colours), and the browser draws them.

**1. Setting it up**

* `%pip install pandas altair`

**2. Example: a scatter plot**

```python
import pandas as pd
import altair as alt

data = pd.read_csv("missions.csv")

chart = alt.Chart(data).mark_circle().encode(
    x="year:Q",
    y=alt.Y("days:Q").scale(type="log"),
    color="country:N",
    tooltip=["name", "year", "days"],
).interactive()                                    # zoom and pan
chart.save("scatter_altair.html")                  # in a notebook, just write: chart
```

* The chart is a description: points (`mark_circle`), with year and days as positions and the country as colour. `:Q` means a number, `:N` a category.
* `tooltip` lists what appears when the mouse is over a point; `.interactive()` adds zoom and pan.

**3. Special features**

* Linked charts without programming: a selection in one chart (a rectangle, a click) can filter or colour other charts, described in a few lines. The whole dashboard needed no event code at all, and all charts update while the mouse moves.
* The menu "…" next to each chart saves it as an image or opens its description in an online editor.
* Less control over the exact layout than in the other libraries; some details had to be approximated.

**4. Bringing it online**

* **One HTML file:** `chart.save("chart.html")`; upload it anywhere, no server and no Python needed (about 0.1 MB for the example, because the Vega library is loaded from the internet).
* **Embedding:** the chart description can be placed into an existing web page.
* **On a Jupyter Book website:** tested; the chart stays fully interactive, including tooltips.

**5. Large data, and where the data is**

* **Good for:** up to about 100,000 rows.
    * Above 5,000 rows, Altair refuses the table by default, to protect the browser; `alt.data_transformers.disable_max_rows()` lifts the limit.
    * Its files are about twice as large as Plotly's or Bokeh's.
* **More than 100,000 rows:** avoid; a million points took about 12 seconds to appear (72 MB file).
    * Summarise the data first; Altair can count and bin data itself.
* **Data:** all data is inside the HTML file, readable in the page source and through the menu "…". Sharing the chart means sharing the data.

**6. Phones and small screens**

* A single chart can fill the width of the page (`.properties(width="container")`); dashboards with several charts keep their fixed size.

**7. Rendering and download**

* Drawn by the reader's browser (on a canvas, or as SVG).
* Readers download PNG or SVG through the menu "…".

## Bokeh

Version 3.10.1. A toolbox for interactive charts in the web browser.

**1. Setting it up**

* `%pip install pandas bokeh`
* In a notebook, run `from bokeh.io import output_notebook` and `output_notebook()` once, so that charts appear in the notebook.

**2. Example: a scatter plot**

```python
import pandas as pd
from bokeh.plotting import figure, output_file, save
from bokeh.transform import factor_cmap

data = pd.read_csv("missions.csv")
groups = sorted(data["country"].unique())

p = figure(y_axis_type="log", x_axis_label="Year", y_axis_label="Duration in days",
           tooltips=[("Name", "@name"), ("Days", "@days{0.0}")])
p.scatter("year", "days", source=data, alpha=0.6, legend_field="country",
          color=factor_cmap("country", "Category10_10", groups))
output_file("scatter_bokeh.html")
save(p)                                            # in a notebook: output_notebook() and show(p)
```

* `tooltips` defines what appears over a point (`@name` is the column `name`); `factor_cmap` gives each group its own colour.
* The toolbar on the right (zoom, pan, save) is added automatically.

**3. Special features**

* Many ready-made building blocks: tools for selecting with a rectangle, clicking, hovering; buttons, sliders and menus.
* Exact control over sizes and positions.
* Linking several charts is written in Python and runs on a **Bokeh server**, a program that receives the reader's clicks; in a notebook, it starts by itself.
    * The charts update while the mouse moves.

**4. Bringing it online**

* **One HTML file:** `save(p)`; upload it anywhere, no server and no Python needed (about 0.05 MB for the example, because the Bokeh library is loaded from the internet).
* **Embedding:** Bokeh can produce the pieces to insert a chart into an existing web page.
* **On a Jupyter Book website:** tested; the chart stays fully interactive, including tooltips.
* **Linked highlighting** (the same points marked in several charts): works in the HTML file, if the charts share one data source.
* **Charts recalculated after a selection**, as in the dashboard: cannot be saved as a file; they need a Bokeh server (`bokeh serve`) that runs Python all the time, which needs hosting.

**5. Large data, and where the data is**

* **Good for:** up to about 100,000 rows; the web page is a few MB and opens in about a second.
* **100,000 to 1 million rows:** still works; turn on drawing with the graphics card (`figure(..., output_backend="webgl")`).
    * A million points appeared in about a second; the file was 28 MB, which readers must download first.
* **More than 1 million rows:** summarise the data first (counts, averages, bins) and chart the summary.
* **Data:** all data is inside the HTML file, readable in the page source.
    * For private data, share summarised data, or use a Bokeh server, which sends only what is shown.

**6. Phones and small screens**

* Charts and layouts can stretch with the page (`sizing_mode="stretch_width"` or `"scale_width"`).
* Tooltips depend on moving a mouse; touch screens were not tested.

**7. Rendering and download**

* Drawn by the reader's browser, on a canvas (WebGL optional).
* Readers download a PNG image with the save icon in the toolbar (if the toolbar is shown).
