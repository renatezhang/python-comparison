"""Short examples for the Plotly pages of the website.

They continue notebooks/03_plotly.ipynb and do not run on their own. Each block is a cell with a label, as in
the notebook. "-result" blocks draw one chart (Part 1); "-example" blocks make a selection in code (Part 2).
"""

# %%
#| label: plotly-scatter-result
fig = make_subplots()
draw_scatter(fig)
fig.update_layout(VIEW, title_text="Mission duration over time")
fig.show()

# %%
#| label: plotly-line-result
fig = make_subplots()
draw_line(fig)
fig.update_layout(VIEW, title_text="Missions per year")
fig.show()

# %%
#| label: plotly-bar-result
fig = make_subplots()
draw_bar(fig)
fig.update_layout(VIEW, title_text="Missions by occupation")
fig.show()

# %%
#| label: plotly-hist-result
fig = make_subplots()
draw_hist(fig)
fig.update_layout(VIEW, title_text="Age at mission")
fig.show()

# %%
#| label: plotly-layout-result
fig = new_dashboard()
draw_legends(fig)
fig.show()  # the four places are still empty

# %%
#| label: plotly-step1-example
# [example] A selection written in code: the figure starts with one hidden group
example = go.Figure(linked)
example.update_traces(visible="legendonly", selector=dict(legendgroup="U.S."))  # try "Other" or "female"
example.show()

# %%
#| label: plotly-step2-example
# [example] A rectangle written in code, instead of dragging the mouse
first_year, last_year = 1995, 2010  # try other years
min_days, max_days = 100, 300  # try 5 and 20

example = go.Figure(linked)
example.update_layout(selections=[dict(
    type="rect", xref="x", yref="y", x0=first_year, x1=last_year, y0=min_days, y1=max_days)])
example.show()

# %%
#| label: plotly-step3-example
# [example] Another meaning of the clicks: one click shows only this group
example = go.Figure(linked)
example.update_layout(legend_itemclick="toggleothers", legend_itemdoubleclick="toggle")  # put a # in front to compare
example.show()

# %%
#| label: plotly-step4-example
# [example] Which charts follow? A rectangle and a hidden group at the same time
example = go.Figure(linked)
example.update_layout(selections=[dict(  # changes the scatter plot only
    type="rect", xref="x", yref="y", x0=1995, x1=2010, y0=100, y1=300)])
example.update_traces(visible="legendonly", selector=dict(legendgroup="U.S.S.R/Russia"))  # changes three charts
example.show()

# %%
#| label: plotly-step5-example
# [example] Another text for the tooltips: %{x} and %{y} are the position of the point, <br> starts a new line
text = "%{customdata[0]}<br>%{y:.0f} days in %{x}<extra></extra>"  # try %{customdata[3]} for the occupation

example = go.Figure(linked)
example.update_traces(hovertemplate=text, selector=dict(meta="points"))
example.show()

# %%
#| label: plotly-step6-example
# [example] The dashboard starts with a hidden group and a rectangle; press Reset to remove both
example = go.Figure(linked)
example.update_layout(selections=[dict(type="rect", xref="x", yref="y", x0=1965, x1=1980, y0=1, y1=100)])
example.update_traces(visible="legendonly", selector=dict(legendgroup="Other"))
example.show()

# %%
#| label: plotly-linked-example
# [example] The rectangle in the scatter plot: missions of 100 days or more
first_year, last_year = 1970, 2020
min_days, max_days = 100, 600

example = go.Figure(linked)
example.update_layout(selections=[dict(
    type="rect", xref="x", yref="y", x0=first_year, x1=last_year, y0=min_days, y1=max_days)])
# Hide a group as well: remove the # at the start of the line
# example.update_traces(visible="legendonly", selector=dict(legendgroup="U.S."))  # or "U.S.S.R/Russia", "Other"
example.show()

# The same missions, counted once in Python; these numbers do not follow the mouse
inside = df["year_of_mission"].between(first_year, last_year) & df["mission_days"].between(min_days, max_days)
print(f"{inside.sum()} of {len(df)} missions in the rectangle")
print("Occupations:", df.loc[inside, "occupation"].value_counts().loc[lambda n: n > 0].to_dict())
print(f"Median age: {df.loc[inside, 'age_at_mission'].median():.0f} years")
