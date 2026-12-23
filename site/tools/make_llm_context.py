"""Builds the ZIP file with the course content for a reader's personal LLM
(site/downloads/python-dataviz-llm-context.zip, offered on the home page).

Run after every change to a notebook, a page, common/ or data/:  python site/tools/make_llm_context.py

An LLM cannot use the pages directly, because they take their code and text from the notebooks. This script
puts everything together as plain Markdown. Four texts are written by hand, in site/tools/llm-context/:
README.txt, 00_start-here.md, 02_example-dashboard.md and 03_your-own-data.md (with its code in examples.py).
Words in curly brackets, such as {versions}, are filled in here.
"""

import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = ROOT / "site"
TEXTS = SITE / "tools" / "llm-context"
NAME = "python-dataviz-llm-context"

sys.path.append(str(ROOT))
from common.load_data import load_astronauts  # noqa: E402

# File name: (title, notebook, folder of the chapter). Without a folder on the website, the overview and the
# sharing section come from docs/COMPARISON.md and the notebook; this changes by itself once the chapter exists.
LIBRARIES = {
    "matplotlib": ("Matplotlib", "01_matplotlib.ipynb", "1-matplotlib"),
    "seaborn": ("Seaborn", "02_seaborn.ipynb", "2-seaborn"),
    "plotly": ("Plotly", "03_plotly.ipynb", "3-plotly"),
    "altair": ("Altair", "04_altair.ipynb", "4-altair"),
    "bokeh": ("Bokeh", "05_bokeh.ipynb", "5-bokeh"),
}
FENCE = "`" * 3


def read(path):
    return path.read_text(encoding="utf-8")


def python(code):
    return f"{FENCE}python\n{code.strip()}\n{FENCE}"


def cells(notebook):
    """The cells of a notebook as (type, label, text), without the label line of code cells."""
    result = []
    for cell in json.loads(read(ROOT / "notebooks" / notebook))["cells"]:
        source = "".join(cell["source"])
        label = cell["metadata"].get("label")
        found = re.match(r"#\| label: (\S+)\n*", source)
        if found:
            label, source = found[1], source[found.end():]
        result.append((cell["cell_type"], label, source.strip()))
    return result


CELLS = {path.name: cells(path.name) for path in sorted((ROOT / "notebooks").glob("0*.ipynb"))}
LABELS = {label: (kind, text) for notebook in CELLS.values() for kind, label, text in notebook if label}


def outside_code(text, function):
    """Apply a function to everything except the code blocks."""
    parts = re.split(rf"(^{FENCE}.*?^{FENCE}[ ]*$)", text, flags=re.M | re.S)
    return "".join(part if i % 2 else function(part) for i, part in enumerate(parts))


def demote(text, levels):
    """Move all headings down, so that every file has one title."""
    return outside_code(text, lambda part: re.sub(r"^(#+) ", lambda m: "#" * min(len(m[1]) + levels, 6) + " ",
                                                  part, flags=re.M))


def clean(text):
    """Remove what works only on the website: pictures, links between pages, colour marks."""
    text = re.sub(r"\{span [^}]*\}`([^`]*)`", r"\1", text)
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"(Picture: \1)", text)
    return re.sub(r"(?<!!)\[([^\]]+)\]\((?!https?:)[^)]*\)", r"\1", text)


def embedded(match):
    kind, text = LABELS[match[1]]
    if kind == "markdown":
        return text
    return "" if ":remove-input:" in match[2] else python(text)


def code_cell(match):
    """A live code box becomes its code; other cells only show a result."""
    found = re.search(r'\blive_code\("[^"]+", \[([^\]]*)\]', match[1])
    return python("\n\n".join(LABELS[name][1] for name in re.findall(r'"([^"]+)"', found[1]))) if found else ""


def opening(match):
    kind, title = match[1], (match[2] or "").strip()
    if kind == "tab-item":
        return f"## {title}"
    return f"**{title}**" if title else ""


def page(path):
    """A page of the website as plain Markdown, with the text and code from the notebooks."""
    text = re.sub(r"\A---\n.*?\n---\n", "", read(path), flags=re.S)
    text = re.sub(r"^% .*\n", "", text, flags=re.M)  # comments; "%pip" has no space
    text = re.sub(r"^\([\w-]+\)=\n", "", text, flags=re.M)
    text = re.sub(r"^(:{4,})\{grid\}.*?^\1$", "", text, flags=re.M | re.S)  # logos and cards
    text = re.sub(rf"^{FENCE}\{{embed\}} #(\S+)\n(.*?)^{FENCE}[ ]*$", embedded, text, flags=re.M | re.S)
    text = re.sub(rf"^{FENCE}\{{code-cell\}}[^\n]*\n(.*?)^{FENCE}[ ]*$", code_cell, text, flags=re.M | re.S)
    text = re.sub(rf"^{FENCE}\{{image\}}.*?^{FENCE}[ ]*$", "", text, flags=re.M | re.S)

    def fences(part):
        part = re.sub(r"^:{3,}\{([\w-]+)\}(.*)$", opening, part, flags=re.M)
        part = re.sub(r"^:{3,}[ ]*$", "", part, flags=re.M)
        part = re.sub(r"^:[\w-]+:.*$", "", part, flags=re.M)
        part = part.replace("**Expected result (already plotted)**", "").replace("**Run code**", "**Code**")
        return clean(part)

    return outside_code(text, fences).strip()


