# Prototype notes: the base dashboard in Seaborn, Plotly, Altair and Bokeh

Technical details of the prototypes (feature tables, workarounds, problems found). For a non-technical comparison of the libraries, see `COMPARISON.md`.

Status: 2026-11-23; Bokeh Part 2 rewritten in Python only on 2026-12-02; Plotly Part 2 reduced to Plotly's own features and Matplotlib/Seaborn Part 2 moved to a Tk window on the same day (no add-on packages). Results of building the frozen base dashboard (see `CLAUDE.md` and `notebooks/01_matplotlib.ipynb`) as prototypes in the four other libraries:

- `notebooks/02_seaborn.ipynb`
- `notebooks/03_plotly.ipynb`
- `notebooks/04_altair.ipynb`
- `notebooks/05_bokeh.ipynb`

Each prototype contains Parts 1 and 2 of the base dashboard, uses the shared code in `common/`, and needs no package beyond the libraries themselves, pandas and NumPy.

**Method.** Each notebook was executed with `nbconvert`. For Plotly, Altair and Bokeh, the Part 2 output and a standalone HTML file were driven in headless Firefox with real mouse events (Selenium, installed only in a temporary test environment, not in `.venv`); the selection state was checked after each step, and screenshots were inspected. For Seaborn, the interactions were simulated with Matplotlib mouse events, as for the Matplotlib notebook. **Not tested:** manual use inside VS Code or JupyterLab (except the Plotly problem reported by the author, see below), phones, and web servers.

**Versions of 2026-12-02:** the notebooks were executed with `nbconvert` (Bokeh: the app was also served once by a Bokeh server). Bokeh: every selection was checked by sending the browser's messages to the Python callbacks (changes of the rectangle and `Tap` events). Matplotlib and Seaborn in the Tk window: simulated Matplotlib mouse events on the Tk backend and on Agg. Plotly: the figure options were checked in Python. **Not yet driven with a real mouse in a browser**, because headless Firefox did not start in the test environment.

**Bokeh, 2026-12-23:** the notebook was restructured for the website (one drawing function per view, labels, examples in code); the behaviour is the same. The linked dashboard was driven with real mouse events in headless Chrome on a Bokeh server: drawing and moving the rectangle, clicks in every chart and in the legend, Reset. Not tested inside JupyterLab or VS Code. If the mouse button is held down for a moment before dragging, Bokeh takes it for a long press and draws no rectangle.

**Notation in the tables:** **N** = native (the library provides it); **W** = workaround (own code, invisible helper marks, or calculations by hand); **✗** = not possible.

## Overview: strengths and weaknesses of each library

All five libraries can build the complete base dashboard. They differ in how much of it they provide, in which language the interaction is written, and where the result runs.

