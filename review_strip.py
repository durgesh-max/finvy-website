"""Client review strip - SWITCHED OFF (12 Dec 2026) for ICAI compliance.

ICAI Code of Ethics, 2026, Volume I, Chapter 3 (Council Guidelines for Advertisement), clause 3.1.3E:
a write-up, which includes a website, "should not contain testimonials or endorsements concerning
Member(s) or the fees charged". So no client quotes, star ratings or review counts on this site.
With ENABLED = False, add_reviews() leaves only the empty marker pair
<!-- bqp-reviews --><!-- /bqp-reviews --> after the first booking buttons. fastds_offer.py anchors on it.
Do not switch it back on unless ICAI's guidelines change.

Original purpose: client review strip shown under the first 'Book a call' buttons on every page.

The quotes are genuine Topmate testimonials (topmate.io/cadurgesh_chavda), shown with the
client's first name and last initial. Run `python3 review_strip.py` after any rebuild: it is
idempotent (it replaces an existing strip rather than adding a second one), and build_lib /
build_v2_pages call add_reviews() for every page they write.

When the rating or count changes on Topmate, update RATING / RATINGS / TESTIMONIALS below
and re-run this script. Also update the rating line in the homepage hero (index.html, class "hero-rating").
"""
import glob
import os
import re
import zlib

RATING, RATINGS, TESTIMONIALS = "4.9", 15, 14
TOPMATE = "https://topmate.io/cadurgesh_chavda"

Q = {
    # Clients' own words, verbatim apart from spacing after full stops; "&hellip;" marks a cut.
    "jayesh": ("Durgesh sir &hellip; understood my situation. He is very calm and friendly. He cleared most of my "
               "queries &hellip; He then shared a clear plan of execution with prices and timeline.", "Jayesh L.", "Nov 2026"),
    "shivam": ("Clear, practical, no fluff. Durgesh answered my US company + FEMA/ODI questions in 15 "
               "minutes and told me exactly what to do next. Highly recommend.", "Shivam S.", "Nov 2026"),
    "vinayaka": ("Durgesh was punctual, on point and knowledgable about the subject matter. Would recommend him "
                 "for NRI Taxation/Startup's any day.", "Vinayaka T.", "Nov 2026"),
    "jashi": ("Durgesh was prepared in advance for all the possible scenarios regarding our business "
              "model. i got answers to all my queries in detail. I highly recommend him.", "Jashi", "Dec 2026"),
    "annesha": ("Rather a helpful and resourceful call. Mr. Durgesh had prepared for my case in advance &hellip;",
                "Annesha G.", "Nov 2026"),
    "client": ("Durgesh is very knowledgeable, listens to all your questions patiently and provides clear guidance "
               "on available options based on your case.", "Topmate client", "Nov 2026"),
}

NRI = re.compile(r"nri|rnor|returning|non-resident|oci|lrs|remittance|dtaa|repatriat|send-money|gift|fast-ds|schedule-fa")
CROSS = re.compile(r"(^|-)(us|usa|llc|delaware|c-corp|corp|5472|1120|irs|ein|fbar|fatca|odi|fema|fdi|flip|wyoming|"
                   r"w-8ben|stripe|doola|firstbase|uk|singapore|uae|dubai|incorporat|foreign|overseas|cross-border|"
                   r"transfer-pricing|startup|founder|fund|esop|ipo|investor|gift-city|ifsc)(-|\.|$)")

START, END = "<!-- bqp-reviews -->", "<!-- /bqp-reviews -->"
ENABLED = False  # ICAI clause 3.1.3E: no testimonials or endorsements on a CA's website


def pick(slug):
    if NRI.search(slug):
        return ["vinayaka", "jayesh"]
    if CROSS.search(slug):
        return ["shivam", "jashi"]
    return [["jayesh", "annesha"], ["jashi", "client"]][zlib.crc32(slug.encode()) % 2]


def strip_html(slug):
    figs = "".join(
        f'<figure class="bqp-review"><blockquote>&ldquo;{Q[k][0]}&rdquo;</blockquote>'
        f'<figcaption>{Q[k][1]} &middot; {Q[k][2]} &middot; Topmate</figcaption></figure>'
        for k in pick(slug))
    return (f'{START}<aside class="bqp-reviews" aria-label="Client reviews">'
            f'<p class="bqp-reviews__top"><span class="bqp-reviews__stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span>'
            f'<strong>{RATING}/5</strong> from {RATINGS} client ratings</p>'
            f'<div class="bqp-reviews__list">{figs}</div>'
            f'<a class="bqp-reviews__all" href="{TOPMATE}" target="_blank" rel="noopener">'
            f'Read all {TESTIMONIALS} reviews on Topmate &rarr;</a></aside>{END}')


# Where the first booking buttons end: the guide-page hero button row, or the service-page hero CTA paragraph.
ANCHORS = [
    re.compile(r'(<div class="cta-row">\s*<a href="(?:https://topmate\.io/cadurgesh_chavda|https://wa\.me/917801887130)[^"]*" class="primary".*?</div>)', re.S),
    re.compile(r'(<p class="svc-hero-cta"[^>]*>.*?</p>)', re.S),
    re.compile(r'(<p class="lead-cta"[^>]*>.*?</p>)', re.S),            # calculators and tools
    re.compile(r'(<div class="reach-row">.*?</div>)', re.S),             # founder page
    re.compile(r'(<section id="about" class="section">\s*<div class="card">.*?<div class="card-body">.*?</div>)', re.S),  # homepage
]
EXISTING = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)


def add_reviews(html, slug):
    """Return html with exactly one review strip after the first booking buttons (unchanged if no anchor)."""
    html = EXISTING.sub("", html)
    if 'name="robots" content="noindex' in html or 'http-equiv="refresh"' in html:
        return html
    for rx in ANCHORS:
        m = rx.search(html)
        if m:
            return html[:m.end()] + (strip_html(slug) if ENABLED else START + END) + html[m.end():]
    return html


if __name__ == "__main__":
    root = os.path.dirname(os.path.abspath(__file__))
    added = skipped = 0
    for path in sorted(glob.glob(os.path.join(root, "*.html"))):
        slug = os.path.basename(path)[:-5]
        with open(path, encoding="utf-8", newline="") as f:
            old = f.read()
        new = add_reviews(old, slug)
        if START in new:
            added += 1
        else:
            skipped += 1
        if new != old:
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(new)
    print(f"review markers on {added} pages (strip {'ON' if ENABLED else 'OFF - ICAI 3.1.3E'}); {skipped} pages have no matching booking block")
