# -*- coding: utf-8 -*-
"""Batch RB (30 Nov 2026): Income tax for architects and interior designers in India - architectural profession is one of the original
specified professions under old section 44AA(1) (legal, medical, engineering, architectural, accountancy), with others notified by CBDT
(widely published lists include interior decoration, technical consultancy, film artists, company secretaries, IT professionals - full list
not asserted); specified professionals can use presumptive taxation under old section 44ADA at 50% of gross receipts up to 50 lakh, or 75
lakh where cash receipts are within 5%; otherwise books under 44AA, actual expenses (studio rent, staff, software, site visits, consultants)
and tax audit above the receipts limit; TDS on professional fees at 10% under old section 194J by payers required to deduct; individuals
building their own house who pay architects / contractors above the limit deduct under old section 194M (site page); GST at 18% on
architectural and interior design services (site page); declared turnover must match AIS / 26AS and GST; ITR-4 for presumptive, else ITR-3;
advance tax by 15 March for presumptive filers; a November 2026 article notes the list now sits in the Income-tax Act, 2025 and calls it
dated - from Tax Year 2026-27 these provisions continue under new section numbers of the Income-tax Act, 2025.
Demand: sweep ac332 (30 Nov 2026), all 7 markets: 'tax for architects' (0.50); site has GST on architect / interior design services and
TDS 194M pages, but no income tax page for architects. Architects and interior designers need a CA. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - Income Tax Department pages on section 44AA and maintenance of books, notification S.O. 17(E)
(1977) on other professions, BCAJ, Taxguru (including a November 2026 note on the list under the 2025 Act), Angel One and BankBazaar on
44AA; site 44ADA facts from the lawyers and doctors pages). No prices or fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "income-tax-for-architects-interior-designers-india-specified-profession-44ada-50-percent-75-lakh-194j-tds-gst-18-percent-itr-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your professional receipts (with cash share), Form 26AS / "
     "AIS, GST returns, studio and staff expenses, project-wise fee details and last year's ITR. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Income Tax for Architects and Interior Designers in India (2026): Specified Profession, Section 44ADA at 50%, the 75 Lakh Limit, 194J TDS and GST",
    em="a specified profession - presumptive tax, or books if your costs are high.",
    kicker="/ Architects, interior designers, design studios &middot; Income tax &middot; Updated 2026-11-30",
    lead=("<strong>Architecture is a specified profession, so architects can declare 50% of gross receipts as income under section 44ADA when receipts are within 50 lakh - or 75 lakh where cash receipts are within 5% - without detailed books or audit. "
          "Studios with heavy rent, staff and software costs may pay less on actual profit with regular books. "
          "Clients deduct 10% TDS on fees, and GST at 18% applies to design services above the registration threshold.</strong>"),
    sections=[
        ("/ How architects are taxed", "Key rules.",
         table(["Point", "Position"], [
             ["Profession type", "Architectural - an original specified profession (old section 44AA(1))"],
             ["Interior designers", "Interior decoration appears in widely published notified lists - confirm for your work"],
             ["Presumptive option", "50% of gross receipts under old 44ADA - up to 50 lakh, or 75 lakh with cash up to 5%"],
             ["Regular method", "Books, actual expenses, ITR-3; tax audit above the receipts limit"],
             ["TDS on fees", "10% under old 194J by payers required to deduct; house builders may deduct under old 194M"],
             ["GST", "18% on architectural and interior design services"],
             ["From Tax Year 2026-27", "Continues under new section numbers of the Income-tax Act, 2025"]])
         + ul("<strong>Match the numbers:</strong> receipts in the ITR should reconcile with TDS in AIS / 26AS and GST turnover.",
              "<strong>Project billing:</strong> fees billed in stages are income when they accrue under the regular method - track milestone invoices.")),
        ("/ Practical points", "Choose the cheaper legal route.",
         ul("<strong>Compare methods:</strong> run both 44ADA and actual profit every year before choosing.",
            "<strong>Expenses under books:</strong> studio rent, staff, software licences, site travel, consultants and depreciation on equipment.",
            "<strong>Reimbursements:</strong> treat client reimbursements carefully for GST and income - see the GST architect page.",
            "<strong>Advance tax:</strong> presumptive filers pay in one instalment by 15 March; others quarterly.",
            "<strong>Firm or LLP:</strong> partnership firms can use 44ADA; LLPs cannot - consider structure as the practice grows.",
            "<strong>Regime choice:</strong> compare old and new regimes; switching rules are stricter for professional income.")
         + call_box("Architect tax help", ["44ADA vs books comparison",
                                           "ITR-4 / ITR-3 filing",
                                           "TDS and GST reconciliation",
                                           "Studio accounts and depreciation",
                                           "Practice structure review"],
                    "Receipts, AIS, GST returns, expenses, project fees, last ITR.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025; Income Tax Department pages on section 44AA and maintenance of books; CBDT notification S.O. 17(E) (1977) on other professions; BCAJ, Taxguru, Angel One and BankBazaar notes on specified professions; site 44ADA, GST on architect services and TDS 194M pages.")),
    ],
    faqs=[("Can architects use section 44ADA?", "Yes. Architecture is a specified profession, so architects can declare 50% of gross receipts as income within the receipts limit (50 lakh, or 75 lakh where cash receipts are within 5%)."),
          ("Are interior designers covered by 44ADA?", "Interior decoration appears in widely published lists of CBDT-notified professions. Confirm your work fits before using 44ADA."),
          ("What TDS applies to architects' fees?", "10% under old section 194J from payers required to deduct. Individuals building their own house may deduct under old section 194M above the limit."),
          ("Do architects charge GST?", "Yes. Architectural and interior design services are taxed at 18% once registration is required."),
          ("Which ITR should an architect file?", "ITR-4 under the presumptive scheme where eligible, otherwise ITR-3 with books."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with receipts, AIS, GST returns, expenses, project fees and last ITR. Or book a call directly.")],
    related=[("gst-on-architect-interior-design-services-india-18-percent-sac-99832-itc-architect-fees-section-17-5-d-works-contract-export-2026.html", "GST on architect and interior design services"),
             ("tds-on-payment-to-contractor-by-individual-india-section-194m-50-lakh-2-percent-house-construction-architect-form-26qd-16d-no-tan-2026.html", "TDS under 194M on house construction"),
             ("income-tax-for-lawyers-advocates-india-section-44ada-presumptive-50-percent-75-lakh-194j-tds-gst-reverse-charge-itr-4-itr-3-2026.html", "Section 44ADA for professions"),
             ("books-of-accounts-for-sole-proprietorship-india-section-44aa-limits-2-5-lakh-25-lakh-specified-profession-rule-6f-retention-penalty-271a-2026.html", "Books of accounts and specified professions")],
    cta_h="Running an architecture or design practice?", cta_b=C,
    keywords="tax for architects, income tax for architects india, architect 44ada, interior designer income tax, specified profession 44aa architect, 194j tds architect fees, gst on architect services 18 percent, itr for architects, architect presumptive taxation, design studio tax india",
    desc="Income tax for architects and interior designers: architecture is a specified profession; 44ADA at 50% of receipts up to 50 lakh (75 lakh with cash up to 5%); books and audit otherwise; 10% TDS under 194J, 194M for house builders; GST 18%; ITR-4 / ITR-3; firm vs LLP point.",
    howto={"name": "How architects should file income tax", "description": "Total, compare, reconcile, file.", "steps": [
        {"name": "Total receipts", "text": "Project fees for the year, with cash share."},
        {"name": "Compare methods", "text": "44ADA at 50% vs actual profit with books."},
        {"name": "Reconcile", "text": "Match TDS in AIS / 26AS and GST turnover."},
        {"name": "File the right ITR", "text": "ITR-4 for presumptive, ITR-3 otherwise; pay advance tax."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RB complete")
