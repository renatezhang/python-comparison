# Handover: course website (Jupyter Book)

Status: 23 December 2026. Read this together with `CLAUDE.md` (notebook rules) before continuing.

**State:** the first chapter (*Choosing a library*), the five library chapters and the two comparison pages exist as complete drafts.

## Goal

A public website that replaces the video tutorials. The slides are a download: a compact summary of the website. It compares five Python visualization libraries (Matplotlib, Seaborn, Plotly, Altair, Bokeh) for scientists without coding training: one general comparison, then one chapter per library. Code, charts and the text about the code come from the notebooks, so nothing is written twice.

## Folders

```
myst.yml                     configuration and menu
site/
  index.md                   Home
  0-choosing-a-library/      1-overview, 2-scatterplot, 3-dashboard
  1-matplotlib/              1-overview, 2-part1-static-dashboard, 3-part2-linked-views,
                             4-sharing-data-and-download, 5-summary
  2-seaborn/                 the same five pages
  3-plotly/                  the same five pages
  4-altair/                  the same five pages
  5-bokeh/                   the same five pages
  6-comparison/              1-library-comparison, 2-code-comparison
  images/, downloads/        pictures; slides (PDF) and notebooks (ZIP)
  demo-videos/               screen recordings (.mov original, .mp4 for the website)
  style.css, sidebar-footer.md
  examples/                  <notebook>.py: single charts and selections in code, used only by the pages
  tools/                     live_code.py + .html (live code boxes), embed_dashboard.py (saved dashboards, videos),
                             code_markers.mjs (plugin: colours for "# [by hand]", "# [built in]" and "# [example]";
                             "# [example]" colours everything up to the end of the code box),
                             compare_code.py + .html (two libraries side by side, on the page "Code comparison"),
                             compare_pages.py + .html (the same page of two chapters, on the page "Library comparison"),
                             make_downloads.py (builds the ZIP files with the notebooks),
                             make_llm_context.py + llm-context/ (builds the ZIP file for the reader's personal LLM)
notebooks/                   00_scatterplot, 01_matplotlib ... 05_bokeh: the source of code and most text
common/, data/               shared code and data
apps/                        dashboards saved by the "Sharing" cells of notebooks 03, 04 and 05
docs/                        background notes, not on the website
```

* **The folders and file names follow the menu.** The numbers only sort the files; they do not appear in the web address (`/site/matplotlib/overview`).
* **A new chapter:** folder `site/3-plotly/` (and so on) with the same five files as Matplotlib, a group in `myst.yml`, and the notebook at the end of the `toc` with `hidden: true`.

## Preview

* `source .venv/bin/activate`, then `jupyter book start --execute` → http://localhost:3000.
* **Restart after changes to** `myst.yml` or `site/tools/code_markers.mjs`. Changes to pages, `style.css` and the text cells of notebooks appear on reload.
* **Outdated live boxes, preview cards or dashboards** (for example, old code in a box although the notebook is correct): results are stored until the code cell on the page changes. After changing a notebook, `apps/` or `site/tools/`, run `jupyter book clean --execute -y` and restart. (Without `-y`, the command waits for a yes and deletes nothing until then.)
* Cells tagged `skip-execution` are not run (Part 2 of `01_matplotlib.ipynb` and `02_seaborn.ipynb` opens a Tk window).

## Examples for the website

* **The notebooks draw only two plots:** the static and the linked dashboard. The other 12 plots per library are needed only by the website and are in `site/examples/<notebook>.py`, for example `site/examples/05_bokeh.py`.
* **Two kinds of blocks:** `<library>-scatter-result` and so on draw a single chart (Part 1 page); `<library>-stepN-example` and `<library>-linked-example` make a selection in code (last lines of the code boxes on the Part 2 page).
* **How they are found:** `notebook_cells` in `live_code.py` reads the notebook and its example file together, so the pages use the labels as before. Each block starts with `# %%` and a line `#| label: ...`.
* **Not embedded:** `{embed} #label` works only for cells of a notebook. The charts of these blocks are drawn with `expected_result(...)`.

## ZIP files with the notebooks

* A notebook does not run on its own: it needs `common/` and `data/` in the folder above it. The website therefore offers one ZIP file per chapter (`site/downloads/<chapter>-notebook.zip`) with the notebook, the shared files it uses, `requirements.txt` and `README.txt`.
* **After every change to a notebook, `common/` or `data/`:** `python site/tools/make_downloads.py`. Otherwise, the download is older than the website.
* **A new chapter:** add a line to `CHAPTERS` in this script.

