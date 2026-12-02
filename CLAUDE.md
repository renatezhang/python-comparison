## Specification status: frozen (since 2026-11-01)

The base dashboard described below is frozen while the prototypes in Plotly,
Altair and Bokeh are built.

- Do not add, remove or change features of the base dashboard.
- Bug fixes and corrections to the notebook text are allowed.
- New ideas go into the "Ideas for later" list below, not into the code.
- If a feature cannot reasonably be built in another library, report it
  instead of changing the specification. The author decides.

# Project: comparing Python visualization libraries

Teaching materials for a university course. Students download this repository and work through one Jupyter notebook per library. Every notebook builds the **same** interactive dashboard, so that differences between the notebooks come only from the library, never from the data or the design.

## Notebooks and order

All notebooks are in `notebooks/`; all five are built.

1. `01_matplotlib.ipynb` (the reference for the others)
2. `02_seaborn.ipynb`
3. `03_plotly.ipynb`
4. `04_altair.ipynb`
5. `05_bokeh.ipynb`

The order moves from static to interactive and from low-level to declarative. Bokeh comes last, as the library with the most detailed control.

## The dashboard (identical in every notebook)

Title "Human spaceflight missions, 1961–2019", then a legend strip, then four views in a 2 × 2 grid (scatter and line on top, bar and histogram below), figure size 13 × 9 inches:

1. **Scatter plot:** `year_of_mission` against `mission_days` (log scale), coloured by `nationality_group`. In Matplotlib, plotted as `log10(mission_days)` on a linear axis with log-style tick labels, so the brushing rectangle keeps its size when moved
2. **Line chart:** missions per year, one line per `sex`, fixed y-axis maximum
3. **Bar chart:** missions per `occupation`, horizontal, most frequent at the top, stacked by `nationality_group` (U.S., U.S.S.R/Russia, Other from the baseline); the number of missions at the end of each bar ("n", or "selected / total" during a selection)
4. **Histogram:** `age_at_mission`, bins `np.arange(20, 83, 3)`, stacked by `nationality_group` in the same order

Legends: no legends inside the charts. One strip between the title and the charts holds "Nationality:" (points) and "Sex:" (lines), starting at the left edge of the scatter plot frame. In the interactive version, the Reset button sits in the same strip, aligned with the right edge of the line chart frame.

Interactions (all selections are combined with AND):

- **Brushing:** a rectangle in the scatter plot selects missions; the other views update. Dragging inside the rectangle moves it (move cursor over it); a click outside it without dragging removes the rectangle (all missions count again)
- **Median cross:** while a rectangle exists, a black cross (`MEDIAN_COLOR`, lines across the whole scatter plot) marks the median year and the median duration of the missions in all selections (median, not mean: the durations form two bands, and the mean falls in the gap between them); it follows the rectangle live while dragging, the other views update on release
- **Nationality selection:** clicking a nationality entry (dot or name) in the legend strip selects that group (click again to deselect, several possible); entries that are not selected turn grey
- **Sex selection:** clicking a line in the line chart, or its entry in the legend strip, selects that sex (click again to deselect, both lines possible, click an empty area to clear); the line chart ignores its own selection, so both lines stay clickable, and the unselected line fades to `DEFAULT`
- **Age selection:** clicking histogram bars selects age bins (click again to deselect, click above the bars to clear)
- **Occupation selection:** clicking a bar or its whole row selects occupations (so the single journalist mission can be clicked); click in a gap between rows to clear
- **Tooltips** on scatter points: name, mission title and year, occupation, age, duration in days
- **Hand cursor** over everything that can be clicked
- **Reset** clears every selection
- Removed again from the Matplotlib notebook (do not re-add without asking): a list of the selected missions and search fields for name, country and sex (ipywidgets), occupation info icons, checkbox filters
 
## Notebook structure (follow `01_matplotlib.ipynb`)

1. Introduction: what the notebook shows
2. Data preparation: load via `common.load_data.load_astronauts()`, remove the six missions with `mission_days == 0` (log scale), fixed category order and bins
3. Drawing functions, one per view, plus the shared layout (`new_dashboard`: grid, title and free strip; `draw_legends`: legend strip)
4. Part 1: static dashboard, then observations and limits
5. Part 2: linked views (Matplotlib and Seaborn: in a separate Tk window; Plotly: only what Plotly does on its own), introduced by a bullet list of the interactions, then the same six steps in every notebook (a step a library does not need says so in one line):
   1. Selection state
   2. Brushing and the median cross
   3. Click selections
   4. Updating the views
   5. Tooltips and hand cursor
   6. Reset and showing the dashboard (the dashboard appears only here)
