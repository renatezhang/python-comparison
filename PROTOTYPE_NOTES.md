# Prototype notes: the base dashboard in Seaborn, Plotly, Altair and Bokeh

Technical details of the prototypes (feature tables, workarounds, problems found). For a non-technical comparison of the libraries, see `COMPARISON.md`.

Status: 2026-11-23. Results of building the frozen base dashboard (see `CLAUDE.md` and `notebooks/01_matplotlib.ipynb`) as prototypes in the four other libraries:

- `notebooks/02_seaborn.ipynb`
- `notebooks/03_plotly.ipynb`
- `notebooks/04_altair.ipynb`
- `notebooks/05_bokeh.ipynb`

Each prototype contains Parts 1 and 2 of the base dashboard, uses the shared code in `common/`, and needs no package beyond those in `requirements.txt`.

**Method.** Each notebook was executed with `nbconvert`. For Plotly, Altair and Bokeh, the Part 2 output and a standalone HTML file were driven in headless Firefox with real mouse events (Selenium, installed only in a temporary test environment, not in `.venv`); the selection state was checked after each step, and screenshots were inspected. For Seaborn, the interactions were simulated with Matplotlib mouse events, as for the Matplotlib notebook. **Not tested:** manual use inside VS Code or JupyterLab (except the Plotly problem reported by the author, see below), phones, and web servers.

**Notation in the tables:** **N** = native (the library provides it); **W** = workaround (own JavaScript, invisible helper marks, or calculations by hand); **✗** = not possible.

## Overview: strengths and weaknesses of each library

All five libraries can build the complete base dashboard. They differ in how much of it they provide, in which language the interaction is written, and where the result runs.

| | Matplotlib | Seaborn | Plotly | Altair | Bokeh |
|---|---|---|---|---|---|
| Interaction written in | Python (events) | Python (Matplotlib events) | JavaScript | declarations (no event code) | JavaScript (`CustomJS`) |
| Code for the linked views | about 250 lines | the same as Matplotlib | about 200 lines of JavaScript | none beyond the chart definition | about 85 lines of JavaScript |
| Other views update while dragging | no, on release | no, on release | no, on release | yes, live | yes, live |
| Standalone HTML file | no (Python must run) | no (Python must run) | yes | yes | yes |
| Main weakness | everything by hand | adds no interaction | fights its own defaults | layout control, legends | no linking of views |

### Matplotlib (reference)

- **Strengths:** full control over every element; the layout, legend strip and Reset button match the specification exactly; all logic is plain Python that students can read and step through; no JavaScript.
- **Weaknesses:** no linking of views; every selection, redraw, click test and cursor is written by hand (about 250 lines for Part 2). Each update redraws whole charts (about 300 ms), so the views update only when the mouse button is released. A log axis needs a workaround so that the rectangle keeps its size. Interactive only while Python runs (ipympl, WebAgg).

### Seaborn

- **Strengths:** shorter drawing code for statistical charts: counting, stacking (`multiple="stack"`) and categorical order are built in; works with the shared palette and font.
- **Weaknesses:** no interaction of its own; Part 2 is the Matplotlib code. Several defaults must be switched off (theme, transparency of stacked bars, legends, axis labels), stacking runs in reverse order, and its lines are unnamed. Same limits as Matplotlib for live updates and sharing.
- **For the course:** shows clearly that Seaborn is a layer for statistical charts on top of Matplotlib, not an interactive library.

### Plotly

- **Strengths:** polished interactive charts out of the box (tooltips, zoom, a rectangle that can be moved in screen space, a move cursor); precise layout in paper coordinates; the result works as a standalone HTML file.
- **Weaknesses:** no linking across different chart types, so the interactive part is about 200 lines of JavaScript. Several of Plotly's own behaviours had to be worked around: clicks in other charts remove the rectangle, there are no tooltips inside the rectangle, no events while a rectangle is moved, and its update loop broke the figure until guarded. The workarounds depend on Plotly's internal page structure. The Python route (`FigureWidget`) needs an extra package (`anywidget`). In VS Code, the dashboard first failed because of another Plotly version on the shared page, and now runs in an iframe.
- **For the course:** easy static start, but the linked dashboard teaches more about JavaScript and Plotly's internals than about visualization.

### Altair

