# Handover: course website (Jupyter Book)

Status: 23 December 2026. Read this together with `CLAUDE.md` (notebook rules) before continuing.

## Goal

A public website that replaces the video tutorials. The slides are a download: a compact summary of the website. It compares five Python visualization libraries (Matplotlib, Seaborn, Plotly, Altair, Bokeh) for scientists without coding training: one general comparison, then one chapter per library. Code, charts and the text about the code come from the notebooks, so nothing is written twice.

## Folders

```
myst.yml                     configuration and menu
site/
  index.md                   Home
  0-general-comparison/      1-overview, 2-scatterplot, 3-dashboard
  1-matplotlib/              1-overview, 2-part1-static-dashboard, 3-part2-linked-views,
                             4-sharing-data-and-download, 5-summary
  images/, downloads/        pictures and the slides PDF
  demo-videos/               screen recordings (.mov original, .mp4 for the website)
  style.css, sidebar-footer.md
  tools/                     live_code.py + .html (live code boxes), embed_dashboard.py (saved dashboards, videos),
                             code_markers.mjs (plugin: colours for "# [by hand]", "# [built in]" and "# [example]";
                             "# [example]" colours everything up to the end of the code box)
notebooks/                   00_scatterplot, 01_matplotlib ... 05_bokeh: the source of code and most text
common/, data/               shared code and data
apps/                        dashboards saved by the "Sharing" cells of notebooks 03, 04 and 05
docs/                        background notes, not on the website
```

* **The folders and file names follow the menu.** The numbers only sort the files; they do not appear in the web address (`/site/matplotlib/overview`).
* **A new chapter:** folder `site/2-seaborn/` with the same five files as Matplotlib, a group in `myst.yml`, and the notebook at the end of the `toc` with `hidden: true`.

## Preview

* `source .venv/bin/activate`, then `jupyter book start --execute` → http://localhost:3000.
* **Restart after changes to** `myst.yml` or `site/tools/code_markers.mjs`. Changes to pages, `style.css` and notebooks appear on reload.
* **Outdated live boxes or dashboards:** results are stored until the code cell on the page changes. After changing a notebook, `apps/` or `site/tools/`, run `jupyter book clean --execute -y` and restart. (Without `-y`, the command waits for a yes and deletes nothing until then.)
* Cells tagged `skip-execution` are not run (Part 2 of `01_matplotlib.ipynb` opens a Tk window). Its example cells (`matplotlib-step1-example` ... `matplotlib-linked-example`, section "Selections in code") provide the last lines of the code boxes on the Part 2 page.

## Structure of a library chapter

1. **Overview:** when to use it, strengths and limits, philosophy, installation, first chart (live).
2. **Part 1: Static dashboard:** finished figure; "Preparing the data" (Coding tips, Show code); one tab per drawing function; putting it together.
3. **Part 2: Linked views:** recording or live dashboard, how to open the real one, preview of the interactions (one card each, with the number of its step), one tab per step, "Putting it together", limits. Matplotlib: the tabs do not react to the mouse; the last lines of each code box make a selection in code and the result is a picture.
4. **Sharing, data and download:** sharing, where the data is and large data, rendering and download. Written in full on the page; the notebook has a short version.
5. **Summary:** status card, feature table and conclusion, all embedded from the notebook.

**Every code tab:** "Coding tips" (closed) → "Run code" (open, live box) → "Expected result (already plotted)" (closed). On the Scatterplot page, "Conclusion" follows.

**Part 1 and Part 2 of the notebooks:** Part 1 holds everything that works in a single chart without a server (tooltips, zoom, pan); Part 2 holds the linked views and everything that needs a server or a running Python (all interaction in Matplotlib and Seaborn).

## Conventions

