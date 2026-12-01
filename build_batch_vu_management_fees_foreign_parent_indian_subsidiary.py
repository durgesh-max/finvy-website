# -*- coding: utf-8 -*-
"""Batch VU (1 Dec 2026): Management fees / intra-group service charges paid by an Indian subsidiary to its foreign parent. Verified:
a management or service fee is fees for technical services under domestic law only if for managerial, technical or consultancy
services (Explanation 2 to section 9(1)(vii) of the 1961 Act, as summarised by TaxGuru and ITAT orders); many treaties narrow FTS with
a 'make available' or 'ancillary to royalty' test - if not met, the payment is business profits taxable only with a PE (TaxGuru; ITAT
orders); India-UK treaty excludes managerial services from FTS while India-France has no make-available condition (TaxGuru summary) -
stated as reported; Bangalore ITAT held administrative services from a foreign AE not FTS under the India-USA treaty without make
available (LiveLaw); Delhi High Court 2025 matter on make-available interpretation (Delhi HC order). Withholding section 393 (old 195),
forms 15CA -> 145, 15CB -> 146, 10F -> 41, 3CEB -> 48 (site form map); GST reverse charge on imported services (site remittance GST
page); equalisation levy abolished (site page). Domestic FTS rate NOT stated (not verified this round). No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "management-fees-paid-by-indian-subsidiary-to-foreign-parent-tds-section-393-fts-make-available-dtaa-transfer-pricing-benefit-test-gst-reverse-charge-2026"

P = {
    "itr": "does-foreign-company-need-to-file-income-tax-return-in-india-royalty-fees-dividend-capital-gains-itr-6-2026.html",
    "forms": "old-vs-new-income-tax-form-numbers-2026-15ca-145-15cb-146-10f-41.html",
    "tp": "best-ca-transfer-pricing-form-3ceb-india.html",
    "gst": "gst-on-foreign-remittance-india-outward-inward-currency-conversion-rule-32-rcm-import-of-services-export-tcs-difference-2026.html",
    "nope": "no-pe-declaration-india-format-sample-foreign-vendor-trc-form-41-10f-what-indian-customers-ask-for-2026.html",
    "eq": "equalisation-levy-india-abolished-6-percent-2-percent-what-applies-now-foreign-digital-companies-2026.html",
    "second": "gst-on-secondment-of-employees-india-foreign-group-company-northern-operating-systems-circular-210-2024-nil-value-full-itc-pe-tds-transfer-pricing-2026.html",
    "15ca": "form-15ca-15cb-foreign-remittance-india.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the intra-group service agreement, invoices, the parent country "
     "and its tax residency certificate, a description of services actually received, and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Management Fees Paid by an Indian Subsidiary to Its Foreign Parent (2026): Is It Fees for Technical Services, Treaty Make-Available Tests, Withholding Under Section 393, Transfer Pricing and GST",
    em="whether the fee is taxable in India often turns on the treaty - and on proof the services were real.",
    kicker="/ Foreign groups with Indian subsidiaries, CFOs and finance teams &middot; Withholding, transfer pricing and GST &middot; Updated 2026-12-01",
    lead=("<strong>Management or service fees charged by a foreign parent to its Indian subsidiary are fees for technical services under Indian law only if they are for managerial, technical or consultancy services, and many tax treaties narrow this further: under a 'make available' clause the fee is taxable in India only if technical knowledge or skill is transferred, otherwise it is business profit taxable only if the parent has a permanent establishment. "
          "Tribunals have applied this - the Bangalore bench, for example, held administrative services from a US parent were not taxable without make available. "
          "The Indian subsidiary must still examine withholding under section 393 of the Income-tax Act, 2025 (old section 195), file Forms 145 / 146 (old 15CA / 15CB), support the charge under transfer pricing, and pay GST under reverse charge on the imported service.</strong>"),
    sections=[
        ("/ The rules at a glance", "Five questions for every intra-group fee.",
         table(["Question", "What to check"], [
             ["Is it FTS under Indian law?", "Only if managerial, technical or consultancy in nature"],
             ["What does the treaty say?", "Make-available or ancillary tests in many treaties; some treaties differ - e.g. India-UK excludes managerial services, India-France has no make-available condition (as reported)"],
             ["If not FTS under the treaty?", "Business profits - taxable in India only if the parent has a PE"],
             ["Withholding", "Section 393 (old 195): treaty rate needs TRC and Form 41 (old 10F)"],
             ["Remittance forms", "Form 145 / 146 (old 15CA / 15CB)"],
             ["Transfer pricing", "Arm's length price and evidence the services were received; accountant's report Form 48 (old 3CEB)"],
             ["GST", "Indian subsidiary pays GST under reverse charge on the imported service"],
             ["Equalisation levy", "Abolished - not a factor for management fees"]])
         + ul("<strong>Foreign parent filing in India:</strong> see " + L("itr", "does a foreign company need to file an Indian return") + ".",
              "<strong>TRC, Form 41 and no-PE declarations:</strong> see " + L("nope", "documents Indian payers ask for") + ".",
              "<strong>Form numbers:</strong> see the " + L("forms", "old vs new form map") + ".")),
        ("/ What finance teams should do", "Practical points.",
         ul("<strong>Write a real service agreement:</strong> describe services, deliverables, cost base and mark-up.",
            "<strong>Keep benefit evidence:</strong> emails, reports, attendance and outputs show the services were received - the key transfer pricing question.",
            "<strong>Test the treaty clause:</strong> decide whether services make available knowledge, with reasons on file.",
            "<strong>Withhold carefully:</strong> if tax is not withheld when due, the expense can be disallowed - see " + L("15ca", "Form 15CA / 15CB") + ".",
            "<strong>Pay GST under reverse charge:</strong> see " + L("gst", "GST on imported services") + "; seconded staff have separate rules - see " + L("second", "GST on secondment") + ".",
            "<strong>Transfer pricing report:</strong> see " + L("tp", "transfer pricing and Form 48") + ".")
         + call_box("intra-group charges", ["FTS and treaty analysis",
                                            "Withholding and Forms 145 / 146",
                                            "Transfer pricing documentation",
                                            "GST reverse charge",
                                            "Notice and assessment support"],
                    "Service agreement, invoices, TRC, service evidence, notices.")
         + sources("Income-tax Act, 1961 section 9(1)(vii) and Income-tax Act, 2025 section 393; tax treaties (India-USA, India-UK, India-France); ITAT Bangalore as reported by LiveLaw; Delhi High Court 2025 order; TaxGuru; CGST / IGST reverse charge on import of services.")),
    ],
    faqs=[("Are management fees paid to a foreign parent taxable in India?", "Only if they are fees for technical services under Indian law and the treaty allows India to tax them; under make-available treaties, fees without transfer of knowledge are business profits taxable only with a PE."),
          ("Does every treaty have a make-available clause?", "No. Treaties differ - for example, the India-UK treaty excludes managerial services from FTS, while India-France has no make-available condition, as reported."),
          ("Which section governs withholding on payments to a foreign parent?", "Section 393 of the Income-tax Act, 2025 (old section 195), with Forms 145 / 146 (old 15CA / 15CB)."),
          ("What does transfer pricing require for management fees?", "An arm's length charge and evidence that real services were received and benefited the Indian company."),
          ("Is GST payable on management fees from a foreign parent?", "Yes, the Indian subsidiary pays GST under reverse charge on the imported service."),
          ("What should we send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the agreement, invoices and TRC. Or book a call directly.")],
    related=[(P["itr"], "Foreign company Indian tax return"),
             (P["nope"], "TRC, Form 41 and no-PE declarations"),
             (P["tp"], "Transfer pricing and Form 48"),
             (P["gst"], "GST on imported services")],
    cta_h="Charging your Indian subsidiary management fees?", cta_b=C,
    keywords="management fees foreign parent india tds, intra group service charges india, fees for technical services make available, management fees dtaa india usa, section 393 tds foreign parent, section 195 management fees, transfer pricing management fees benefit test, gst reverse charge management fees, form 145 146 management fees, indian subsidiary cost allocation tax",
    desc="Management fees from a foreign parent to an Indian subsidiary (2026): FTS only if managerial / technical / consultancy; treaty make-available tests (India-USA; India-UK excludes managerial services; India-France differs); business profits without PE not taxable; section 393 withholding, Forms 145 / 146, Form 48 transfer pricing, GST reverse charge.",
    howto={"name": "How to handle intra-group management fees", "description": "Document, test, withhold, report.", "steps": [
        {"name": "Document", "text": "Sign a service agreement and keep evidence of services received."},
        {"name": "Test", "text": "Check FTS status under Indian law and the treaty."},
        {"name": "Withhold", "text": "Apply section 393 with TRC and Form 41; file Forms 145 / 146."},
        {"name": "Report", "text": "Cover the charge in transfer pricing and pay GST under reverse charge."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VU complete")
