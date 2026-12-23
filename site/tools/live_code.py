"""Shows cells of a notebook as code that readers can change and run on the website.

Python runs in the reader's browser (Pyodide), not on a server. The code comes from the notebook.
"""

import base64
import gzip
import io
import json
import os
from html import escape
from pathlib import Path

from IPython.display import HTML, Image, display

from embed_dashboard import show_page

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent.parent
PYODIDE = "https://cdn.jsdelivr.net/pyodide/v314.0.8/full/"

# Packages that Pyodide does not contain; the reader's browser loads them from the Python package index
FROM_INDEX = ["seaborn", "plotly"]

# This part runs in the browser
RUNNER = '''
import ast, base64, contextlib, gzip, io, json, linecache, os, sys, traceback, warnings
os.environ["MPLBACKEND"] = "agg"
NAMESPACES = {}
PAGES = []  # interactive charts of the current run, as web pages


def without_magics(code):
    """The code without lines such as %matplotlib inline, which only Jupyter understands."""
    return "\\n".join("" if line.startswith("%") else line for line in code.split("\\n"))


def live_import(library):
    """Replaces the show functions of a library: its charts are collected instead."""
    def show(chart, *args, **kwargs):
        display(chart)

    if library == "matplotlib":
        import matplotlib.pyplot as plt
        plt.show = lambda *args, **kwargs: None  # the pictures are collected after the run
        # Messages about future versions of Matplotlib do not concern the reader's code
        from matplotlib import MatplotlibDeprecationWarning
        warnings.filterwarnings("ignore", category=MatplotlibDeprecationWarning)
    elif library == "plotly":
        import plotly.basedatatypes
        plotly.basedatatypes.BaseFigure.show = show
    elif library == "bokeh":
        import bokeh.io, bokeh.plotting
        for module in [bokeh.io, bokeh.plotting]:
            module.show = show
            module.output_notebook = lambda *args, **kwargs: None
        # A dashboard shown without its server reacts only in part; the page says so, not a warning
        import logging
        logging.getLogger("bokeh.embed.util").setLevel(logging.ERROR)


def display(value):
    """Collects an interactive chart; returns False for everything else."""
    library = type(value).__module__.partition(".")[0]
    if library == "plotly":
        width, height = value.layout.width, value.layout.height or 450
        page = value.to_html(include_plotlyjs="cdn", config={"displaylogo": False}, default_height=f"{height}px")
        # Size with the margin of a web page. A chart without a width is as wide as the code box
        PAGES.append({"page": page, "width": width and width + 16, "height": height + 16})
    elif library == "altair" and hasattr(value, "to_html"):
        PAGES.append({"page": value.to_html(), "measure": True})  # the browser finds out the size
    elif library == "bokeh":
        from bokeh.embed import file_html
        from bokeh.resources import CDN
        # Size of a dashboard (from its settings) or of a chart with a fixed frame (with room for its axis and toolbar)
        width, height = getattr(value, "width", None), getattr(value, "height", None)
        if getattr(value, "frame_width", None):
            width = value.min_border_left + value.frame_width + value.min_border_right + 10
            height = value.frame_height + (70 if any(axis.visible for axis in value.axis) else 10)
        PAGES.append({"page": file_html(value, CDN, "Chart"), "width": width, "height": height})
    else:
        return False
    return True


def execute(code, name, namespace):
    """Runs the code like a notebook cell: the value of the last line is returned."""
    tree = ast.parse(code, name)
    last = tree.body.pop() if tree.body and isinstance(tree.body[-1], ast.Expr) else None
    exec(compile(tree, name, "exec"), namespace)
    return eval(compile(ast.Expression(last.value), name, "eval"), namespace) if last else None


def live_prepare(group, files, setup):
    """Writes the files of the course folder and runs the cells that come before the code box."""
    for name, content in json.loads(files).items():
        path = "/course/" + name
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as file:
            file.write(gzip.decompress(base64.b64decode(content)))
    os.makedirs("/course/notebooks", exist_ok=True)
    os.chdir("/course/notebooks")
    live_setup(group, setup)


def live_setup(group, setup):
    """Runs the cells that come before the code box and keeps their variables."""
    namespace = {"__name__": "__main__"}
    with contextlib.redirect_stdout(io.StringIO()):
        execute(without_magics(setup), "setup", namespace)
    NAMESPACES[group] = namespace


def live_run(group, code, before=""):
    """Runs the code; returns the charts, the printed text and the error message.

    before: cells that run unseen before every run, for code that changes their figure or variables.
    """
    plt = sys.modules.get("matplotlib.pyplot")
    if plt:
        plt.close("all")
    PAGES.clear()
    code, text, error, images = without_magics(code), io.StringIO(), "", []
    linecache.cache["your code"] = (len(code), None, code.splitlines(True), "your code")
    namespace = dict(NAMESPACES[group])
    with contextlib.redirect_stdout(io.StringIO()):
        execute(without_magics(before), "before", namespace)
    with contextlib.redirect_stdout(text), contextlib.redirect_stderr(text):
        try:
            value = execute(code, "your code", namespace)
            with warnings.catch_warnings():  # warnings about saving do not come from the reader's code
                warnings.simplefilter("ignore")
                for number in plt.get_fignums() if plt else []:
                    picture = io.BytesIO()
                    plt.figure(number).savefig(picture, format="png", dpi=200)
                    images.append(base64.b64encode(picture.getvalue()).decode())
                shown = value is None or display(value)
            if not shown and not images and not code.rstrip().endswith(";"):
                print(value)
        except BaseException as problem:
            trace = problem.__traceback__
            while trace and trace.tb_frame.f_code.co_filename != "your code":
                trace = trace.tb_next  # without the functions of this file
            error = "".join(traceback.format_exception(type(problem), problem, trace))
    return json.dumps({"images": images, "pages": PAGES, "text": text.getvalue(), "error": error})
'''


