# Findings: feasibility of the base dashboard in Seaborn, Plotly, Altair and Bokeh

Assessment of 2026-11-01, made before any prototype code was written. It covers every feature of the frozen base dashboard (see `CLAUDE.md` and `notebooks/01_matplotlib.ipynb`). Claims marked **(verify)** are not certain for the installed versions and should be tested in the first prototype of each library.

The sections [Plotly prototype results](#plotly-prototype-results), [Altair prototype results](#altair-prototype-results) and [Bokeh prototype results](#bokeh-prototype-results) below replace the corresponding columns of the feature table. Seaborn was not part of the assessment, because it builds on Matplotlib; see [Seaborn prototype results](#seaborn-prototype-results).

## Environment

- Plotly 7.1, Altair 6.3, Bokeh 3.10 (in `.venv`)
- `anywidget` and `jupyter_bokeh` are **not** installed. Plotly's `FigureWidget` refuses to start without `anywidget` (checked).

## Assumed approach per library

Each library is assumed to use the approach that needs no additional package and also works outside Jupyter:

- **Plotly:** a normal figure plus custom JavaScript, embedded with `fig.to_html(post_script=...)` and displayed in the notebook. The alternative, `FigureWidget` with Python callbacks, needs `anywidget` and works only inside Jupyter.
- **Altair:** only Vega-Lite's declarative selections and filters; no Python callbacks.
- **Bokeh:** `CustomJS` callbacks (JavaScript in the browser); no Bokeh server.

## Legend

- **N** (native): the library provides the feature.
- **W** (workaround): needs custom JavaScript, invisible helper marks, or calculations done by hand.
- **✗**: not possible.
- **†**: does **not** work in a standalone HTML file, even with the assumed approach.

Every feature not marked † also works in a standalone HTML file (Plotly `write_html`, Altair `chart.save("….html")`, Bokeh `save`).

## Feature table

| Feature | Plotly | Altair | Bokeh |
|---|---|---|---|
| **Layout** | | | |
| 2 × 2 grid, title, 13 × 9 in (≈ 1250 × 860 px) | N: `make_subplots`, `layout.title`, width/height in px | W: `(scatter \| line) & (bar \| hist)` is native, but the size is set per view, so the total size is only approximate | N: `gridplot` + `Div` title, sizes in px |
| Log y-axis (scatter) | N: `type="log"` | N: `scale=alt.Scale(type="log")` | N: `y_axis_type="log"` |
| Horizontal bars, most frequent on top, fixed stacking order | N: `barmode="stack"`, `categoryarray` | N: `sort` + `order` encoding | N: `hbar_stack`, reversed `FactorRange` |
| Histogram, bins `arange(20, 83, 3)`, stacked | W: pre-binned `go.Bar` (`go.Histogram` cannot put the grey total behind a stack) | N: `alt.Bin(extent=[20, 83], step=3)` | N: `np.histogram` + `vbar_stack` |
| Line chart, fixed y maximum | N | N | N |
| Count labels "n" / "selected / total" | W: text on the grey total bar; updating it needs JavaScript | W: `joinaggregate` + an expression that tests whether any selection is active | W: `LabelSet`, text recomputed in JavaScript |
| Grid behind the data, vertical lines only in the bar chart | N | N | N |
| Font (`FONT_FAMILY_CSS`), palette from `common/colors.py` | N | N | N |
| **Legend strip** | | | |
| Strip below the title: "Nationality:" (points) and "Sex:" (lines), no legends inside the charts | N: two legends (`legend`, `legend2`), horizontal, `title.side="left"`; duplicates hidden with `showlegend=False` | W: `orient="top"` on the composite is native, but the legends are placed next to each other only roughly (verify) | W: a legend belongs to one plot, so the strip is a separate figure without axes, with dummy glyphs (or an HTML `Div`) |
| Strip starts at the left edge of the scatter frame | N: the subplot domain is known in paper coordinates | W: pixel offsets (`legendX`, `orient="none"`); the frame position depends on the widths of the axis labels | W: fixed `min_border_left`, so that the frame position is known |
| Reset button in the strip, aligned with the right edge of the line chart | W: `updatemenus` button in paper coordinates; its action in JavaScript | **✗** inside the chart (Vega-Lite has no buttons). W: HTML button + `vega-embed` JavaScript (standalone only), or `ipywidgets` button + `JupyterChart` (needs `anywidget`, notebook only †) | N: `Button` + `CustomJS` in the strip row; alignment through fixed widths |
| **Interactions** | | | |
| Brushing: a rectangle selects missions, the other views recompute | W: box select is native (`plotly_selected`); recomputing bars, histogram and lines needs JavaScript | N: `selection_interval` + `transform_filter`; Vega recomputes the aggregates | W: `BoxSelectTool` is native; recomputation in `CustomJS` |
| All selections combined with AND | W: own JavaScript logic | N: chained filters; an empty selection counts as all missions by default | W: own JavaScript logic |
| The rectangle can be moved and keeps its size on the log axis | N: persistent, editable selections that move in screen space (verify) | N: `translate` is on by default and works in screen space (verify on a log scale) | W: persistent box overlay; moving it needs an editable `BoxAnnotation` or own drag code; behaviour on the log axis (verify) |
| Move cursor over the rectangle | W: JavaScript | N: Vega shows a move cursor over a brush by default | W: JavaScript/CSS |
| A click without dragging removes the rectangle | W: double-click clears natively; single click (verify) | N: a click creates an empty brush; double-click clears (verify) | N: a zero-size box or a tap on empty space clears the selection |
| Median cross, follows the rectangle live | W: two `shapes` (`yref="paper"`) moved in JavaScript on `plotly_selecting` | N: layered `mark_rule` with the `median` of the brushed missions, updated live | W: two `Span` annotations moved in `CustomJS` (`BoxSelectTool(continuous=True)`) |
| Nationality: click a legend entry, toggle, unselected entries grey | W: a legend click hides traces by default; override with `plotly_legendclick` returning `false` + JavaScript; greying through legend-only dummy traces | N for selecting: `selection_point(fields=["nationality_group"], bind="legend")` with the toggle option. W for greying the labels: legend `encode` / expression (verify) | W: legend clicks only hide or mute; trick: `click_policy="mute"` on dummy renderers + `js_on_change("muted")`; muted entries look faded, not grey |
| Sex: click a line or legend entry; the line chart ignores its own selection; the unselected line turns grey; an empty click clears | W: click events belong to data points, not line segments; a click on empty space has no event, so it needs a DOM listener | N: point selection on the line paths + legend binding, `condition` colours; an empty click clears. One selection bound to both the lines and the legend (verify) | W: `TapTool` on the line renderers + JavaScript; a tap on empty space clears |
| Age: click histogram bars (toggle); a click above the bars clears | W: `plotly_click` per bar; clearing needs a DOM listener | N: point selection on the bin field, toggle; an empty click clears | W: `TapTool` on the bars + JavaScript |
| Occupation: click a bar or its whole row; a click in a gap clears | W: invisible full-width bars + JavaScript | W: invisible full-width bar layer (opacity ≈ 0); clearing in the gaps is native | W: invisible `hbar` + `TapTool` |
| Tooltip: name, mission and year, occupation, age, days | N: `hovertemplate` + `customdata` | N: `tooltip` encoding | N: `HoverTool` |
| The tooltip prefers a selected point when points overlap | W: hover only on the top layer, `hoverinfo="skip"` for hidden points | N: the top layer receives the hover | N: `HoverTool(renderers=[top layer])` |
| Hand cursor over everything that can be clicked | W: the plot-area cursor depends on the drag mode; changing it needs JavaScript on `plotly_hover`/`plotly_unhover` (native in the legend) | N: `cursor="pointer"` per mark | W: no cursor per glyph; JavaScript/CSS |
| Reset clears every selection | W: JavaScript resets all state | see the Reset button row (✗ in the chart / W) | N: `CustomJS` clears all selections |
| **Colour rules** | | | |
| Stacked in nationality colours; during a selection, the full data in grey behind | W: `barmode="stack"` would stack the grey too, so `base` is set by hand | N: grey layer (unfiltered) + stacked layer (filtered) | N: total `hbar` behind `hbar_stack`; values set in JavaScript |
| Scatter: unselected points grey, selected points in a second layer on top | W: `selectedpoints` / `unselected.marker` is native, but the top layer is a second trace updated in JavaScript | N: two layered marks (grey for all, colour for the selection) | W: `nonselection_glyph` is native; the top layer is a second renderer with a `CDSView` filter updated in JavaScript |
| Line chart: light lines of all missions behind, the selection in front, the unselected sex grey | W: traces native, values via JavaScript | N: layers + `condition` | W: renderers native, values in JavaScript |
| Points: white outline 0.5, alpha 0.5 | N | N | N |

## Summary

- **Altair** builds the most features natively (19 of 29), and nearly all of them keep working in a standalone HTML file without custom code. Its weak points are layout control (legend alignment, total size) and the **Reset button, which Vega-Lite cannot provide inside the chart**.
- **Plotly** has a native layout and native legends, but the linked views, all click selections and the cursor need custom JavaScript. Its Python route needs `anywidget` and works only in Jupyter.
- **Bokeh** has native layout elements, a Reset button and live box selection, but every recalculation, the legend clicks and the cursor need `CustomJS`. Python callbacks would need a Bokeh server or `jupyter_bokeh` and would not work as a standalone file.

## Open points for the author (specification frozen, nothing changed)

1. **Reset in Altair:** cannot be a button inside the chart. Options are an HTML/JavaScript button (standalone file only) or an `ipywidgets` button outside the chart (needs `anywidget`, notebook only).
2. **"Other views update on release":** this describes a limitation of Matplotlib. In all three browser libraries, live updating while dragging is the natural behaviour and costs nothing extra. Should the other notebooks match Matplotlib, or show the difference?
3. **New packages:** the Python-callback routes need `anywidget` (Plotly, Altair) or `jupyter_bokeh`. The assumed routes need none, but they ask students to read JavaScript in the Plotly and Bokeh notebooks.
4. **Possible bug in the Matplotlib notebook:** `CLAUDE.md` lists the age in the tooltip, but the tooltip in `01_matplotlib.ipynb` does not show it. Under the freeze, adding it would count as a bug fix.

## Plotly prototype results

Prototype: `prototypes/03_plotly.ipynb` (2026-11-01), Parts 1 and 2, built as assumed above: a normal Plotly figure plus custom JavaScript (`fig.to_html(post_script=...)`), shown in the notebook with `IPython.display.HTML`. No additional package.

**How it was tested.** The notebook was executed with `nbconvert`. Its Part 2 output, and the same dashboard saved as a standalone HTML file, were loaded in headless Firefox and driven with real mouse events (Selenium, installed only in a temporary test environment, not in `.venv`). Each step checked the selection state, and screenshots were inspected. **Not tested:** the display inside VS Code or JupyterLab themselves. In VS Code, the linking first failed (see problem 5 below); Part 2 now uses an iframe.

**Size:** the figure code (both parts) has about 120 lines; Part 2 adds about 200 lines of JavaScript and 30 lines of Python. For comparison, Part 2 of the Matplotlib notebook has about 250 lines.

### The three risky features (built first)

| Feature | Result | How |
|---|---|---|
| Grey full data behind stacked selections | **Works (W)** | `barmode="overlay"` with the grey total as the first trace and each nationality group placed on the previous ones with `base`. The histogram uses pre-binned `go.Bar` traces (bin width 3), because `go.Histogram` cannot keep the grey total behind the stack. All bars need an explicit `width` and `marker_line_width=0`, otherwise the stacks are taller than the grey bars and show white lines from the default template. |
| Row clicking in the bar chart (including the single journalist mission) | **Works (W)** | An invisible bar across the whole row (`x` = axis maximum, transparent) receives the hover; the click selects its occupation. A click in a gap hits no bar and clears the selection. |
| Median cross | **Works, with two extra workarounds (W)** | Two `shapes` (`yref="y domain"` / `xref="x domain"`). On a log axis, shape coordinates are in days, not in log10(days). While a **new** rectangle is drawn, `plotly_selecting` gives the live range. While an existing rectangle is **moved**, Plotly sends no event at all and does not update `layout.selections` until release; the prototype therefore watches the outline's SVG path with a `MutationObserver` and converts its pixel position to data units. |

### All other features

| Feature | Result | Notes |
|---|---|---|
| 2 × 2 grid, title, size | N | `make_subplots`, 1248 × 864 px (13 × 9 in at 96 px per inch) |
| Log scale, fixed category order, fixed y maximum, grid, font, palette | N | Tick labels read "0.1, 1, 10, 100" instead of Matplotlib's powers of ten. |
| Legend strip with "Nationality:" and "Sex:" | W | Two legends (`legend`, `legend2`) fed by legend-only dummy traces. The strip starts exactly at the scatter frame (`x=0`). Plotly cannot place one legend after another, so the x position of the "Sex:" legend is an estimate (`x=0.37`); a first estimate (0.30) covered the "Other" entry. |
| Count labels "n" / "selected / total" | W | Text trace; the totals must be passed to the JavaScript separately, because Plotly keeps the Python arrays in a binary format in `gd.data` (reading them gave "undefined"). |
| Reset in the strip, aligned with the line chart | W | `updatemenus` button at `x=1` (right edge of the line chart frame) with `method="skip"`; the action runs in `plotly_buttonclicked`. |
| Brushing, other views recompute, AND combination | W | `dragmode="select"`; all counts are recomputed in JavaScript and redrawn with `Plotly.react`. The other views update when the mouse button is released. |
| Moving the rectangle, size on the log axis | **N** | Plotly selections can be moved (and resized at handles on the edges) natively, in screen space, so the size stays constant on the log axis. |
| Move cursor over the rectangle | **N** | Plotly shows a move cursor over a selection by default. |
| Click without dragging removes the rectangle | N | Plotly reports it as an empty selection; the outline must then be removed from `layout.selections` by hand. |
| Clicks in the line chart, bar chart and histogram while a rectangle exists | **W (unexpected problem)** | In select mode, Plotly treats every click in any chart as "deselect" and removes the rectangle in the scatter plot; the click itself is lost. The prototype intercepts mouse presses in these three charts before Plotly receives them and uses the point that Plotly last reported on hover. This also makes "click on empty space clears" possible, and prevents rectangles in the other charts. |
| Nationality and sex via the legend; unselected entries grey | W | `plotly_legendclick` returns `false` (no hiding); the dummy traces are greyed out, and the names are wrapped in `<span style="color:…">`, because Plotly has no per-entry text colour. |
| Sex via clicking a line; empty click clears | W | Works through the hover point, so a click must be within about 20 px of a data point (one per year, so in practice anywhere on the line). |
| Age via histogram bars; click above the bars clears | W | The grey total is the click target, so a bar can be clicked even where only grey is shown. |
| Tooltips | N outside the rectangle, **W inside** | `hovertemplate` with `customdata` (includes the age, as in the specification). The movable rectangle covers the points and receives the mouse events, so Plotly shows **no tooltips inside the rectangle**. The prototype finds the nearest point itself and shows its tooltip with `Plotly.Fx.hover`. |
| Hand cursor over clickable elements | W | Set on the chart's drag layer in `plotly_hover` / `plotly_unhover`; legend items and the Reset button show a hand natively. |
| Scatter: grey bottom layer, selected points on top | W | Two traces whose points are recomputed in JavaScript; Plotly's own selection styling is neutralised (`selected` / `unselected` opacity = `POINT_ALPHA`). |
| Line chart: light lines of all missions behind | N | Two background traces; the front lines are recomputed in JavaScript. |
| Standalone HTML file | **Works** | The same JavaScript works unchanged in `dashboard_html(full_html=True)` (same test, same results). With `include_plotlyjs="cdn"`, the file needs an internet connection; `include_plotlyjs=True` embeds plotly.js (about 4.8 MB) for offline use. |

### Unexpected problems found while building

1. **Endless update loop when the rectangle is moved.** `Plotly.react` reports the selection again, which triggered another update ("too much recursion") and left Plotly's internal state broken; afterwards no click worked. Fixed by ignoring selection events during an update and selections that have not changed.
2. **Clicks in other charts removed the rectangle** (see above).
3. **No events while a rectangle is moved** (see the median cross).
4. **No tooltips inside the rectangle** (see above).
5. **No linking in VS Code (found on 2026-11-23).** In VS Code, the figure appeared and a rectangle could be drawn, but no view updated; the same output worked in a browser. VS Code shows all outputs of a notebook in one shared page. If another Plotly version is already loaded there (for example by VS Code's renderer for Part 1) and the CDN script loads after the inline code, the figure is drawn with the old version and the linking code fails. Reproduced in Firefox with Plotly 2.12 loaded first: drawing a rectangle threw errors and stored no selection. **Fix:** Part 2 shows the dashboard in an `iframe` (`srcdoc` with the full HTML page), so that it always loads its own Plotly; with Plotly 2.12 on the outer page, the dashboard in the iframe ran Plotly 4.1.1 and all views updated. Not yet confirmed in VS Code itself.

### Fragile points

The workarounds rely on Plotly's DOM structure, which is not a public API: the drag layers (`.nsewdrag[data-subplot="x2y2"]`), the selection outline (`.selectionlayer` path) and the pixel attributes of the drag rectangle. A future Plotly version may change them. `Plotly.Fx.hover` and the events (`plotly_selecting`, `plotly_legendclick`, `plotly_buttonclicked`) are documented.

### Consequences for the Plotly notebook

- Every interaction of the base dashboard can be built, and everything also works in a standalone HTML file.
- Unlike in the assessment above, **moving the rectangle and the move cursor are native**, while **clicks in other charts and tooltips inside the rectangle need workarounds** that the assessment did not anticipate.
- The interactive part is mostly JavaScript (about 200 lines). For the course, this is the main point of comparison: Plotly makes the static dashboard short, but linked views across different chart types are not part of the library.

## Altair prototype results

Prototype: `prototypes/04_altair.ipynb` (2026-11-02), Parts 1 and 2. Altair 6.3 compiles to Vega-Lite 6.4.1 and is displayed with vega-embed 7. **Both parts are plain Altair charts**: no custom JavaScript, no HTML wrapper and no additional package. Part 2 is a single call, `build_dashboard(interactive=True)`, and the same chart saved with `chart.save("….html")` works as a standalone file.

**How it was tested.** As for Plotly: the notebook was executed with `nbconvert`, and its Part 2 output and a standalone file saved with `chart.save` were driven in headless Firefox with real mouse events (Selenium in a temporary test environment). For the tests only, one line was added to the page to reach the Vega view object; the notebook itself is unchanged. **Not tested:** the display inside VS Code or JupyterLab themselves (both render Altair natively).

**Size:** the chart code (both parts) has about 170 lines, including about 40 for the hand-made legend strip and Reset. Part 2 adds no code of its own; the interactive version differs only in the selections and filters inside the same function.

### The three risky features (built first)

| Feature | Result | How |
|---|---|---|
| Grey full data behind stacked selections | **Works (N)** | Layers: the unfiltered totals in grey, then the filtered missions stacked by nationality (`order` encoding). The histogram uses pre-binned bars (`bin="binned"` with `x`/`x2`); without `bin="binned"`, Vega-Lite draws the bars as thin lines at the top of each bar. |
| Row clicking in the bar chart (including the single journalist mission) | **Works (W)** | An invisible bar layer (`opacity=0`) across the whole row carries the occupation selection; invisible marks still receive clicks. A click in a gap between rows clears the selection (see "click on empty space" below). |
| Median cross | **Works (N), live** | Two `mark_rule` layers with `median(year_of_mission)` and `median(mission_days)` of the missions in the rectangle (`empty=False`) and in all other selections. The cross follows the rectangle **live while it is drawn and while it is moved**, with no extra code, and disappears when there is no rectangle. |

### All other features

| Feature | Result | Notes |
|---|---|---|
| 2 × 2 grid, title | W | Grid with `alt.concat(..., columns=2, bounds="flush")`: the charts are placed by their plot areas only, so legends and titles outside the plot areas do not push them apart. Sizes are set per plot area (470 × 290 px), so the total size is only approximately 13 × 9 in. Without `"flush"`, the legend strip shifted the line chart to the right; with `"flush"` on nested `vconcat`/`hconcat`, the rows overlapped, hence the single grid. |
| Chart titles | W | Drawn as text marks at a fixed position: a Vega-Lite title is placed above everything in the chart, so the title of the line chart moved above the legend strip. |
| Log scale, fixed category order, fixed y maximum, grid, font, palette, point style | N | |
| Count labels "n" / "selected / total" | W | A text layer computes, for every mission, whether it is in all selections, with Vega expressions on the selection stores (`vlSelectionTest('brush_store', datum)`); "selected / total" is shown while any selection is non-empty. |
| Legend strip with "Nationality:" and "Sex:", starting at the scatter frame | **W (unexpected problem)** | Drawn with marks (points, short lines, text) in the first row of the grid, **not with Vega-Lite legends**. A selection bound to a legend (`bind="legend"`) repeats its last value on every click anywhere in the dashboard; together with "every click toggles", each click elsewhere selected or deselected the last nationality again. Text widths are estimated, because Vega-Lite cannot measure text in advance. |
| Reset in the strip, aligned with the line chart | **W, but native (unexpected)** | Contrary to the assessment, no HTML button is needed: Reset is a rectangle and a text mark in the strip, and every selection has `clear` set to "a click on a mark whose data has `reset: true`". Marks without a selection do not receive clicks; a tooltip ("Remove all selections") makes them clickable. |
| Brushing, other views recompute, AND combination | **N** | `selection_interval` + `transform_filter`; filters are chained. All views update **live while dragging**, not only on release. |
| Moving the rectangle, size on the log axis | N | `translate` is on by default and works in screen space. |
| Move cursor over the rectangle | N | |
| A click without dragging removes the rectangle | N | |
| Clicks in other charts while a rectangle exists | N | The rectangle stays; no problem as in Plotly. |
| Click selections that toggle, several values | W | `toggle="true"` (every click toggles) and an explicit `on` event that only accepts marks carrying the field, so that a click on the Reset mark is not stored as a selection. |
| Click on empty space clears the chart's selection (row gaps, above the histogram, empty line chart) | W | `clear` event: a click whose target is the chart background (a group mark). |
| Nationality via the strip; unselected entries grey | W | Point selection on the strip marks; symbols and labels change colour with `alt.when(...)`. |
| Sex via clicking a line or the strip; line chart ignores its own selection; unselected line grey | W | One selection used in two charts (strip and line chart). **Limitation:** Vega-Lite stores a separate entry for each chart. A sex selected by clicking its line and then clicked in the strip is not deselected but stored twice; each control removes only its own entry. Altair also warns about the shared selection ("Automatically deduplicated selection parameter"); the prototype silences this warning. |
| Age via histogram bars | N | Point selection on the grey totals; the coloured stack in front belongs to the same chart, so clicks on it count too. |
| Tooltips | N outside the rectangle, **✗ inside** | `tooltip` encoding. The rectangle's movable layer (`brush_brush`) lies on top of **all** layers of the scatter plot, even when the selection is defined on the bottom layer, so points inside the rectangle show no tooltip. Changing this would need a patch of the compiled Vega specification. |
| Hand cursor over everything that can be clicked | N | `cursor="pointer"` on the marks. |
| Line chart: light lines of all missions behind | N | Separate colour scale (`resolve_scale(color="independent")`); missing years filled with 0 (`transform_impute`). |
| Standalone HTML file | **Works** | `chart.save("….html")`; same test, same results. The file loads Vega, Vega-Lite and vega-embed from a CDN (internet needed). |

### Unexpected problems found while building

1. **Altair attaches selections to the wrong layers.** Inside a concatenated chart, Altair attaches every selection of a layered chart to all of its layers that have selections. With the rectangle on one scatter layer and the nationality selection on another, both were attached to both layers, and Vega stopped with "Duplicate signal name". Each layered chart may therefore have selections on only one layer.
2. **Legend binding and toggling do not work together** (see the legend strip above).
3. **Layout:** legends and titles outside the plot areas shift the charts, unless the layout uses `bounds="flush"` in a single grid.
4. **Vega expressions have no `undefined`**; `isDefined(...)` must be used, otherwise Vega reports "Unrecognized signal name".

### Fragile points

The workarounds use documented Vega-Lite features (`clear`/`on` event streams, selection stores in expressions, `bounds="flush"`), but they depend on compiled names: the selection stores are named `<selection>_store`, and the Reset filter relies on Vega's event item (`event.item.datum`). The text widths in the strip are estimated.

### Consequences for the Altair notebook

- Almost the whole dashboard is declarative, and Part 2 needs no event handling code at all; the same chart works in the notebook and as a standalone HTML file. This is the clearest contrast with Matplotlib and Plotly.
- Corrections to the assessment above: **Reset is possible inside the chart** (as marks with `clear` events), the **median cross and all views update live**, but **Vega-Lite legends cannot be used** for toggling selections, and **tooltips inside the rectangle are not possible** without patching the compiled specification.
- Open point for the author: the shared sex selection behaves differently from Matplotlib when the line and the strip are mixed (see above).

## Bokeh prototype results

Prototype: `prototypes/05_bokeh.ipynb` (2026-11-02), Parts 1 and 2, built as assumed above: Bokeh tools for the selections and `CustomJS` (JavaScript in the browser) for the linking; no Bokeh server and no additional package. Shown in the notebook with `output_notebook()` and `show()`.

**How it was tested.** The notebook was executed with `nbconvert`. Two pages were driven in headless Firefox with real mouse events (Selenium in a temporary test environment): the notebook's own Part 2 output (its BokehJS loader and display scripts), and a standalone file made with `bokeh.embed.file_html` from the same function. Both gave the same results. For the tests, the figures, the rectangle and the selection sources have names (`name=...`). **Not tested:** the display inside VS Code or JupyterLab themselves.

**Size:** the chart code (both parts) has about 250 lines, of which about 85 are JavaScript (one update callback of about 60 lines, plus short callbacks for line clicks, empty clicks, the scatter click, the hand cursor and Reset) and about 45 lines of Python set up the interactions.

### The three risky features (built first)

| Feature | Result | How |
|---|---|---|
| Grey full data behind stacked selections | **Works (N + JavaScript)** | A grey `hbar`/`vbar` with the totals behind `hbar_stack`/`vbar_stack`; the callback writes the selected counts into the stacked columns. Bokeh's selection styling had to be switched off for **every** glyph (see below), otherwise the grey totals of the bins that were not clicked faded almost to white. |
| Row clicking in the bar chart (including the single journalist mission) | **Works (N)** | An invisible `hbar` (`alpha=0`) across the whole row with a `TapTool`; invisible glyphs are still hit. Mode `"xor"` adds or removes the clicked row; mode `"toggle"` deselects all other rows. A click in a gap clears the selection (workaround, see below). |
| Median cross | **Works, live (N + JavaScript)** | Two `Span` annotations moved by the update callback. Because the callback runs on every change of the rectangle, the cross follows it **live while it is drawn and while it is moved**, and all other views update live as well. |

### All other features

| Feature | Result | Notes |
|---|---|---|
| 2 × 2 grid, title, size | N | `gridplot` of figures with fixed plot areas (`frame_width`/`frame_height` 470 × 290 px) and fixed borders (`min_border_left` etc.), so that all positions are known in advance. Title as a `Div`. |
| Log scale, fixed category order, fixed y maximum, grid, font, palette, point style | N | The log axis is labelled with powers of ten, as in Matplotlib. Fonts of glyphs and labels must be wrapped in `value(...)`; a plain string is read as a column name. |
| Count labels "n" / "selected / total" | N + JavaScript | `LabelSet`; the text is a column recomputed by the callback. |
| Legend strip with "Nationality:" and "Sex:", starting at the scatter frame | W | A separate figure without axes, with the same left border as the charts; symbols, labels and invisible click areas are glyphs. Bokeh legends belong to one chart, and a click on them can only hide or mute a renderer. Text widths are estimated. |
| Reset in the strip, aligned with the line chart | **N** | A Bokeh `Button` next to the strip; its right edge lies exactly on the right edge of the line chart frame (after removing the default left margin). |
| Brushing, other views recompute, AND combination | N + JavaScript | `BoxSelectTool(persistent=True, continuous=True)` with its own `BoxAnnotation`; the selection is computed from the rectangle's coordinates in the callback. All views update **live while dragging**. |
| Moving the rectangle, size on the log axis | **N** | With `editable=True`, the rectangle can be moved (and resized at its edges). Bokeh moves it in screen space: its height stayed exactly 188 px when it was moved down by a factor of 20 on the log axis. Note: Bokeh's default rectangle is editable, but a `BoxAnnotation` created by hand is not, until `editable=True` is set; without it, dragging inside the rectangle started a new one. |
| Move cursor over the rectangle | N | Bokeh shows a "grab" cursor. |
| A click without dragging removes the rectangle | W | Not native (the rectangle stayed); a `tap` event callback hides it if the click lies outside it. |
| Clicks in other charts while a rectangle exists | N | Separate figures with separate tools; the rectangle stays. |
| Click selections that toggle, several values | **N** | `TapTool(mode="xor")`; the selections are the sources' `selected.indices`. |
| Click on empty space clears the chart's selection | W | A `tap` event callback clears the selection if no tap-tool selection changed within 100 ms of the click; the order in which the tap tool and the event run is not documented. |
| Nationality via the strip; unselected entries grey | N + JavaScript | Tap tool on the strip; colours of symbols and labels set by the callback. |
| Sex via clicking a line or the strip; line chart ignores its own selection; unselected line grey | W | The selection is stored in the strip only. A click on a line (tap tool on the line renderers) toggles that sex in the strip and clears the line's own selection, so both controls share **one** selection and undo each other's clicks, as in Matplotlib (unlike in Altair). |
| Age via histogram bars; click above the bars clears | N + W | Tap tool on the grey totals (`xor`); clearing as for empty clicks. |
| Tooltips | N, also inside the rectangle | `HoverTool` on both point layers. Unlike in Plotly and Altair, points inside the rectangle show tooltips. **Difference:** for crew members on the same position, Bokeh lists all of them in one tooltip (up to seven entries), where Matplotlib shows one. |
| Hand cursor over everything that can be clicked | **W (fragile)** | Bokeh has no cursor setting per glyph. A `mousemove` callback hit-tests the click targets with BokehJS internals (`Bokeh.index`, `renderer_views`, `hit_test`) and sets the cursor just after Bokeh has set its own. The same callback removes a dotted focus frame that Firefox drew around a chart after a click; that element lies inside Bokeh's shadow DOM, where a stylesheet does not reach. |
| Bokeh's selection styling | **W (unexpected problem)** | When a source has a selection, Bokeh fades every glyph that uses that source. This affected the grey histogram totals and the symbols and labels of the strip. It is switched off for all renderers (`selection_glyph = nonselection_glyph = glyph`). |
| Standalone HTML file | **Works** | `file_html`/`save` with the same callbacks; same test, same results. BokehJS is loaded from a CDN (internet needed) unless `INLINE` resources are used. |

### Unexpected problems found while building

1. **Bokeh's selection styling** fades all glyphs that share a source with a selection (see above).
2. **A hand-made `BoxAnnotation` is not editable by default**, so the rectangle could not be moved until `editable=True` was set.
3. **`TapTool(mode="toggle")` deselects all other items**; `"xor"` is the mode that matches the specification.
4. **Fonts in glyphs** must be wrapped in `value(...)`, otherwise Bokeh reports a missing column.
5. **`renderer_view()`** from older examples does not exist in Bokeh 3.10 (`renderer_views.get()` does); this matters only for the cursor workaround.

### Fragile points

The hand cursor and the removal of the focus frame use BokehJS internals (`Bokeh.index.query_one`, `renderer_views`, `hit_test`, `canvas_view.events_el`). The empty-click detection relies on timing (a 50 ms delay and a 100 ms window). Everything else uses documented Bokeh models and events.

### Consequences for the Bokeh notebook

- Every feature of the base dashboard works, in the notebook and in a standalone HTML file, without a server.
- Bokeh provides more of the interaction natively than expected: toggling click selections (`xor`), a rectangle that can be moved in screen space, live updates, tooltips inside the rectangle, and a real Reset button. What Bokeh does not provide is the **linking**: all counts are recomputed in one JavaScript callback of about 60 lines, which students will have to read.
- Corrections to the assessment above: moving the rectangle is **native** (not a workaround), Reset is **native**, and the hand cursor is **possible only with BokehJS internals**.
- Open point for the author: tooltips for overlapping crew members list all of them, unlike the single tooltip in Matplotlib.

## Seaborn prototype results

Prototype: `prototypes/02_seaborn.ipynb` (2026-11-02), Parts 1 and 2. Seaborn 0.13.2 on Matplotlib 3.11.2 with `ipympl`.

**Approach.** Seaborn draws charts but has no interaction of its own. The prototype therefore keeps everything from `01_matplotlib.ipynb` except the four drawing functions, which use `sns.scatterplot`, `sns.lineplot` and `sns.histplot`. **Part 1 and Part 2 are character for character the same code as in the Matplotlib notebook**; Part 2 uses Matplotlib's events, `RectangleSelector` and `Button`, and calls the Seaborn drawing functions to redraw.

**How it was tested.** The notebook was executed with `nbconvert` (with `ipympl`; both figures appear as widgets, no errors). The interactions were simulated with Matplotlib mouse events under the non-interactive backend, as for the Matplotlib notebook, and the figures were saved and inspected. **Not tested:** clicking in a real browser.

**Size:** the drawing functions have about 60 lines (Matplotlib: about 70). One update (recompute and redraw) takes about 340 ms (Matplotlib notebook: about 310 ms).

### The three risky features (built first)

| Feature | Result | How |
|---|---|---|
| Grey full data behind stacked selections | **Works (N)** | Two `sns.histplot` calls on the same axes: the full data in grey, then the selection with `hue="nationality_group"` and `multiple="stack"`. Checked: the histogram bar 41–44 consists of the grey total (258) and the stacked groups 181 + 51 + 26 = 258. The bar chart is also a `histplot` (categorical `y`, `discrete=True`, `shrink=0.8`), because `barplot` cannot stack. **Unexpected:** Seaborn puts the *last* group of `hue_order` on the baseline, so the order is reversed to put U.S. on the baseline. For an empty selection, the Seaborn call is skipped (`if len(sel)`); how Seaborn itself handles empty data was not tested. |
| Row clicking in the bar chart (including the single journalist mission) | **Works (same code as Matplotlib)** | The occupation is made a categorical column in the order of the bars (`cat.set_categories(OCCUPATIONS)`), so Seaborn places the rows at y = 0, 1, 2, … in that order, also when a selection contains no mission of an occupation. The click test of the Matplotlib notebook (row = rounded y position) then works unchanged. |
| Median cross | **Works (same code as Matplotlib)** | `axvline`/`axhline` on the Seaborn axes; Seaborn has reference lines only for its grid classes (`FacetGrid.refline`), not for single axes. As in Matplotlib, the cross follows the rectangle while it is drawn or moved, and the other views update on release. |

### All other features

| Feature | Result | Notes |
|---|---|---|
| Layout, title, legend strip, Reset | Same as Matplotlib | `subplot_mosaic`, Matplotlib legends in the strip (`legend=False` in every Seaborn call, so that Seaborn adds no legends inside the charts). |
| Log scale | Same as Matplotlib | log10(days) on a linear axis with log-style tick labels. |
| Palette, font, grid | N | Colours passed as `palette=NATIONALITY_COLORS` / `SEX_COLORS`; `sns.set_theme` is **not** called, so that Seaborn does not replace the shared font, grid and colours. Seaborn's default transparency for stacked bars (0.75) and its axis labels (column names, "Count") are overridden. |
| Scatter: grey bottom layer, selected points on top | W | Seaborn draws the bottom layer once; its points cannot be recoloured through Seaborn, so Part 2 changes the colours of the Matplotlib collection that Seaborn returns (`ax.collections[-1]`). The top layer is a plain Matplotlib scatter. |
| Line chart | N | `sns.lineplot` on counts in long form with zeros for years without missions. Seaborn does not name its lines, so the prototype sets the names (`set_label`) that the click test uses. |
| All interactions | Same as Matplotlib | Brushing, moving the rectangle, click without dragging, click selections, legend clicks, tooltips, hand and move cursors, Reset: all checked, all identical to the Matplotlib notebook, including its limitations (other views update on release). The tooltip, copied from the Matplotlib notebook, does not show the age (see open point 4 above). |
| Standalone HTML file | ✗ | As for Matplotlib: only while Python runs (WebAgg or Voilà). |

### Consequences for the Seaborn notebook

- Seaborn shortens the static drawing code a little and handles stacking, counting and categorical order, but it adds nothing to the interactive part: Part 2 is the Matplotlib code. For the course, this makes the point clearly: Seaborn is a layer for statistical charts on top of Matplotlib, not an interactive library.
- The only Seaborn-specific traps were the reversed stacking order, the categorical order of the bar chart (needed for the row clicks), unnamed lines, and Seaborn's own defaults (transparency, axis labels, legends) that had to be switched off.
