"""Remove self-praising superlatives ("best CA", "top IPO advisor"...) from pages - ICAI compliance.

ICAI Code of Ethics, 2026, Vol I, Ch 3 (Council Guidelines for Advertisement), clause 3.1.3B: no
exaggerated claims; 3.1.3C: no unsubstantiated comparisons. ICAI's website advisory of 14 Oct 2020
names "best", "top" and "leading" firm as prohibited. Source: https://resource.cdn.icai.org/93219cg_advt2008.pdf

Only superlatives placed directly before an adviser noun (CA, CA firm, chartered accountant, startup /
IPO / M&A / tax advisor, consultant) are changed; "best way", "best structure", "top-up tax" etc. are
factual and stay. URLs (slugs such as best-ca-...) are not touched, so no link breaks.

build_lib.write_page and build_v2_pages call clean() for every page they write. Run
`python3 compliance_wording.py` to apply it to all pages plus llms.txt / llms-full.txt (idempotent).
"""
import glob
import os
import re

# Pages that explain advertising rules and quote the banned words on purpose.
SKIP = ("seo-for-chartered-accountants", "seo-aeo-geo-for-financial-advisors", "geo-generative-engine-optimization-for-law-firms",
        "generative-engine-optimization-geo-for-professional")

N = (r"(?:CA firms?|CAs|CA|chartered accountants?|startup advisors?|IPO advisors?|M&(?:amp;)?A advisors?|"
     r"NRI tax CA|tax advisors?|tax consultants?|advisors?|consultants?)")
SUP = r"(?:best|top|top-rated)"


def _an(noun):
    return "an" if re.match(r"(?i)(ipo|m&|nri)", noun) else "a"


ACRONYM = re.compile(r"^(Ca|Cas|Ipo|M&a|M&amp;a|Nri)\b")
FIXED = {"Ca": "CA", "Cas": "CAs", "Ipo": "IPO", "M&a": "M&A", "M&amp;a": "M&amp;A", "Nri": "NRI"}


def _case(src, out):
    """Give `out` the first-letter case of `src` (keeping CA / IPO / M&A / NRI in capitals)."""
    out = out[:1].upper() + out[1:] if src[:1].isupper() else out[:1].lower() + out[1:]
    out = ACRONYM.sub(lambda m: FIXED[m.group(1)], out)
    return re.sub(r"^(ca|cas|ipo|nri)\b", lambda m: m.group(1), out)


RULES = [
    # "Who is the best CA for X?" -> "Which CA can I consult for X?"
    (re.compile(r"\bWho is the " + SUP + r" (" + N + r")\b", re.I),
     lambda m: _case(m.group(0), "Which " + m.group(1) + " can I consult")),
    # "Which CA is best for X" -> "How to choose a CA for X"
    (re.compile(r"\bWhich (" + N + r") (is|Is) (?:the )?(best|Best) for\b"),
     lambda m: _case(m.group(0), ("How to Choose " if m.group(3) == "Best" else "How to choose ") + _an(m.group(1)) + " " + m.group(1) + " for")),
    # "Looking for (a) top/best X" -> "Looking for a/an X"
    (re.compile(r"\b(Looking|looking) for (?:an? )?" + SUP + r" (" + N + r")\b", re.I),
     lambda m: m.group(1) + " for " + _an(m.group(2)) + " " + m.group(2)),
    # "the best <em>X</em>" -> "the right <em>X</em>" (superlative split from the noun by a tag)
    (re.compile(r"\b(the|The) " + SUP + r" ((?:<[a-z]+>)+)(" + N + r")\b", re.I),
     lambda m: m.group(1) + " right " + m.group(2) + m.group(3)),
    # "the best X" -> "the right X"
    (re.compile(r"\b(the|The) " + SUP + r" (" + N + r")\b", re.I),
     lambda m: m.group(1) + " right " + m.group(2)),
    # any other "Best X" / "best X" / "top X": drop the superlative
    (re.compile(r"\b(" + SUP + r") (" + N + r")\b", re.I),
     lambda m: _case(m.group(1), m.group(2)) if m.group(2)[:1].islower() else m.group(2)),
]

PROTECT = re.compile(r"<!-- bqp-reviews -->.*?<!-- /bqp-reviews -->|<style[^>]*>.*?</style>|\b(?:href|src)=\"[^\"]*\"", re.S)


def clean_text(text):
    for rx, fn in RULES:
        text = rx.sub(fn, text)
    return text


def clean(html, slug=""):
    if slug.startswith(SKIP):
        return html
    out, last = [], 0
    for m in PROTECT.finditer(html):
        out.append(clean_text(html[last:m.start()]))
        out.append(m.group(0))
        last = m.end()
    out.append(clean_text(html[last:]))
    return "".join(out)


if __name__ == "__main__":
    root = os.path.dirname(os.path.abspath(__file__))
    changed = 0
    for path in sorted(glob.glob(os.path.join(root, "*.html"))) + [os.path.join(root, "llms.txt"), os.path.join(root, "llms-full.txt")]:
        slug = os.path.basename(path).rsplit(".", 1)[0]
        with open(path, encoding="utf-8", newline="") as f:
            old = f.read()
        if path.endswith(".txt"):
            # llms files list every page, so protect the rule-explainer entries line by line
            new = "\n".join(l if any(s in l for s in SKIP) else clean_text(l) for l in old.split("\n"))
        else:
            new = clean(old, slug)
        if new != old:
            changed += 1
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(new)
    print(f"superlatives removed on {changed} files")
