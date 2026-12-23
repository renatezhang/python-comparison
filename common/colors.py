"""Shared colours for all notebooks, so every library shows identical colours.

Each colour has one meaning across the whole dashboard. The colours come from
Paul Tol's "light" qualitative scheme (the grey DEFAULT from his "bright" scheme),
which is designed to remain
distinguishable for people with red-green colour vision deficiencies:
https://sronpersonalpages.nl/~pault/data/colourschemes.pdf
"""

DEFAULT = "#BBBBBB"     # data outside the current selection, and all data drawn behind a selection
HIGHLIGHT = "#EEDD88"   # the selection rectangle only (yellow)
GRID_COLOR = "#E5E5E5"  # light grid lines behind the data
MEDIAN_COLOR = "#000000"  # the cross at the median of the selected missions in the scatter plot

SEX_COLORS = {"male": "#99DDFF", "female": "#EE8866"}
# Light tints of SEX_COLORS (45 % colour, 55 % light grey #CCCCCC) for all missions behind a selection
# in the line chart, so the overall shape stays visible but recedes behind the selected lines
SEX_BACKGROUND_COLORS = {"male": "#B5D4E3", "female": "#DBAD9E"}

# Nationality groups use colours that carry no other meaning in the dashboard
NATIONALITY_COLORS = {"U.S.": "#77AADD", "U.S.S.R/Russia": "#FFAABB", "Other": "#44BB99"}