| | Matplotlib | Seaborn | Plotly | Altair | Bokeh |
|---|---|---|---|---|---|
| Interaction written in | Python (events), in a Tk window | Python (Matplotlib events), in a Tk window | figure options only (no event code) | declarations (no event code) | Python (callbacks on a Bokeh server) |
| Code for the linked views | about 250 lines | the same as Matplotlib | about 25 lines of options; most linking not possible | none beyond the chart definition | about 155 lines |
| Other views update while dragging | no, on release | no, on release | other views not linked | yes, live | yes, live (via the server) |
| Standalone HTML file | no (Python must run) | no (Python must run) | yes (Part 2, with Plotly's own interactions) | yes | only Part 1 (no linking) |
| Main weakness | everything by hand | adds no interaction | no linking across chart types without add-ons | layout control, legends | linking needs a server |

### Matplotlib (reference)

- **Strengths:** full control over every element; the layout, legend strip and Reset button match the specification exactly; all logic is plain Python that students can read and step through; no JavaScript.
- **Weaknesses:** no linking of views; every selection, redraw, click test and cursor is written by hand (about 250 lines for Part 2). Each update redraws whole charts (about 300 ms), so the views update only when the mouse button is released. A log axis needs a workaround so that the rectangle keeps its size. Interactive only while Python runs (Tk window, WebAgg); without `ipympl`, not inside the notebook.

### Seaborn

- **Strengths:** shorter drawing code for statistical charts: counting, stacking (`multiple="stack"`) and categorical order are built in; works with the shared palette and font.
- **Weaknesses:** no interaction of its own; Part 2 is the Matplotlib code. Several defaults must be switched off (theme, transparency of stacked bars, legends, axis labels), stacking runs in reverse order, and its lines are unnamed. Same limits as Matplotlib for live updates and sharing.
- **For the course:** shows clearly that Seaborn is a layer for statistical charts on top of Matplotlib, not an interactive library.

### Plotly

- **Strengths:** polished interactive charts out of the box (tooltips, zoom, pan); precise layout in paper coordinates; a selection rectangle that can be moved, legend groups that act on all views, and a Reset button, all as figure options; the dashboard works as a standalone HTML file.
- **Weaknesses:** a selection does not change other chart types; no median cross, no click selections on lines or bars, no tooltips inside the rectangle. A legend click hides a group instead of selecting it. These would need `FigureWidget` (with `anywidget`), Dash or JavaScript.
- **For the course:** easy start, and a clear contrast with Altair: many interactions for free, but no linking of different views.

### Altair

- **Strengths:** the linked views are declared, not programmed: selections, filters and AND combinations are part of the chart definition, and Part 2 is a single function call with no event code. All views and the median cross update live. Reset can be built inside the chart. The same chart works in the notebook and as a standalone HTML file, with no JavaScript and no extra package.
- **Weaknesses:** limited control over layout: legends and titles shift the charts unless a special layout is used, text widths must be estimated, and the total size is only approximate. Vega-Lite legends cannot be used for toggling selections, so the legend strip is drawn by hand. Tooltips inside the rectangle need a nested layer, which means the rectangle can be moved only between the points. A selection shared by the line chart and the legend keeps separate entries per chart. Altair attaches selections to the wrong layers in concatenated charts, and some error messages are hard to read ("Unrecognized signal name").
- **For the course:** the clearest contrast with Matplotlib; it shows what a declarative grammar of interaction makes possible, and where its fixed vocabulary ends.

### Bokeh

- **Strengths:** many interactive building blocks are native and work as specified: a rectangle that can be moved in screen space, live updates, tooltips also inside the rectangle, a real Reset button, and exact pixel layout. `Tap` events report every click with its position, so Python decides what was hit, including empty space. `show` starts a Bokeh server inside the notebook; no extra package.
- **Weaknesses:** the linking itself is not provided: Python callbacks recompute all views, and they need a running Bokeh server, so the linked dashboard is no longer a standalone HTML file. Bokeh's selection styling fades unselected points and is switched off. Several defaults surprise (a hand-made rectangle is not movable, the rectangle reports each side separately, fonts must be wrapped in `value()`). Not possible in Python: a hand cursor. Overlapping points show all of them in one tooltip.
- **For the course:** the most complete toolkit for interaction, with the linking in Python at the price of a server; a good end point after Altair.

## Differences from the Matplotlib template

**Seaborn** behaves exactly like the template, because its Part 2 is the same code.

### Does not work like the template

| Library | Feature | What happens instead |
|---|---|---|
| Altair | Moving the rectangle by pressing on a point inside it | The press is ignored; the rectangle moves only when dragged between the points. Cost of the tooltips inside the rectangle (see the Altair section). |
| Altair | Sex selected by clicking a line, then clicked in the legend | The legend click adds a second entry instead of deselecting the sex; each control undoes only its own click. |
| Bokeh | Tooltips for crew members at the same position | One tooltip lists all of them (up to seven entries); the template shows one. |
| Plotly | Linked views, median cross, click selections on lines and bars, "selected / total" | Not possible with Plotly alone (see the Plotly section). |
| Plotly | Nationality and sex selection | A legend click hides the group (double-click: only this group); the sex affects the line chart only. |
| Plotly | Tooltips inside the rectangle | None. |
| Plotly | Hand cursor | Only over the legend and Reset. |
| Bokeh | Hand cursor | None; not possible in Python. |

### Works, but differs from the template

- **Live updates:** in Altair and Bokeh, all views update while the rectangle is dragged; in the template (and in Seaborn), only when the mouse button is released; in Plotly, the other views do not update.
- **Legend positions:** in Plotly, the position of the "Sex:" legend is estimated; in Altair and Bokeh, the text widths in the legend strip are estimated. The spacing may therefore be slightly off.
- **Total size in Altair:** only approximately 13 × 9 inches, because the size is set per chart.
- **Visual details:** Plotly labels the log axis 0.1, 1, 10 instead of 10⁻¹, 10⁰, 10¹; Plotly's rectangle shows resize handles and a dotted outline; Plotly and Altair show their own toolbar or menu icons.
- **Tooltip content:** Plotly, Altair and Bokeh show the age, as `CLAUDE.md` specifies; the template (and Seaborn) does not.
- **Fragile workarounds:** none of the versions uses library internals.

## Open decisions for the author

The specification is frozen; nothing below has been changed.

1. **Live updates:** "the other views update on release" describes a limitation of Matplotlib. In Altair and Bokeh, live updates are natural and cost nothing. Should the later notebooks imitate the template, or show the difference?
2. **Age in the tooltip:** `CLAUDE.md` lists the age, but the tooltip in `01_matplotlib.ipynb` (and so in Seaborn) does not show it. Under the freeze, adding it would count as a bug fix.
3. **Decided 2026-12-02: Python only, library only.** No JavaScript, and no add-on packages besides pandas and NumPy. Bokeh links the views with Python callbacks on a server started by `show`; that its linked dashboard is not a standalone HTML file is stated as a disadvantage. Plotly shows only its own features. Matplotlib and Seaborn open Part 2 in a Tk window instead of using `ipympl`.
4. **Accept or change the remaining differences:** the shared sex selection in Altair and the combined tooltips in Bokeh (see the table above).
5. **To check by hand:** Part 2 of Plotly (see the Plotly section) and of Bokeh with a real mouse, in JupyterLab and in VS Code (Bokeh's notebook server accepts any page address, `notebook_url` in Step 6); the Tk window of Matplotlib and Seaborn from JupyterLab and VS Code (does it open in front?); Altair in VS Code.

## Sharing and publishing

Based on how the libraries work and on the prototype code; **not tested on a phone or on a web server.**

| | Matplotlib / Seaborn | Plotly | Altair | Bokeh |
|---|---|---|---|---|
| **Online: what is needed** | Interactive only while Python runs (Tk window, WebAgg). Without Python: a static image (PNG, SVG). | The Part 2 dashboard as one self-contained HTML file (`write_html`), with Plotly's own interactions; can be uploaded to any web space or embedded with an `iframe`. Fully linked views: only with a Python server (Dash, not used). | One HTML file (`chart.save`), or the chart specification (JSON) embedded in an existing page with vega-embed. | Part 1: one HTML file (`save`), or `components()` for a script and a `div` in an existing page. The linked dashboard: only with a Bokeh server (`bokeh serve`). |
| **Libraries in the browser** | none (images are sent) | plotly.js from a CDN, or embedded (about 4.8 MB) | Vega, Vega-Lite and vega-embed from a CDN | BokehJS from a CDN, or embedded |
| **Phone and small screens** | Fixed-size image; not responsive. | Fixed size in the prototype (1248 × 864 px); `responsive` exists, but the 2 × 2 layout and legend positions would need a redesign. | Fixed size per chart; `width="container"` works for single charts, hardly for this grid. | Fixed sizes in the prototype (needed for the alignment); `sizing_mode` can stretch or scale layouts. |
| **Where the data is** | On the server; the browser receives only rendered images. | **In the HTML file**: every mission, with names, missions and ages, readable in the page source. | **In the HTML file** (inline in the specification); readable, and the "…" menu can open it in the Vega editor. | **In the HTML file** (serialized data sources); readable in the page source. |
| **Rendering** | On the server with Agg (raster images). | In the browser, as SVG. | In the browser, on a canvas (SVG optional). | In the browser, on a canvas (WebGL optional). |
| **Download for the viewer** | Tk and WebAgg toolbars can save the figure (PNG, SVG, PDF). | Camera icon in the toolbar (PNG). | "…" menu: PNG, SVG, source, Vega editor. | Only with a `SaveTool` in the toolbar (PNG); the prototype hides the toolbars, so no download at the moment. |
| **Export from Python** | `savefig` (PNG, SVG, PDF) | needs `kaleido` (not installed) | needs `vl-convert-python` (not installed) | needs Selenium and a browser driver |

- **Phones:** in all libraries, the tooltips and the hand and move cursors depend on hovering with a mouse, which touch screens do not have; dragging a rectangle may conflict with scrolling the page. A phone version would need its own design rather than a scaled-down dashboard.
- **Private data:** with Plotly, Altair and Bokeh as built here, **sharing the dashboard means sharing the data**: Altair computes the linked views in the browser from the individual missions, and in Plotly and Bokeh every point carries its tooltip data, also when Python computes the views. To keep data private, either the HTML contains only aggregated data (which breaks brushing and tooltips for individual missions), or the computation runs on a server (Dash for Plotly, a Bokeh server, Python callbacks), which then needs hosting. Matplotlib and Seaborn keep the data on the server by design, but need that server for any interaction.
- **Simplest way online:** Altair (one small file, everything in the browser, including the linked views). Plotly: one file with its own interactions, but no linking of different views. Bokeh: one file for the unlinked dashboard; the linked dashboard needs a Python server, as for Matplotlib and Seaborn, which are otherwise published as static images.

## Seaborn

Seaborn 0.13.2 on Matplotlib 3.11.2; Part 2 in a Tk window, as in the Matplotlib notebook. Seaborn draws charts but has no interaction of its own, so the prototype keeps everything from `01_matplotlib.ipynb` except the four drawing functions, which use `sns.scatterplot`, `sns.lineplot` and `sns.histplot`. **Part 1 and Part 2 are character for character the same code as in the Matplotlib notebook.** The drawing functions have about 60 lines (Matplotlib: about 70); one update takes about 340 ms (Matplotlib: about 310 ms).

| Feature | Result | How |
|---|---|---|
| Grey full data behind stacked selections | N | Two `sns.histplot` calls on the same axes: the full data in grey, then the selection with `hue="nationality_group"` and `multiple="stack"`. Checked: histogram bar 41–44 = grey total 258 = stacked groups 181 + 51 + 26. The bar chart is also a `histplot` (categorical `y`, `discrete=True`, `shrink=0.8`), because `barplot` cannot stack. Seaborn puts the *last* group of `hue_order` on the baseline, so the order is reversed. Empty selections skip the call; how Seaborn handles empty data was not tested. |
| Row clicking in the bar chart (incl. journalist) | same as Matplotlib | The occupation is a categorical column in the order of the bars (`cat.set_categories(OCCUPATIONS)`), so the rows lie at y = 0, 1, 2, … also when a selection lacks some occupations; the Matplotlib click test works unchanged. |
| Median cross | same as Matplotlib | `axvline`/`axhline`; Seaborn has reference lines only for its grid classes (`FacetGrid.refline`). |
| Layout, legend strip, Reset, log scale | same as Matplotlib | `legend=False` in every Seaborn call. |
| Palette, font, grid | N | Colours via `palette=`; `sns.set_theme` is **not** called, so the shared font, grid and colours stay. Default transparency of stacked bars (0.75) and automatic axis labels are overridden. |
| Scatter layers | W | The points Seaborn draws are recoloured through the Matplotlib collection it returns (`ax.collections[-1]`); the top layer is a plain Matplotlib scatter. |
| Line chart | N | `sns.lineplot` on counts in long form; the lines get names (`set_label`) for the click test, because Seaborn leaves them unnamed. |
| All interactions | same as Matplotlib | Including the limitations: other views update on release, no age in the tooltip, no standalone HTML file. |

## Plotly

Plotly 7.1 (plotly.js 4.1.1), **library only** since 2026-12-02 (no `FigureWidget`, no `anywidget`, no ipywidgets). Part 1 is one figure (`make_subplots`); Part 2 is the same figure with Plotly's own interactions switched on (about 25 lines of options, no callbacks). Everything runs in plotly.js, so the Part 2 dashboard is also the standalone HTML file. The drawing functions have about 125 lines.

| Feature | Result | How |
|---|---|---|
| Grey full data behind the stacked groups | W | `barmode="stack"`; the grey total on the chart's own axes, the groups on a hidden y-axis laid over it (`overlaying`, `matches`), because Plotly stacks only bars on the same pair of axes. The histogram uses pre-binned `go.Bar` traces. When a group is hidden in the legend, the remaining groups restack from the baseline in front of the grey total. |
| 2 × 2 grid, title, size, log scale, palette, font | N | `make_subplots`, 1248 × 864 px. Log axis labelled 0.1, 1, 10. |
| Legend strip | N | Two legends fed by legend-only traces; position of the "Sex:" legend estimated. |
| Brushing in the scatter plot | N | `dragmode="select"`; `unselected` marker colour `DEFAULT`; `activeselection` in `HIGHLIGHT`. |
| Moving the rectangle | N | Plotly's default (`editSelection`); the selected points follow. |
| Click without dragging removes the rectangle | ✗ | Only a double-click removes it (tested with a mouse in Chromium, 2026-12-23). |
| Selected points on top | ✗ | Plotly keeps the trace order; a grey point can cover a selected point at the same position. |
| Recomputing line chart, bar chart and histogram from the rectangle; AND combination | ✗ | Needs code that runs on every selection (an additional package or JavaScript). |
| Median cross | ✗ | Same reason. |
| Nationality selection in the legend | N (other meaning) | `legendgroup` shared by the legend entry, the scatter trace, the bar segments and the histogram segments of a group; `itemclick="toggle"` hides the group in all views, `itemdoubleclick="toggleothers"` shows only this group. Hidden entries are greyed by Plotly. |
| Sex selection in the legend | N (line chart only) | `legendgroup` of the front line. Filtering the other views: ✗ (their traces are split by nationality; a trace has only one legend group). |
| Click selections on lines, bars, histogram bars | ✗ | Plotly emits `plotly_click`, but nothing in the figure reacts to it. |
| "selected / total" labels | ✗ | The labels always show the total. |
| Select mode in other charts | — | Dragging in the bar chart or histogram draws a second rectangle there; the one in the scatter plot stays. `unselected` keeps the bars and their numbers unchanged. |
| Tooltips | N outside, ✗ inside the rectangle | `hovertemplate` (with age). The rectangle receives the mouse events. |
| Hand cursor | N over legend and Reset, ✗ over traces | Plotly sets the pointer cursor on legend items and buttons; it has no cursor setting for traces. |
| Reset | N | `updatemenus` button at `x=1` in the strip, `method="update"` with `{"visible": True, "selectedpoints": None}` and `{"selections": []}`. |
| Standalone HTML file | N | `write_html` of the Part 2 figure, with all its interactions. |

**Not tested:** the Part 2 figure in a browser (the author asked to skip browser tests). Checked: the notebook runs with `nbconvert`, and the figure has the intended axes, legend groups, options and Reset arguments. To check by hand: the overlay axes (stacks in front of the grey total), legend clicks across the two legends (whether a double-click in one legend also hides the entries of the other), and Reset.

**Removed:**

- **JavaScript version (until 2026-12-02):** a `post_script` with about 200 lines of JavaScript; live median cross, tooltips inside the rectangle, hand cursor.
- **`FigureWidget` version (2026-12-02, same day):** one `FigureWidget` per chart, arranged with ipywidgets, with Python callbacks (about 190 lines); needed `anywidget`. Problems found there: select mode turns a click in any chart of the same figure into "remove the rectangle"; `FigureWidget` hard-codes `editSelection: false`, so the rectangle could not be moved; click callbacks run for every trace; `layout.selections` was stale in Python, so Reset needed `plotly_relayout`. Replaced because each notebook now shows only what its library can do by itself.

## Altair

Altair 6.3 (Vega-Lite 6.4.1, vega-embed 7). **Both parts are plain Altair charts**: no custom JavaScript, no HTML wrapper; Part 2 is `build_dashboard(make_selections())`, and `chart.save("….html")` gives the standalone file. The chart code has about 170 lines, including about 40 for the hand-made legend strip and Reset.

| Feature | Result | How |
|---|---|---|
| Grey full data behind stacked selections | N | Layers: unfiltered totals in grey, then the filtered missions stacked (`order` encoding). Histogram with `bin="binned"` and `x`/`x2` (without it, bars become thin lines). |
| Row clicking in the bar chart (incl. journalist) | W | Invisible bar layer (`opacity=0`) across the whole row; invisible marks still receive clicks. |
| Median cross | N, live | Two `mark_rule` layers with the medians of the missions in the rectangle (`empty=False`) and in all other selections; follows the rectangle while it is drawn and moved, with no extra code. |
| 2 × 2 grid, title | W | One grid with `alt.concat(..., columns=2, bounds="flush")`, so that legends and titles outside the plot areas do not push the charts apart (nested `vconcat`/`hconcat` with `"flush"` made the rows overlap). Sizes per plot area (470 × 290 px). |
| Chart titles | W | Text marks at a fixed position: a Vega-Lite title is placed above everything in the chart, including the legend strip. |
| Log scale, order, palette, font, point style | N | |
| Count labels | W | Vega expressions on the selection stores (`vlSelectionTest('brush_store', datum)`). |
| Legend strip | W | Drawn with marks in the first grid row, **not with Vega-Lite legends**: a selection bound to a legend repeats its last value on every click anywhere, which toggles it again. Text widths estimated. |
| Reset | W (inside the chart) | A rectangle and a text mark; every selection has `clear` set to "a click on a mark whose data has `reset: true`". A tooltip makes the marks clickable. |
| Brushing, recomputation, AND combination | N, live | `selection_interval` + chained `transform_filter`. |
| Moving the rectangle, size on the log axis, move cursor, click without dragging | N, **except on points** | Since the tooltip fix, the selected points lie above the rectangle; a press on one of them is ignored (`on` event with a filter), so the rectangle moves only when dragged between the points, and the move cursor shows only there. |
| Clicks in other charts while a rectangle exists | N | |
| Click selections that toggle; empty click clears | W | `toggle="true"`, an `on` event that only accepts marks carrying the field, and a `clear` event for clicks on the chart background. |
| Nationality via the strip, greyed entries | W | `alt.when(...)` on symbols and labels. |
| Sex via line or strip | W | One selection in two charts; **limitation:** separate entries per chart (see the differences above). Altair's warning about the shared selection is silenced. |
| Age via histogram bars, hand cursor, line chart background | N | |
| Tooltips | N outside, W inside the rectangle | Vega-Lite draws the rectangle's movable layer above all layers of a layered chart, which hid the tooltips inside it. The grey layer is wrapped in a layer of its own (`alt.layer(bottom)`), so the rectangle lies between the grey and the selected points. |
| Standalone HTML file | works | Vega libraries from a CDN. |

**Problems found:**

1. **Selections attached to the wrong layers:** in a concatenated chart, Altair attaches every selection of a layered chart to all of its layers that have selections ("Duplicate signal name"). Each layered chart may have selections on only one layer.
2. **Legend binding and toggling do not work together** (see the legend strip).
3. **Layout** needs `bounds="flush"` in a single grid.
4. **Vega expressions have no `undefined`**; `isDefined(...)` must be used ("Unrecognized signal name").

**Fragile points:** the workarounds use documented Vega-Lite features, but depend on compiled names (`<selection>_store`) and on Vega's event item (`event.item.datum`).

## Bokeh

Bokeh 3.10.1. Bokeh tools and events for the selections, Python callbacks for the linking, run by a Bokeh server that `show(dashboard_app, ...)` starts inside the notebook. The chart code has about 245 lines; Part 2 has about 155 lines of Python.

| Feature | Result | How |
|---|---|---|
| Grey full data behind stacked selections | N + Python | Grey `hbar`/`vbar` behind `hbar_stack`/`vbar_stack`; `update_views` writes the selected counts. |
| Row clicking in the bar chart (incl. journalist) | Python | `Tap` event; the categories lie at 0.5, 1.5, … from the bottom, so a click within 0.4 of a centre hits the row, otherwise the gap. |
| Median cross | N + Python, live | Two `Span` annotations moved by `update_views`, which runs on every change of the rectangle. |
| 2 × 2 grid, title, size | N | `gridplot` with fixed plot areas (470 × 290 px) and fixed borders; title as a `Div`. |
| Log scale, order, palette, font, point style | N | Log axis labelled with powers of ten, as in Matplotlib. |
| Count labels | N + Python | `LabelSet`, text recomputed by `update_views`. |
| Legend strip | W | A separate figure without axes with glyphs; Bokeh legends can only hide or mute renderers. The area of each entry (`left`, `right`) is stored in its source for the click test. Text widths estimated. |
| Reset | N | A `Button` with `on_click`, exactly aligned with the right edge of the line chart. |
| Brushing, recomputation, AND combination | N + Python, live | `BoxSelectTool(persistent=True, continuous=True)`; `on_change` of the rectangle's sides; masks in NumPy. One update takes about 2 ms in Python. |
| Moving the rectangle, size on the log axis | N | `BoxAnnotation(editable=True)` moves in screen space. |
| Move cursor | N | "grab" cursor. |
| Click without dragging removes the rectangle | W | `Tap` callback: a click outside the rectangle hides it. |
| Click selections that toggle; empty click clears | Python | `Tap` events with the click position; Python tests what was hit (bar chart rows, histogram bins up to the grey total, line within 6 px, strip entries). No `TapTool`. |
| Sex via line or strip | Python | One set in the state, changed by both controls, as in Matplotlib. |
| Tooltips | N, also inside the rectangle | **Difference:** overlapping crew members are all listed in one tooltip. |
| Hand cursor | ✗ | Bokeh has no cursor setting per glyph; only JavaScript in the browser. |
| Standalone HTML file | Part 1 only | `save`; the linked dashboard needs a Bokeh server (`bokeh serve`). |

**Problems found:**

1. **Selection styling:** the box select tool also selects points, and Bokeh fades the unselected ones; switched off (`selection_glyph = nonselection_glyph = glyph`).
2. **A hand-made `BoxAnnotation` is not editable by default**, so the rectangle could not be moved until `editable=True`.
3. **The rectangle reports each side separately:** four callbacks per movement; `update` schedules one recomputation with `add_next_tick_callback`.
4. **Websocket origin:** `show` accepts only pages from `localhost:8888` by default, which fails for JupyterLab on another port and probably in VS Code. `notebook_url` returns `"*"` as the allowed origin, and the server listens only on `127.0.0.1`; Bokeh's warning about the wildcard is silenced.
5. **Fonts in glyphs** must be wrapped in `value(...)`, otherwise Bokeh reports a missing column.
6. **Dark editor themes** (reported 2026-11-23): fixed with a white background on the whole layout (`styles=` on the outer `column`) and black title text.

**Removed (JavaScript version until 2026-12-02):** `CustomJS` callbacks (about 85 lines of JavaScript), with `TapTool(mode="xor")`, an empty-click test based on timing, and a hand cursor using BokehJS internals; it worked as a standalone HTML file.

## Environment

- Python 3.15 in `.venv`; Matplotlib 3.11.2, Seaborn 0.13.2, Plotly 7.1.0 (plotly.js 4.1.1), Altair 6.3.0 (Vega-Lite 6.4.1, vega-embed 7), Bokeh 3.10.1; Tk 9.0 (comes with Python).
- Removed on 2026-12-02: `ipympl`, `anywidget` (with `psygnal`). `ipywidgets` stays installed because the `jupyter` package requires it; no notebook uses it.
- Not installed: `jupyter_bokeh`, `kaleido`, `vl-convert-python`.
