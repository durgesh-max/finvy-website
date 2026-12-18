"""Keep the existing builder hook while retiring the old FAST-DS sales banner.

Only legacy templates have the review marker. New educational guides provide
their own contextual links. Use static text that remains accurate after December.
"""
from pathlib import Path
import re
import sys

from fastds_corrections import FAQ, PAY

ANCHOR = "<!-- /bqp-reviews -->"
START = "<!-- bqp-fastds-dates -->"
END = "<!-- /bqp-fastds-dates -->"
EXISTING = re.compile(r"<!-- bqp-fastds-(offer|dates) -->.*?<!-- /bqp-fastds-\1 -->", re.S)
NOTE = (
    START + '<p class="card-body" data-update="fastds-dates">'
    '31 December 2026 is the Form 1 deadline. Payment depends on the Form 2 order. '
    f'<a href="{PAY}.html">Filed Form 1? Check payment and Form 3</a> &middot; '
    f'<a href="{FAQ}.html">Missed the cutoff or left out an item?</a>'
    '<br><small>Bharat Quantum Prospera &middot; This filing note was prepared with AI assistance.</small></p>' + END
)


def apply(html, remove=False):
    html = EXISTING.sub("", html)
    if remove or ANCHOR not in html:
        return html
    return html.replace(ANCHOR, ANCHOR + NOTE, 1)


if __name__ == "__main__":
    changed = 0
    for path in Path(__file__).resolve().parent.glob("*fast-ds*.html"):
        old = path.read_bytes().decode("utf-8")
        new = apply(old, remove="--remove" in sys.argv)
        if new != old:
            path.write_bytes(new.encode("utf-8"))
            changed += 1
    print(f"Updated {changed} FAST-DS filing notes")
