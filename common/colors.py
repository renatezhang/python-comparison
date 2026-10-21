"""Shared colours for all notebooks, so every library shows identical colours.

Each colour has one meaning across the whole dashboard. All combinations that
appear together in a chart remain distinguishable with the common forms of
colour vision deficiency.

Bright qualitative colours by https://sronpersonalpages.nl/~pault/data/colourschemes.pdf
"""

DEFAULT = "#BBBBBB"  # data outside the current selection
GRID_COLOR = "#E5E5E5"  # light grid lines behind the data
HIGHLIGHT = "#CCBB44"   # data inside the current selection (orange)

SEX_COLORS = {"male": "#66CCEE" , "female": "#AA3377"}

# Nationality groups avoid blue, red and orange, which already carry a meaning
NATIONALITY_COLORS = {"U.S.": "#4477AA", "U.S.S.R/Russia": "#EE6677", "Other": "#228833"}