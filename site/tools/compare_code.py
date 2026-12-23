"""Shows the code of two libraries side by side, for the same view or step of the dashboard.

Used on the page "Code comparison". Code and coding tips come from the notebooks, the
example lines from site/examples; the charts are
drawn while the website is built, with the same function as "Expected result" in the chapters. Nothing is written
twice: the labels of the notebook cells (<library>-scatter, <library>-step1 ...) are the same in all notebooks.
"""

import base64
import gzip
import io
import json
import tokenize
from html import escape

import mistune
from IPython.display import HTML
from IPython.utils.capture import capture_output
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer

from live_code import ROOT, TOOLS, expected_result, notebook_cells

PICTURE = "A picture. The interactive version opens in a separate window."
MOUSE = "This chart reacts to the mouse."

# name: title, notebook, packages, cells before the views, cells with functions for stacked bars, notes on the charts
LIBRARIES = {
    "matplotlib": dict(title="Matplotlib", notebook="01_matplotlib.ipynb", packages=["matplotlib"],
                       start=["imports", "data"], stacking=[], notes=("A picture.", PICTURE)),
    "seaborn": dict(title="Seaborn", notebook="02_seaborn.ipynb", packages=["matplotlib", "seaborn"],
                    start=["imports", "data"], stacking=[], notes=("A picture.", PICTURE)),
    "plotly": dict(title="Plotly", notebook="03_plotly.ipynb", packages=["plotly"],
                   start=["imports", "data"], stacking=["stacking"], notes=(MOUSE, MOUSE)),
    "altair": dict(title="Altair", notebook="04_altair.ipynb", packages=["altair"],
                   start=["imports", "data", "helpers"], stacking=[], notes=(MOUSE, MOUSE)),
    "bokeh": dict(title="Bokeh", notebook="05_bokeh.ipynb", packages=["bokeh"],
                  start=["imports", "data", "figure"], stacking=["stacking"],
                  notes=(MOUSE, "Tooltips work here. The other interactions need a running Bokeh server.")),
}

# The features to choose from; the names are those of the tabs in the chapters
VIEWS = {"scatter": "Scatter plot", "line": "Line chart", "bar": "Bar chart", "hist": "Histogram",
         "layout": "Title, legends, layout", "static-dashboard": "Putting it together"}
STEPS = {"step1": "1. Selection state", "step2": "2. Rectangle", "step3": "3. Clicks",
         "step4": "4. Updating", "step5": "5. Tooltips", "step6": "6. Reset"}


def tips(notebook):
    """The coding tips of a notebook (text cells with the label <name>-intro) as HTML."""
    cells = json.loads((ROOT / "notebooks" / notebook).read_text(encoding="utf-8"))["cells"]
    return {cell["metadata"]["label"].removesuffix("-intro"): mistune.html("".join(cell["source"]))
            for cell in cells if cell["metadata"].get("label", "").endswith("-intro")}


def count_lines(code):
    """Lines of code without empty lines and comments, counted in the same way as on the other pages."""
    code = "\n".join("" if line.startswith("%") else line for line in code.split("\n"))  # lines such as %matplotlib tk
    skip = {tokenize.COMMENT, tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT, tokenize.ENDMARKER}
    return len({number for token in tokenize.generate_tokens(io.StringIO(code).readline) if token.type not in skip
                for number in range(token.start[0], token.end[0] + 1)})


def coloured(code):
    """The code as text and as HTML with coloured words, line by line."""
    if not code:
        return None
    html = highlight(code, PythonLexer(stripnl=False), HtmlFormatter(nowrap=True)).rstrip("\n").split("\n")
    assert len(html) == len(code.split("\n"))
    return {"text": code, "html": html, "count": count_lines(code)}