def notebook_text(notebook, skip):
    """A complete notebook as Markdown, without the sections named in skip and the cards of the website."""
    parts, skipping = [], False
    for kind, label, text in CELLS[notebook]:
        if kind == "markdown" and re.match(r"#{1,2} ", text):
            skipping = any(text.split("\n")[0].endswith(title) for title in skip)
        if skipping or re.search(r"-linked-interactions$|-interaction-\w+$", label or ""):
            continue
        if text == "### **Interactions**":
            continue
        parts.append(python(text) if kind == "code" else outside_code(text, clean))
    parts[0] = re.sub(r"^# .*\n*", "", parts[0])  # the title of the notebook
    return "\n\n".join(parts)


def library(name):
    title, notebook, folder = LIBRARIES[name]
    folder = SITE / folder
    intro = (f"# {title}\n\nThis file contains, in this order: when to use {title}, sharing and limits with data, and "
             f"the complete notebook `{notebook}` (dashboard code, feature table, conclusion).")
    if (folder / "1-overview.md").exists():
        parts = ["## Overview", demote(page(folder / "1-overview.md"), 1),
                 "## Sharing, data and download", demote(page(folder / "4-sharing-data-and-download.md"), 1)]
        skip = ["philosophy", "Sharing outside the notebook"]
    else:
        section = re.search(rf"^## {title}\n(.*?)(?=^## |\Z)", read(ROOT / "docs" / "COMPARISON.md"), flags=re.M | re.S)
        parts = ["## Overview", outside_code(section[1], clean).strip()]
        skip = []
    parts += ["## The notebook: building the dashboard", demote(notebook_text(notebook, skip), 1)]
    return "\n\n".join([intro, *parts])


def versions():
    raw = (ROOT / "requirements.txt").read_bytes()
    text = raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8")
    found = dict(line.strip().split("==") for line in text.splitlines() if "==" in line)
    return "\n".join(f"* {name}: {found[name]}" for name in ["matplotlib", "seaborn", "plotly", "altair", "bokeh",
                                                              "pandas", "numpy"])


def fill(name, **values):
    text = read(TEXTS / name)
    for key, value in values.items():
        assert text.count("{" + key + "}") == 1, f"{{{key}}} is missing in {name}"
        text = text.replace("{" + key + "}", value)
    return text


def build():
    df = load_astronauts()
    data = (f"One row per astronaut per mission: {len(df):,} rows, {df['name'].nunique()} astronauts, missions from "
            f"{df['year_of_mission'].min()} to {df['year_of_mission'].max()}.")
    sample = df.iloc[::180][["name", "sex", "nationality_group", "occupation", "year_of_mission", "mission_title",
                             "age_at_mission", "mission_days"]].round(2).to_csv(index=False).strip()
    blocks = re.split(r"^# %% (.+)\n", read(TEXTS / "examples.py"), flags=re.M)[1:]
    examples = dict(zip(blocks[::2], (python(code) for code in blocks[1::2])))

    choose = "\n\n".join([
        "# Choosing a library",
        re.search(r"^## In a nutshell\n.*", page(SITE / "index.md"), flags=re.M | re.S)[0].replace("**Conclusion**", ""),
        "## General and feature overview", demote(page(SITE / "0-choosing-a-library" / "1-overview.md"), 1),
        "## A first chart in all five libraries", demote(notebook_text("00_scatterplot.ipynb", []), 1),
    ])
    files = {
        "00_start-here.md": fill("00_start-here.md", versions=versions()),
        "01_choose-a-library.md": choose,
        "02_example-dashboard.md": fill(
            "02_example-dashboard.md", data=data, sample=sample,
            dashboard="## The five versions compared\n\n"
                      + demote(page(SITE / "0-choosing-a-library" / "3-dashboard.md"), 1),
            **{name: python(read(ROOT / "common" / f"{name}.py")) for name in ["load_data", "colors", "fonts"]}),
        "03_your-own-data.md": fill(
            "03_your-own-data.md",
            examples="\n\n".join(f"### {title}\n\n{examples[title]}" for title, _, _ in LIBRARIES.values()),
            **{name: examples[name] for name in ["linked-altair", "linked-bokeh"]}),
        **{f"libraries/{name}.md": library(name) for name in LIBRARIES},
    }
    files = {name: outside_code(text, lambda part: re.sub(r"\n{3,}", "\n\n", part)).strip() + "\n"
             for name, text in files.items()}

    # Stop if something of the website was not translated
    for name, text in files.items():
        for leftover in ["{embed}", "live_code(", "expected_result(", "show_dashboard(", ":::", "{span", "{code-cell}"]:
            assert leftover not in text, f"{leftover} is left in {name}"
        assert f"{FENCE}python\n{FENCE}" not in text, f"an empty code block is in {name}"
        assert text.count(FENCE) % 2 == 0, f"a code block is not closed in {name}"

    contents = "\n".join(f"* `{name}`" for name in files)
    everything = (f"# Python Libraries for Data Visualization: all course files in one\n\nParts, in this order:\n\n"
                  f"{contents}\n\nFollow the instructions in the first part, `00_start-here.md`.\n")
    for name, text in files.items():
        everything += f"\n\n<!-- ===== FILE: {name} ===== -->\n\n{text}"
    return {"README.txt": read(TEXTS / "README.txt"), "all-in-one.md": everything, **files}


def main():
    files = build()
    path = SITE / "downloads" / f"{NAME}.zip"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        for file, text in files.items():
            # A fixed date: the ZIP file changes only if its content changes
            info = zipfile.ZipInfo(f"{NAME}/{file}", date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, text.encode("utf-8"))
            print(f"  {file:28} {len(text) / 1000:5.0f} thousand characters")
    print(f"{path.relative_to(ROOT)}  {path.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
