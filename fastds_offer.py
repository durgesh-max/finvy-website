"""FAST-DS 2026 offer box: the three FAST-DS options (arranged on WhatsApp), shown on every FAST-DS page.

Inserted right after the client review strip (see review_strip.py). Idempotent: running it again
replaces the box. The box removes itself in the browser once the scheme closes (after 31 December
2026, India time). After the deadline, run `python3 fastds_offer.py --remove` to take it out of
the pages for good. No prices on the website (owner's choice): prices are given only in the WhatsApp conversation.
Booking moved from Topmate to WhatsApp (ICAI advertising guidelines 3.3.18 / 3.4).
"""
import glob
import os
import re
import sys

T = "https://wa.me/917801887130?text=Hi%20Durgesh%2C%20I%20would%20like%20"
OFFERS = [
    ("FAST-DS Self-Check Kit", "Excel + guide: your category, cost and checklist in 30 minutes", "Get the kit", T + "the%20FAST-DS%20Self-Check%20Kit.", False),
    ("CA's written opinion in 48 hours", "Send your facts; get CA Durgesh's written FAST-DS opinion on your case", "Get my opinion", T + "your%20written%20FAST-DS%20opinion%20on%20my%20case.", False),
    ("FAST-DS Complete", "Kit + 48-hour written opinion + 20-minute call", "Book the package", T + "the%20FAST-DS%20Complete%20package.", True),
]
START, END = "<!-- bqp-fastds-offer -->", "<!-- /bqp-fastds-offer -->"
CLOSES = "2026-12-31T18:30:00Z"  # end of 31 December 2026 in India (IST)


def box_html():
    cards = "".join(
        f'<a class="fds-card{" fds-card--best" if best else ""}" href="{url}" target="_blank" rel="noopener">'
        f'{"<span class=fds-badge>Most complete</span>" if best else ""}'
        f'<span class="fds-name">{name}</span><span class="fds-desc">{desc}</span>'
        f'<span class="fds-cta">{cta} &rarr;</span></a>'
        for name, desc, cta, url, best in OFFERS)
    return (f'{START}<aside class="fds-offer" id="fdsOffer" aria-label="FAST-DS help from a CA">'
            f'<p class="fds-title"><strong>FAST-DS closes 31 December 2026.</strong> Three ways to get it right in time:</p>'
            f'<div class="fds-grid">{cards}</div>'
            f'<p class="fds-note">Arranged on WhatsApp. Not sure which one? '
            f'<a href="https://wa.me/917801887130?text=Hi%20Durgesh%2C%20which%20FAST-DS%20option%20suits%20my%20case%3F%20My%20situation%3A%20" '
            f'target="_blank" rel="noopener">Ask on WhatsApp</a>.</p></aside>'
            f'<script>(function(){{if(Date.now()>Date.parse("{CLOSES}")){{var e=document.getElementById("fdsOffer");if(e)e.remove();}}}})();</script>{END}')


EXISTING = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)


def apply(html, remove=False):
    html = EXISTING.sub("", html)
    if remove:
        return html
    i = html.find("<!-- /bqp-reviews -->")
    if i < 0:
        return html
    i += len("<!-- /bqp-reviews -->")
    return html[:i] + box_html() + html[i:]


if __name__ == "__main__":
    remove = "--remove" in sys.argv
    root = os.path.dirname(os.path.abspath(__file__))
    n = 0
    for path in sorted(glob.glob(os.path.join(root, "*fast-ds*.html"))):
        with open(path, encoding="utf-8", newline="") as f:
            old = f.read()
        new = apply(old, remove)
        n += START in new
        if new != old:
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(new)
    print(f"FAST-DS offer box on {n} pages" + (" (removed)" if remove else ""))
