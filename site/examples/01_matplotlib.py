"""Short examples for the Matplotlib pages of the website.

They continue notebooks/01_matplotlib.ipynb and do not run on their own. Each block is a cell with a label, as in
the notebook. "-result" blocks draw one chart (Part 1); "-example" blocks make a selection in code (Part 2).
"""

# %%
#| label: matplotlib-scatter-result
fig, ax = plt.subplots(figsize=(7, 4.5), layout="constrained")
draw_scatter(ax)
plt.show()

# %%
#| label: matplotlib-line-result
fig, ax = plt.subplots(figsize=(7, 4.5), layout="constrained")
draw_line(ax, df)
plt.show()

# %%
#| label: matplotlib-bar-result
fig, ax = plt.subplots(figsize=(7, 4.5), layout="constrained")
draw_bar(ax, df)
plt.show()

# %%
#| label: matplotlib-hist-result
fig, ax = plt.subplots(figsize=(7, 4.5), layout="constrained")
draw_hist(ax, df)
plt.show()

# %%
#| label: matplotlib-layout-result
fig, axes = new_dashboard()
draw_legends(fig, axes["scatter"])
plt.show()  # the four places are still empty

# %%
#| label: matplotlib-step1-example
# [example] A selection written in code, instead of clicks
selected_occupations.add("commander")  # try "pilot" or "flight engineer"
selected_groups.add("U.S.S.R/Russia")  # try "U.S." or "Other"

mask = all_selections(rect_mask)  # True for every selected mission
print(f"{mask.sum()} of {len(df)} missions selected")
draw_line(axes2["line"], df[mask])
draw_bar(axes2["bar"], df[mask])
draw_hist(axes2["hist"], df[mask])
fig2.canvas.draw_idle()

# %%
#| label: matplotlib-step2-example
# [example] A rectangle written in code, instead of dragging the mouse
first_year, last_year = 1995, 2010  # try other years
min_days, max_days = 100, 300  # try 5 and 20

selector.extents = (first_year, last_year, np.log10(min_days), np.log10(max_days))
rect_mask = missions_in_rectangle(*selector.extents)
move_cross(rect_mask)
print(f"{rect_mask.sum()} missions in the rectangle")
print(f"Median duration: {df.loc[rect_mask, 'mission_days'].median():.0f} days")
fig2.canvas.draw_idle()

# %%
#| label: matplotlib-step3-example
# [example] Which bar lies under the mouse? The mouse position is written in code
from matplotlib.backend_bases import MouseEvent

x, y = 100, 1  # 100 missions, row 1 (the first row is 0); try y = 3, or y = 1.5 for a gap

draw_bar(axes2["bar"], df)
axes2["bar"].plot(x, y, marker="x", color="black", markersize=10, markeredgewidth=2)  # shows the position
fig2.canvas.draw()  # the charts get their final place only when the figure is drawn
event = MouseEvent("button_press_event", fig2.canvas, *axes2["bar"].transData.transform((x, y)))
print("Under the mouse:", occupation_under_mouse(event))

# %%
#| label: matplotlib-step4-example
# [example] Change the selections, then call update()
selected_occupations.add("commander")  # try "pilot" or "flight engineer"
selected_groups.add("U.S.S.R/Russia")  # try "U.S." or "Other"

update()  # all four views follow
print(f"{mask.sum()} of {len(df)} missions selected")

# %%
#| label: matplotlib-step5-example
# [example] The tooltip of one mission. The mouse position is written in code
from matplotlib.backend_bases import MouseEvent

i = df["mission_days"].idxmax()  # the longest mission; try idxmin() for the shortest one

update()
fig2.canvas.draw()  # the charts get their final place only when the figure is drawn
event = MouseEvent("motion_notify_event", fig2.canvas, *ax_scatter.transData.transform(xy[i]))
on_hover(event)

# %%
#| label: matplotlib-step6-example
# [example] Select one group, then reset
selected_groups.add("Other")
update()
print(f"Before the reset: {mask.sum()} missions selected")

on_reset(None)  # what the Reset button does; put a # in front of this line to keep the selection
print(f"At the end: {mask.sum()} missions selected")

# %%
#| label: matplotlib-linked-example
# [example] The rectangle in the scatter plot: missions of 100 days or more
first_year, last_year = 1970, 2020
min_days, max_days = 100, 1000
selector.extents = (first_year, last_year, np.log10(min_days), np.log10(max_days))
rect_mask = missions_in_rectangle(*selector.extents)

# More selections: remove the # at the start of a line
# selected_sexes.add("female")  # or "male"
# selected_groups.add("U.S.")  # or "U.S.S.R/Russia", "Other"
# selected_occupations.add("flight engineer")  # or "commander", "pilot"
# selected_bins.add(5)  # bar 5 of the histogram: ages 35 to 37 (the first bar is 0)

update()
print(f"{mask.sum()} of {len(df)} missions selected")
