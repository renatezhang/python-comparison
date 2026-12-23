# Project: comparing Python visualization libraries

Teaching materials for a university course. Students download this repository and work through one Jupyter notebook per library. Every notebook builds the **same** interactive dashboard, so that differences between the notebooks come only from the library, never from the data or the design.

## Notebooks and order

1. `01_matplotlib.ipynb` (done)
2. `02_seaborn.ipynb`
3. `03_plotly.ipynb`
4. `04_altair.ipynb`
5. `05_bokeh.ipynb`

The order moves from static to interactive and from low-level to declarative. Bokeh comes last, as the library with the most detailed control.

## The dashboard (identical in every notebook)

Four views, arranged in a 2 × 2 grid (scatter and line on top, bar and histogram below):

1. **Scatter plot:** `year_of_mission` against `mission_days` (log scale), coloured by `nationality_group`
2. **Line chart:** missions per year, one line per `sex`, fixed y-axis maximum
3. **Bar chart:** missions per `occupation`, horizontal, most frequent at the top
4. **Histogram:** `age_at_mission`, bins `np.arange(20, 83, 3)`

Interactions:

- **Brushing:** selecting a region in the scatter plot updates the other three views
- **Tooltips** on scatter points: name, mission title and year, occupation, age, duration in days
- **Reset** to the full dataset
- Planned, not yet in the Matplotlib notebook: dropdown to change the colour encoding, year range slider, highlighting all missions of one astronaut, animation over time

## Notebook structure (follow `01_matplotlib.ipynb`)

1. Introduction: what the notebook shows
2. Data preparation: load via `common.load_data.load_astronauts()`, remove the six missions with `mission_days == 0` (log scale), fixed category order and bins
3. Drawing functions, one per view
4. Part 1: static dashboard, then observations and limits
5. Part 2: linked views inside the notebook
6. Things to try (questions for students)
7. Sharing outside the notebook: short version only (how to save the chart or web page, the main limit, a pointer to the website)
8. Summary table for the comparison: each feature marked as native, workaround, or not possible

Notebooks import shared code with `sys.path.append("..")`.

**Where the closing sections live:** text about the code (summary table, conclusion) is written in the notebook and embedded on the website. Text about using the finished chart (sharing, where the data is, large data, rendering, download) is written in full on the website; the notebook has only the short version. The slides are a download that summarises the website. `01_matplotlib.ipynb` follows this; the other four notebooks still have the long version until their chapters are written.

## Shared code: always use it, never duplicate it

- `common/load_data.py`: loads `data/astronauts.csv` and renames the CORGIS-style columns (`Profile.Name` etc.) to short snake_case names. Column names with dots break Altair, so never use the original names in notebooks.
- `common/colors.py`: the only place colours are defined, using Paul Tol's "bright" scheme. Each colour has exactly one meaning:
  - `DEFAULT` (grey): default colour of all charts, and data outside the current selection
  - `HIGHLIGHT` (yellow): data inside the current selection, and the selection rectangle
  - `SEX_COLORS`: cyan (male), purple (female)
  - `NATIONALITY_COLORS`: blue (U.S.), red (U.S.S.R/Russia), green (Other)
  - `GRID_COLOR`: light grid behind the data in every chart
- Bars and histogram always show the full data in `DEFAULT`; during a selection, the selected part is drawn in `HIGHLIGHT` on top. Unselected scatter points fade to `DEFAULT`.
- The palette was chosen for colour vision deficiencies. Do not replace it with a library's default palette.
- Scatter points: fully opaque, white outline (`linewidths=0.5`), no transparency, because mixed colours look like extra categories.
- Every chart has a light grid behind the data; horizontal bar charts have vertical grid lines only.

## Data

- `data/astronauts.csv`: Kaggle `mexwell/astronauts-in-space-missions`, version 1, a copy of the CORGIS Astronauts dataset. 1,270 rows, one row per astronaut per mission.
- Original source: Stavnichuk & Corlett (2020), Mendeley Data, https://doi.org/10.17632/86tsnnbv2w.1

## Other files

- `apps/*.html`: the dashboards that notebooks 03, 04 and 05 save in their "Sharing" section; the website shows them.
- `site/`, `myst.yml`: the course website, see `HANDOVER.md`.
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
