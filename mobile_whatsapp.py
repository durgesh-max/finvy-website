"""Phone-only WhatsApp button in the hero of service pages and calculators.

Guide pages already have a WhatsApp button in their hero row; bqp.css moves it first and makes it
the main (green) button on phones. Service pages (<p class="svc-hero-cta">) and calculators
(<p class="lead-cta">) only had "Book a call", so this script adds a WhatsApp link before it.
The link is hidden on computers (class "hero-wa") and shown as the main button on phones.
bqp-track.js fills in a WhatsApp opener naming the page topic when it is clicked.
Idempotent: pages that already have the link are left alone.
"""
import glob
import os
import re

LINK = ('<a href="https://wa.me/917801887130" class="hero-wa" target="_blank" rel="noopener">'
        'WhatsApp CA Durgesh</a>')
HERO = re.compile(r'(<p class="(?:svc-hero-cta|lead-cta)"[^>]*>)(?!<a href="https://wa\.me)')


def add_whatsapp(html):
    if 'class="hero-wa"' in html:
        return html
    return HERO.sub(lambda m: m.group(1) + LINK, html, count=1)


if __name__ == "__main__":
    root = os.path.dirname(os.path.abspath(__file__))
    n = 0
    for path in sorted(glob.glob(os.path.join(root, "*.html"))):
        with open(path, encoding="utf-8", newline="") as f:
            old = f.read()
        new = add_whatsapp(old)
        if new != old:
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(new)
        n += 'class="hero-wa"' in new
    print(f"phone WhatsApp button in the hero of {n} service and calculator pages")
