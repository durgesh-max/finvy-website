"""FAST-DS 2026 offer box: the three FAST-DS products on Topmate, shown on every FAST-DS page.

Inserted right after the client review strip (see review_strip.py). Idempotent: running it again
replaces the box. The box removes itself in the browser once the scheme closes (after 31 December
2026, India time). After the deadline, run `python3 fastds_offer.py --remove` to take it out of
the pages for good. Prices are as listed on Topmate on 12 December 2026; update OFFERS if they change.
"""
import glob
import os
import re
import sys

T = "https://topmate.io/cadurgesh_chavda/"
OFFERS = [
    ("FAST-DS Self-Check Kit", "Excel + guide: your category, cost and checklist in 30 minutes", "&#8377;1,999", T + "2442166", False),
    ("CA's written opinion in 48 hours", "Send your facts; get CA Durgesh's written FAST-DS opinion on your case", "&#8377;4,999", T + "2442203", False),
    ("FAST-DS Complete", "Kit + 48-hour written opinion + 20-minute call", "&#8377;6,499", T + "2442226", True),
]
START, END = "<!-- bqp-fastds-offer -->", "<!-- /bqp-fastds-offer -->"
CLOSES = "2026-12-31T18:30:00Z"  # end of 31 December 2026 in India (IST)


def box_html():
    cards = "".join(
        f'<a class="fds-card{" fds-card--best" if best else ""}" href="{url}" target="_blank" rel="noopener">'
        f'{"<span class=fds-badge>Best value</span>" if best else ""}'
        f'<span class="fds-name">{name}</span><span class="fds-desc">{desc}</span>'
        f'<span class="fds-price">{price} &rarr;</span></a>'
        for name, desc, price, url, best in OFFERS)
    return (f'{START}<aside class="fds-offer" id="fdsOffer" aria-label="FAST-DS help from a CA">'
            f'<p class="fds-title"><strong>FAST-DS closes 31 December 2026.</strong> Three ways to get it right in time:</p>'
            f'<div class="fds-grid">{cards}</div>'
            f'<p class="fds-note">Booked and paid on Topmate. Not sure which one? '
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
