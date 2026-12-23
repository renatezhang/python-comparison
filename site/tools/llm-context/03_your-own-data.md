# Your own data

This file leads from the astronaut example to the reader's own table. The code was tested with the versions in `00_start-here.md`.

## 1. The shape of the table

* **One row per observation, one column per variable** ("long" or "tidy" table). All five libraries can use such a table directly.
* A table with one column per group (for example `control`, `drug_a`, `drug_b`) is "wide". Convert it first:

```python
long = wide.melt(id_vars="patient", value_vars=["control", "drug_a", "drug_b"],
                 var_name="treatment", value_name="response")
```

* **Column names:** short, without dots, colons, brackets or spaces. Dots cause errors in Altair. Rename with `data.rename(columns={"Old name": "new_name"})`.

## 2. Loading and checking

```python
import pandas as pd

data = pd.read_csv("my_file.csv")          # the file is in the same folder as the notebook
data.info()                                # columns, number of rows, missing values, types
data.head()
```

| Problem | Solution |
|---|---|
| Everything is in one column, or numbers have decimal commas (common in European Excel files) | `pd.read_csv("my_file.csv", sep=";", decimal=",")` |
| Excel file | `pd.read_excel("my_file.xlsx")` (needs the package `openpyxl`) |
| Letters such as æ, ø, å or ü look wrong | add `encoding="cp1252"` (or `"utf-8-sig"`) |
| Dates are text | `data["date"] = pd.to_datetime(data["date"], dayfirst=True)`; use `dayfirst=True` only for dates written as day, month, year |
| A number column contains text | `data["value"] = pd.to_numeric(data["value"], errors="coerce")`; entries that are not numbers become missing, so count them afterwards |
| Missing values | Most charts leave these rows out without a message. Count them with `data.isna().sum()` and mention it in the caption |
| Zeros on a logarithmic axis | A log axis cannot show zero. Remove the rows deliberately and say so, or use a linear axis |
| Groups are numbers (1, 2, 3) | `data["group"] = data["group"].astype(str)`; otherwise the libraries treat them as a continuous scale |
| Too many groups for a legend | Keep the most frequent ones and combine the rest: `data["group"].where(data["group"].isin(top), "Other")` |

## 3. Which chart for which question

| Question | Chart |
|---|---|
| Are two measurements related? | Scatter plot |
| How does something change over time? | Line chart |
| How often does each category occur? | Bar chart, sorted, horizontal for long names |
| How are the values distributed? | Histogram |
| Do groups differ? | Points or box plot per group; for small groups, show every point rather than only an average with an error bar |

## 4. The same four charts in every library

All examples use a table `data` with the number columns `x` and `y` and the text column `group`. Replace the names with your own. For the line chart, `x` is the year or another ordered value.

{examples}

## 5. Charts that react to each other, in one file

**Altair, cross-filtering:** draw a rectangle in the scatter plot, and the bars count only the selected points. It works in the saved HTML file, without Python.

{linked-altair}

**Bokeh, linked highlighting:** both charts share one data source, so points selected in one are also marked in the other. It works in the saved HTML file, without Python.

{linked-bokeh}

For more complex dashboards, use the notebook code in `libraries/<name>.md`.

## 6. Large tables and private data

* **Up to about 100,000 rows** work in every library. Altair stops at 5,000 rows by default; `alt.data_transformers.disable_max_rows()` lifts the limit.
* **Above that:** summarise the data first, or use Matplotlib, whose pictures stay small.
* **Private data:** an HTML file from Plotly, Altair or Bokeh contains every value used in the chart, including the tooltips. A PNG picture contains only pixels. SVG and PDF contain the position of every point.
