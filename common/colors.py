"""Shared colours for all notebooks, so every library shows identical colours.

Each colour has one meaning across the whole dashboard. The colours come from
Paul Tol's "bright" qualitative scheme, which is designed to remain
distinguishable for people with red-green colour vision deficiencies:
https://sronpersonalpages.nl/~pault/data/colourschemes.pdf
"""

DEFAULT = "#BBBBBB"     # default colour of all charts, and data outside the current selection
HIGHLIGHT = "#FFEA4B"   # data inside the current selection (yellow), and the selection rectangle
GRID_COLOR = "#E5E5E5"  # light grid lines behind the data

SEX_COLORS = {"male": "#66CCEE", "female": "#AA3377"}

# Nationality groups use colours that carry no other meaning in the dashboard
NATIONALITY_COLORS = {"U.S.": "#4477AA", "U.S.S.R/Russia": "#EE6677", "Other": "#228833"}