- **Strengths:** the linked views are declared, not programmed: selections, filters and AND combinations are part of the chart definition, and Part 2 is a single function call with no event code. All views and the median cross update live. Reset can be built inside the chart. The same chart works in the notebook and as a standalone HTML file, with no JavaScript and no extra package.
- **Weaknesses:** limited control over layout: legends and titles shift the charts unless a special layout is used, text widths must be estimated, and the total size is only approximate. Vega-Lite legends cannot be used for toggling selections, so the legend strip is drawn by hand. Tooltips inside the rectangle need a nested layer, which means the rectangle can be moved only between the points. A selection shared by the line chart and the legend keeps separate entries per chart. Altair attaches selections to the wrong layers in concatenated charts, and some error messages are hard to read ("Unrecognized signal name").
- **For the course:** the clearest contrast with Matplotlib; it shows what a declarative grammar of interaction makes possible, and where its fixed vocabulary ends.

### Bokeh

- **Strengths:** many interactive building blocks are native and work as specified: click selections that toggle (`TapTool(mode="xor")`), a rectangle that can be moved in screen space, live updates, tooltips also inside the rectangle, a real Reset button, and exact pixel layout. One sex selection can be shared by the line chart and the legend. Works in the notebook and as a standalone HTML file without a server.
- **Weaknesses:** the linking itself is not provided: one JavaScript callback of about 60 lines recomputes all views. Bokeh's selection styling fades glyphs that share a source and had to be switched off everywhere. The hand cursor needs BokehJS internals. Several defaults surprise (a hand-made rectangle is not movable, `mode="toggle"` deselects other items, fonts must be wrapped in `value()`). Python callbacks would need a Bokeh server. Overlapping points show all of them in one tooltip.
- **For the course:** the most complete toolkit for interaction, at the price of writing the linking in JavaScript; a good end point after Altair.

## Differences from the Matplotlib template

**Seaborn** behaves exactly like the template, because its Part 2 is the same code.

### Does not work like the template

| Library | Feature | What happens instead |
|---|---|---|
| Altair | Moving the rectangle by pressing on a point inside it | The press is ignored; the rectangle moves only when dragged between the points. Cost of the tooltips inside the rectangle (see the Altair section). |
| Altair | Sex selected by clicking a line, then clicked in the legend | The legend click adds a second entry instead of deselecting the sex; each control undoes only its own click. |
| Bokeh | Tooltips for crew members at the same position | One tooltip lists all of them (up to seven entries); the template shows one. |
| Plotly | Display in VS Code | The linking failed in VS Code (the figure appeared, but no view updated). Fixed by showing the dashboard in an iframe; the fix is not yet confirmed in VS Code itself. |

### Works, but differs from the template

- **Live updates:** in Altair and Bokeh, all views update while the rectangle is dragged; in the template (and in Seaborn and Plotly), only when the mouse button is released.
- **Legend positions:** in Plotly, the position of the "Sex:" legend is estimated; in Altair and Bokeh, the text widths in the legend strip are estimated. The spacing may therefore be slightly off.
- **Total size in Altair:** only approximately 13 × 9 inches, because the size is set per chart.
- **Visual details:** Plotly labels the log axis 0.1, 1, 10 instead of 10⁻¹, 10⁰, 10¹; Plotly's rectangle shows resize handles and a dotted outline; Plotly and Altair show their own toolbar or menu icons.
- **Tooltip content:** Plotly, Altair and Bokeh show the age, as `CLAUDE.md` specifies; the template (and Seaborn) does not.
- **Fragile workarounds:** Plotly's workarounds and Bokeh's hand cursor rely on library internals and may break with later versions; Bokeh's clearing on an empty click depends on timing.

## Open decisions for the author

The specification is frozen; nothing below has been changed.

