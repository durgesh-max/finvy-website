# -*- coding: utf-8 -*-
"""Batch UL (1 Dec 2026): Bank account attached / frozen by the income tax department - garnishee notice under old section 226(3), now
section 416 of the Income-tax Act, 2025. Verified from 2+ sources: other modes of recovery / garnishee - section 416 of the 2025 Act
corresponds to section 226 of the 1961 Act (Income Tax Department section 416 pages; comparison table via taxguru; TaxTMI commentary:
change in cross-reference, no substantive change); 1961 Act provisions remain relevant for demands from earlier proceedings; copy of a bank
attachment notice to be forwarded to the assessee (TaxTMI case note on 226(3)(iii)); High Court orders: attachments released / quashed on
payment of 20% of disputed demand where an appeal is pending, and stay applications cannot be rejected without reasons (Delhi HC 2025;
Bombay, Madras HC digests on itatonline); arrest power removed by Finance Act 2026 but garnishee proceedings continue (LiveLaw; TaxTMI).
Sub-section numbering under section 416 NOT stated. Not legal advice; no fees; no amounts other than the 20% practice as reported."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "bank-account-attached-by-income-tax-department-garnishee-notice-section-226-3-now-section-416-stay-of-demand-20-percent-what-to-do-2026"

P = {
    "dem": "income-tax-outstanding-demand-what-to-do-section-245-refund-adjustment-disagree-rectification-2026.html",
    "app": "first-appeal-income-tax-act-2025-joint-commissioner-appeals-section-356-commissioner-appeals-section-357-replaces-246-246a-form-99-2026.html",
    "hub": "income-tax-notices-and-disputes-hub-india-2026-scrutiny-reassessment-148a-search-survey-rectification-revision-penalty-appeal-itat.html",
    "rect": "rectification-under-section-154-income-tax-now-section-287-time-limit-online-request-format-2026.html",
    "ita": "income-tax-act-2025-guides-hub-what-changed-old-vs-new-sections-tds-393-itr-u-263-faceless-273-appeals-356-357-362-interest-423-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the bank's message or notice, the demand notice and order, "
     "and details of any appeal or stay application already filed. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Bank Account Attached by the Income Tax Department (2026): Garnishee Notice under Section 226(3), Now Section 416 - Stay of Demand, the 20% Practice and What to Do Now",
    em="act within days - a stay application and an appeal are your strongest tools.",
    kicker="/ Individuals, business owners and companies with a frozen bank account &middot; Income tax &middot; Updated 2026-12-01",
    lead=("<strong>When a tax demand is unpaid, the income tax department can order your bank to pay over money from your account through a garnishee notice - old section 226(3), now section 416 of the Income-tax Act, 2025. "
          "If you dispute the demand, file an appeal and a stay application at once. High Courts have released attached accounts where 20% of the disputed demand was paid with an appeal pending, and have quashed attachments where a stay application was rejected without reasons.</strong>"),
    sections=[
        ("/ The position at a glance", "Law and practice.",
         table(["Point", "Position (as reported)"], [
             ["Power", "Recovery from third parties such as banks (garnishee notice)"],
             ["Law", "Old section 226(3); section 416 of the Income-tax Act, 2025"],
             ["Change in 2025 Act", "Renumbering, described by commentary as no substantive change"],
             ["Old demands", "1961 Act provisions still relevant for demands from earlier proceedings"],
             ["Notice to you", "A copy of the bank attachment notice is to be forwarded to the assessee"],
             ["Stay practice", "Accounts released by courts on payment of 20% of disputed demand with appeal pending"],
             ["Arrest power", "Removed by Finance Act 2026; attachment and garnishee powers continue"]])
         + ul("<strong>Reasoned orders:</strong> courts have held that a stay application cannot be rejected without reasons.",
              "<strong>Timing:</strong> attachments made while a stay application was pending have been challenged successfully.",
              "<strong>Wrong demand?</strong> a mistake apparent from the record can be fixed by " + L("rect", "rectification") + ".")),
        ("/ What to do now", "Step by step.",
         ul("<strong>Get the papers:</strong> ask the bank for the notice and find the demand, order and notice number.",
            "<strong>Check the demand:</strong> see " + L("dem", "outstanding demand") + " for how to verify and respond.",
            "<strong>Appeal:</strong> file the first appeal in time - see " + L("app", "first appeal") + ".",
            "<strong>Seek a stay:</strong> apply to the Assessing Officer, and escalate if refused without reasons.",
            "<strong>High Court:</strong> where the attachment is clearly unfair, a writ petition has worked in reported cases.",
            "<strong>Bigger picture:</strong> see the " + L("hub", "notices and disputes hub") + ".")
         + call_box("a bank account attachment", ["Demand and order review",
                                                  "Stay application",
                                                  "Appeal filing",
                                                  "Rectification of wrong demand",
                                                  "Release of attached account"],
                    "Bank notice, demand notice, order, appeal and stay papers.")
         + sources("Income-tax Act, 1961 section 226; Income-tax Act, 2025 section 416 (Income Tax Department section pages); Finance Act 2026 (arrest power removed); High Court orders (Delhi 2025; Bombay and Madras digests on itatonline); TaxTMI, taxguru, LiveLaw.")),
    ],
    faqs=[("Can the income tax department freeze my bank account?", "Yes. It can direct your bank to pay over money towards an unpaid demand through a garnishee notice (old 226(3), now section 416)."),
          ("Which section of the Income-tax Act 2025 covers bank attachment?", "Section 416, which corresponds to section 226 of the 1961 Act."),
          ("How do I get my bank account released?", "File an appeal and stay application; courts have released accounts on payment of 20% of the disputed demand with an appeal pending."),
          ("Can a stay application be rejected without reasons?", "Courts have held it cannot, and have quashed attachments made after non-speaking rejections."),
          ("Can I be arrested for unpaid tax?", "The arrest power was removed by the Finance Act 2026, but attachment and garnishee recovery continue."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the bank notice and demand papers. Or book a call directly.")],
    related=[(P["dem"], "Outstanding demand - what to do"),
             (P["app"], "First appeal under the 2025 Act"),
             (P["hub"], "Notices and disputes hub"),
             (P["rect"], "Rectification, now section 287")],
    cta_h="Bank account frozen by income tax?", cta_b=C,
    keywords="bank account attached by income tax, income tax freeze bank account, garnishee notice 226(3), section 416 income tax act 2025, stay of demand 20 percent, how to release attached bank account, income tax recovery bank, 226(3) notice what to do, demand recovery appeal pending, income tax attachment high court",
    desc="Bank account attached by income tax: garnishee notice under old section 226(3), now section 416 of the 2025 Act; file appeal and stay application at once; courts have released accounts on payment of 20% of the disputed demand and quashed non-speaking stay rejections.",
    howto={"name": "What to do when income tax attaches your bank account", "description": "Collect, check, appeal, seek stay.", "steps": [
        {"name": "Collect", "text": "Bank notice, demand notice and order."},
        {"name": "Check", "text": "Verify the demand; rectify obvious errors."},
        {"name": "Appeal", "text": "File the first appeal within time."},
        {"name": "Seek stay", "text": "Apply for stay and release of the account."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch UL complete")