def result(library, cells, setup, before=()):
    """The result of notebook cells as compressed HTML; it is unpacked when the reader chooses this feature."""
    from PIL import Image  # installed together with Matplotlib

    with capture_output() as captured:
        expected_result(library["notebook"], cells, setup=setup, before=before, packages=library["packages"])
    parts = [f"<pre>{escape(captured.stdout.rstrip())}</pre>"] if captured.stdout.strip() else []
    for output in captured.outputs:
        picture = output.data.get("image/png")
        if picture:
            raw = picture if isinstance(picture, bytes) else base64.b64decode(picture)
            small = io.BytesIO()  # WebP: much smaller than PNG
            Image.open(io.BytesIO(raw)).convert("RGB").save(small, "WEBP", quality=88)
            data = base64.b64encode(small.getvalue()).decode()
            parts.append(f'<img alt="Chart drawn with {library["title"]}" src="data:image/webp;base64,{data}">')
        elif "text/html" in output.data:
            parts.append(output.data["text/html"])
    assert parts, f"no result for {cells}"
    return base64.b64encode(gzip.compress("\n".join(parts).encode(), mtime=0)).decode()


def side(name, library):
    """Everything that the page shows for one library: feature -> code, tips, example, chart."""
    cells, texts = notebook_cells(library["notebook"]), tips(library["notebook"])
    label = lambda names: [f"{name}-{part}" for part in names]
    join = lambda names: "\n\n\n".join(cells[key] for key in names if key in cells)
    start, stacking = label(library["start"]), label(library["stacking"])
    views = [*start, *label(["scatter", "line"]), *stacking, *label(["bar", "hist", "layout"])]
    dashboard = label(["static-dashboard"])
    features = {}

    for feature in VIEWS:
        own = label([feature])
        code = [*stacking, *own] if feature == "bar" else own
        shown = own if feature == "static-dashboard" else label([f"{feature}-result"])
        features[feature] = {
            "code": coloured(join(code)),
            "tips": texts[label(["static" if feature == "static-dashboard" else feature])[0]],
            "note": "The functions for the stacked bars are in the code of the bar chart."
                    if feature == "hist" and stacking else "",
            "chartNote": "Only the title, the legends and the layout. The other functions add the charts."
                         if feature == "layout" else library["notes"][0],
            "chart": result(library, shown, setup=views),
        }

    # In Part 2, the notebooks of Plotly, Altair and Bokeh continue with the dashboard of Part 1
    setup = views if "matplotlib" in library["packages"] else [*views, *dashboard]
    before = []
    for feature in STEPS:
        own = [key for key in label([feature]) if key in cells]  # some steps need no code
        example = label([f"{feature}-example"])
        features[feature] = {
            # The last step also shows the dashboard; in Matplotlib and Seaborn, this is part of the step itself
            "code": coloured(join([*own, *label(["linked-dashboard"])] if feature == "step6" else own)),
            "tips": texts[label([feature])[0]],
            "note": "",
            "example": coloured(cells[example[0]]),
            "chartNote": library["notes"][1],
            "chart": result(library, [*own, *example], setup=setup, before=before),
        }
        before = [*before, *own]
    return features


def compare_code(feature="scatter", left="matplotlib", right="plotly"):
    """The comparison, with the feature and the two libraries it starts with."""
    data = {
        "start": [feature, left, right],
        "groups": [["Part 1: Separate views", VIEWS], ["Part 2: Linked views", STEPS]],
        "libraries": {name: {"title": library["title"], "features": side(name, library)}
                      for name, library in LIBRARIES.items()},
    }
    page = (TOOLS / "compare_code.html").read_text(encoding="utf-8")
    markers = (TOOLS / "code_markers.mjs").read_text(encoding="utf-8").partition("// --- Jupyter Book plugin")[0]
    page = page.replace("__MARKERS__", markers.replace("export ", ""))
    page = page.replace("__DATA__", json.dumps(data).replace("</", "<\\/"))
    return HTML(f'<div><iframe title="Code of two libraries side by side" srcdoc="{escape(page)}" '
                'style="width: 100%; height: 900px; border: 0;"></iframe></div>')
