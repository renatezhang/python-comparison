"""Shared font for all notebooks, so every library shows the same text style.

The fonts are listed in order of preference; each library uses the first one
that is installed. DejaVu Sans is included with Matplotlib, so Matplotlib and
Seaborn always find a font. The browser-based libraries (Plotly, Altair, Bokeh)
expect a single CSS string instead of a list, and fall back to the browser's
default sans-serif font.

Helvetica is not used: Matplotlib cannot render the version included with
macOS at low resolutions (e.g. savefig with dpi=72) and stops with an error.
"""

FONT_FAMILY = ["Helvetica", "Arial", "DejaVu Sans"]
FONT_FAMILY_CSS = ", ".join(FONT_FAMILY) + ", sans-serif"   # Plotly, Altair, Bokeh


def matplotlib_fonts():
    """The installed fonts from FONT_FAMILY, for Matplotlib and Seaborn.

    Matplotlib prints a warning for every missing font in the list, many times
    per figure, so fonts that are not installed are left out.
    """
    from matplotlib import font_manager

    installed = {font.name for font in font_manager.fontManager.ttflist}
    return [name for name in FONT_FAMILY if name in installed]
