# -*- coding: utf-8 -*-
"""Batch ZZZW (8 Dec 2026): How an Indian company or LLP fills Form W-8BEN-E for US clients - chapter 3 status, chapter 4 (FATCA) status and the
active NFFE test, the treaty claim, and common mistakes - priority sweep ac401 (8 Dec) found 'w 8ben e chapter 3 status entity type', 'w-8ben-e for
indian company', 'w-8ben-e part i chapter 3 status' in all 7 markets (coverage 0.50); site has W-8BEN (individual) and contractor pages but no
W-8BEN-E walkthrough (user priority: US taxation).
Verified / sourced: IRS Instructions for Form W-8BEN-E (Rev. October 2021) and About Form W-8BEN-E - the form is given by a foreign entity to a US
payer / withholding agent to document foreign status, chapter 3 status (e.g. corporation, partnership) and chapter 4 (FATCA) status, and any treaty
claim; line 4 is chapter 3 status and line 5 chapter 4 status; an Active NFFE checks that box and completes the Active NFFE certification. Active NFFE
test - for the preceding calendar year less than 50% of gross income is passive and less than 50% of assets produce or are held to produce passive
income (Ecovis; Cornell and Case Western university guidance; form text). Part numbers differ between sources - not stated. Validity period and
foreign TIN rules not stated in detail. Indian LLP US classification stated as 'needs checking' only. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "how-to-fill-form-w-8ben-e-for-indian-company-or-llp-2026-chapter-3-status-chapter-4-fatca-active-nffe-50-percent-test-india-us-treaty-claim-us-clients"

P = {
    "w8ben": "what-is-form-w-8ben.html",
    "contractor": "us-company-paying-indian-contractor-w-8ben-no-1099-gst-lut-pe-risk-2026.html",
    "dtaa": "india-us-dtaa-withholding-rates.html",
    "f1042": "form-1042-vs-1042-s-difference-for-us-companies-paying-indian-shareholders-parents-licensors-2026-due-march-15-extensions-e-filing-w-8ben-treaty.html",
    "gst": "gst-on-export-of-services-lut-without-lut-invoice-format-refund-freelancer-startup-2026.html",
    "purpose": "inward-remittance-purpose-codes-list-india-2026-p0802-software-consultancy-p0803-p1005-p1006-p1007-p1301-for-freelancers-and-service-exporters.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the W-8BEN-E your US client sent, your entity type (private limited, "
     "LLP or other), what you are being paid for (services, software licence, royalty, interest) and whether a treaty rate is being claimed. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="How to Fill Form W-8BEN-E for an Indian Company or LLP (2026): Chapter 3 Status, Chapter 4 FATCA Status and the Active NFFE Test, the India-US Treaty Claim, and Common Mistakes with US Clients",
    em="a private limited company is usually a 'corporation' and an operating business is often an 'Active NFFE' - but check before you sign.",
    kicker="/ Indian private limited companies, LLPs and startups invoicing US clients &middot; US taxation &middot; Updated 2026-12-08",
    lead=("<strong>Form W-8BEN-E is the form a non-US entity gives a US client or payer to show that it is foreign, what kind of entity it is for US tax purposes (chapter 3 status, line 4), its FATCA status (chapter 4 status, line 5), and whether it claims a lower rate under a tax treaty. An Indian private limited company normally selects 'corporation' as its chapter 3 status; an Indian LLP needs its US classification checked before choosing. "
          "For chapter 4, an operating Indian business that is not a bank or investment entity often qualifies as an 'Active NFFE' - broadly, less than 50% of its gross income for the preceding year is passive income (such as dividends, interest, rents or royalties) and less than 50% of its assets produce passive income - and then completes the Active NFFE certification. "
          "A treaty claim is made only where US-source income such as royalties, interest or dividends is being paid; payment for services performed in India is generally not US-source income. "
          "CA Durgesh Chavda's team reviews or completes W-8BEN-E forms for Indian companies, aligns them with the India-US treaty and Indian GST and FEMA paperwork, and answers US client questions.</strong>"),
    sections=[
        ("/ The key lines, explained", "Based on the IRS instructions for Form W-8BEN-E.",
         table(["Line / part", "What it asks", "Typical answer for an Indian operating company"], [
             ["Line 1-3", "Legal name, country of incorporation, disregarded entity (if any)", "Name as on certificate of incorporation; India"],
             ["Line 4", "Chapter 3 status", "Corporation (private limited); LLP - check classification first"],
             ["Line 5", "Chapter 4 (FATCA) status", "Often Active NFFE, if the 50% passive income and asset tests are met"],
             ["Address lines", "Permanent residence address", "Registered office in India - not a US or care-of address"],
             ["Treaty claim part", "Treaty country, LOB, article and rate", "Only where US-source income is paid - see the India-US treaty"],
             ["Active NFFE certification", "Confirms the passive income and asset tests", "Check only if both tests are met"]])
         + ul("<strong>Individuals use W-8BEN instead:</strong> see " + L("w8ben", "what is Form W-8BEN") + ".",
              "<strong>Paying an Indian contractor?</strong> The US side is covered in " + L("contractor", "US company paying an Indian contractor") + ".")),
        ("/ Common mistakes and the Indian side", "Small errors cause withholding or payment holds.",
         ul("<strong>Wrong entity type:</strong> choosing 'partnership' for a private limited company, or guessing an LLP's status.",
            "<strong>Unneeded treaty claim:</strong> claiming a treaty rate on services income that is not US-source anyway.",
            "<strong>Royalties and software:</strong> licence or royalty income may be US-source - check " + L("dtaa", "India-US DTAA withholding rates") + " and " + L("f1042", "Form 1042-S") + ".",
            "<strong>Passive-heavy entities:</strong> holding or investment companies may not be Active NFFEs.",
            "<strong>Keep it current:</strong> update the form when ownership, address or activity changes.",
            "<strong>Indian paperwork:</strong> export invoices under " + L("gst", "GST LUT") + " and the right " + L("purpose", "inward remittance purpose code") + ".")
         + call_box("W-8BEN-E help", ["Entity classification check",
                                       "Chapter 4 status and Active NFFE test",
                                       "Treaty claim review",
                                       "US client query handling",
                                       "GST LUT and FEMA alignment"],
                    "Client form, entity type, income type.")
         + sources("IRS - Instructions for Form W-8BEN-E (Rev. October 2021) and About Form W-8BEN-E; Cornell University and Case Western Reserve University W-8BEN-E guidance; Ecovis - Active NFFE vs Passive NFFE classification; India-US income tax treaty; site guides on US clients and cross-border payments.")),
    ],
    faqs=[("What chapter 3 status should an Indian private limited company choose on W-8BEN-E?", "Usually 'corporation'. An Indian LLP should check its US tax classification first rather than guess."),
          ("What is the chapter 4 status for an Indian operating company?", "Often 'Active NFFE' - where less than 50% of its gross income for the preceding year is passive and less than 50% of its assets produce passive income - with the Active NFFE certification completed."),
          ("Do I need to claim the India-US treaty on W-8BEN-E?", "Only if US-source income such as royalties, interest or dividends is paid. Payment for services performed in India is generally not US-source, so a treaty claim is usually unnecessary for it."),
          ("Should a freelancer use W-8BEN or W-8BEN-E?", "An individual uses W-8BEN; a company or LLP uses W-8BEN-E."),
          ("Does W-8BEN-E replace GST or FEMA compliance in India?", "No. It is a US document; Indian export invoices, GST LUT and inward remittance purpose codes are separate."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the form your US client sent and your entity type. Or book a call directly.")],
    related=[(P["w8ben"], "What is Form W-8BEN"),
             (P["contractor"], "US company paying an Indian contractor"),
             (P["dtaa"], "India-US DTAA withholding rates"),
             (P["purpose"], "Inward remittance purpose codes")],
    cta_h="US client asked for a W-8BEN-E?", cta_b=C,
    keywords="w-8ben-e for indian company, how to fill w-8ben-e for indian company, w 8ben e chapter 3 status entity type, w-8ben-e chapter 4 status active nffe, w-8ben-e for indian llp, w-8ben-e private limited company india, w-8ben-e treaty claim india, active nffe meaning, w-8ben-e vs w-8ben, w-8ben-e us client india",
    desc="How an Indian company or LLP fills Form W-8BEN-E for US clients (2026): chapter 3 status (corporation; LLP classification check), chapter 4 FATCA status and the Active NFFE 50% tests, when an India-US treaty claim is needed, and common mistakes.",
    howto={"name": "How to fill Form W-8BEN-E for an Indian company", "description": "Identify, classify, certify, check.", "steps": [
        {"name": "Identify", "text": "Enter the legal name, India as country of incorporation and the registered office address."},
        {"name": "Classify", "text": "Choose chapter 3 status (usually corporation for a private limited company) and chapter 4 status."},
        {"name": "Certify", "text": "If Active NFFE, confirm the 50% passive income and asset tests and complete that certification."},
        {"name": "Check", "text": "Add a treaty claim only for US-source income, then sign and keep a copy."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZW complete")
