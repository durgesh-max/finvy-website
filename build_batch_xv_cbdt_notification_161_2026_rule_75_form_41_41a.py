# -*- coding: utf-8 -*-
"""Batch XV (4 Dec 2026): CBDT Notification 161/2026 dated 4 December 2026 - Income-tax (Eleventh Amendment) Rules 2026 substituting rule 75
(documents a non-resident must furnish to claim DTAA relief under section 159 of the Income-tax Act 2025), substituting Form 41 and introducing
Form 41A. Verified from 2+ sources: TaxGuru (two articles); A2Z Taxcorp (two articles); BW Businessworld; Particle; NationPress. Form 41A for
income from transfer of investments made before 1 April 2017, with TRC and proof of the investment date; Form 41 for investments on or after
1 April 2017 and other income (A2Z; BW Businessworld; NationPress); for Form 41A cases the assessing officer is to accept residence once the
certified statements and TRC are furnished, with further inquiry limited to suspected tax avoidance or treaty conditions and requiring written
reasons and Commissioner / Principal Commissioner approval (BW Businessworld; A2Z) - attributed; a separate notification applies the rule 75
approach to pending assessments under the 1961 Act for AY 2026-27 and earlier (A2Z) - attributed. G.S.R. numbers differ across summaries -
NOT stated. Commentary that a TRC alone may not suffice where substance is questioned (TaxGuru) - attributed. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 4 December 2026."
SLUG = "cbdt-notification-161-2026-rule-75-substituted-form-41-new-form-41a-dtaa-benefit-non-residents-pre-april-2017-investments-trc"

P = {
    "f10f": "how-to-file-form-10f-electronic-india-nri-no-pan-step-by-step.html",
    "s393": "income-tax-act-2025-section-195-now-393-what-changed-nri-foreign.html",
    "mli": "mli-principal-purpose-test-india-tax-treaty-ppt-cbdt-circular-1-2025-grandfathering-mauritius-singapore-treaty-benefits-2026.html",
    "mau": "india-mauritius-tax-treaty-dtaa.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your country of residence, the Indian income or investment, "
     "the investment date, your TRC and any notice or pending assessment. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="CBDT Notification 161/2026: Rule 75 Replaced, Form 41 Substituted and New Form 41A for Treaty Claims by Non-Residents - Pre-April 2017 Investments",
    em="a new documentation route for treaty benefits - and more certainty for older investments.",
    kicker="/ Non-residents, NRIs, foreign investors and funds, foreign companies &middot; DTAA relief &middot; Updated 2026-12-04",
    lead=("<strong>CBDT Notification 161/2026 dated 4 December 2026 - the Income-tax (Eleventh Amendment) Rules 2026 - substitutes rule 75, which lists the documents a non-resident must furnish to claim tax treaty relief under section 159 of the Income-tax Act 2025. "
          "It replaces Form 41 (the successor to Form 10F) and introduces Form 41A. As reported, Form 41A covers income from transferring investments made before 1 April 2017, filed with a tax residency certificate and proof of the investment date, while Form 41 covers later investments and other income. "
          "Reports say that in Form 41A cases the assessing officer must accept residence once the documents are furnished, and can look further only for suspected tax avoidance or treaty conditions, with written reasons and senior approval. "
          "A separate notification is reported to apply the same approach to pending assessments under the 1961 Act.</strong>"),
    sections=[
        ("/ The change at a glance", "What the notification does.",
         table(["Point", "Position"], [
             ["Notification", "161/2026, 4 December 2026 - Income-tax (Eleventh Amendment) Rules 2026"],
             ["Rule", "Rule 75 substituted - documents for DTAA relief under section 159"],
             ["Form 41", "Substituted - investments on or after 1 April 2017 and other income, as reported"],
             ["Form 41A", "New - income from transfer of investments made before 1 April 2017, as reported"],
             ["With Form 41A", "Tax residency certificate and proof of the investment date"],
             ["Officer's role", "Accept residence once documents are furnished; further inquiry only on stated grounds with senior approval, as reported"],
             ["Pending older cases", "Same approach applied to pending 1961 Act assessments, as reported"]])
         + ul("<strong>Filing the form:</strong> see " + L("f10f", "Form 10F (now Form 41) online, with or without PAN") + ".",
              "<strong>Withholding on payments:</strong> see " + L("s393", "old section 195, now section 393") + ".",
              "<strong>Treaty anti-abuse rules:</strong> see " + L("mli", "MLI principal purpose test and grandfathering") + ".")),
        ("/ What non-residents and their Indian payers should do", "Practical points.",
         ul("<strong>Sort investments by date:</strong> separate holdings acquired before and after 1 April 2017.",
            "<strong>Collect proof of date:</strong> contract notes, share certificates, FC-GPR / FC-TRS filings or bank records.",
            "<strong>Refresh the TRC:</strong> make sure it covers the relevant period.",
            "<strong>Use the right form:</strong> Form 41A for pre-April 2017 investment exits, Form 41 for the rest.",
            "<strong>Expect substance questions:</strong> commentary notes a TRC alone may not settle every case where substance is doubted.",
            "<strong>Mauritius and Singapore structures:</strong> see " + L("mau", "the India-Mauritius tax treaty") + ".")
         + call_box("treaty claims", ["Form 41 / Form 41A preparation",
                                      "TRC and investment-date evidence",
                                      "Withholding and lower deduction certificates",
                                      "Responses in pending assessments",
                                      "Treaty eligibility review"],
                    "Country, income, investment date, TRC.")
         + sources("Income-tax Act 2025 section 159; Income-tax Rules 2026 rule 75 as substituted by CBDT Notification 161/2026 (4 December 2026); Forms 41 and 41A; TaxGuru, A2Z Taxcorp, BW Businessworld, NationPress, Particle.")),
    ],
    faqs=[("What did CBDT Notification 161/2026 change?", "It substituted rule 75 of the Income-tax Rules 2026 on documents for treaty relief, replaced Form 41 and introduced Form 41A, from 4 December 2026."),
          ("When is Form 41A used?", "As reported, for income from transferring investments made before 1 April 2017, with a TRC and proof of the investment date."),
          ("When is Form 41 used?", "For investments made on or after 1 April 2017 and other income, as reported."),
          ("Can the tax officer still question residence?", "Reports say that in Form 41A cases residence is to be accepted once documents are furnished; further inquiry needs grounds such as suspected tax avoidance, written reasons and senior approval."),
          ("Does it affect pending older assessments?", "A separate notification is reported to apply the same approach to pending assessments under the 1961 Act for AY 2026-27 and earlier."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your income, investment date and TRC. Or book a call directly.")],
    related=[(P["f10f"], "Form 10F / Form 41 online"),
             (P["s393"], "Section 195 now section 393"),
             (P["mli"], "MLI principal purpose test"),
             (P["mau"], "India-Mauritius tax treaty")],
    cta_h="Claiming treaty benefits on Indian income or an exit?", cta_b=C,
    keywords="cbdt notification 161/2026, rule 75 income tax rules 2026, form 41a, form 41 dtaa, income-tax eleventh amendment rules 2026, dtaa benefit non resident 2026, pre april 2017 investments treaty, trc form 41a, section 159 income tax act 2025, form 10f replaced form 41",
    desc="CBDT Notification 161/2026 (4 December 2026) substitutes rule 75 on documents for treaty relief under section 159, replaces Form 41 and introduces Form 41A - reported for income from transfer of investments made before 1 April 2017 with TRC and proof of date; Form 41 for later investments and other income.",
    howto={"name": "How to claim treaty relief under the new rule 75", "description": "Sort, collect, file, respond.", "steps": [
        {"name": "Sort", "text": "Split investments by acquisition date around 1 April 2017."},
        {"name": "Collect", "text": "Gather the TRC and proof of the investment date."},
        {"name": "File", "text": "File Form 41A or Form 41 as applicable."},
        {"name": "Respond", "text": "Answer any reasoned inquiry with supporting evidence."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XV complete")
