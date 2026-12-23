# The example: astronaut data and dashboard

Every notebook of the course builds the same dashboard from the same table. This file describes the data and the design, compares the five results and contains the shared code. The code of each version is in `libraries/<name>.md`.

## The data

{data}

* **Source:** Stavnichuk & Corlett (2020), Astronaut database, Mendeley Data, https://doi.org/10.17632/86tsnnbv2w.1; used here as the CORGIS copy from Kaggle (`mexwell/astronauts-in-space-missions`, version 1).
* The complete table is not included here. It is in every notebook download on the website (`data/astronauts.csv`). **Do not calculate results from the sample rows.**

| Column | Meaning |
|---|---|
| `name`, `sex`, `year_of_birth`, `nationality` | The astronaut |
| `nationality_group` | U.S., U.S.S.R/Russia or Other (calculated) |
| `occupation` | Role on this mission, for example pilot or flight engineer |
| `mission_title`, `year_of_mission` | The mission |
| `age_at_mission` | Year of the mission minus year of birth (calculated) |
| `hours_mission`, `mission_days` | Duration in hours, and in days (calculated) |
| `total_missions`, `total_hours`, `eva_hours_mission`, `total_eva_hours` | All missions of the astronaut; hours outside the spacecraft |
| `selection_group`, `selection_year`, `military`, `number_overall`, `number_nationwide` | Further details of the astronaut |
| `ascent_vehicle`, `orbit_vehicle`, `descent_vehicle` | Spacecraft |

* The dashboard leaves out the six missions with a duration of 0, because a logarithmic axis cannot show zero.
* The introductory examples use shorter names: `year` (= `year_of_mission`), `age` (= `age_at_mission`) and `country` (= `nationality_group`).

Some sample rows:

```text
{sample}
```

## The dashboard

Four charts in a 2 × 2 grid:

1. **Scatter plot** (top left): year of the mission and duration in days (logarithmic), coloured by nationality group
2. **Line chart** (top right): missions per year, one line per sex
3. **Bar chart** (bottom left): missions per occupation, horizontal, most frequent at the top, stacked by nationality group
4. **Histogram** (bottom right): age at the mission in bins of 3 years, stacked by nationality group

Interactions, as far as the library allows them:

* **Brushing:** a rectangle in the scatter plot selects missions; the other charts show only these, in front of all missions in grey. A black cross marks their median.
* **Clicks** on a nationality, a sex, an occupation or an age bar select missions. All selections are combined with AND.
* **Tooltips** on the points, and a **Reset** button.

{dashboard}

## Shared code

These modules belong to the course download. They are shown here so that you can read the notebook code; the reader's own code does not need them.

**`common/load_data.py`**

{load_data}

**`common/colors.py`**

{colors}

**`common/fonts.py`**

{fonts}
