"""Short examples for the Bokeh pages of the website.

They continue notebooks/05_bokeh.ipynb and do not run on their own. Each block is a cell with a label, as in
the notebook. "-result" blocks draw one chart (Part 1); "-example" blocks make a selection in code (Part 2).
"""

# %%
#| label: bokeh-scatter-result
charts = SimpleNamespace()
draw_scatter(charts)
add_zoom(charts.scatter)
show(charts.scatter)

# %%
#| label: bokeh-line-result
charts = SimpleNamespace()
draw_line(charts)
add_zoom(charts.line)
show(charts.line)

# %%
#| label: bokeh-bar-result
charts = SimpleNamespace()
draw_bar(charts)
add_zoom(charts.bar)
show(charts.bar)

# %%
#| label: bokeh-hist-result
charts = SimpleNamespace()
draw_hist(charts)
add_zoom(charts.hist)
show(charts.hist)

# %%
#| label: bokeh-layout-result
charts = SimpleNamespace()
draw_legends(charts)
show(charts.strip)  # only the legends; the charts follow below

# %%
#| label: bokeh-step1-example
# [example] A selection written in code, instead of clicks
charts, state = build_dashboard(), new_state()
state.occupations.add("commander")  # try "pilot" or "flight engineer"
state.groups.add("U.S.S.R/Russia")  # try "U.S." or "Other"

mask = selection_mask(state)  # True for every selected mission
print(f"{mask.sum()} of {len(df)} missions selected")
charts.bar_source.data.update(stacked_counts(df["occupation"], OCCUPATIONS, mask))
charts.hist_source.data.update(stacked_counts(AGE_BIN, range(len(AGE_BINS) - 1), mask))
show(charts.layout)

# %%
#| label: bokeh-step2-example
# [example] A rectangle written in code, instead of dragging the mouse
first_year, last_year = 1995, 2010  # try other years
min_days, max_days = 100, 300  # try 5 and 20

charts, state = build_dashboard(linked=True), new_state()
add_brushing(charts, state, update=lambda: move_cross(charts, state))  # only the cross follows; the rest in Step 4
charts.rectangle.update(left=first_year, right=last_year, bottom=min_days, top=max_days, visible=True)

inside = df[selection_mask(state)]
print(f"{len(inside)} missions in the rectangle")
print(f"Median duration: {inside['mission_days'].median():.0f} days")
show(charts.layout)

# %%
#| label: bokeh-step3-example
# [example] Which bar lies under the mouse? The mouse position is written in code
x, y = 100, 5.5  # 100 missions, row 5 (counted from the bottom, starting with 0); try y = 3.5, or y = 5 for a gap

charts = SimpleNamespace()
draw_bar(charts)
charts.bar.scatter(x, y, marker="x", size=12, color="black", line_width=2)  # shows the position
print("Under the mouse:", occupation_at(y))
show(charts.bar)

# %%
#| label: bokeh-step4-example
# [example] Change the selections, then call update_views()
charts, state = build_dashboard(linked=True), new_state()
add_brushing(charts, state, update=lambda: None)
state.occupations.add("commander")  # try "pilot" or "flight engineer"
state.groups.add("U.S.S.R/Russia")  # try "U.S." or "Other"

update_views(charts, state)  # all four views follow
print(f"{selection_mask(state).sum()} of {len(df)} missions selected")
show(charts.layout)

# %%
#| label: bokeh-step5-example
# [example] Another text for the tooltips: @ and the name of a column
charts = SimpleNamespace()
draw_scatter(charts)
charts.scatter.select_one(HoverTool).tooltips = [  # try ("Occupation", "@occupation")
    ("Astronaut", "@name"),
    ("Duration", "@mission_days{0} days in @year_of_mission"),
]
show(charts.scatter)

# %%
#| label: bokeh-step6-example
# [example] Select one group, then reset
charts, state = linked_dashboard()
state.groups.add("Other")
update_views(charts, state)
print(f"Before the reset: {selection_mask(state).sum()} missions selected")

clear_selections(charts, state)  # what the Reset button does; put a # in front of this line to keep the selection
update_views(charts, state)
print(f"At the end: {selection_mask(state).sum()} missions selected")
show(charts.layout)

# %%
#| label: bokeh-linked-example
# [example] The rectangle in the scatter plot: missions of 100 days or more
first_year, last_year = 1970, 2020
min_days, max_days = 100, 1000

charts, state = linked_dashboard()
charts.rectangle.update(left=first_year, right=last_year, bottom=min_days, top=max_days, visible=True)

# More selections: remove the # at the start of a line
# state.sexes.add("female")  # or "male"
# state.groups.add("U.S.")  # or "U.S.S.R/Russia", "Other"
# state.occupations.add("flight engineer")  # or "commander", "pilot"
# state.bins.add(5)  # bar 5 of the histogram: ages 35 to 37 (the first bar is 0)

update_views(charts, state)
print(f"{selection_mask(state).sum()} of {len(df)} missions selected")
show(charts.layout)
