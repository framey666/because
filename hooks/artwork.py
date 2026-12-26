"""Put the book's line drawings into the page, so they follow light and dark mode.

The drawings live in chapters/assets/art/ as SVG files. Their colours are CSS
custom properties (--book-art-ink and friends, set in assets/css/site.css) with
the light-mode colours as fallbacks, so each file also looks right on its own.

An <img> can't see the page's CSS, so this hook does two things:

1. Any Markdown image that points at assets/art/*.svg, such as the cover on
   the home page, is replaced by the drawing itself, inline. Its alt text
   becomes the drawing's accessible name.
2. The first chapter of each Part gets an opener above its title: the Part's
   drawing and its name. The chapter files are not touched.

Standard library only; no network.
"""

import html as htmllib
import os
import re

ART_DIR = os.path.join(os.path.dirname(__file__), "..", "chapters", "assets", "art")

# First chapter of each Part -> (label or None, name, drawing, alt text).
PART_OPENERS = {
    "00-the-surprise-gig.md": (
        None, "Opening", "opening.svg",
        "Line drawing of a slice of pizza with a bite taken out, and two gig tickets.",
    ),
    "01-the-logbook.md": (
        "Part 1", "Why", "part-1.svg",
        "Line drawing of an open logbook, every line ticked, under a T-shirt on a hanger.",
    ),
    "03-pull-the-thread.md": (
        "Part 2", "How", "part-2.svg",
        "Line drawing of three index cards pinned to a wall, joined by string from a ball.",
    ),
    "07-machines-check-people-decide.md": (
        "Part 3", "Do", "part-3.svg",
        "Line drawing of a ringing phone beside an index card with one item ticked.",
    ),
    "10-the-first-chord.md": (
        None, "Close", "close.svg",
        "Line drawing of a guitar amplifier, with a pint glass rattling on top.",
    ),
}

IMG = re.compile(r"<img\b[^>]*?\bsrc=\"(?:[^\"]*/)?assets/art/([\w-]+\.svg)\"[^>]*>")
ALT = re.compile(r"\balt=\"([^\"]*)\"")
CLASS = re.compile(r"\bclass=\"([^\"]*)\"")
COMMENT = re.compile(r"\s*<!--.*?-->", re.DOTALL)


def inline_svg(name, alt):
    """Return the drawing as inline SVG, named by its alt text."""
    with open(os.path.join(ART_DIR, name), encoding="utf-8") as f:
        svg = COMMENT.sub("", f.read()).strip()
    label = htmllib.escape(alt, quote=True)
    return svg.replace("<svg ", '<svg role="img" aria-label="%s" focusable="false" ' % label, 1)


def _swap_img(found):
    tag = found.group(0)
    alt = ALT.search(tag)
    alt = htmllib.unescape(alt.group(1)) if alt else ""
    cls = CLASS.search(tag)
    cls = (cls.group(1) + " ") if cls else ""
    return '<span class="%sbook-art">%s</span>' % (cls, inline_svg(found.group(1), alt))


def on_page_content(html, page, config, files):
    html = IMG.sub(_swap_img, html)
    opener = PART_OPENERS.get(page.file.src_uri)
    if opener:
        label, name, art, alt = opener
        label = (
            '<span class="book-part-number">%s</span><span class="book-sr">: </span>' % label
            if label else ""
        )
        html = (
            '<div class="book-part-opener"><span class="book-art">%s</span>'
            '<p class="book-part-name">%s%s</p></div>'
        ) % (inline_svg(art, alt), label, name) + html
    return html
