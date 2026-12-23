# Project: comparing Python visualization libraries

Teaching materials for a university course. Students download this repository and work through one Jupyter notebook per library. Every notebook builds the **same** interactive dashboard, so that differences between the notebooks come only from the library, never from the data or the design.

## Notebooks and order

1. `01_matplotlib.ipynb` (done)
2. `02_seaborn.ipynb` (done)
3. `03_plotly.ipynb` (done)
4. `04_altair.ipynb` (done)
5. `05_bokeh.ipynb` (done)

The order moves from static to interactive and from low-level to declarative. Bokeh comes last, as the library with the most detailed control.

## The dashboard (identical in every notebook)

Four views, arranged in a 2 × 2 grid (scatter and line on top, bar and histogram below):

1. **Scatter plot:** `year_of_mission` against `mission_days` (log scale), coloured by `nationality_group`; a black cross marks the median of a selection
2. **Line chart:** missions per year, one line per `sex`, fixed y-axis maximum
3. **Bar chart:** missions per `occupation`, horizontal, most frequent at the top, stacked by `nationality_group`
4. **Histogram:** `age_at_mission`, bins `np.arange(20, 83, 3)`, stacked by `nationality_group`

Interactions:

- **Brushing:** selecting a region in the scatter plot updates the other three views
- **Click selections:** nationality (legend), sex (line or legend), occupation (bars) and age (histogram bars); all selections are combined with AND
- **Tooltips** on scatter points: name, mission title and year, occupation, age, duration in days
- **Reset** to the full dataset
- Planned, not yet in the Matplotlib notebook: dropdown to change the colour encoding, year range slider, highlighting all missions of one astronaut, animation over time

## Notebook structure (follow `01_matplotlib.ipynb`)

1. Introduction: what the notebook shows
2. Data preparation: load via `common.load_data.load_astronauts()`, remove the six missions with `mission_days == 0` (log scale), fixed category order and bins
3. Drawing functions, one per view
4. Part 1: static dashboard, then observations and limits
5. Part 2: linked views in six steps, the same steps in every notebook. In the Matplotlib and Seaborn notebooks, the dashboard opens in a separate window (`%matplotlib tk`)
6. Sharing outside the notebook: short version only (how to save the chart or web page, the main limit, a pointer to the website)
7. Summary table for the comparison: each feature marked as native, workaround, or not possible

**Only two plots per notebook:** the static dashboard (Part 1) and the linked dashboard (Part 2). Single charts and selections in code are needed only by the website; they are in `site/examples/<notebook>.py` (one labelled block per example).

Notebooks import shared code with `sys.path.append("..")`.

**Where the closing sections live:** text about the code (summary table, conclusion) is written in the notebook and embedded on the website. Text about using the finished chart (sharing, where the data is, large data, rendering, download) is written in full on the website; the notebook has only the short version. The slides are a download that summarises the website. All notebooks follow this.

## Shared code: always use it, never duplicate it

- `common/load_data.py`: loads `data/astronauts.csv` and renames the CORGIS-style columns (`Profile.Name` etc.) to short snake_case names. Column names with dots break Altair, so never use the original names in notebooks.
- `common/colors.py`: the only place colours are defined, using Paul Tol's "light" scheme (pastel tones; the grey `DEFAULT` is from his "bright" scheme). Each colour has exactly one meaning:
  - `DEFAULT` (grey): data outside the current selection, and all data drawn behind a selection
  - `HIGHLIGHT` (yellow): the selection rectangle only
  - `MEDIAN_COLOR` (black): the median cross
  - `SEX_COLORS`: light blue (male), orange (female)
  - `SEX_BACKGROUND_COLORS`: light tints of `SEX_COLORS`, for the lines of all missions behind a selection. Mix them again if `SEX_COLORS` changes
  - `NATIONALITY_COLORS`: blue (U.S.), pink (U.S.S.R/Russia), green (Other)
  - `GRID_COLOR`: light grid behind the data in every chart
- Bars and histogram are stacked in the nationality colours. During a selection, the full data is drawn in `DEFAULT` behind, and the selected part in the nationality colours in front. Unselected scatter points, lines and legend entries fade to `DEFAULT`.
- **After changing a colour:** save the dashboards in `apps/` and the pictures `site/images/dashboard-*.svg`, `plotly-card-*.png`, `altair-card-*.png` and `bokeh-card-*.png` again.
- The palette was chosen for colour vision deficiencies. Do not replace it with a library's default palette.
- Scatter points: transparency 0.5 (`POINT_ALPHA`), white outline (`linewidths=0.5`).
- Every chart has a light grid behind the data; horizontal bar charts have vertical grid lines only.

## Data

- `data/astronauts.csv`: Kaggle `mexwell/astronauts-in-space-missions`, version 1, a copy of the CORGIS Astronauts dataset. 1,270 rows, one row per astronaut per mission.
- Original source: Stavnichuk & Corlett (2020), Mendeley Data, https://doi.org/10.17632/86tsnnbv2w.1

## Other files

- `apps/*.html`: the dashboards that notebooks 03, 04 and 05 save in their "Sharing" section; the website shows them.
- `site/`, `myst.yml`: the course website, see `HANDOVER.md`.
- `site/downloads/*-notebook.zip`: the notebooks for readers, with `common/` and `data/`. After changing a notebook, `common/` or `data/`, run `python site/tools/make_downloads.py`.
- `site/downloads/python-dataviz-llm-context.zip`: the course as context for a reader's personal LLM. After changing a notebook, a page, `common/`, `data/` or `requirements.txt`, run `python site/tools/make_llm_context.py`.
- `docs/`: background notes (`COMPARISON.md`, `PROTOTYPE_NOTES.md`), not part of the website.

## Part 1 and Part 2

- **Part 1:** everything that works within a single chart and without a server (tooltips, zoom, pan).
- **Part 2:** linked views, and every feature that needs a server or a running Python (for Matplotlib and Seaborn, all interaction).
- The features of each part are the same in all notebooks, so that they stay comparable; the exceptions are the limits of a library.

## Conventions

- Writing in notebooks: precise, neutral, academic English. Avoid formulaic phrasing such as "delve into", "leverage", "unleash", "elevate", "tapestry", "embark".
- Notebooks are committed without outputs (`nbstripout` is installed for this repository).
- Environment: Python 3.15 in `.venv`; update `requirements.txt` with `pip freeze > requirements.txt` after installing packages.
- When a request is ambiguous, ask before making changes.