1. **Live updates:** "the other views update on release" describes a limitation of Matplotlib. In Altair and Bokeh, live updates are natural and cost nothing. Should the later notebooks imitate the template, or show the difference?
2. **Age in the tooltip:** `CLAUDE.md` lists the age, but the tooltip in `01_matplotlib.ipynb` (and so in Seaborn) does not show it. Under the freeze, adding it would count as a bug fix.
3. **JavaScript or extra packages:** Plotly and Bokeh link the views in JavaScript, which students will have to read. The Python alternatives need `anywidget` (Plotly `FigureWidget`, Altair `JupyterChart`) or `jupyter_bokeh` / a Bokeh server, and would no longer work as standalone HTML files.
4. **Accept or change the remaining differences:** the shared sex selection in Altair and the combined tooltips in Bokeh (see the table above).
5. **To check by hand:** the Plotly iframe fix in VS Code, and Altair and Bokeh in VS Code (Bokeh, like Plotly, loads its own JavaScript into the shared notebook page).

## Sharing and publishing

Based on how the libraries work and on the prototype code; **not tested on a phone or on a web server.**

| | Matplotlib / Seaborn | Plotly | Altair | Bokeh |
|---|---|---|---|---|
| **Online: what is needed** | Interactive only with a running Python server (Voilà, WebAgg, Jupyter). Without Python: a static image (PNG, SVG). | One self-contained HTML file (`to_html`); can be uploaded to any web space or embedded with an `iframe`. | One HTML file (`chart.save`), or the chart specification (JSON) embedded in an existing page with vega-embed. | One HTML file (`file_html`), or `components()` for a script and a `div` in an existing page. A Bokeh server only for Python callbacks (not used). |
| **Libraries in the browser** | none (images are sent) | plotly.js from a CDN, or embedded (about 4.8 MB) | Vega, Vega-Lite and vega-embed from a CDN | BokehJS from a CDN, or embedded |
| **Phone and small screens** | Fixed-size image; not responsive. | Fixed size in the prototype (1248 × 864 px); `responsive` exists, but the 2 × 2 layout and legend positions would need a redesign. | Fixed size per chart; `width="container"` works for single charts, hardly for this grid. | Fixed sizes in the prototype (needed for the alignment); `sizing_mode` can stretch or scale layouts. |
| **Where the data is** | On the server; the browser receives only rendered images. | **In the HTML file**: every mission, with names, missions and ages, readable in the page source. | **In the HTML file** (inline in the specification); readable, and the "…" menu can open it in the Vega editor. | **In the HTML file** (serialized data sources); readable in the page source. |
| **Rendering** | On the server with Agg (raster images). | In the browser, as SVG. | In the browser, on a canvas (SVG optional). | In the browser, on a canvas (WebGL optional). |
| **Download for the viewer** | ipympl and WebAgg toolbars can save the figure (PNG; WebAgg also SVG, PDF). | Camera icon in the toolbar (PNG). | "…" menu: PNG, SVG, source, Vega editor. | Only with a `SaveTool` in the toolbar (PNG); the prototype hides the toolbars, so no download at the moment. |
| **Export from Python** | `savefig` (PNG, SVG, PDF) | needs `kaleido` (not installed) | needs `vl-convert-python` (not installed) | needs Selenium and a browser driver |

- **Phones:** in all libraries, the tooltips and the hand and move cursors depend on hovering with a mouse, which touch screens do not have; dragging a rectangle may conflict with scrolling the page. A phone version would need its own design rather than a scaled-down dashboard.
- **Private data:** with Plotly, Altair and Bokeh as built here, **sharing the dashboard means sharing the data**, because the linked views are computed in the browser from the individual missions. To keep data private, either the HTML contains only aggregated data (which breaks brushing and tooltips for individual missions), or the computation runs on a server (Dash for Plotly, a Bokeh server, Python callbacks), which then needs hosting. Matplotlib and Seaborn keep the data on the server by design, but need that server for any interaction.
- **Simplest way online:** Altair (one small file, everything in the browser, no custom JavaScript), then Plotly and Bokeh (one file each, with the custom JavaScript inside). Matplotlib and Seaborn need a Python server, or are published as static images.

## Seaborn

Seaborn 0.13.2 on Matplotlib 3.11.2 with `ipympl`. Seaborn draws charts but has no interaction of its own, so the prototype keeps everything from `01_matplotlib.ipynb` except the four drawing functions, which use `sns.scatterplot`, `sns.lineplot` and `sns.histplot`. **Part 1 and Part 2 are character for character the same code as in the Matplotlib notebook.** The drawing functions have about 60 lines (Matplotlib: about 70); one update takes about 340 ms (Matplotlib: about 310 ms).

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

