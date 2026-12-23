# Python Libraries for Data Visualization

Teaching materials that compare five Python libraries for data visualization: **Matplotlib**, **Seaborn**, **Plotly**, **Altair** and **Bokeh**. They are written for scientists without formal training in programming and show what each library is used for and what can be achieved with it.

**Website: https://renatezhang.github.io/python-comparison/**

![The example dashboard, drawn with Matplotlib](site/images/dashboard-matplotlib.svg)

Each of the five library notebooks builds the same dashboard from the same data. Differences between them therefore come from the library, not from the data or the design.

## Which library for which task?

| Task | Library | Notebook |
|---|---|---|
| A figure for a paper, with full control | Matplotlib | [`01_matplotlib.ipynb`](notebooks/01_matplotlib.ipynb) |
| A statistical chart with little code | Seaborn | [`02_seaborn.ipynb`](notebooks/02_seaborn.ipynb) |
| A single interactive chart on a website | Plotly | [`03_plotly.ipynb`](notebooks/03_plotly.ipynb) |
| Several linked charts in a simple web page | Altair | [`04_altair.ipynb`](notebooks/04_altair.ipynb) |
| A custom interactive application, with a running Python server | Bokeh | [`05_bokeh.ipynb`](notebooks/05_bokeh.ipynb) |

[`00_scatterplot.ipynb`](notebooks/00_scatterplot.ipynb) is a good place to start: it draws the same scatter plot, with and without histograms, in all five libraries with their default settings.

## Running the notebooks

**A single notebook:** each chapter of the website offers a ZIP file with the notebook and all files it needs.

**All notebooks:** the package versions in `requirements.txt` were tested with Python 3.15.

1. Download the repository (**Code → Download ZIP**) and unzip it, or clone it:

   ```bash
   git clone https://github.com/renatezhang/python-comparison.git
   ```

2. Open a terminal in the repository folder and create an environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Start Jupyter, open a notebook in the folder `notebooks` and run the cells from top to bottom:

   ```bash
   jupyter lab
   ```

Keep the folders together: the notebooks need `common/` and `data/`. In the Matplotlib and Seaborn notebooks, the interactive dashboard opens in a separate window.

## Building the website

The website is made with [Jupyter Book 2](https://jupyterbook.org), which needs [Node.js](https://nodejs.org).

```bash
pip install jupyter-book==2.2.0
jupyter book start --execute
```

The preview then opens at http://localhost:3000. Every push to `main` publishes the website through GitHub Actions.

## Folders

| Folder | Content |
|---|---|
| `notebooks/` | One notebook per library, and one that compares all five |
| `common/` | Shared code: loads the data, defines colours and fonts |
| `data/` | The astronaut data (CSV file) |
| `apps/` | The finished Plotly, Altair and Bokeh dashboards as HTML files |
| `site/` | Pages, pictures, slides and downloads of the website |

## Data

The dataset has 1,270 rows, one per astronaut and mission. The file is the [Kaggle version](https://www.kaggle.com/datasets/mexwell/astronauts-in-space-missions) of the CORGIS Astronauts dataset, which is based on:

> Stavnichuk, M., & Corlett, T. (2020). *Astronaut database*. Mendeley Data, V1. https://doi.org/10.17632/86tsnnbv2w.1

## Terms of use

Copyright © 2026 Renate Nana Zhang. All rights reserved.

These materials are intended for teaching and learning at Aarhus University. Any other use requires prior written permission; see [LICENSE](LICENSE). The dataset and the logos of the libraries belong to their owners and are not covered by these terms.