def versions():
    """The package versions of the course, from requirements.txt."""
    raw = (ROOT / "requirements.txt").read_bytes()
    text = raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8")
    return dict(line.strip().split("==") for line in text.splitlines() if "==" in line)


def notebook_cells(notebook):
    """The code of all labelled cells of a notebook, and of the examples for it (site/examples/<name>.py)."""
    sources = ["".join(cell["source"])
               for cell in json.loads((ROOT / "notebooks" / notebook).read_text(encoding="utf-8"))["cells"]
               if cell["cell_type"] == "code"]
    examples = ROOT / "site" / "examples" / Path(notebook).with_suffix(".py").name
    if examples.exists():
        sources += examples.read_text(encoding="utf-8").split("\n# %%\n")[1:]
    cells = {}
    for source in sources:
        label, _, code = source.partition("\n")
        if label.startswith("#| label:"):
            cells[label.removeprefix("#| label:").strip()] = code.strip("\n")
    return cells


def live_code(notebook, labels, setup, title, packages=("matplotlib",), before=()):
    """A code box with the notebook cells `labels`; the cells `setup` run unseen before it.

    packages: the libraries that the code needs besides pandas.
    before: cells that also run unseen, but again before every run. Needed when the code in the box
    changes a figure or a variable of these cells; otherwise a second run would start from the first one.
    """
    cells = notebook_cells(notebook)
    files = [*sorted((ROOT / "common").glob("*.py")), ROOT / "data" / "astronauts.csv"]
    data = {
        "pyodide": PYODIDE,
        "runner": RUNNER,
        "group": " ".join([notebook, *setup]),
        "packages": [f"{name}=={versions()[name]}" if name in FROM_INDEX else name for name in packages],
        "files": {str(file.relative_to(ROOT)): base64.b64encode(gzip.compress(file.read_bytes())).decode()
                  for file in files},
        "setup": "\n\n".join(cells[label] for label in setup),
        "before": "\n\n".join(cells[label] for label in before),
        "code": "\n\n\n".join(cells[label] for label in labels),
    }
    page = (TOOLS / "live_code.html").read_text(encoding="utf-8")
    markers = (TOOLS / "code_markers.mjs").read_text(encoding="utf-8").partition("// --- Jupyter Book plugin")[0]
    page = page.replace("__MARKERS__", markers.replace("export ", ""))
    page = page.replace("__DATA__", json.dumps(data).replace("</", "<\\/"))
    return HTML(f'<div><iframe title="{escape(title)}" srcdoc="{escape(page)}" '
                'style="width: 100%; height: 600px; border: 0;"></iframe></div>')


BUILD = {}  # the functions of RUNNER, for running cells while the website is built


def expected_result(notebook, labels, setup, before=(), crop=None, packages=("matplotlib",), width=760):
    """The result of a code box with the same arguments, drawn while the website is built.

    For cells that the build skips ("skip-execution"), such as those that open a window.
    An interactive chart (Plotly, Altair, Bokeh) stays interactive; it is scaled down to the width of the page.
    crop: shows only this part of the picture, without the printed text: (left, top, right, bottom),
    each from 0 to 1.
    width: of an interactive chart that has no width of its own.
    """
    cells = notebook_cells(notebook)
    group = " ".join([notebook, *setup])
    folder = Path.cwd()
    os.chdir(ROOT / "notebooks")
    try:
        if not BUILD:
            exec(RUNNER, BUILD)
        for library in packages:
            BUILD["live_import"](library)
        if group not in BUILD["NAMESPACES"]:
            BUILD["live_setup"](group, "\n\n".join(cells[label] for label in setup))
        result = json.loads(BUILD["live_run"](
            group, "\n\n\n".join(cells[label] for label in labels), "\n\n".join(cells[label] for label in before)))
    finally:
        os.chdir(folder)
    if result["error"]:
        raise RuntimeError(result["error"])  # stops the build instead of publishing a page without a chart
    if result["text"] and not crop:
        print(result["text"].rstrip())
    for image in result["images"]:
        picture = base64.b64decode(image)
        if crop:
            from PIL import Image as Picture  # installed together with Matplotlib
            whole, part = Picture.open(io.BytesIO(picture)), io.BytesIO()
            width, height = whole.size
            left, top, right, bottom = crop
            whole.crop((int(left * width), int(top * height), int(right * width), int(bottom * height))).save(part, "PNG")
            picture = part.getvalue()
        display(Image(picture))
    for chart in result["pages"]:
        size = (None, None) if chart.get("measure") else (chart.get("width") or width, chart.get("height") or 480)
        display(show_page(chart["page"], "Interactive chart", *size))
