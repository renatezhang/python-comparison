# Tested code for 03_your-own-data.md. "# %% name" starts a block; make_llm_context.py copies the blocks into the text.
# %% Matplotlib
import matplotlib.pyplot as plt

# Scatter plot: one colour per group
fig, ax = plt.subplots(figsize=(7, 4.5))
for name, rows in data.groupby("group"):
    ax.scatter(rows["x"], rows["y"], label=name, alpha=0.6)
ax.set(xlabel="x (unit)", ylabel="y (unit)")
ax.legend(title="Group")

# Line chart: average of y for every x
fig, ax = plt.subplots(figsize=(7, 4.5))
data.groupby("x")["y"].mean().plot(ax=ax)
ax.set(xlabel="x (unit)", ylabel="Average y (unit)")

# Bar chart: number of rows per group, most frequent at the top
fig, ax = plt.subplots(figsize=(7, 3))
data["group"].value_counts(ascending=True).plot.barh(ax=ax)
ax.set(xlabel="Number of rows", ylabel="")

# Histogram
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.hist(data["y"].dropna(), bins=20)
ax.set(xlabel="y (unit)", ylabel="Number of rows")

fig.savefig("chart.png", dpi=300, bbox_inches="tight")   # saves the last chart; .svg or .pdf for print
# %% Seaborn
import matplotlib.pyplot as plt
import seaborn as sns

# Scatter plot: one colour per group
fig, ax = plt.subplots(figsize=(7, 4.5))
sns.scatterplot(data=data, x="x", y="y", hue="group", ax=ax)

# Line chart: average of y for every x, one line per group; the shaded band is a 95 % confidence interval
fig, ax = plt.subplots(figsize=(7, 4.5))
sns.lineplot(data=data, x="x", y="y", hue="group", ax=ax)

# Bar chart: number of rows per group, most frequent at the top
fig, ax = plt.subplots(figsize=(7, 3))
sns.countplot(data=data, y="group", order=data["group"].value_counts().index, ax=ax)

# Histogram, stacked by group
fig, ax = plt.subplots(figsize=(7, 4.5))
sns.histplot(data=data, x="y", hue="group", multiple="stack", bins=20, ax=ax)

fig.savefig("chart.png", dpi=300, bbox_inches="tight")   # saves the last chart; .svg or .pdf for print
# %% Plotly
import plotly.express as px

# Scatter plot: one colour per group
fig = px.scatter(data, x="x", y="y", color="group", labels={"x": "x (unit)", "y": "y (unit)"})
fig.show()
fig.write_html("scatter.html")                           # a web page that works without Python

# Line chart: average of y for every x, one line per group
averages = data.groupby(["x", "group"], as_index=False)["y"].mean()
px.line(averages, x="x", y="y", color="group").show()

# Bar chart: number of rows per group, most frequent at the top
counts = data["group"].value_counts().rename_axis("group").reset_index(name="rows")
bars = px.bar(counts, x="rows", y="group", orientation="h")
bars.update_yaxes(categoryorder="total ascending")
bars.show()

# Histogram, stacked by group
px.histogram(data, x="y", color="group", nbins=20).show()
# %% Altair
import altair as alt

# Scatter plot: one colour per group, with tooltips, zoom and pan
scatter = alt.Chart(data).mark_circle(opacity=0.6).encode(
    alt.X("x:Q").title("x (unit)").scale(zero=False),
    alt.Y("y:Q").title("y (unit)").scale(zero=False),
    color="group:N",
    tooltip=["group", "x", "y"],
).interactive()
scatter.save("scatter.html")                             # a web page that works without Python

# Line chart: average of y for every x, one line per group
line = alt.Chart(data).mark_line().encode(alt.X("x:Q").scale(zero=False), y="mean(y):Q", color="group:N")

# Bar chart: number of rows per group, most frequent at the top
bars = alt.Chart(data).mark_bar().encode(x="count()", y=alt.Y("group:N").sort("-x"))

# Histogram, stacked by group
histogram = alt.Chart(data).mark_bar().encode(alt.X("y:Q").bin(maxbins=20), y="count()", color="group:N")

scatter & line & bars & histogram                        # shows the four charts below each other
# %% Bokeh
import numpy as np
from bokeh.layouts import column
from bokeh.palettes import Bright
from bokeh.plotting import figure, output_file, output_notebook, save, show

output_notebook()                                        # once per notebook
colors = Bright[7]                                       # for up to 7 groups; suited for colour vision deficiencies

# Scatter plot: one colour per group, with tooltips
scatter = figure(width=600, height=350, x_axis_label="x (unit)", y_axis_label="y (unit)",
                 tooltips=[("Group", "@group"), ("x", "@x"), ("y", "@y")])
for (name, rows), color in zip(data.groupby("group"), colors):
    scatter.scatter("x", "y", source=rows, color=color, alpha=0.6, legend_label=str(name))

# Line chart: average of y for every x
averages = data.groupby("x")["y"].mean()
line = figure(width=600, height=350, x_axis_label="x (unit)", y_axis_label="Average y (unit)")
line.line(averages.index, averages.values, line_width=2)

# Bar chart: number of rows per group, most frequent at the top
counts = data["group"].value_counts(ascending=True)
bars = figure(width=600, height=250, y_range=[str(name) for name in counts.index], x_axis_label="Number of rows")
bars.hbar(y=[str(name) for name in counts.index], right=counts.values, height=0.8)

# Histogram: NumPy counts, Bokeh draws the bars
heights, edges = np.histogram(data["y"].dropna(), bins=20)
histogram = figure(width=600, height=350, x_axis_label="y (unit)", y_axis_label="Number of rows")
histogram.quad(left=edges[:-1], right=edges[1:], bottom=0, top=heights, line_color="white")

show(column(scatter, line, bars, histogram))
# To save a web page instead: output_file("charts.html"); save(column(scatter, line, bars, histogram))
# %% linked-altair
import altair as alt

brush = alt.selection_interval()                         # the rectangle

scatter = alt.Chart(data).mark_circle().encode(
    alt.X("x:Q").scale(zero=False),
    alt.Y("y:Q").scale(zero=False),
    color=alt.when(brush).then("group:N").otherwise(alt.value("lightgrey")),
).add_params(brush)

bars = alt.Chart(data).mark_bar().encode(x="count()", y="group:N", color="group:N").transform_filter(brush)

(scatter & bars).save("linked.html")
# %% linked-bokeh
from bokeh.layouts import row
from bokeh.models import ColumnDataSource
from bokeh.plotting import figure, output_file, save

source = ColumnDataSource(data)                          # shared by both charts
tools = "box_select,reset"

left = figure(width=400, height=350, tools=tools, x_axis_label="x", y_axis_label="y")
left.scatter("x", "y", source=source)
right = figure(width=400, height=350, tools=tools, x_axis_label="y", y_axis_label="z")
right.scatter("y", "z", source=source)                   # z: another number column of the table

output_file("linked.html")
save(row(left, right))
