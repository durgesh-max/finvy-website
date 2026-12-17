"""Rebuild the deadline desk and the existing GST credit guide."""
from build_return_deadlines import DESK, desk
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources, contact
from build_lib import page, write_page

A.UPDATED = "Last updated: 21 November 2026."

ITC = "gst-itc-last-date-30-november-2026-fy-2025-26-section-16-4-claim-before-cutoff"

PAGES = []

desk()

C_ITC = contact("your GSTIN, filing frequency (monthly or quarterly), and whether GSTR-2B and your books are reconciled for FY 2025-26")
PAGES.append(dict(
    slug=ITC,
    title="GST Input Tax Credit Last Date for FY 2025-26: 30 November 2026 Under Section 16(4) - What to Claim, Reconcile and Fix Before the Cut-Off",
    em="credit not claimed by then is lost.",
    kicker="/ GST &middot; Input tax credit &middot; Deadline &middot; Updated 2026-11-19",
    lead=("Input tax credit on purchases relating to <strong>FY 2025-26</strong> must be claimed by <strong>30 November 2026</strong>, or by the date you file the FY 2025-26 annual return (GSTR-9) if that is earlier. This is the rule in <strong>section 16(4) of the CGST Act</strong>, and credit not claimed by then is <strong>lost permanently</strong>. "
          "For monthly filers, the practical vehicle is the <strong>October 2026 GSTR-3B</strong>, due on 20 November and acceptable for this purpose if filed by 30 November. Before filing, reconcile your purchase register with <strong>GSTR-2B</strong>, chase suppliers who have not filed GSTR-1, and claim missed credits and credit notes. Reverse credit on invoices unpaid beyond 180 days. "
          "Filing GSTR-9 early closes the window early, so finish the credit review first."),
    sections=[
        ("/ The cut-off in practice", "What to do in the next ten days.",
         table(["Step", "What to check", "Why it matters"], [
             ["Reconcile with GSTR-2B", "Purchase register vs GSTR-2B for April 2025 to March 2026", "Only credits reflected in GSTR-2B can generally be claimed"],
             ["Chase suppliers", "Invoices missing from GSTR-2B because suppliers did not file GSTR-1", "If they file before your return, the credit can still flow"],
             ["Claim missed credits", "Invoices received late, debit notes, import IGST (ICEGATE)", "Last chance for FY 2025-26"],
             ["Reverse where required", "Unpaid invoices beyond 180 days, blocked credits, exempt use", "Avoid interest and notices"],
             ["File the right return", "October GSTR-3B (monthly) by 30 November; quarterly filers check which return carries the credit", "Credit claimed after 30 November is invalid"],
             ["Then GSTR-9", "Annual return for FY 2025-26 by 31 December 2026", "Filing it earlier ends the credit window earlier"]])
         + call_box("GST input tax credit before 30 November", ["A quick reconciliation of your FY 2025-26 credit against GSTR-2B",
                                                                 "Which missed credits can still be claimed and in which return",
                                                                 "Reversals that avoid notices later",
                                                                 "GSTR-9 and GSTR-9C preparation for 31 December",
                                                                 "Exporters: refunds of unutilised credit"],
                    "your GSTIN, purchase register and GSTR-2B downloads for FY 2025-26.")),
        ("/ Questions businesses ask", "Common edge cases.",
         ul("<strong>Credit notes and debit notes:</strong> the 30 November limit also applies to debit notes relating to FY 2025-26; check the date on the debit note under current rules.",
            "<strong>Import IGST:</strong> claim credit on bills of entry for FY 2025-26 before the cut-off; reconcile with ICEGATE data.",
            "<strong>Quarterly (QRMP) filers:</strong> the return that can carry FY 2025-26 credit must be filed by 30 November 2026; confirm the filing route before the date.",
            "<strong>Suppliers who never filed:</strong> credit generally cannot be claimed; pursue the supplier for tax and keep evidence of payment.",
            "<strong>After the cut-off:</strong> credit cannot be claimed in GSTR-9 itself; the annual return only reports what was claimed.")
         + '<p>Related: <a href="' + DESK + '.html">deadline desk to 31 January 2027</a> &middot; <a href="gstr-9-fy-2024-25-december-2026-last-mile-checklist.html">GSTR-9 for FY 2025-26</a> &middot; <a href="gstr-9-pre-filing-audit-checklist-december-2026.html">GSTR-9 pre-filing checklist</a> &middot; <a href="gst-changes-from-1-november-2026-57th-gst-council-cbic-circulars.html">GST changes from 1 November 2026</a>.</p>'
         + sources("CGST Act, 2017, section 16(2) and 16(4) (as amended by the Finance Act, 2022) and rule 36(4)/37 of the CGST Rules; GSTN advisories on GSTR-9/9C for FY 2025-26 (portal opened 8 October 2026). Reports checked 19 November 2026: Taxscan, CAclubindia. General information; confirm your filing route before the date.")),
    ],
    faqs=[("What is the last date to claim ITC for FY 2025-26?", "30 November 2026, or the date of filing the FY 2025-26 annual return if earlier, under section 16(4) of the CGST Act."),
          ("In which return should FY 2025-26 ITC be claimed?", "For monthly filers, usually the October 2026 GSTR-3B, due 20 November and accepted for this purpose if filed by 30 November 2026."),
          ("Can missed ITC be claimed in GSTR-9?", "No. GSTR-9 only reports credit already claimed in returns; credit not claimed by the cut-off is lost."),
          ("Does filing GSTR-9 early affect the ITC deadline?", "Yes. The window closes on the earlier of 30 November and the date the annual return is filed, so finish the credit review before filing GSTR-9."),
          ("What if my supplier has not filed GSTR-1?", "The credit generally will not appear in GSTR-2B and cannot be claimed; follow up with the supplier before the cut-off."),
          ("Can BQP review our ITC before 30 November?", "Yes. " + C_ITC)],
    related=[(DESK + ".html", "Deadline desk to 31 January 2027"), ("gstr-9-fy-2024-25-december-2026-last-mile-checklist.html", "GSTR-9 for FY 2025-26"),
             ("gstr-9-pre-filing-audit-checklist-december-2026.html", "GSTR-9 pre-filing checklist")],
    cta_h="Worried about losing GST credit?", cta_b=C_ITC,
    keywords="GST ITC last date FY 2025-26, ITC claim deadline 30 November 2026, section 16(4) time limit, last date to claim input tax credit 2026, GSTR-2B reconciliation November 2026, October GSTR-3B ITC FY 2025-26",
    desc="GST input tax credit for FY 2025-26 must be claimed by 30 November 2026 (or GSTR-9 filing if earlier) under section 16(4): reconcile with GSTR-2B, chase suppliers, claim missed credits in the October GSTR-3B, reverse where needed, then file GSTR-9 by 31 December.",
    howto={"name": "How to secure FY 2025-26 input tax credit before 30 November 2026", "description": "Last-mile steps.", "steps": [
        {"name": "Reconcile", "text": "Purchase register vs GSTR-2B for FY 2025-26."},
        {"name": "Chase suppliers", "text": "Get missing GSTR-1 filings before your return."},
        {"name": "Claim and reverse", "text": "Claim missed credits; reverse unpaid or blocked credits."},
        {"name": "File by 30 November", "text": "October GSTR-3B (monthly) or the applicable return."},
        {"name": "File GSTR-9 after", "text": "Annual return by 31 December 2026."}]}))

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch DQ complete:", len(PAGES))