## ZIP file for the reader's personal LLM

* **What it is:** `site/downloads/python-dataviz-llm-context.zip`, offered on the home page ("Context for your personal LLM"). It holds the course as plain Markdown: `all-in-one.md`, the same content in single files, and `README.txt` for the reader. The reader chooses how the LLM helps: A complete code, B step by step, C explanation only.
* **After every change to a notebook, a page of the website, `common/`, `data/` or `requirements.txt`:** `python site/tools/make_llm_context.py`.
* **Written by hand:** the four texts and the code examples in `site/tools/llm-context/`. Everything else comes from the notebooks and pages. If `examples.py` changes, run its blocks again with a small table (columns `x`, `y`, `z`, `group`).
* **When statements about a library change:** also check "Facts that are often confused" in `00_start-here.md`.

## Library comparison page

* **What it is:** `site/6-comparison/1-library-comparison.md` shows the same page of two chapters side by side: Overview, Sharing or Summary. Part 1 and Part 2 are left to the code comparison.
* **Where it comes from:** `site/tools/compare_pages.py` reads `1-overview.md` and `4-sharing-data-and-download.md` of each chapter, the cells `<library>-philosophy`, `-conclusion`, `-status` and `-summary` of the notebooks, and the first chart from `00_scatterplot.ipynb`.
* **Keep the same in all chapters:** the section titles, the cards "When to use …", "Strengths" and "Limits", and the feature names in the summary tables. A missing section stops the cell with a message; a renamed feature becomes a row of its own.
* **Aligned points:** a list is split into rows if its main points start with the same bold words in all five chapters (for example *Private data* and *Large data*).
* **Left out:** the link to the general overview in "When to use …", and the last point of a conclusion if it starts with "The next notebook".
* **After changing a chapter page or a notebook:** run `jupyter book clean --execute -y` and restart, because the result is stored.
* **Link to one comparison:** `/site/comparison/library-comparison#compare=summary,altair,plotly`. Names of the pages: `overview`, `sharing`, `summary`.

## Code comparison page

* **What it is:** `site/6-comparison/2-code-comparison.md` shows the code of two libraries side by side, for the same view (Part 1) or step (Part 2), with coding tips and the resulting chart. Readers choose the feature and both libraries.
* **Why it comes last:** it refers to the views and steps that readers meet in the library chapters. *Choosing a library* answers "Which library suits my task?"; this page is for looking things up afterwards. The Dashboard Preview stays at the beginning, because it shows what all chapters build.
* **Links to it:** the end of the Dashboard Preview page, and the end of each `5-summary.md`, which opens it with that library already chosen (compared with Seaborn, Matplotlib, Altair, Plotly and Plotly, in the order of the chapters). The summary pages link to the web address of the page, not to the file, because Jupyter Book removes `#compare=...` from links to files.
* **Where it comes from:** `site/tools/compare_code.py` finds code, tips and example lines by the labels of the notebook cells (`<library>-scatter`, `<library>-step3`, `<library>-step3-intro`, `<library>-step3-example` ...). Keep these labels the same in all notebooks. The charts are drawn with `expected_result` during the build (about 40 seconds).
* **After changing a notebook:** as for the live boxes, run `jupyter book clean --execute -y` and restart.
* **Link to one comparison:** `/site/comparison/code-comparison#compare=step3,plotly,altair`. Names of the views: `scatter`, `line`, `bar`, `hist`, `layout`, `static-dashboard`; of the steps: `step1` to `step6`.
* **Not shown:** the cells for the data and the shared functions of Altair (`altair-helpers`) and Bokeh (`bokeh-figure`). The functions for stacked bars are shown with the bar chart.
* **Line counts:** without empty lines and comments, but with the descriptions of functions, which fits the counts on the Dashboard Preview page.
* **Example selections** differ between the libraries, because the examples do.

## Structure of a library chapter

1. **Overview:** when to use it, strengths and limits, philosophy, installation, first chart (live).
2. **Part 1: Static dashboard:** finished figure; "Preparing the data" (Coding tips, Show code); one tab per drawing function; putting it together.
3. **Part 2: Linked views:** see below.
4. **Sharing, data and download:** sharing, where the data is and large data, rendering and download. Written in full on the page; the notebook has a short version.
5. **Summary:** status card, feature table and conclusion, all embedded from the notebook; at the end, a link to the code comparison.

**Every code tab:** "Coding tips" (closed) → "Run code" (open, live box) → "Expected result (already plotted)" (closed). On the Scatterplot page, "Conclusion" follows.

