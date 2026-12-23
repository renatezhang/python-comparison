"""Shows a saved dashboard (apps/*.html) or a screen recording (site/demo-videos/*.mp4) on a page of the website."""

import base64
from html import escape
from pathlib import Path

from IPython.display import HTML

APPS = Path(__file__).resolve().parents[2] / "apps"
VIDEOS = Path(__file__).resolve().parents[1] / "demo-videos"


def show_dashboard(filename, title, width, height):
    """The web page apps/<filename> in a frame that is scaled down to the width of the tab.

    width and height: size of the dashboard in pixels, before scaling.
    """
    return show_page((APPS / filename).read_text(encoding="utf-8"), title, width, height)


def show_page(page, title, width, height):
    """A web page (as text) in a frame, for example an interactive chart; the arguments are those of show_dashboard.

    width=None: the size is measured in the browser, for Altair charts, whose size Python does not know.
    """
    # The dashboard is loaded when its tab is opened: Plotly cannot measure its labels in a hidden tab.
    # The scale is updated whenever the width of the tab changes.
    script = (
        "if (this.dataset.ready) return;"
        "this.dataset.ready = 'yes';"
        "const frame = this, box = frame.parentElement;"
        f"let width = {width or 1200}, height = {height or 480};"
        "const fit = () => {"
        "if (!box.clientWidth) return;"
        "const scale = Math.min(1, box.clientWidth / width);"
        "frame.style.transform = `scale(${scale})`;"
        "box.style.height = `${height * scale}px`;"
        "if (!frame.srcdoc) { frame.srcdoc = frame.dataset.page; measure(); }"
        "};"
        "const measure = () => {"
        f"if ({'false' if width else 'true'}) {{"
        "const chart = frame.contentDocument?.querySelector('#vis svg.marks, #vis canvas.marks');"
        "if (!chart) { setTimeout(measure, 200); return; }"
        "const size = chart.getBoundingClientRect();"
        "width = Math.ceil(size.width) + 54;"  # with the margin of the page and the menu "…"
        "height = Math.ceil(size.height) + 24;"
        "frame.style.width = `${width}px`; frame.style.height = `${height}px`;"
        "fit();"
        "}"
        "};"
        "new ResizeObserver(fit).observe(box);"
    )
    return HTML(
        '<div style="overflow: hidden; background: white;">'
        f'<iframe scrolling="no" title="{escape(title)}" data-page="{escape(page)}" onload="{escape(script)}" '
        f'style="width: {width or 1200}px; height: {height or 480}px; max-width: none; border: 0; transform-origin: 0 0;">'
        "</iframe></div>"
    )


def show_video(filename, title):
    """The video site/demo-videos/<filename> with buttons for play and pause.

    A {figure} would play it in an endless loop without these buttons.
    """
    video = base64.b64encode((VIDEOS / filename).read_bytes()).decode()
    return HTML(
        f'<video controls muted playsinline preload="metadata" aria-label="{escape(title)}" '
        f'src="data:video/mp4;base64,{video}" style="display: block; width: 100%; height: auto;"></video>'
    )
