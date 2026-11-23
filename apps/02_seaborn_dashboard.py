"""Browser version of the Seaborn dashboard (Part 2 of notebooks/02_seaborn.ipynb).

Uses WebAgg, Matplotlib's own browser backend (Seaborn draws into Matplotlib figures). Start it
from the project folder with

    python apps/02_seaborn_dashboard.py

The dashboard opens in a browser tab (http://127.0.0.1:8988). Stop it with Control + C in the
Terminal. The page works only while this script is running.

The code is a copy of the notebook, so that the dashboard can be read in one place.
Changes to the notebook must be made here as well.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))  # makes the common/ folder importable

import matplotlib
matplotlib.use("webagg")  # before pyplot is imported: show the figure in the browser

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from matplotlib.backend_tools import Cursors
from matplotlib.colors import to_rgba, to_rgba_array
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedLocator, FuncFormatter, MultipleLocator
from matplotlib.widgets import Button, RectangleSelector

from common.load_data import load_astronauts

df = load_astronauts()


df = df[df["mission_days"] > 0].reset_index(drop=True)

from common.colors import (  # shared by all notebooks
    DEFAULT, GRID_COLOR, HIGHLIGHT, MEDIAN_COLOR, NATIONALITY_COLORS, SEX_BACKGROUND_COLORS, SEX_COLORS,
)
from common.fonts import matplotlib_fonts

# Shared font, and a light grid behind the data in every chart. ax.clear() restores these
# settings, so the grid is kept when the linked views are redrawn.
plt.rcParams.update({
    "axes.grid": True,
    "axes.axisbelow": True,  # grid behind bars, lines and points
    "grid.color": GRID_COLOR,
    "grid.linewidth": 0.8,
    "font.family": matplotlib_fonts(),  # first installed font is used
})


GROUPS = list(NATIONALITY_COLORS)  # stacking order: U.S. on the baseline
OCCUPATIONS = df["occupation"].value_counts().index.tolist()  # most frequent first
# Category order = row order of the bar chart, also for selections without some occupations
df["occupation"] = df["occupation"].cat.set_categories(OCCUPATIONS)
AGE_BINS = np.arange(20, 83, 3)
YEARS = np.arange(df["year_of_mission"].min(), df["year_of_mission"].max() + 1)
MAX_PER_YEAR = df.groupby("year_of_mission").size().max()


POINT_ALPHA = 0.5  # transparency of the scatter points
POINT_STYLE = dict(s=18, alpha=POINT_ALPHA, edgecolor="white", linewidth=0.5)
POINT_COLORS = to_rgba_array(df["nationality_group"].astype(str).map(NATIONALITY_COLORS).tolist())
# Stacked by nationality. Seaborn puts the last group of hue_order on the baseline, so the order is
# reversed to put U.S. on the baseline.
STACK = dict(hue="nationality_group", hue_order=GROUPS[::-1], palette=NATIONALITY_COLORS, multiple="stack",
             alpha=1, linewidth=0, legend=False)

# Mission duration on a log scale: the points are plotted at log10(days) on a linear axis, and
# the ticks are labelled like a log axis, so that the selection rectangle in Part 2 keeps its size
LOG_DAYS = np.log10(df["mission_days"]).to_numpy()


def draw_scatter(ax):
    """Mission year against mission duration; returns the scatter object (a Matplotlib collection)."""
    sns.scatterplot(x=df["year_of_mission"], y=LOG_DAYS, hue=df["nationality_group"], hue_order=GROUPS,
                    palette=NATIONALITY_COLORS, legend=False, ax=ax, **POINT_STYLE)
    ax.yaxis.set_major_locator(MultipleLocator(1))  # one tick per power of ten
    ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"$10^{{{y:.0f}}}$"))
    ax.yaxis.set_minor_locator(FixedLocator(  # minor ticks at 2, 3, ..., 9 times each power of ten
        [np.log10(k * 10.0**e) for e in range(-3, 4) for k in range(2, 10)]
    ))
    ax.set(title="Mission duration over time", xlabel="Year of mission", ylabel="Mission duration in days")
    return ax.collections[-1]


def draw_bar(ax, sel):
    """Missions per occupation, stacked by nationality; grey behind for a selection."""
    ax.clear()
    # The occupation is a category in the order of OCCUPATIONS, so every bar keeps its row
    # even when a selection contains no mission of that occupation
    bar = dict(y="occupation", discrete=True, shrink=0.8, ax=ax)
    if len(sel) < len(df):  # a selection is active: all missions in grey behind
        sns.histplot(data=df, color=DEFAULT, alpha=1, linewidth=0, **bar)
    if len(sel):
        sns.histplot(data=sel, **STACK, **bar)
    total = df["occupation"].value_counts().reindex(OCCUPATIONS, fill_value=0)
    selected = sel["occupation"].value_counts().reindex(OCCUPATIONS, fill_value=0)
    # Number of missions at the end of each bar, so that very short bars can be read too
    for i, (n_sel, n_all) in enumerate(zip(selected, total)):
        text = f"{n_sel}" if len(sel) == len(df) else f"{n_sel} / {n_all}"
        ax.text(n_all, i, f" {text}", va="center", fontsize=8)
    ax.set_xlim(0, total.max() * 1.15)  # room for the labels
    ax.set_ylim(len(OCCUPATIONS) - 0.5, -0.5)  # most frequent occupation at the top
    ax.grid(axis="y", visible=False)  # horizontal bars: vertical grid lines only
    ax.set(title="Missions by occupation", xlabel="Number of missions", ylabel="")


def draw_hist(ax, sel):
    """Age at mission, stacked by nationality; grey behind for a selection."""
    ax.clear()
    hist = dict(x="age_at_mission", bins=AGE_BINS, ax=ax)
    if len(sel) < len(df):  # a selection is active: all missions in grey behind
        sns.histplot(data=df, color=DEFAULT, alpha=1, linewidth=0, **hist)
    if len(sel):
        sns.histplot(data=sel, **STACK, **hist)
    ax.set_xlim(AGE_BINS[0] - 3.15, AGE_BINS[-1] + 3.15)
    ax.set(title="Age at mission", xlabel="Age", ylabel="Number of missions")


def per_year(data):
    """Missions per year and sex in long form, with 0 for years without missions."""
    return (data.groupby(["year_of_mission", "sex"], observed=False).size()
            .unstack(fill_value=0).reindex(index=YEARS, columns=list(SEX_COLORS), fill_value=0)
            .stack().rename("missions").reset_index())


def draw_line(ax, sel, selected_sexes=()):
    """Missions per year, one line per sex: all missions in light tints behind, the selection in front.

    If lines are selected by clicking (Part 2), the lines that are not selected fade to grey.
    """
    ax.clear()
    line = dict(x="year_of_mission", y="missions", hue="sex", hue_order=list(SEX_COLORS), legend=False, ax=ax)
    sns.lineplot(data=per_year(df), palette=SEX_BACKGROUND_COLORS, linewidth=0.8, **line)
    colors = {sex: DEFAULT if selected_sexes and sex not in selected_sexes else color
              for sex, color in SEX_COLORS.items()}  # a line that is not selected fades to grey
    sns.lineplot(data=per_year(sel), palette=colors, linewidth=1.5, **line)
    # Seaborn does not name its lines; the names identify the lines when they are clicked in Part 2
    for line_, sex in zip(ax.get_lines()[-len(SEX_COLORS):], SEX_COLORS):
        line_.set_label(sex)
        line_.set_zorder(3 if sex in selected_sexes else 2)
    ax.set_xlim(YEARS[0] - 3, YEARS[-1] + 3)
    ax.set_ylim(0, MAX_PER_YEAR * 1.05)  # fixed scale, so selections stay comparable
    ax.set(title="Missions per year", xlabel="Year of mission", ylabel="Number of missions")


STRIP_Y = 0.9325  # vertical centre of the strip between the title and the charts


def new_dashboard():
    """Figure with the four charts in a 2 x 2 grid, the title, and a free strip below the title.

    Returns the figure and a dictionary of the charts ("scatter", "line", "bar", "hist").
    """
    fig, axes = plt.subplot_mosaic(
        [["scatter", "line"], ["bar", "hist"]],
        figsize=(13, 9), layout="constrained",
    )
    fig.canvas.header_visible = False  # hide the "Figure n" title of the widget
    fig.canvas.footer_visible = False  # hide the cursor coordinates below the figure
    fig.get_layout_engine().set(rect=(0, 0, 1, 0.91))  # the charts start below the strip
    # Placed by hand: inside the layout, the title would be put below the strip
    fig.suptitle("Human spaceflight missions, 1961–2019", fontsize=15, y=0.99, va="top").set_in_layout(False)
    return fig, axes


NATIONALITY_HANDLES = [  # legend entries: points, as in the scatter plot
    Line2D([], [], marker="o", linestyle="", markersize=8,
           markerfacecolor=color, markeredgecolor="white", label=group)
    for group, color in NATIONALITY_COLORS.items()
]
SEX_HANDLES = [  # legend entries: lines, as in the line chart
    Line2D([], [], color=color, linewidth=2, label=sex) for sex, color in SEX_COLORS.items()
]


def legend_in_strip(fig, x, title, handles):
    """A title and a one-row legend in the strip above the charts, starting at x.

    Returns the legend and the position where it ends (figure coordinates from 0 to 1).
    """
    renderer = fig.canvas.get_renderer()
    label = fig.text(x, STRIP_Y, title, va="center")
    x += label.get_window_extent(renderer).width / fig.bbox.width
    legend = fig.legend(handles=handles, loc="center left", bbox_to_anchor=(x, STRIP_Y),
                        ncols=len(handles), frameon=False, handletextpad=0.3, columnspacing=1.2)
    return legend, legend.get_window_extent(renderer).x1 / fig.bbox.width


def draw_legends(fig, left_ax):
    """The legends for nationality and sex, side by side in the strip above the charts.

    The strip starts at the left edge of left_ax. Constrained layout places the charts only
    when the figure is drawn, so the layout is computed here to read that position.
    Returns both legends, which Part 2 makes clickable.
    """
    fig.get_layout_engine().execute(fig)
    nationality, x = legend_in_strip(fig, left_ax.get_position().x0, "Nationality:", NATIONALITY_HANDLES)
    sex, _ = legend_in_strip(fig, x + 0.02, "Sex:", SEX_HANDLES)
    return nationality, sex


# ---------------------------------------------------------------- Step 1: Selection state

# Created with interactive mode off, so that the figure is shown only in Step 6,
# after all interactions are connected
with plt.ioff():
    fig2, axes2 = new_dashboard()  # the strip below the title holds the legends and Reset
ax_scatter = axes2["scatter"]
points = draw_scatter(ax_scatter)
# Crew members of the same mission share the same position. The selected points are
# therefore drawn in a second layer on top, so that grey points cannot hide them.
selected_points = ax_scatter.scatter([], [], **POINT_STYLE, zorder=3)
# In the bottom layer, the transparency is set per point in update(), because selected
# points are made invisible there; a transparency for the whole layer would override this.
points.set_alpha(None)
xy = np.column_stack([df["year_of_mission"], LOG_DAYS])  # positions of the points
scatter_xlim = ax_scatter.get_xlim()

unselected_rgba = to_rgba(DEFAULT, POINT_ALPHA)
unselected_edge = to_rgba("white", POINT_ALPHA)
invisible = (0, 0, 0, 0)
# The selections, combined with AND in update()
ALL_MISSIONS = np.ones(len(df), dtype=bool)
rect_mask = ALL_MISSIONS  # missions inside the rectangle (all if there is none)
selected_bins = set()  # indices of the clicked histogram bars; empty if no bar is selected
selected_occupations = set()  # occupations of the clicked bars in the bar chart; empty if none
selected_sexes = set()  # sexes of the clicked lines in the line chart; empty if none
selected_groups = set()  # nationality groups clicked in the legend; empty if none
nationality_legend = sex_legend = None  # created in Step 6, once the layout is known

# Histogram bar of each mission, and the height of each bar, for the clicks on the histogram
bin_of_mission = np.searchsorted(AGE_BINS, df["age_at_mission"], side="right") - 1
bin_of_mission = np.minimum(bin_of_mission, len(AGE_BINS) - 2)  # the last bar includes its right edge
bin_heights, _ = np.histogram(df["age_at_mission"], bins=AGE_BINS)


def in_selection(values, selection):
    """Missions whose value is in the selection; all missions if nothing is selected."""
    return np.isin(values, list(selection)) if selection else ALL_MISSIONS


def other_selections():
    """Missions in the age, occupation and nationality selections (all but the rectangle and sex)."""
    return (
        in_selection(bin_of_mission, selected_bins)
        & in_selection(df["occupation"], selected_occupations)
        & in_selection(df["nationality_group"], selected_groups)
    )


def all_selections(rectangle):
    """Missions in the rectangle (a mask) and in all other selections."""
    return rectangle & other_selections() & in_selection(df["sex"], selected_sexes)


# ---------------------------------------------------------------- Step 2: Brushing and the median cross

def missions_in_rectangle(x0, x1, y0, y1):
    """Missions inside the rectangle; y0 and y1 are log10(days), like the positions of the points."""
    return df["year_of_mission"].between(x0, x1).to_numpy() & (y0 <= LOG_DAYS) & (LOG_DAYS <= y1)


def move_cross(selected):
    """Move the cross to the median year and the median duration of the selected missions.

    The median of log10(days) equals log10 of the median in days, so the log axis needs no
    special treatment. Without selected missions, the cross is hidden.
    """
    visible = selected is not None and selected.any()
    if visible:
        median_year, median_log_days = np.median(xy[selected], axis=0)
        median_vline.set_xdata([median_year, median_year])
        median_hline.set_ydata([median_log_days, median_log_days])
    median_vline.set_visible(visible)
    median_hline.set_visible(visible)


def on_select(press, release):
    """Called by the RectangleSelector when a rectangle has been drawn."""
    global rect_mask
    x0, x1 = sorted([press.xdata, release.xdata])
    y0, y1 = sorted([press.ydata, release.ydata])
    if x0 == x1 or y0 == y1:  # a click without dragging: no rectangle, so all missions count
        rect_mask = ALL_MISSIONS
        selector.clear()
    else:
        rect_mask = missions_in_rectangle(x0, x1, y0, y1)
    update()


def toolbar_active():
    """True if zoom or pan is active in the toolbar; the charts then ignore clicks."""
    return fig2.canvas.toolbar is not None and bool(fig2.canvas.toolbar.mode)


def on_press(event):
    """Remember whether the mouse button was pressed in the scatter plot (start of a drag)."""
    global dragging_rectangle
    dragging_rectangle = event.inaxes == ax_scatter and not toolbar_active()


def on_release(event):
    """End of a drag."""
    global dragging_rectangle
    dragging_rectangle = False


def on_drag(event):
    """While the rectangle is drawn or moved, the cross follows it.

    Only the cross is updated here; the other views are redrawn when the mouse button is
    released, because redrawing them on every mouse movement would be slow.
    """
    if dragging_rectangle:  # the selector redraws the figure itself, including the cross
        move_cross(all_selections(missions_in_rectangle(*selector.extents)))


# The selector and the button must be stored in variables, otherwise Python
# removes them from memory and they stop responding.
selector = RectangleSelector(
    ax_scatter, on_select,
    useblit=False,  # blitting can hide the rectangle in Jupyter
    interactive=True,  # the rectangle stays visible after drawing
    drag_from_anywhere=True,  # dragging inside the rectangle moves it
    props=dict(facecolor=HIGHLIGHT, edgecolor="black", alpha=0.2, fill=True),
    handle_props=dict(alpha=0),  # hide the corner, edge and centre handles
)
ax_scatter.set_xlim(scatter_xlim)  # the selector's hidden rectangle would otherwise widen the axis

# The cross at the median of the selected missions, across the whole scatter plot; moved by move_cross()
median_vline = ax_scatter.axvline(xy[0, 0], color=MEDIAN_COLOR, linewidth=1, zorder=4, visible=False)
median_hline = ax_scatter.axhline(xy[0, 1], color=MEDIAN_COLOR, linewidth=1, zorder=4, visible=False)
dragging_rectangle = False  # True while the mouse button is held after a press in the scatter plot

# Connected after the selector, so that on_drag reads the rectangle after it has been moved
fig2.canvas.mpl_connect("button_press_event", on_press)
fig2.canvas.mpl_connect("button_release_event", on_release)
fig2.canvas.mpl_connect("motion_notify_event", on_drag)


# ---------------------------------------------------------------- Step 3: Click selections

def entry_under_mouse(event, legend, values):
    """The value of the legend entry (symbol or name) under the mouse, or None."""
    for value, text, handle in zip(values, legend.get_texts(), legend.legend_handles):
        if text.contains(event)[0] or handle.contains(event)[0]:
            return value
    return None


def line_under_mouse(event):
    """The sex of the line under the mouse in the line chart, or None."""
    if event.inaxes != axes2["line"]:
        return None
    for line in axes2["line"].get_lines():
        if line.get_label() in SEX_COLORS and line.contains(event)[0]:
            return line.get_label()
    return None


def bin_under_mouse(event):
    """Index of the histogram bar under the mouse, or None."""
    if event.inaxes != axes2["hist"]:
        return None
    i = np.searchsorted(AGE_BINS, event.xdata, side="right") - 1
    if 0 <= i < len(bin_heights) and event.ydata <= bin_heights[i]:
        return int(i)
    return None


def occupation_under_mouse(event):
    """The occupation of the row under the mouse in the bar chart, or None.

    The whole row of a bar counts, so that very short bars (journalist) can be clicked too.
    """
    if event.inaxes != axes2["bar"]:
        return None
    i = round(event.ydata)  # the bars are drawn at y = 0, 1, 2, ... and are 0.8 high
    if 0 <= i < len(OCCUPATIONS) and abs(event.ydata - i) <= 0.4:
        return OCCUPATIONS[i]
    return None


def toggle(selection, clicked):
    """Select or deselect the clicked item; a click on an empty area (None) deselects all."""
    if clicked in selection:
        selection.remove(clicked)  # second click on a selected item deselects it
    elif clicked is not None:
        selection.add(clicked)
    elif selection:  # click on an empty area of the chart
        selection.clear()
    else:
        return  # nothing changed
    update()


def on_click(event):
    """Click in the legend, the line chart, the histogram or the bar chart: change that selection."""
    # The legends lie outside the charts; the sex legend changes the same selection as the lines
    group = entry_under_mouse(event, nationality_legend, GROUPS)
    sex = entry_under_mouse(event, sex_legend, SEX_COLORS)
    if group is not None:
        toggle(selected_groups, group)
    elif sex is not None:
        toggle(selected_sexes, sex)
    elif event.inaxes == axes2["line"]:
        toggle(selected_sexes, line_under_mouse(event))
    elif event.inaxes == axes2["hist"]:
        toggle(selected_bins, bin_under_mouse(event))
    elif event.inaxes == axes2["bar"]:
        toggle(selected_occupations, occupation_under_mouse(event))


fig2.canvas.mpl_connect("button_press_event", on_click)


# ---------------------------------------------------------------- Step 4: Updating the views

def update():
    """Combine all selections, fade unselected points to grey and redraw the other views."""
    global mask  # the combined selection is also used by the tooltip
    mask = all_selections(rect_mask)
    # Bottom layer: unselected points in grey. Selected points are invisible here and are
    # drawn in the top layer instead, so that each point appears only once.
    selected = mask[:, np.newaxis]  # one row per point, to choose between colours
    points.set_facecolor(np.where(selected, invisible, unselected_rgba))
    points.set_edgecolor(np.where(selected, invisible, unselected_edge))
    selected_points.set_offsets(xy[mask])
    selected_points.set_facecolor(POINT_COLORS[mask])
    move_cross(mask if rect_mask is not ALL_MISSIONS else None)  # only with a rectangle
    sel = df[mask]
    # The line chart ignores its own selection, so both lines stay visible and clickable;
    # the line that is not selected fades to grey
    draw_line(axes2["line"], df[rect_mask & other_selections()], selected_sexes)
    draw_bar(axes2["bar"], sel)
    draw_hist(axes2["hist"], sel)
    style_legend()
    fig2.canvas.draw_idle()


def style_legend():
    """Grey out the legend entries of nationality groups and sexes that are not selected."""
    if nationality_legend is None:
        return
    for group, text, handle in zip(GROUPS, nationality_legend.get_texts(), nationality_legend.legend_handles):
        active = not selected_groups or group in selected_groups
        handle.set_markerfacecolor(NATIONALITY_COLORS[group] if active else DEFAULT)  # a dot
        text.set_color("black" if active else DEFAULT)
    for sex, text, handle in zip(SEX_COLORS, sex_legend.get_texts(), sex_legend.legend_handles):
        active = not selected_sexes or sex in selected_sexes
        handle.set_color(SEX_COLORS[sex] if active else DEFAULT)  # a line
        text.set_color("black" if active else DEFAULT)


# ---------------------------------------------------------------- Step 5: Tooltips and hand cursor

# Tooltip: one annotation that is moved and filled in on hover
tooltip = ax_scatter.annotate(
    "", xy=(0, 0), xytext=(12, 12), textcoords="offset points", fontsize=9, multialignment="left",
    bbox=dict(boxstyle="round", fc="white", ec="grey"),
)
tooltip.set_visible(False)
tooltip.set_in_layout(False)  # the tooltip must not change the figure layout

def on_hover(event):
    """Show the tooltip for the point under the mouse, or hide it."""
    if event.inaxes != ax_scatter:
        return
    found, info = points.contains(event)
    if found:
        # Several points can lie on top of each other: prefer a selected one
        hits = info["ind"]
        selected_hits = [i for i in hits if mask[i]]
        i = (selected_hits or hits)[0]
        row = df.iloc[i]
        tooltip.xy = xy[i]
        # Position of the mouse within the chart, from 0 (left/bottom) to 1 (right/top)
        x_frac, y_frac = ax_scatter.transAxes.inverted().transform((event.x, event.y))
        # Right half: show the tooltip to the left; upper half: show it below
        right, top = x_frac > 0.5, y_frac > 0.5
        tooltip.xyann = (-12 if right else 12, -12 if top else 12)
        tooltip.set_horizontalalignment("right" if right else "left")
        tooltip.set_verticalalignment("top" if top else "bottom")
        tooltip.set_text(
            f"{row['name']}\n{row['mission_title']}, {row['year_of_mission']}\n"
            f"{row['occupation']}, age {row['age_at_mission']}\n{row['mission_days']:.1f} days"
        )
        tooltip.set_visible(True)
    elif tooltip.get_visible():
        tooltip.set_visible(False)
    else:
        return  # nothing changed, so no redraw is needed
    fig2.canvas.draw_idle()


def update_cursor(event):
    """Show a hand cursor over everything that can be clicked: legend entries, lines, bars, Reset.

    Over the rectangle in the scatter plot, a move cursor shows that it can be dragged.
    """
    if toolbar_active():
        return  # zoom or pan sets its own cursor
    if event.inaxes == ax_scatter and rect_mask is not ALL_MISSIONS:  # a rectangle is drawn
        x0, x1, y0, y1 = selector.extents
        if x0 <= event.xdata <= x1 and y0 <= event.ydata <= y1:
            fig2.canvas.set_cursor(Cursors.MOVE)
            return
    clickable = (
        event.inaxes == reset_button.ax
        or entry_under_mouse(event, nationality_legend, GROUPS) is not None
        or entry_under_mouse(event, sex_legend, SEX_COLORS) is not None
        or line_under_mouse(event) is not None
        or bin_under_mouse(event) is not None
        or occupation_under_mouse(event) is not None
    )
    fig2.canvas.set_cursor(Cursors.HAND if clickable else Cursors.POINTER)


fig2.canvas.mpl_connect("motion_notify_event", on_hover)
fig2.canvas.mpl_connect("motion_notify_event", update_cursor)


# ---------------------------------------------------------------- Step 6: Reset and showing the dashboard

def on_reset(event):
    """Remove all selections."""
    global rect_mask
    rect_mask = ALL_MISSIONS
    selected_bins.clear()
    selected_occupations.clear()
    selected_sexes.clear()
    selected_groups.clear()
    selector.clear()
    update()


update()  # draws the initial state

# The strip at the top: the same legends as in Part 1, aligned with the scatter plot, and
# Reset aligned with the right edge of the line chart (draw_legends computes the layout)
nationality_legend, sex_legend = draw_legends(fig2, ax_scatter)
right = axes2["line"].get_position().x1
reset_button = Button(fig2.add_axes([right - 0.09, STRIP_Y - 0.0175, 0.09, 0.035]), "Reset")
reset_button.on_clicked(on_reset)

plt.show()
