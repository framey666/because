"""Small touches to each page, so the chapter files can stay plain Markdown.

1. Titles. "# 1. The logbook" is shown as a small "Chapter 1" label with the
   title underneath. The full stop is kept as visually hidden text, so screen
   readers and copy-paste still get a sensible title.
2. "What this means for you" tables get a wrapper, so the stylesheet can pick
   out the small business owner's row and stack the rows on phones.
3. {{ subtitle }} and {{ author }} on the home page are filled in from
   site_description and site_author in mkdocs.yml, so each is only written
   down once.

Standard library only; no network.
"""

import html as htmllib
import re

H1 = re.compile(r"<h1([^>]*)>(\d+)\. (.*?)(<a class=\"headerlink\".*?</a>)?</h1>", re.DOTALL)
ROLES = re.compile(
    r"(<h2 id=\"what-this-means-for-you\">.*?</h2>\s*)(<table>.*?</table>)", re.DOTALL
)
PLACEHOLDERS = {"{{ subtitle }}": "site_description", "{{ author }}": "site_author"}


def on_page_markdown(markdown, page, config, files):
    for placeholder, setting in PLACEHOLDERS.items():
        markdown = markdown.replace(placeholder, htmllib.escape(config[setting], quote=False))
    return markdown


def on_page_content(html, page, config, files):
    html = H1.sub(
        r'<h1\1><span class="book-title-label">Chapter \2</span>'
        r'<span class="book-sr">. </span>'
        r'<span class="book-title-main">\3</span>\4</h1>',
        html,
        count=1,
    )
    return ROLES.sub(r'\1<div class="book-roles">\2</div>', html)
