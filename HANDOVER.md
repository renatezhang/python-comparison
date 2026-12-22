# Handover: course website (Jupyter Book)

Status: 22 December 2026. Read this together with `CLAUDE.md` (notebook rules) before continuing.

## Goal

A public website that replaces the video tutorials. It compares five Python visualization libraries (Matplotlib, Seaborn, Plotly, Altair, Bokeh) for scientists without coding training: one general comparison, then one chapter per library. The slide content moves onto the website (the website replaces the slides). Text, code and charts come from the notebooks, so nothing is written twice.

## How the site is built

* **Tool:** Jupyter Book 2 (MyST Markdown), theme `book-theme`. Configuration: `myst.yml` in the repository root.
* **Preview:** `source .venv/bin/activate`, then `jupyter book start --execute` → http://localhost:3000 (content server on port 3100).
* **Restart the preview after every change to `myst.yml`** (menu, titles, options). Changes to `site/*.md`, `site/style.css` and notebooks appear on reload.
* **`--execute`:** the notebooks are run during the build, because they are committed without outputs (`nbstripout`). Cells tagged `skip-execution` (hidden cell metadata) are skipped: the six Part 2 cells of `01_matplotlib.ipynb` (they open a Tk window).
* `_build/` is in `.gitignore`.

## Menu (myst.yml)

```
Home                              site/index.md
0 · General comparison            (group; the first page may not have children)
   1. Overview                    site/compare.md
   2. Scatterplot and Histogram   site/scatterplot.md   (all content from notebooks/00_scatterplot.ipynb)
   3. Dashboard                   site/dashboard.md
1 · Matplotlib                    site/matplotlib.md
   The complete notebook          notebooks/01_matplotlib.ipynb
(hidden)                          notebooks/00_scatterplot.ipynb  (built for embedding, not shown in the menu)
```

Site options in `myst.yml`: `logo_text` (top bar), `parts.primary_sidebar_footer: site/sidebar-footer.md` (side menu footer: "Aarhus University, Data Visualization"), `style: ./site/style.css`, `folders: true` (URLs are `/site/<page>`).

## Pages

* **Home (`index.md`):** introduction; five philosophy cards (logo links to the library website, quote links to its source); "In a nutshell". Download button offers the slides PDF.
* **Overview (`compare.md`):** tabs "General overview" and "Feature overview" (standard table style, first column bold, same as the Comparison table on the Scatterplot page); "Making a chart vs. sharing it" and "Exporting plots", each a figure plus short bullets. Table rows "Putting it online" and "Exporting plots" link to these sections via labels `(making-vs-sharing)=` and `(exporting-plots)=`.
* **Scatterplot and Histogram (`scatterplot.md`):** only arranges embeds from `00_scatterplot.ipynb`. Order: intro, "Requirements for the plots" (fold-out), Data (fold-outs), two tab boxes (Scatter plot, With histograms) with one tab per library, Comparison table, "Conclusion" (fold-out). Each library tab: Approach (folded) → Show code (open, `:open:`) → chart → Summary (folded). The two tab boxes are not linked (no `:sync:`).
* **Dashboard (`dashboard.md`):** screenshots with line counts and the coloured feature table (still the slide style: black grid, green/yellow/red cells via `{span .built-in}`, `.by-hand`, `.no`). Not interactive.
* **Matplotlib (`matplotlib.md`):** first draft from the beginning of the project; mostly placeholders; embeds `#matplotlib-static-dashboard`.

## Conventions (important)

* **Edit the notebook, not the page**, for anything on the Scatterplot page.
* **Labels:** code cells get a visible first line `#| label: <name>`; text cells get the label in hidden cell metadata (`"label": "<name>"`), because a `#|` line in a text cell is shown as text.
* **Embedding:** ```` ```{embed} #label ```` for a cell; options `:remove-input: true` (chart only) and `:remove-output: true` (code only).
* **Fold-out titles:** a labelled text cell must not start with its own title, or the title appears twice. Put the title in a separate unlabelled cell above (done for "The rules" and "Conclusion").
* **Wide sections** use `:class: col-page-right`, not `col-page`: `col-page` extends under the invisible side menu, which then catches the clicks.
* **Tabs inside tabs do not work** (Jupyter Book merges them into the outer tab bar). Fold-outs cannot be opened and closed together across tabs.
* **Images:** cut from the slides PDF into `site/images/`. The vector/raster figure is an original drawing (the slide image came from a third-party blog). `scatter-*.png` and `scatter-marginal-*.png` are no longer used and can be deleted.
* **Writing:** precise, neutral, academic English; concise bullets; the user dislikes "delve into", "leverage", "elevate", etc. Ask before making changes when a request is ambiguous.

## Working notes for Claude

* The repository is on the user's Mac: `~/Documents/PhD/Teaching/DataVis/datavis-comparison`. Edit files in place with `device_bash`.
* The cloud workspace cannot download the Jupyter Book theme, so it cannot render the site; it can run `jupyter-book build` (with or without `--execute`) to check that pages parse and embeds resolve.
* The rendered site can be checked in the built-in browser at http://localhost:3000 while the user's preview runs. In that browser, images and Altair charts from port 3100 do not load ("Failed to fetch"); the user's own browser shows them.
* The slides are Google Slides (`…/data visualization/*.gslides`); their text can be read with the Google Drive connector; the PDF of the general deck is `site/downloads/general-comparison-slides.pdf`.

## Open items

1. **Library chapters:** Seaborn, Plotly, Altair and Bokeh chapters do not exist yet. The Matplotlib chapter still has the old layout and placeholders; bring it to the pattern of the Scatterplot page (content from the notebook via labels and embeds, fold-outs, tabs where useful).
2. **Placeholders:** dashboard video and dataset description (`dashboard.md`); slide text and Part 2 screen recording (`matplotlib.md`).
3. **Numbering:** "0 · General comparison", "1. / 2. / 3." for its pages, and "1 · Matplotlib" clash; decide on one scheme.
4. **Bokeh quote on Home:** "interactive graphics, ranging from simple plots to complex dashboards" does not match docs.bokeh.org, which now says "beautiful graphics, ranging from simple plots to complex dashboards with streaming datasets". Not yet decided.
5. **`%matplotlib inline`** in `00_scatterplot.ipynb` does nothing (it is the default); remove or explain (undecided).
6. **Dashboard table style** differs from the Overview tables (slide style with colours); keep or align.
7. **Publishing:** GitHub Pages planned (`jupyter book init --gh-pages`); the workflow must install `requirements.txt`, use Python 3.15, build with `--execute`, and set `BASE_URL` for the subfolder.
8. **Minor:** the "Contents" button overlaps the Bokeh card on wide screens; warning "Duplicate identifier drawing-functions" in `01_matplotlib.ipynb`; `CLAUDE.md` mentions `apps/01_matplotlib_dashboard.py`, which does not exist; a comment in `myst.yml` still says "First look".
9. **Check in the user's browser:** Altair charts on the Scatterplot page (failed only in Claude's browser view).