Plotly 7.1 (plotly.js 4.1.1). A normal Plotly figure plus custom JavaScript (`fig.to_html(post_script=...)`); Part 2 shows the resulting page in an iframe. The figure code has about 120 lines; Part 2 adds about 200 lines of JavaScript and 30 lines of Python.

| Feature | Result | How |
|---|---|---|
| Grey full data behind stacked selections | W | `barmode="overlay"`, grey total first, each group placed on the previous ones with `base`. The histogram uses pre-binned `go.Bar` traces, because `go.Histogram` cannot keep the grey total behind the stack. All bars need an explicit `width` and `marker_line_width=0`. |
| Row clicking in the bar chart (incl. journalist) | W | An invisible bar across the whole row receives the hover; the click selects its occupation. A click in a gap clears. |
| Median cross | W, live | Two `shapes` (`yref="y domain"` / `xref="x domain"`; on a log axis, coordinates in days). `plotly_selecting` gives the range while a new rectangle is drawn; while a rectangle is **moved**, Plotly sends no event, so a `MutationObserver` watches the outline's SVG path and converts its pixel position. |
| 2 × 2 grid, title, size, log scale, palette, font | N | `make_subplots`, 1248 × 864 px (13 × 9 in at 96 px per inch). Log axis labelled 0.1, 1, 10. |
| Legend strip | W | Two legends (`legend`, `legend2`) fed by legend-only dummy traces; starts exactly at the scatter frame. The x position of the "Sex:" legend is estimated. |
| Count labels | W | Text trace; totals passed separately, because Plotly keeps Python arrays in a binary format in `gd.data`. |
| Reset | W | `updatemenus` button at the right edge of the line chart (`method="skip"`); action in `plotly_buttonclicked`. |
| Brushing, recomputation, AND combination | W | `dragmode="select"`; all counts recomputed in JavaScript and redrawn with `Plotly.react`, on release. |
| Moving the rectangle, size on the log axis, move cursor | N | Plotly selections move in screen space; resize handles on the edges. |
| Click without dragging removes the rectangle | N | Reported as an empty selection; the outline is removed from `layout.selections` by hand. |
| Clicks in other charts while a rectangle exists | W | In select mode, Plotly treats every click as "deselect" and loses the click. Mouse presses in the three other charts are intercepted before Plotly receives them; the point last reported on hover is the click target. |
| Legend clicks; unselected entries grey | W | `plotly_legendclick` returns `false`; dummy traces greyed, names wrapped in `<span style="color:…">`. |
| Line and histogram clicks, empty click clears | W | Via the hovered point (line clicks within about 20 px of a data point). |
| Tooltips | N outside, W inside the rectangle | `hovertemplate` (with age). Inside the rectangle, the nearest point is found in JavaScript and shown with `Plotly.Fx.hover`. |
| Hand cursor | W | Set on the drag layer in `plotly_hover` / `plotly_unhover`. |
| Standalone HTML file | works | `dashboard_html(full_html=True)`; CDN needs internet, `include_plotlyjs=True` embeds plotly.js. |

**Problems found:**

1. **Endless update loop** when the rectangle was moved: `Plotly.react` reported the selection again, which broke Plotly's internal state. Fixed by ignoring selection events during an update and unchanged selections.
2. **Clicks in other charts removed the rectangle** (see above).
3. **No events while a rectangle is moved** (see the median cross).
4. **No tooltips inside the rectangle** (see above).
5. **No linking in VS Code** (reported 2026-11-23): the figure appeared, but no view updated; the same output worked in a browser. VS Code shows all outputs in one shared page; if another Plotly version is already there and the CDN script loads after the inline code, the old version draws the figure and the linking fails. Reproduced in Firefox with Plotly 2.12 loaded first. Fixed by an iframe (`srcdoc`), which always loads its own Plotly; tested in Firefox, not yet in VS Code.

**Fragile points:** the workarounds use Plotly's DOM structure (`.nsewdrag[data-subplot=…]`, `.selectionlayer`, pixel attributes of the drag rectangle), which is not a public API.

## Altair

Altair 6.3 (Vega-Lite 6.4.1, vega-embed 7). **Both parts are plain Altair charts**: no custom JavaScript, no HTML wrapper; Part 2 is `build_dashboard(interactive=True)`, and `chart.save("….html")` gives the standalone file. The chart code has about 170 lines, including about 40 for the hand-made legend strip and Reset.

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

