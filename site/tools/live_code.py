"""Shows cells of a notebook as code that readers can change and run on the website.

Python runs in the reader's browser (Pyodide), not on a server. The code comes from the notebook.
"""

import base64
import gzip
import json
from html import escape
from pathlib import Path

from IPython.display import HTML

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
    elif library == "plotly":
        import plotly.basedatatypes
        plotly.basedatatypes.BaseFigure.show = show
    elif library == "bokeh":
        import bokeh.io, bokeh.plotting
        for module in [bokeh.io, bokeh.plotting]:
            module.show = show
            module.output_notebook = lambda *args, **kwargs: None


def display(value):
    """Collects an interactive chart; returns False for everything else."""
    library = type(value).__module__.partition(".")[0]
    if library == "plotly":
        height = f"{value.layout.height or 450}px"
        PAGES.append(value.to_html(include_plotlyjs="cdn", config={"displaylogo": False}, default_height=height))
    elif library == "altair" and hasattr(value, "to_html"):
        PAGES.append(value.to_html())
    elif library == "bokeh":
        from bokeh.embed import file_html
        from bokeh.resources import CDN
        PAGES.append(file_html(value, CDN, "Chart"))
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
    namespace = {"__name__": "__main__"}
    with contextlib.redirect_stdout(io.StringIO()):
        execute(without_magics(setup), "setup", namespace)
    NAMESPACES[group] = namespace


def live_run(group, code):
    """Runs the code; returns the charts, the printed text and the error message."""
    plt = sys.modules.get("matplotlib.pyplot")
    if plt:
        plt.close("all")
    PAGES.clear()
    code, text, error, images = without_magics(code), io.StringIO(), "", []
    linecache.cache["your code"] = (len(code), None, code.splitlines(True), "your code")
    with contextlib.redirect_stdout(text), contextlib.redirect_stderr(text):
        try:
            value = execute(code, "your code", dict(NAMESPACES[group]))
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


def live_code(notebook, labels, setup, title, packages=("matplotlib",)):
    """A code box with the notebook cells `labels`; the cells `setup` run unseen before it.

    packages: the libraries that the code needs besides pandas.
    """
    cells = {}
    for cell in json.loads((ROOT / "notebooks" / notebook).read_text(encoding="utf-8"))["cells"]:
        label, _, code = "".join(cell["source"]).partition("\n")
        if cell["cell_type"] == "code" and label.startswith("#| label:"):
            cells[label.removeprefix("#| label:").strip()] = code.strip("\n")
    files = [*sorted((ROOT / "common").glob("*.py")), ROOT / "data" / "astronauts.csv"]
    data = {
        "pyodide": PYODIDE,
        "runner": RUNNER,
        "group": " ".join([notebook, *setup]),
        "packages": [f"{name}=={versions()[name]}" if name in FROM_INDEX else name for name in packages],
        "files": {str(file.relative_to(ROOT)): base64.b64encode(gzip.compress(file.read_bytes())).decode()
                  for file in files},
        "setup": "\n\n".join(cells[label] for label in setup),
        "code": "\n\n\n".join(cells[label] for label in labels),
    }
    page = (TOOLS / "live_code.html").read_text(encoding="utf-8")
    markers = (TOOLS / "code_markers.mjs").read_text(encoding="utf-8").partition("// --- Jupyter Book plugin")[0]
    page = page.replace("__MARKERS__", markers.replace("export ", ""))
    page = page.replace("__DATA__", json.dumps(data).replace("</", "<\\/"))
    return HTML(f'<div><iframe title="{escape(title)}" srcdoc="{escape(page)}" '
                'style="width: 100%; height: 600px; border: 0;"></iframe></div>')
