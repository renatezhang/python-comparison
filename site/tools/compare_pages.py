"""Shows the same page of two library chapters side by side: Overview, Sharing or Summary.

Used on the page "Library comparison". Nothing is written twice: the text comes from the pages of the chapters and
from the notebooks, and the first chart from 00_scatterplot.ipynb. The sections are found by their titles, which are
therefore the same in all chapters. The build stops with a message if a section is missing.
"""

import json
import re
from html import escape
from textwrap import dedent

import mistune
from IPython.display import HTML

from compare_code import LIBRARIES, coloured, result
from live_code import ROOT, TOOLS, notebook_cells

PAGES = {"overview": "Overview", "sharing": "Sharing, data and download", "summary": "Summary"}
FILES = {"overview": "1-overview.md", "sharing": "4-sharing-data-and-download.md"}
FIRST_CHART = "00_scatterplot.ipynb"


def web_address(path):
    """The address of a page file: 3-plotly/1-overview.md -> /site/plotly/overview."""
    return "/site/" + "/".join(re.sub(r"^\d+-", "", part) for part in path.removesuffix(".md").split("/"))


def to_html(text, folder=""):
    """Markdown as HTML. Links to other pages of the website become web addresses."""
    text = re.sub(r"\]\(\./([^)]+\.md)\)", lambda link: f"]({web_address(folder + '/' + link[1])})", text)
    text = re.sub(r"\]\(\.\./([^)]+\.md)\)", lambda link: f"]({web_address(link[1])})", text)
    # The sections that the chapters link to (#making-vs-sharing ...) are on the general overview page
    text = re.sub(r"\]\((#[\w-]+)\)", rf"]({web_address('0-choosing-a-library/1-overview.md')}\1)", text)
    return mistune.html(dedent(text).strip())


def texts(notebook):
    """The labelled text cells of a notebook."""
    cells = json.loads((ROOT / "notebooks" / notebook).read_text(encoding="utf-8"))["cells"]
    return {cell["metadata"]["label"]: "".join(cell["source"]) for cell in cells
            if cell["cell_type"] == "markdown" and "label" in cell["metadata"]}


def find(pattern, text, what):
    found = re.search(pattern, text, flags=re.M | re.S)
    assert found, f"{what} not found"
    return found[1]


def card(text, title, page):
    """The content of a card such as :::{note} When to use Plotly."""
    return find(rf"^:::\{{\w+\}}[^\n]*{title}[^\n]*\n(?::[\w-]+:[^\n]*\n)*(.*?)^:::$", text, f"card '{title}' in {page}")


def section(text, title, page):
    """The content below a heading, up to the next one."""
    return find(rf"^## {title}\n(.*?)(?=^## |\Z)", text, f"section '{title}' in {page}")


def points(text):
    """The main points of a list, by the bold words they start with; None if some of them have no such words."""
    parts = re.split(r"^(?=\* )", dedent(text).strip(), flags=re.M)
    names = [re.match(r"\* \*\*(.+?):?\*\*", part) for part in parts if part.strip()]
    return {name[1]: name.string for name in names} if all(names) else None


def read_page(name, page):
    """The sections of a page of one library: title -> Markdown."""
    folder = f"{LIBRARIES[name]['notebook'][1]}-{name}"
    path = f"{folder}/{FILES[page]}"
    text = (ROOT / "site" / path).read_text(encoding="utf-8")
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = re.sub(r"^% .*\n", "", text, flags=re.M).strip()  # comments
    if page == "sharing":
        return folder, {title: section(text, title, path) for title in
                        ["Sharing outside the notebook", "Where the data is and large data", "Rendering and download"]}
    use = card(text, "When to use", path)
    return folder, {
        "In one sentence": text.split("\n\n")[0],
        "When to use it": re.sub(r"^\* All five libraries .*\n", "", use, flags=re.M),  # a link that all pages share
        "Strengths": card(text, "Strengths", path),
        "Limits": card(text, "Limits", path),
        "Philosophy": texts(LIBRARIES[name]["notebook"])[f"{name}-philosophy"],
        "Getting started": find(r"^## Getting started\n(.*?)^:::", text, f"section 'Getting started' in {path}"),
    }


def text_pages():
    """The rows of the pages Overview and Sharing: [title, {library: HTML}]."""
    pages = {}
    for page in FILES:
        found = {name: read_page(name, page) for name in LIBRARIES}
        rows = []
        for title in next(iter(found.values()))[1]:
            parts = {name: points(sections[title]) for name, (_, sections) in found.items()}
            # Lists with the same main points in all libraries are split, so that these points stay level
            names = {tuple(part or ()) for part in parts.values()}
            if len(names) == 1 and (keys := names.pop()):
                rows += [[title if key == keys[0] else "",
                          {name: to_html(parts[name][key], found[name][0]) for name in found}] for key in keys]
            else:
                rows.append([title, {name: to_html(sections[title], folder) for name, (folder, sections) in found.items()}])
        pages[page] = rows
    return pages


def first_chart(name, library):
    """Code and chart of the last section of the overview page."""
    label = f"first-look-{name}-scatter"
    return {"code": coloured(notebook_cells(FIRST_CHART)[label])["html"],
            "chart": result(library | {"notebook": FIRST_CHART}, [label], setup=["first-look-data"])}


def summary():
    """The conclusions and one table with the features of all libraries, in the order of the notebooks."""
    conclusions, tables, order = {}, {}, []
    for name, library in LIBRARIES.items():
        cells = texts(library["notebook"])
        # The last point of most conclusions leads to the next notebook, which does not matter here
        conclusions[name] = to_html(re.sub(r"^\* The next notebook .*$", "", cells[f"{name}-conclusion"], flags=re.M))
        rows = [[cell.strip() for cell in line.strip().strip("|").split("|")]
                for line in cells[f"{name}-summary"].splitlines() if line.startswith("|")][2:]
        tables[name] = {feature: [status, mistune.html(text).strip().removeprefix("<p>").removesuffix("</p>")]
                        for feature, status, text in rows}
        previous = -1
        for feature, _, _ in rows:  # a feature that only some libraries list is placed after the one before it
            if feature not in order:
                order.insert(previous + 1, feature)
            previous = order.index(feature)
    status = to_html(texts(next(iter(LIBRARIES.values()))["notebook"])["matplotlib-status"])
    return {"conclusions": conclusions, "features": order, "tables": tables, "status": status}


def compare_pages(page="overview", left="matplotlib", right="plotly"):
    """The comparison, with the page and the two libraries it starts with."""
    data = {
        "start": [page, left, right],
        "pages": PAGES,
        "libraries": {name: library["title"] for name, library in LIBRARIES.items()},
        "rows": text_pages(),
        "first": {name: first_chart(name, library) for name, library in LIBRARIES.items()},
        "summary": summary(),
    }
    html = (TOOLS / "compare_pages.html").read_text(encoding="utf-8")
    html = html.replace("__DATA__", json.dumps(data).replace("</", "<\\/"))
    return HTML(f'<div><iframe title="Pages of two libraries side by side" srcdoc="{escape(html)}" '
                'style="width: 100%; height: 900px; border: 0;"></iframe></div>')