6. Things to try (questions for students)
7. Sharing outside the notebook: how this library reaches a browser or a standalone web page
8. Summary table for the comparison: the same rows in every notebook, with a Status column (Native, Workaround used, Suggested workaround, Not possible) and a few plain words on how; keep it simple, not technical

Notebooks import shared code with `sys.path.append("..")`.

## Shared code: always use it, never duplicate it

- `common/load_data.py`: loads `data/astronauts.csv` and renames the CORGIS-style columns (`Profile.Name` etc.) to short snake_case names. Column names with dots break Altair, so never use the original names in notebooks. Also harmonises occupation labels (e.g. "mission specialist", "payload specialist", "space tourist") and creates `nationality_group`.
- `common/colors.py`: the only place colours are defined, using Paul Tol's "bright" scheme. Each colour has exactly one meaning:
  - `DEFAULT` (grey): data outside the current selection, and the full data drawn behind a selection
  - `HIGHLIGHT` (yellow): the selection rectangle only
  - `SEX_COLORS`: cyan (male), purple (female)
  - `SEX_BACKGROUND_COLORS`: light tints of the sex colours (light blue-grey, light reddish-grey) for all missions behind the selection in the line chart
  - `NATIONALITY_COLORS`: blue (U.S.), red (U.S.S.R/Russia), green (Other)
  - `GRID_COLOR`: light grid behind the data in every chart
  - `MEDIAN_COLOR` (black): the median cross in the scatter plot
- `common/fonts.py`: the only place the font is defined. `matplotlib_fonts()` for Matplotlib and Seaborn (leaves out fonts that are not installed, to avoid warnings), `FONT_FAMILY_CSS` for browser-based libraries and HTML. Do not put Helvetica first: the macOS version crashes Matplotlib when saving below 100 dpi.
- `common/occupations.py`: short job descriptions per occupation. Currently not used (the info icons were removed from the Matplotlib notebook); keep for later notebooks unless told otherwise.

Colour rules:

- Bars and histogram are always stacked in `NATIONALITY_COLORS`. During a selection, the full data is drawn in `DEFAULT` behind, the selected missions stacked in front.
- Scatter: unselected points fade to `DEFAULT`; selected points are drawn in a second layer on top, because crew members of the same mission share the same position (1,264 points on 643 positions).
- Line chart: the lines of all missions are always drawn behind in `SEX_BACKGROUND_COLORS`; in front, the missions of all other selections (not its own sex selection) in `SEX_COLORS`; a line not selected by clicking fades to `DEFAULT`.
- The palette was chosen for colour vision deficiencies. Do not replace it with a library's default palette.
- Scatter points: white outline (`linewidths=0.5`), transparency `POINT_ALPHA = 0.5` (the author's choice; overlapping colours can blend, which is a known trade-off).
- Every chart has a light grid behind the data; horizontal bar charts have vertical grid lines only.

## Data

- `data/astronauts.csv`: Kaggle `mexwell/astronauts-in-space-missions`, version 1, a copy of the CORGIS Astronauts dataset. 1,270 rows, one row per astronaut per mission (1,264 after removing the zero-duration missions).
- Original source: Stavnichuk & Corlett (2020), Mendeley Data, https://doi.org/10.17632/86tsnnbv2w.1
- Known data quirks, shown as they are: country names "Malysia" and "Netherland"; Dennis Tito's mission title is "-1".
- `common/download_data.py` is meant to document the download (students never run it); it is not in the repository yet.

## Other files

- `apps/01_matplotlib_dashboard.py`: browser version of the Matplotlib dashboard with WebAgg, Matplotlib's own browser backend (`python apps/01_matplotlib_dashboard.py`, http://127.0.0.1:8988), used in the "Sharing outside the notebook" section. It is a self-contained copy of the notebook's code cells (imports, data preparation, drawing functions, Part 2) without printed output; only the backend line (`matplotlib.use("webagg")`) and the import path differ. Voilà was used before and removed, to avoid an extra package. After changes to the dashboard, sync the copy only when the author says the visualization is finished.
- `apps/02_seaborn_dashboard.py`: the same for Seaborn (WebAgg, same rules). Both scripts mark the six Part 2 steps with comment headings.
- `apps/03_plotly_dashboard.html`, `apps/04_altair_dashboard.html`, `apps/05_bokeh_dashboard.html`: standalone web pages written by the "Sharing outside the notebook" cell of each notebook. Regenerated whenever that cell runs; they contain all mission data. Altair's page is the linked dashboard; Plotly's is the Part 2 dashboard with Plotly's own interactions (rectangle, legend groups, Reset); Bokeh's is the static dashboard of Part 1 (no linked views), because its linking runs in Python.
- `COMPARISON.md`: comparison of the five libraries for readers **without coding experience** (e.g. a biologist or business analyst who wants to put data online): overview table, speed test, and per library: setup, a minimal scatter plot from a CSV, special features, putting it online, large data and where the data is, phones and small screens, rendering and download. Keep it in plain language; explain every technical term.
- `PROTOTYPE_NOTES.md`: technical notes on the dashboard prototypes (feature tables per library, workarounds, problems found, differences from the Matplotlib template).

## Publishing: what was tested (2026-11-23)

- **Single HTML file per chart** (Plotly `write_html`, Altair `chart.save`, Bokeh `save`): works without any extra tool; the simplest route for readers. The data is inside the file.
- **Jupyter Book 2 (2.1.7):** builds a website from notebooks; Plotly, Altair and Bokeh charts stay interactive with tooltips; Matplotlib and Seaborn (also ipympl figures) become static images. Needs **Node.js** besides Python: a one-time installer from nodejs.org (or `conda install nodejs`); Jupyter Book reportedly offers to install it itself (not confirmed). The bigger hurdles for non-technical readers are the terminal commands, managed computers without admin rights, and hosting.
- **JupyterLab export to HTML (nbconvert):** not reliable. Only Altair survived; Plotly 7 stores only its own output format, Bokeh's loader script does not run, and ipympl figures come out empty.
- **Not yet tested:** Quarto (single installer, `quarto publish` for hosting; possibly the easiest website route) and Jupyter Book 1 (pure Python, no Node.js).
- Tests ran in a temporary environment; nothing was added to `.venv` or `requirements.txt`.

## Conventions

- Writing in notebooks: precise, neutral, academic English. Avoid formulaic phrasing such as "delve into", "leverage", "unleash", "elevate", "tapestry", "embark".
- Notebook text is concise and structured as bullet lists: each bullet starts with a bold label or a function name; a bullet with more than one point is split into sub-bullets (indented by four spaces). No long paragraphs; the summary tables stay as tables, followed by a short "Conclusion" bullet list.
- Keep the notebook text (Part 2 bullets, Things to try, summary table) in sync with the code after every change.
- Notebooks are committed without outputs (`nbstripout` is installed for this repository).
- **Python only (decided 2026-12-02):** the interactions in every notebook are written in Python; no JavaScript (`CustomJS`, `post_script`). Bokeh uses Python callbacks on the Bokeh server that `show` starts in the notebook; that its linked dashboard is not a standalone web page is stated as a disadvantage. Altair's Vega expressions count as part of the chart description.
- **Library only (decided 2026-12-02):** each notebook shows what its library can do by itself; no add-on packages besides pandas and NumPy (no `ipympl`, `ipywidgets`, `anywidget`, Dash). Consequences:
    - Matplotlib and Seaborn: Part 1 is a static picture (`%matplotlib inline`); Part 2 opens the dashboard in a separate window with `%matplotlib tk` (Tk comes with Python). It works only when Jupyter runs on the user's own computer.
    - Plotly: Part 2 is the figure of Part 1 with Plotly's own interactions (select mode with grey unselected points, `legendgroup` linking the legend to scatter, bars and histogram, an `updatemenus` Reset button). Everything else (linked recomputation, median cross, click selections in the charts, tooltips inside the rectangle, hand cursor over traces) is marked "not possible".
    - Where a feature is missing, the notebook says so instead of adding a package.
- Environment: Python 3.15 in `.venv`; update `requirements.txt` with `pip freeze > requirements.txt` after installing packages. Do not add packages beyond the five libraries, pandas, NumPy and Jupyter itself (`ipywidgets` stays installed only because the `jupyter` package requires it; the notebooks do not use it).
- When a request is ambiguous, ask before making changes.
