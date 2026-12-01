# -*- coding: utf-8 -*-
"""Batch UC (1 Dec 2026): Form 173A and rule 281A - claiming the government securities exemptions under Schedule IV, serial numbers 13D and
13E, of the Income-tax Act, 2025. Verified from 2+ sources (Income Tax Department Notification No. 137/2026 PDF; StaffNews; Taxscan; StudyCafe;
corplawupdates; TeamLease RegTech; a2ztaxcorp notification PDF): the Income-tax (Seventh Amendment) Rules, 2026 - Notification No. 137/2026,
G.S.R. 901(E), dated 19 October 2026 - insert rule 281A and Form 173A; an assessee claiming exemption under serial numbers 13D or 13E of the
Table in Schedule IV must furnish Form 173A with the prescribed particulars; sources describe 13D as interest on government securities and 13E
as capital gains on their transfer; Form 173A has Part A (basic information) and Part B (details of the securities and exempt income, including
ISIN, type and tenor). Who qualifies for the exemption itself and the Form 173A time limit are not asserted (not in the sources reviewed).
Caution: a separate Notification No. 50/2026 also carries the title Seventh Amendment Rules (ITR-7). No fees; no amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "form-173a-rule-281a-government-securities-exemption-schedule-iv-13d-13e-income-tax-act-2025-notification-137-2026"

P = {
    "bonds": "can-nri-invest-in-bonds-india-government-securities-rbi-retail-direct-ncd-tax-free-bonds-2026.html",
    "nriinv": "nri-investment-options-in-india-2026-schemes-nre-fd-fcnr-mutual-funds-shares-nps-bonds-gift-city-tax-repatriation.html",
    "forms": "old-vs-new-income-tax-form-numbers-2026-15ca-145-15cb-146-10f-41.html",
    "ita": "income-tax-act-2025-guides-hub-what-changed-old-vs-new-sections-tds-393-itr-u-263-faceless-273-appeals-356-357-362-interest-423-2026.html",
    "cg": "capital-gains-tax-hub-india-2026-ltcg-12-5-percent-stcg-property-section-54-now-82-54ec-now-85-mutual-funds-losses-nri.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your holdings of government securities, interest and sale "
     "details for the year, and your residential status. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Form 173A and Rule 281A (2026): Claiming the Government Securities Exemptions under Schedule IV (13D and 13E) of the Income-tax Act 2025",
    em="the exemption now comes with a form - no Form 173A, no clean claim.",
    kicker="/ Investors in government securities, including non-residents &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>The CBDT's Income-tax (Seventh Amendment) Rules, 2026 - Notification No. 137/2026 dated 19 October 2026 - added rule 281A and a new Form 173A. "
          "Anyone claiming the exemptions in serial numbers 13D or 13E of Schedule IV of the Income-tax Act, 2025 - described by sources as interest on government securities and capital gains on their transfer - must furnish Form 173A with details of the securities and the exempt income.</strong>"),
    sections=[
        ("/ The rule at a glance", "What changed.",
         table(["Point", "Position (as reported)"], [
             ["Notification", "No. 137/2026, G.S.R. 901(E), 19 October 2026"],
             ["Title", "Income-tax (Seventh Amendment) Rules, 2026"],
             ["New rule", "Rule 281A, Income-tax Rules 2026"],
             ["New form", "Form 173A"],
             ["Who files", "Anyone claiming exemption under Schedule IV serial numbers 13D or 13E"],
             ["13D / 13E", "Interest on government securities / capital gains on their transfer (as described)"],
             ["Form content", "Part A basic information; Part B securities and exempt income (ISIN, type, tenor)"]])
         + ul("<strong>Eligibility:</strong> the exemption applies only to the persons and securities the Act specifies - check the Schedule IV conditions before claiming.",
              "<strong>Same title, different notification:</strong> Notification No. 50/2026 (ITR-7) also uses the Seventh Amendment title - do not mix them up.",
              "<strong>Other new forms:</strong> see the " + L("forms", "old vs new form numbers") + ".")),
        ("/ Getting the claim right", "Practical steps.",
         ul("<strong>List the securities:</strong> ISIN, type and tenor for every holding.",
            "<strong>Track income:</strong> interest received and gains on transfer during the year.",
            "<strong>Check eligibility:</strong> confirm the Schedule IV conditions apply to you.",
            "<strong>File Form 173A:</strong> with the prescribed particulars, alongside your return.",
            "<strong>NRIs and foreign investors:</strong> see " + L("bonds", "NRI investment in bonds") + ".",
            "<strong>Capital gains generally:</strong> see the " + L("cg", "capital gains hub") + ".")
         + call_box("government securities exemptions", ["Eligibility review",
                                                         "Form 173A preparation",
                                                         "Interest and gains computation",
                                                         "Return filing",
                                                         "NRI investment planning"],
                    "Holdings, interest and sale details, residential status.")
         + sources("Income-tax Act, 2025 Schedule IV serial numbers 13D and 13E; Income-tax Rules, 2026 rule 281A and Form 173A; Notification No. 137/2026 (G.S.R. 901(E)) dated 19 October 2026; StaffNews, Taxscan, StudyCafe, corplawupdates, TeamLease RegTech.")),
    ],
    faqs=[("What is Form 173A?", "The form required by rule 281A for claiming the exemptions under Schedule IV serial numbers 13D or 13E of the Income-tax Act, 2025."),
          ("Which notification introduced Form 173A?", "Notification No. 137/2026 (G.S.R. 901(E)) dated 19 October 2026 - the Income-tax (Seventh Amendment) Rules, 2026."),
          ("What do serial numbers 13D and 13E cover?", "Sources describe them as interest on government securities and capital gains on their transfer."),
          ("What details does Form 173A ask for?", "Basic information, and details of the securities and exempt income such as ISIN, type and tenor."),
          ("Does everyone holding government securities get the exemption?", "No - it applies only to the persons and securities specified in the Act; check the conditions."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your holdings and income details. Or book a call directly.")],
    related=[(P["bonds"], "Can NRIs invest in Indian bonds?"),
             (P["nriinv"], "NRI investment options in India"),
             (P["forms"], "Old vs new income tax form numbers"),
             (P["ita"], "Income-tax Act 2025 guides hub")],
    cta_h="Claiming the government securities exemption?", cta_b=C,
    keywords="form 173a, rule 281a, government securities exemption income tax act 2025, schedule iv 13d 13e, notification 137/2026, income-tax seventh amendment rules 2026, g-sec interest exemption, government securities capital gains exemption, cbdt new form 2026, form 173a filing",
    desc="Form 173A and rule 281A: Notification 137/2026 (19 October 2026) requires anyone claiming the Schedule IV 13D / 13E exemptions (interest on and gains from government securities, as described) under the Income-tax Act 2025 to furnish Form 173A with security and income details.",
    howto={"name": "How to claim the government securities exemption", "description": "Check, list, compute, file.", "steps": [
        {"name": "Check eligibility", "text": "Schedule IV 13D / 13E conditions."},
        {"name": "List holdings", "text": "ISIN, type and tenor of each security."},
        {"name": "Compute income", "text": "Exempt interest and gains for the year."},
        {"name": "File Form 173A", "text": "With the prescribed particulars."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UC complete")