Bokeh 3.10.1. Bokeh tools for the selections and `CustomJS` for the linking; no Bokeh server. The chart code has about 250 lines, of which about 85 are JavaScript (one update callback of about 60 lines, plus short callbacks).

| Feature | Result | How |
|---|---|---|
| Grey full data behind stacked selections | N + JavaScript | Grey `hbar`/`vbar` behind `hbar_stack`/`vbar_stack`; the callback writes the selected counts. |
| Row clicking in the bar chart (incl. journalist) | N | Invisible `hbar` across the whole row with `TapTool(mode="xor")`. |
| Median cross | N + JavaScript, live | Two `Span` annotations moved by the update callback, which runs on every change of the rectangle. |
| 2 × 2 grid, title, size | N | `gridplot` with fixed plot areas (470 × 290 px) and fixed borders; title as a `Div`. |
| Log scale, order, palette, font, point style | N | Log axis labelled with powers of ten, as in Matplotlib. |
| Count labels | N + JavaScript | `LabelSet`, text recomputed by the callback. |
| Legend strip | W | A separate figure without axes with glyphs and invisible click areas; Bokeh legends can only hide or mute renderers. Text widths estimated. |
| Reset | N | A `Button`, exactly aligned with the right edge of the line chart. |
| Brushing, recomputation, AND combination | N + JavaScript, live | `BoxSelectTool(persistent=True, continuous=True)`; the selection is computed from the rectangle's coordinates. |
| Moving the rectangle, size on the log axis | N | `BoxAnnotation(editable=True)` moves in screen space (height unchanged at 188 px after moving down by a factor of 20). |
| Move cursor | N | "grab" cursor. |
| Click without dragging removes the rectangle | W | `tap` event callback. |
| Clicks in other charts while a rectangle exists | N | |
| Click selections that toggle | N | `TapTool(mode="xor")`. |
| Empty click clears | W | `tap` event callback; checks whether a tap-tool selection changed within 100 ms. |
| Nationality via the strip; greyed entries | N + JavaScript | |
| Sex via line or strip | W | Stored in the strip only; a line click toggles the strip, so both controls share **one** selection, as in Matplotlib. |
| Tooltips | N, also inside the rectangle | **Difference:** overlapping crew members are all listed in one tooltip. |
| Hand cursor | W (fragile) | `mousemove` callback with BokehJS internals; it also removes a dotted focus frame that Firefox draws after a click. |
| Standalone HTML file | works | BokehJS from a CDN, or `INLINE` resources. |

**Problems found:**

1. **Selection styling:** Bokeh fades every glyph that shares a source with a selection (grey histogram totals, legend strip); switched off for all renderers (`selection_glyph = nonselection_glyph = glyph`).
2. **A hand-made `BoxAnnotation` is not editable by default**, so the rectangle could not be moved until `editable=True`.
3. **`TapTool(mode="toggle")` deselects all other items**; `"xor"` matches the specification.
4. **Fonts in glyphs** must be wrapped in `value(...)`, otherwise Bokeh reports a missing column.
5. **`renderer_view()`** from older examples does not exist in Bokeh 3.10 (`renderer_views.get()` does).
6. **Dark editor themes** (reported 2026-11-23): only the charts have their own white background; the title, the gaps and the space around Reset showed the dark VS Code theme, and the title was drawn in the theme's light text colour. Fixed with a white background on the whole layout (`styles=` on the outer `column`) and black title text; checked in Firefox on a dark page.

**Fragile points:** the hand cursor and the focus frame use BokehJS internals (`Bokeh.index.query_one`, `renderer_views`, `hit_test`, `canvas_view.events_el`); the empty-click detection relies on timing.

## Environment

- Python 3.15 in `.venv`; Matplotlib 3.11.2, Seaborn 0.13.2, Plotly 7.1.0 (plotly.js 4.1.1), Altair 6.3.0 (Vega-Lite 6.4.1, vega-embed 7), Bokeh 3.10.1, ipympl 0.10.0.
- Not installed: `anywidget` (Plotly's `FigureWidget` refuses to start without it), `jupyter_bokeh`, `kaleido`, `vl-convert-python`.
