"""Short examples for the Altair pages of the website.

They continue notebooks/04_altair.ipynb and do not run on their own. Each block is a cell with a label, as in
the notebook. "-result" blocks draw one chart (Part 1); "-example" blocks make a selection in code (Part 2).
"""

# %%
#| label: altair-scatter-result
style(draw_scatter())

# %%
#| label: altair-line-result
style(draw_line())

# %%
#| label: altair-bar-result
style(draw_bar())

# %%
#| label: altair-hist-result
style(draw_hist())

# %%
#| label: altair-layout-result
empty = alt.Chart(alt.Data(values=[{}])).mark_point(opacity=0).properties(
    width=WIDTH, height=HEIGHT, view=alt.ViewBackground(stroke="black"))
arrange(draw_legends(), empty, empty, empty, empty)  # the four places are still empty

# %%
#| label: altair-step1-example
# [example] A selection in its shortest form: a name, a column, and the value to start with
simple = alt.selection_point(name="groups", fields=["nationality_group"],
                             value=[{"nationality_group": "U.S."}])  # try "Other" or "U.S.S.R/Russia"
build_dashboard({"groups": simple})

# %%
#| label: altair-step2-example
# [example] A rectangle written in code, instead of dragging the mouse
first_year, last_year = 1995, 2010  # try other years
min_days, max_days = 100, 300  # try 5 and 20

build_dashboard({"brush": brush_selection({"x": [first_year, last_year], "y": [min_days, max_days]})})

# %%
#| label: altair-step3-example
# [example] Clicks on the legend and on the bars only; two occupations are selected from the start
build_dashboard({
    "groups": click_selection("groups", "nationality_group"),
    "occupations": click_selection("occupations", "occupation", ["commander", "pilot"]),  # try ["flight engineer"]
})

# %%
#| label: altair-step4-example
# [example] All four charts follow: a rectangle and a nationality at the same time
build_dashboard({
    "brush": brush_selection({"x": [1995, 2010], "y": [100, 300]}),
    "groups": click_selection("groups", "nationality_group", ["U.S.S.R/Russia"]),  # try ["U.S.", "Other"]
})

# %%
#| label: altair-step5-example
# [example] Other tooltips: a list of columns, each with a title
short = [alt.Tooltip("name:N", title="Astronaut"),
         alt.Tooltip("mission_days:Q", title="Days", format=".0f")]  # try "occupation:N", without format

build_dashboard({"brush": brush_selection()}, tooltip=short)

# %%
#| label: altair-step6-example
# [example] The dashboard opens with three selections; press Reset to remove them
build_dashboard(make_selections(brush={"x": [1980, 2000], "y": [5, 20]}, sexes=["female"], groups=["U.S."]))

# %%
#| label: altair-linked-example
# [example] The rectangle in the scatter plot: missions of 100 days or more
first_year, last_year = 1970, 2020
min_days, max_days = 100, 600

build_dashboard(make_selections(
    brush={"x": [first_year, last_year], "y": [min_days, max_days]},
    # More selections: remove the # at the start of a line
    # sexes=["female"],  # or "male"
    # groups=["U.S."],  # or "U.S.S.R/Russia", "Other"
    # occupations=["flight engineer"],  # or "commander", "pilot"
    # bins=[5],  # bar 5 of the histogram: ages 35 to 37 (the first bar is 0)
))
