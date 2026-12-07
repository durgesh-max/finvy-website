# -*- coding: utf-8 -*-
"""Batch ZZT (7 Dec 2026): Form 5472 part by part for Indian-owned US LLCs and corporations - Parts I to VIII, with Part V (foreign-owned DE) and
Part VI (nonmonetary / less-than-full consideration) - priority sweep ac389 (7 Dec) found 'form 5472 part vi' in all 7 markets (coverage 0.50); earlier
sweeps showed 'form 5472 part v' and 'reportable transactions examples'; site 5472 pages explain who files and penalties but not the parts (user
priority: US tax).
Verified / sourced: Part I reporting corporation; Part II 25% foreign shareholder; Part III related party; Part IV monetary transactions; Part V
reportable transactions only for a reporting corporation that is a foreign-owned US DE, covering transactions not already reported in Part IV;
Part VI nonmonetary and less-than-full consideration transactions, described on an attached sheet (e.g. property contributed for shares); Part VII
additional information completed by every reporting corporation, with a cost sharing question that triggers Part VIII; Part VIII one schedule per
cost sharing arrangement, count shown in Part I (IRS Form 5472 and Instructions (12/2024); TaxDome; Firstbase; Kruze) - revisions shift line
numbers, stated at part level only. Foreign-owned DE reportable transactions include contributions, distributions, loans and payments of LLC costs by
the owner, including formation costs - Treas. Reg. 1.6038A (2016 final regulations) via site 5472 pages and IRS instructions. USD 25,000 penalty
per site 5472 pages. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "form-5472-part-by-part-guide-for-indian-owned-us-llc-2026-part-iv-v-vi-vii-reportable-transactions-foreign-owned-de-nonmonetary-less-than-full-consideration"

P = {
    "file": "file-form-5472-foreign-owned-us-llc.html",
    "how": "how-to-file-form-5472.html",
    "what": "what-is-form-5472.html",
    "abate": "form-5472-penalty-abatement-reasonable-cause-form-843-foreign-owned-us-llc-2026.html",
    "calc": "form-5472-penalty-calculator.html",
    "f7004": "irs-form-7004-extension-for-indian-owned-us-llc-and-c-corporation-2026-6-months-form-1120-5472-foreign-owned-de-fax-mail-does-not-extend-payment.html",
    "f8832": "irs-form-8832-entity-classification-election-for-indian-owned-us-llc-2026-llc-taxed-as-c-corp-75-days-60-months-late-relief-why-no-s-corp-form-2553.html",
    "books": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the LLC or corporation details, the owner details, bank statements for "
     "the year, and a list of money or property moved between you (or your group) and the US entity. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Form 5472 Part by Part for Indian-Owned US LLCs and Corporations (2026): Parts I to VIII Explained, Part V for Foreign-Owned Disregarded Entities, Part VI Nonmonetary Transactions, and Common Mistakes",
    em="most Form 5472 penalties start with a transaction nobody thought was reportable - like the owner paying the LLC's bills.",
    kicker="/ Indian founders and NRIs with US LLCs or C corporations, Indian groups with US subsidiaries &middot; US tax &middot; Updated 2026-12-07",
    lead=("<strong>Form 5472 reports transactions between a US reporting corporation - including a foreign-owned single-member LLC treated as a disregarded entity - and its foreign related parties. It has eight parts: Part I identifies the reporting corporation, Part II its 25% foreign shareholder, Part III the related party, and Part IV monetary transactions such as sales, services, loans and payments. "
          "Part V is completed only by a foreign-owned US disregarded entity, for reportable transactions not already shown in Part IV - typically capital contributions, distributions, owner loans and LLC costs the owner paid personally, including formation costs. "
          "Part VI is checked when there were nonmonetary transactions or transactions for less than full consideration (for example property contributed for shares), described on an attached sheet. Part VII asks additional questions for every filer, and Part VIII is completed for each cost sharing arrangement. "
          "A missed or incomplete form can draw a USD 25,000 penalty. CA Durgesh Chavda's team builds the transaction list from the bank records and owner payments before completing each part.</strong>"),
    sections=[
        ("/ The eight parts", "Part-level summary - line numbers change between revisions.",
         table(["Part", "What it covers"], [
             ["Part I", "The reporting corporation (or foreign-owned DE)"],
             ["Part II", "The 25% foreign shareholder"],
             ["Part III", "The related party the transactions were with"],
             ["Part IV", "Monetary transactions - sales, services, rents, royalties, loans, interest"],
             ["Part V", "Foreign-owned US DE only - reportable transactions not shown in Part IV"],
             ["Part VI", "Nonmonetary or less-than-full-consideration transactions (attach description)"],
             ["Part VII", "Additional information - completed by every filer"],
             ["Part VIII", "One schedule per cost sharing arrangement"]])
         + ul("<strong>Who files and when:</strong> see " + L("file", "filing Form 5472") + " and " + L("what", "what is Form 5472") + ".",
              "<strong>Step-by-step filing:</strong> see " + L("how", "how to file Form 5472") + ".",
              "<strong>Extension:</strong> see " + L("f7004", "Form 7004 extension") + ".")),
        ("/ Common reportable items for Indian-owned LLCs", "Check each one against the bank statements.",
         ul("<strong>Capital contributions:</strong> money the owner sends to fund the LLC.",
            "<strong>Distributions and owner draws:</strong> money taken out of the LLC by the owner.",
            "<strong>Owner-paid costs:</strong> formation, registered agent or software costs the owner paid personally for the LLC.",
            "<strong>Loans:</strong> amounts lent between the owner (or group companies) and the US entity, and any interest.",
            "<strong>Property or services without full payment:</strong> report in Part VI with a description.",
            "<strong>Penalty notices:</strong> see " + L("abate", "Form 5472 penalty abatement") + " and the " + L("calc", "Form 5472 penalty calculator") + "; classification choices - see " + L("f8832", "Form 8832") + ".")
         + call_box("Form 5472 preparation", ["Transaction list built from bank and owner records",
                                               "Parts I to VIII completed",
                                               "Pro forma Form 1120 for foreign-owned LLCs",
                                               "Extension and fax or mail filing",
                                               "Penalty abatement where needed"],
                    "Entity, owner, bank statements, transfers.")
         + sources("IRS - Form 5472 and Instructions for Form 5472 (12/2024); Treas. Reg. 1.6038A (foreign-owned disregarded entities); TaxDome, Firstbase and Kruze guides to Form 5472 parts; site guides on Form 5472 filing and penalties.")),
    ],
    faqs=[("What is reported in Part V of Form 5472?", "Part V is only for a foreign-owned US disregarded entity: reportable transactions with the foreign owner or related parties not already shown in Part IV - typically contributions, distributions, owner loans and owner-paid costs."),
          ("What is Part VI of Form 5472?", "A checkbox for nonmonetary transactions or transactions for less than full consideration, such as property contributed for shares, described on an attached sheet."),
          ("Does every filer complete Part VII?", "Yes. Part VII asks additional questions of every reporting corporation, including whether there is a cost sharing arrangement."),
          ("When is Part VIII needed?", "When the reporting corporation is part of a cost sharing arrangement - one Part VIII for each arrangement."),
          ("My LLC had no income - do I still have reportable transactions?", "Usually yes: formation costs or other expenses paid by the owner, and money contributed to or withdrawn from the LLC, are reportable for a foreign-owned disregarded entity."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the entity details and bank statements. Or book a call directly.")],
    related=[(P["file"], "Filing Form 5472"),
             (P["how"], "How to file Form 5472"),
             (P["abate"], "Form 5472 penalty abatement"),
             (P["books"], "US bookkeeping and tax compliance")],
    cta_h="Preparing Form 5472?", cta_b=C,
    keywords="form 5472 part vi, form 5472 part v, form 5472 part iv, form 5472 reportable transactions examples, form 5472 instructions part by part, form 5472 foreign owned de part v, form 5472 nonmonetary transactions, form 5472 less than full consideration, form 5472 part vii part viii, form 5472 line by line indian llc",
    desc="Form 5472 part by part (2026) for Indian-owned US LLCs and corporations: Parts I to VIII, Part V for foreign-owned disregarded entities (contributions, distributions, owner loans and owner-paid costs), Part VI nonmonetary and less-than-full-consideration transactions, Part VII and VIII, and the USD 25,000 penalty risk.",
    howto={"name": "How to complete Form 5472 for an Indian-owned US LLC", "description": "Collect, classify, complete, file.", "steps": [
        {"name": "Collect", "text": "Collect bank statements and every payment between the owner or group and the US entity."},
        {"name": "Classify", "text": "Classify each item as monetary (Part IV), DE-only reportable (Part V) or nonmonetary (Part VI)."},
        {"name": "Complete", "text": "Complete Parts I to III and VII, plus Part VIII for any cost sharing arrangement."},
        {"name": "File", "text": "Attach to the return (pro forma Form 1120 for a foreign-owned DE) and file by the due date including extensions."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZT complete")
