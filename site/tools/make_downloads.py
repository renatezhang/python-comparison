"""Builds the ZIP files with the notebooks for the website (site/downloads/*-notebook.zip).

Run after every change to a notebook, common/ or data/:  python site/tools/make_downloads.py

A notebook does not run on its own: it needs common/ and data/ in the folder above it. Each ZIP file
therefore holds one notebook (without outputs), the shared files it uses, a list of packages and a README.
"""

import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOWNLOADS = ROOT / "site" / "downloads"

# Name of the ZIP file: (title, notebook, packages besides pandas and jupyter)
CHAPTERS = {
    "general-comparison": ("General comparison", "00_scatterplot.ipynb",
                           ["matplotlib", "seaborn", "plotly", "altair", "bokeh"]),
    "matplotlib": ("Matplotlib", "01_matplotlib.ipynb", ["matplotlib"]),
    "seaborn": ("Seaborn", "02_seaborn.ipynb", ["matplotlib", "seaborn"]),
    "plotly": ("Plotly", "03_plotly.ipynb", ["plotly"]),
    "altair": ("Altair", "04_altair.ipynb", ["altair"]),
    "bokeh": ("Bokeh", "05_bokeh.ipynb", ["bokeh"]),
}

README = """\
{title}: notebook of the course "Python Libraries for Data Visualization"

How to start
1. Unzip the file (Windows: right-click, "Extract All"). Keep the folders together:
   the notebook needs the folders "common" and "data".
2. Install the packages once. Open a terminal in this folder and type:
   pip install -r requirements.txt
3. Open notebooks/{notebook} in Jupyter and run the cells from top to bottom.

What is in this folder
notebooks/         the notebook
common/            shared code: loads the data, sets colours and font
data/              the astronaut data (CSV file)
requirements.txt   the packages that the notebook needs

Data: Stavnichuk & Corlett (2020), https://doi.org/10.17632/86tsnnbv2w.1
"""


def versions():
    """The package versions of the course, from requirements.txt."""
    raw = (ROOT / "requirements.txt").read_bytes()
    text = raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8")
    return dict(line.strip().split("==") for line in text.splitlines() if "==" in line)


def chapter_files(title, notebook, packages):
    """The content of one ZIP file: path in the ZIP file -> bytes."""
    content = json.loads((ROOT / "notebooks" / notebook).read_text(encoding="utf-8"))
    for cell in content["cells"]:
        if cell["cell_type"] == "code":
            cell["outputs"], cell["execution_count"] = [], None
    source = "\n".join("".join(cell["source"]) for cell in content["cells"])

    # Versions are named, but not required: older versions of Python cannot install the newest packages
    tested = versions()
    requirements = "# Tested with the versions behind the names\n" + "".join(
        f"{name}  # {tested[name]}\n" for name in ["jupyter", "pandas", *packages])

    files = {
        "README.txt": README.format(title=title, notebook=notebook).encode(),
        "requirements.txt": requirements.encode(),
        f"notebooks/{notebook}": (json.dumps(content, indent=1, ensure_ascii=False) + "\n").encode(),
        "data/astronauts.csv": (ROOT / "data" / "astronauts.csv").read_bytes(),
    }
    for module in sorted(set(re.findall(r"from common\.(\w+) import", source))):
        files[f"common/{module}.py"] = (ROOT / "common" / f"{module}.py").read_bytes()
    for picture in sorted(set(re.findall(r"\]\((images/[^)\s]+)\)", source))):
        files[f"notebooks/{picture}"] = (ROOT / "notebooks" / picture).read_bytes()
    return files


def main():
    for name, chapter in CHAPTERS.items():
        path = DOWNLOADS / f"{name}-notebook.zip"
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
            for file, data in chapter_files(*chapter).items():
                # A fixed date: the ZIP file changes only if its content changes
                info = zipfile.ZipInfo(f"{name}-notebook/{file}", date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                archive.writestr(info, data)
        print(f"{path.relative_to(ROOT)}  {path.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
