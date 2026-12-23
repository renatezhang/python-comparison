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
    page = (APPS / filename).read_text(encoding="utf-8")
    # The dashboard is loaded when its tab is opened: Plotly cannot measure its labels in a hidden tab.
    # The scale is updated whenever the width of the tab changes.
    script = (
        "if (this.dataset.ready) return;"
        "this.dataset.ready = 'yes';"
        "const frame = this, box = frame.parentElement;"
        "new ResizeObserver(() => {"
        "if (!box.clientWidth) return;"
        f"const scale = Math.min(1, box.clientWidth / {width});"
        "frame.style.transform = `scale(${scale})`;"
        f"box.style.height = `${{{height} * scale}}px`;"
        "if (!frame.srcdoc) frame.srcdoc = frame.dataset.page;"
        "}).observe(box);"
    )
    return HTML(
        '<div style="overflow: hidden; background: white;">'
        f'<iframe scrolling="no" title="{escape(title)}" data-page="{escape(page)}" onload="{escape(script)}" '
        f'style="width: {width}px; height: {height}px; max-width: none; border: 0; transform-origin: 0 0;">'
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