**The Part 2 page of Matplotlib, from top to bottom:**

1. Red card: why there is no interactive dashboard on the page (the main weakness of the library, with a link to Altair's version).
2. Fold-out: how to open the interactive dashboard (three steps; it opens in a separate window).
3. Screen recording.
4. "What you can do in the linked dashboard": six cards, one per step, with a picture or small table, one or two sentences and the step number. They are in a fold-out that is open at first. The preview is sorted by interaction, not by chart type, because Part 1 already covers the charts.
5. "The code in six steps": one tab per step, as in Part 1. The code boxes do not react to the mouse: their last lines (`# [example]`, blue) make a selection in code, and the result is a picture. This was chosen on purpose, so that the page does not suggest that Matplotlib is interactive on the web.
6. "Putting it together": a short box with selections for the whole dashboard; it answers the question at the end of Part 1.
7. Limits (closed).

**Where the parts of a step are in the notebook** (N = 1 to 6): `matplotlib-stepN` (code), `matplotlib-stepN-intro` (coding tips). The example lines (`matplotlib-stepN-example`) are in `site/examples/01_matplotlib.py`. The cards use `matplotlib-interaction-memory`, `-brushing`, `-click`, `-linked`, `-tooltip` and `-reset`.

**The Seaborn chapter** has the same structure; its labels start with `seaborn-` instead of `matplotlib-`. Differences:

* **Part 2 code:** the same as in `01_matplotlib.ipynb`. After changing a step or the layout code in one notebook, or an example in `site/examples`, change the other one too.
* **Part 1 page:** one more fold-out, "What Seaborn changes compared with Matplotlib" (`seaborn-static-comparison`).
* **Live boxes:** need `packages=["matplotlib", "seaborn"]`.
* **Screen recording:** the Matplotlib one, which the caption says.

**The Plotly chapter** has the same structure; its labels start with `plotly-`. Differences:

* **Part 1 page:** the finished figure, the empty layout and the whole dashboard have a fixed size. They are shown with `expected_result(..., packages=["plotly"])`, which scales them down to the page; the single charts are drawn in the same way. The three functions for stacked bars have a cell of their own (`plotly-stacking`), shown in the tab *Bar chart*.
* **Part 2 page:** the red card explains that a selection does not update the other charts. The dashboard itself (`apps/03_plotly_dashboard.html`) replaces the screen recording.
* **Steps 4 and 5 have no code cell,** only `plotly-stepN-intro` (and `plotly-stepN-example` in `site/examples`). `STEPS` on the page therefore holds Steps 1, 2, 3 and 6.
* **Examples** work on a copy (`example`), so that the saved dashboard never contains an example selection. The code boxes react to the mouse.
* **Pictures of the cards** (`site/images/plotly-card-*.png`) are screenshots, because Plotly cannot save pictures without an additional package. Make them again after changing colours or layout: `brushing` (Step 2 example), `click` (U.S.S.R/Russia double-clicked), `linked` (Step 4 example), `tooltip` (longest mission), `reset` (the button).
* **The "Sharing" cell** is tagged `skip-execution`, so that building the website does not write to `apps/`. After changing the dashboard, run the notebook to save it again.

**The Altair chapter** has the same structure; its labels start with `altair-`. Differences:

* **Notebook:** `build_dashboard` was split into one function per view (`draw_scatter`, `draw_line`, `draw_bar`, `draw_hist`, `draw_legends`, `arrange`). The same functions draw Part 1 and Part 2: they accept a dictionary `selections`, which is empty in Part 1.
* **Part 1 page:** one more section, "Helper functions" (`altair-helpers`, `altair-helpers-intro`). The empty layout and the whole dashboard are shown with `expected_result(..., packages=["altair"])`.
* **Part 2 page:** a green card (the complete dashboard works on the page) replaces the caution card at the top; the caution card with the main weakness follows below the dashboard (`apps/04_altair_dashboard.html`).
* **Steps 4 and 5 have no code cell,** as in the Plotly chapter.
* **Examples** build a dashboard of their own, with `start` values (for example `brush_selection({"x": [1995, 2010], "y": [100, 300]})`). The examples of Steps 1 to 3 use only the selections up to their step; in the example of Step 1, the Reset button has no effect yet.
* **Size of the charts:** Python does not know the size of an Altair chart. `live_code.py` marks it with `measure`, and `embed_dashboard.py` and `live_code.html` measure it in the browser and scale it down to the page.
* **Pictures of the cards** (`site/images/altair-card-*.png`) are screenshots at double resolution. Make them again after changing colours or layout: `brushing` (Step 2 example), `click` (U.S.S.R/Russia and commander), `linked` (Step 4 example), `tooltip` (longest mission), `reset` (the button).
* **The "Sharing" cell** is tagged `skip-execution`, as in the Plotly notebook.

**The Bokeh chapter** has the same structure; its labels start with `bokeh-`. Differences:

* **Data and style:** a third cell, `bokeh-figure` (an empty chart in the shared style, `add_zoom`), belongs to every `setup` on the pages (`STYLE`).
* **Part 1 page:** all charts have a fixed size and are drawn with `expected_result(..., packages=["bokeh"])`. Only the first chart on the overview page is embedded, from `00_scatterplot.ipynb`.
* **Part 2 page:** the card explains that the linked dashboard needs a Bokeh server. A recording replaces it (`site/demo-videos/bokeh-demo.mp4`, made by a script that operates the real dashboard; there is no `.mov`).
* **Step 5 has no code cell.** `STEPS` on the page therefore holds Steps 1, 2, 3, 4 and 6. The code that starts the server (`bokeh-linked-dashboard`, tagged `skip-execution`) is shown in the tab of Step 6, without a Run button.
* **Examples** build a dashboard of their own and show it without a server: tooltips work, the other interactions do not.
* **Pictures of the cards** (`site/images/bokeh-card-*.png`) are screenshots: `brushing` and `linked` ("All selections together"), `click` (Step 4 example, bar chart), `tooltip` (Gagarin, Part 1), `reset` (Step 6 example). Make them again after changing colours or layout.
* **The "Sharing" cell** is tagged `skip-execution`, as in the Plotly notebook.

**Part 1 and Part 2 of the notebooks:** Part 1 holds everything that works in a single chart without a server (tooltips, zoom, pan); Part 2 holds the linked views and everything that needs a server or a running Python (all interaction in Matplotlib and Seaborn).

## Conventions

* **Edit the notebook, not the page,** for everything that comes from a notebook. Written on the page itself: the introductions, the two cards about the interactive dashboard, the sentence above each code box, and the small table in the Step 1 card.
* **Labels:** code cells get a visible first line `#| label: <name>`; text cells get the label in the hidden cell metadata.
* **Downloads:** every page offers the slides (PDF in `site/downloads/`, exported from Google Slides) and the ZIP file with the notebook of its chapter (*Choosing a library* and *Comparison*: `00_scatterplot.ipynb`, in `general-comparison-notebook.zip`), through `downloads:` in the page header. Replace the PDF after changing the slides.
* **Introduction:** every page starts with one or two sentences on what it shows, before the first card, table or figure.
* **Titles:** a labelled text cell must not start with its own title; put the title in a separate cell above, without a label. Exception: the texts of the preview cards start with the name of the interaction and its step.
* **Embedding:** ```` ```{embed} #label ````; `:remove-input: true` (chart only), `:remove-output: true` (code only).
* **Live code box:** a `{code-cell}` with `:tags: [remove-input]` that calls `live_code(notebook, [labels], setup=[labels], title=..., packages=[...])`. With `before=[labels]`, these cells run again before every run (needed when the box changes their figure or variables, as in Part 2). `expected_result(...)` takes the same arguments without `title` and draws the result during the build, for cells tagged `skip-execution`; `crop=(left, top, right, bottom)` shows a part of the picture, as in the preview cards. Other libraries than Matplotlib need `packages=[...]`; interactive Plotly, Altair and Bokeh charts stay interactive. The first one on a page starts with `import sys; sys.path.append("../tools")`, and the page needs `kernelspec` in its header.
* **Width:** text always has the normal width. `:class: wide` goes around content that does not fit (long code, live dashboards, the five cards); `style.css` keeps notes and closed fold-outs inside it at text width. Do not use the theme's `col-page-right`: it folds up the "Contents" list.
* **Tables with equal columns:** `:class: equal-columns`.
* **Colour markers in the code:** `# [by hand]` (yellow: another library does this by itself), `# [built in]` (green: the library provides it), `# [example]` (blue: lines to change and run). `# [example]` colours everything up to the end of the box, so the example comes last.
* **Cards:** `attention` marks placeholders only; `error` (red) marks the main weakness of a library; `note` (blue) gives instructions.
* **Videos:** `show_video` in `site/tools/embed_dashboard.py`. A `{figure}` would play the video in an endless loop without a pause button.
* **Wording:** as few technical terms as possible in the text for readers; function names belong in the coding tips.
* **Terms for linked views** (defined on the general overview page): *linked highlighting* = the same data points are marked in several charts; *cross-filtering* = the other charts are recalculated for the selection. "Not possible" is only for what needs JavaScript or a server; what an additional package can do in a running notebook is "extra package needed" (dashboard table) or "Suggested workaround" (summary tables).
* **Page titles with a colon** need quotation marks.
* **Tabs inside tabs do not work.**
* **Comparisons between libraries:** Seaborn is compared with Matplotlib. Plotly, Altair and Bokeh are not: their section "What is special about …" (`<library>-static-comparison`) first names what stands out among all five, then compares with the closest relative (Plotly ↔ Altair, Bokeh → Plotly). In these three chapters, Matplotlib and Seaborn appear only as a recommendation, for example for figures in a paper.
* **Writing:** precise, neutral, academic English; concise bullets. Ask before making changes when a request is ambiguous.

## Working notes for Claude

* The repository is on the user's Mac: `~/Documents/PhD/Teaching/DataVis/datavis-comparison`. The user edits files in parallel: check for changes before replacing a file.
* The built-in browser cannot load images and chart data from port 3100. To see complete pages, copy the repository and `_build/templates` to the cloud workspace and run `jupyter-book start --execute` there.
* In the cloud workspace, jsDelivr is blocked, so the live boxes cannot run Python there. Their code can be tested with `expected_result`, which uses the same functions.
* The live boxes use Pyodide 314.0.8 from jsDelivr. Altair (6.0.0), Bokeh (3.9.0) and Matplotlib (3.10.8) are slightly older there than in `requirements.txt`; Seaborn and Plotly have the course version.
* The slides are Google Slides (`…/data visualization/*.gslides`). All slides are finished; each deck is a copy of the previous one with its own text and charts. The decks for Altair and Bokeh are `04_altair (new)` and `05_bokeh (new)`; the old `04_altair` and `05_bokeh` are outdated.
* **Pictures in the slides:** Google Slides accepts only pictures with a web address. Put them into a PowerPoint file, upload it to Drive as Google Slides, use the `contentUrl` of its pictures, and delete the file afterwards.

## Open items

1. **Chapters:** all five are drafted; they still have to be read and corrected.
2. **Screen recordings** for the Part 2 pages of the other chapters, where needed. The Seaborn page shows the Matplotlib recording; replace it if a recording of its own is wanted. As for Matplotlib: save the original in `site/demo-videos/`, make an `.mp4` copy (cropped, 1600 px wide) and show it with `show_video` from `site/tools/embed_dashboard.py`.
3. **Pictures of the dashboards** (`site/images/dashboard-matplotlib.svg`, `dashboard-seaborn.svg`) are exported by hand: `fig.savefig("../site/images/dashboard-….svg")` after the Part 1 cell.
4. **Slides:** after changing a deck, save its PDF as `site/downloads/<library>-slides.pdf`. Line counts used on the website and in the decks: Plotly notebook about 175, Altair notebook about 235 (without comments, examples and the cells that only show one chart), linked charts of Bokeh about 150.
5. **"Part 1: Static dashboard"** is no longer static in the Plotly, Altair and Bokeh notebooks; possible new name: "Part 1: Separate views". The Plotly and Altair pages keep the common title and explain it in their introduction.
6. **Numbering:** "0 · Choosing a library", "1 · Matplotlib", "6 · Comparison" and "1. / 2. / 3." for the pages.
7. **Bokeh:** open Part 2 of `05_bokeh.ipynb` once in JupyterLab or VS Code. The dashboard was tested on a Bokeh server in Chrome, but not inside a notebook.
8. **Publishing:** GitHub Pages planned (`jupyter book init --gh-pages`); the workflow must install `requirements.txt`, use Python 3.15, build with `--execute`, and set `BASE_URL`.
9. **`common/occupations.py`** is not used at present (texts for possible tooltips in the bar chart).
10. **Still to be tested by hand:** press Run in the code boxes of the Plotly, Altair and Bokeh pages and in the Part 2 code boxes in a browser, and run Part 2 of `01_matplotlib.ipynb` and `02_seaborn.ipynb` with the dashboard window open.
11. **`site/demo-videos/matplotlib-demo.mov`** (18 MB) is not needed by the website; consider keeping it outside the repository.
12. **Link to the GitHub repository:** add it to the website once the repository is public.
13. **Optional:** simpler wording for the coding tips of Part 2 (Step 1 first).