* **Edit the notebook, not the page,** for everything that comes from a notebook.
* **Labels:** code cells get a visible first line `#| label: <name>`; text cells get the label in the hidden cell metadata.
* **Downloads:** every page offers the slides (PDF in `site/downloads/`, exported from Google Slides) and the notebook of its chapter (general comparison: `00_scatterplot.ipynb`), through `downloads:` in the page header. Replace the PDF after changing the slides.
* **Introduction:** every page starts with one or two sentences on what it shows, before the first card, table or figure.
* **Titles:** a labelled text cell must not start with its own title; put the title in a separate cell above, without a label.
* **Embedding:** ```` ```{embed} #label ````; `:remove-input: true` (chart only), `:remove-output: true` (code only).
* **Live code box:** a `{code-cell}` with `:tags: [remove-input]` that calls `live_code(notebook, [labels], setup=[labels], title=..., packages=[...])`. With `before=[labels]`, these cells run again before every run (needed when the box changes their figure or variables, as in Part 2). `expected_result(...)` takes the same arguments without `title` and draws the result during the build, for cells tagged `skip-execution`; `crop=(left, top, right, bottom)` shows a part of the picture, as in the preview cards. The first one on a page starts with `import sys; sys.path.append("../tools")`, and the page needs `kernelspec` in its header.
* **Width:** text always has the normal width. `:class: wide` goes around content that does not fit (long code, live dashboards, the five cards); `style.css` keeps notes and closed fold-outs inside it at text width. Do not use the theme's `col-page-right`: it folds up the "Contents" list.
* **Tables with equal columns:** `:class: equal-columns`.
* **`attention` cards** mark placeholders only.
* **Page titles with a colon** need quotation marks.
* **Tabs inside tabs do not work.**
* **Writing:** precise, neutral, academic English; concise bullets. Ask before making changes when a request is ambiguous.

## Working notes for Claude

* The repository is on the user's Mac: `~/Documents/PhD/Teaching/DataVis/datavis-comparison`. The user edits files in parallel: check for changes before replacing a file.
* The built-in browser cannot load images and chart data from port 3100. To see complete pages, copy the repository and `_build/templates` to the cloud workspace and run `jupyter-book start --execute` there.
* The live boxes use Pyodide 314.0.8 from jsDelivr. Altair (6.0.0), Bokeh (3.9.0) and Matplotlib (3.10.8) are slightly older there than in `requirements.txt`; Seaborn and Plotly have the course version.
* The slides are Google Slides (`…/data visualization/*.gslides`). The Seaborn and Altair slides still contain Matplotlib's text, and probably also those of Plotly and Bokeh; their text has to be written.

## Open items

1. **Chapters** for Seaborn, Plotly, Altair and Bokeh. With each chapter, move the long "Sharing" text from the notebook to the page and shorten the notebook, as done for Matplotlib. The home page already links to `2-seaborn/1-overview.md` and so on; these links are broken until the pages exist.
2. **Screen recordings** for the Part 2 pages of the other chapters, where needed. The Matplotlib recording is done: save the original in `site/demo-videos/`, make an `.mp4` copy (cropped, 1600 px wide) and show it with `show_video` from `site/tools/embed_dashboard.py`.
3. **Pictures of the dashboards** (`site/images/dashboard-matplotlib.svg`, `dashboard-seaborn.svg`) are exported by hand: `fig.savefig("../site/images/dashboard-….svg")` after the Part 1 cell.
4. **Seaborn notebook:** the title of the Part 1 figure is cut off in Jupyter; `01_matplotlib.ipynb` has the fix in its first code cell (`print_figure_kwargs`).
5. **"Part 1: Static dashboard"** is no longer static in the Plotly, Altair and Bokeh notebooks; possible new name: "Part 1: Separate views".
6. **Numbering:** "0 · General comparison", "1 · Matplotlib" and "1. / 2. / 3." for the pages.
7. **Bokeh quote on Home** does not match docs.bokeh.org any more.
8. **Publishing:** GitHub Pages planned (`jupyter book init --gh-pages`); the workflow must install `requirements.txt`, use Python 3.15, build with `--execute`, and set `BASE_URL`.
9. **`common/occupations.py`** is not used at present (texts for possible tooltips in the bar chart).
