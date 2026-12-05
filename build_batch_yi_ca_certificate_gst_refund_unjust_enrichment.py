# -*- coding: utf-8 -*-
"""Batch YI (6 Dec 2026): CA certificate for GST refund (unjust enrichment) - demand sweep ac349 (6 Dec) found 'ca certificate for gst refund
format word pdf' in all 7 markets; site had exporter, inverted duty and refund-utility pages but no page on the Rule 89(2)(m) certificate.
Verified: Rule 89(2)(l) - self-declaration that the incidence of tax has not been passed on where the refund does not exceed INR 2 lakh;
Rule 89(2)(m) - certificate in Annexure 2 of FORM GST RFD-01 from a chartered accountant or cost accountant where the refund exceeds INR 2 lakh
(CBIC Rule 89 text; TaxClue; ICAI Navi Mumbai branch text; Taxmann); proviso - declaration / certificate not needed for refunds under section
54(8)(a), (b), (c), (d) or (f) such as zero-rated supplies and unutilised input tax credit (Rule 89 proviso; TaxClue; Delhi High Court ruling that
the certificate cannot be demanded where a section 54(8) exception applies, rejecting a reading of Circular 125/44/2019); excess cash ledger
balance refunds need neither (Circular 166/22/2021 per TaxClue). Refund categories where unjust enrichment applies described generally (for
example excess tax paid) - not exhaustive. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "ca-certificate-for-gst-refund-unjust-enrichment-rule-89-2-m-annexure-2-rfd-01-above-2-lakh-format-when-not-required-2026"

P = {
    "export": "gst-refund-for-exporters-igst-paid-or-lut-unused-itc-rfd-01-shipping-bill-time-limit-documents-2026.html",
    "inverted": "gst-inverted-duty-structure-refund-rule-89-5-formula-inputs-only-2-years-rfd-01-90-percent-provisional-2026.html",
    "utility": "gst-refund-annexure-b-offline-utility-json-mandatory-from-18-may-2026-accumulated-itc-export-lut-sez-inverted-duty-gstr-2b-validation-invalid-documents-report.html",
    "hub": "gst-notices-and-litigation-hub-india-2026-drc-01c-asmt-10-audit-summons-74a-drc-07-128a-appeal-apl-01-gstat-stage-by-stage-guide.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the refund type, the amount band, the period and whether the tax was "
     "charged to your customers. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="CA Certificate for GST Refund (2026): Unjust Enrichment Certificate Under Rule 89(2)(m), Annexure 2 of RFD-01, the INR 2 Lakh Line, and When It Is Not Needed",
    em="the certificate proves you did not pass the tax on to customers - and many refunds do not need it at all.",
    kicker="/ Businesses claiming GST refunds of excess tax, cancelled supplies or appeal outcomes &middot; GST refunds &middot; Updated 2026-12-06",
    lead=("<strong>Where unjust enrichment applies to a GST refund, you must show the tax was not passed on to anyone else. "
          "For refunds up to INR 2 lakh a self-declaration under Rule 89(2)(l) is enough; above INR 2 lakh you need a certificate in Annexure 2 of FORM GST RFD-01 from a chartered accountant or cost accountant under Rule 89(2)(m). "
          "Neither is needed for refunds covered by the section 54(8) exceptions - such as zero-rated supplies and unutilised input tax credit - and the Delhi High Court has held the certificate cannot be demanded in those cases. "
          "The certificate is only as good as the books behind it: invoices, credit notes, the accounting of the tax and proof the customer did not bear it.</strong>"),
    sections=[
        ("/ Certificate, declaration or neither", "As the rule is commonly applied.",
         table(["Situation", "What to file"], [
             ["Refund where unjust enrichment applies, up to INR 2 lakh", "Self-declaration under Rule 89(2)(l)"],
             ["Refund where unjust enrichment applies, above INR 2 lakh", "CA or cost accountant certificate - Annexure 2 of RFD-01, Rule 89(2)(m)"],
             ["Refund on zero-rated supplies (exports, SEZ)", "Not required - section 54(8) exception"],
             ["Unutilised input tax credit (export, inverted duty)", "Not required - section 54(8) exception"],
             ["Excess balance in the cash ledger", "Neither, per Circular 166/22/2021 as commonly cited"],
             ["Officer insists on a certificate in an exception case", "Delhi High Court: cannot be demanded"]])
         + ul("<strong>Export refunds:</strong> see " + L("export", "GST refund for exporters") + ".",
              "<strong>Inverted duty refunds:</strong> see " + L("inverted", "inverted duty structure refund") + ".",
              "<strong>Filing mechanics:</strong> see " + L("utility", "the refund offline utility and validations") + ".")),
        ("/ What the CA checks before signing", "Why the certificate needs work behind it.",
         ul("<strong>How the tax was charged:</strong> whether the invoice to the customer included it.",
            "<strong>Credit notes:</strong> whether tax was later reversed to the customer.",
            "<strong>Accounting entries:</strong> the tax shown as a receivable, not an expense recovered in price.",
            "<strong>Pricing evidence:</strong> contracts or price lists showing the customer did not bear it.",
            "<strong>Period and amount:</strong> tied to returns and the refund application.",
            "<strong>Refund rejected or deficiency memo?</strong> see " + L("hub", "the GST notices and appeals hub") + ".")
         + call_box("GST refund certificates", ["Unjust enrichment review and Annexure 2 certificate",
                                                "Refund application and documents",
                                                "Deficiency memo and show cause replies",
                                                "Export and inverted duty refunds",
                                                "Appeals against refund rejection"],
                    "Refund type, amount band, period.")
         + sources("CGST Act 2017 section 54(8); CGST Rules 2017 Rule 89(2)(l) and (m) and FORM GST RFD-01 Annexure 2 (CBIC); Circular 125/44/2019-GST; Circular 166/22/2021-GST; Delhi High Court ruling on certificate in section 54(8) cases; TaxClue; ICAI Navi Mumbai branch; Taxmann.")),
    ],
    faqs=[("When is a CA certificate needed for a GST refund?", "Where unjust enrichment applies and the refund exceeds INR 2 lakh - a certificate in Annexure 2 of RFD-01 from a chartered accountant or cost accountant under Rule 89(2)(m)."),
          ("What if the refund is below INR 2 lakh?", "A self-declaration under Rule 89(2)(l) that the tax was not passed on is enough."),
          ("Is a CA certificate needed for export or inverted duty refunds?", "No - refunds on zero-rated supplies and unutilised input tax credit fall under section 54(8) exceptions, and the Delhi High Court has held the certificate cannot be demanded there."),
          ("What does the certificate say?", "That the incidence of the tax claimed as refund has not been passed on to any other person, based on the books and records."),
          ("Who can sign it?", "A chartered accountant or a cost accountant."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the refund type and amount band. Or book a call directly.")],
    related=[(P["export"], "GST refund for exporters"),
             (P["inverted"], "Inverted duty structure refund"),
             (P["utility"], "Refund offline utility and validations"),
             (P["hub"], "GST notices and appeals hub")],
    cta_h="Claiming a GST refund above INR 2 lakh?", cta_b=C,
    keywords="ca certificate for gst refund, ca certificate for gst refund format, unjust enrichment certificate gst, rule 89(2)(m) certificate, annexure 2 rfd-01, gst refund above 2 lakh certificate, rule 89(2)(l) declaration, gst refund unjust enrichment, cost accountant certificate gst refund, section 54(8) refund exceptions",
    desc="CA certificate for GST refund (2026): where unjust enrichment applies, refunds up to INR 2 lakh need a Rule 89(2)(l) self-declaration and above INR 2 lakh a CA / cost accountant certificate in Annexure 2 of RFD-01 under Rule 89(2)(m); not needed for exports or unutilised ITC (section 54(8) exceptions).",
    howto={"name": "How to handle the unjust enrichment requirement in a GST refund", "description": "Type, amount, evidence, certificate, file.", "steps": [
        {"name": "Type", "text": "Check whether the refund falls under a section 54(8) exception."},
        {"name": "Amount", "text": "If not, check whether the claim is above or below INR 2 lakh."},
        {"name": "Evidence", "text": "Collect invoices, credit notes, accounting entries and pricing evidence."},
        {"name": "Certificate", "text": "Get the Annexure 2 certificate from a CA or cost accountant above INR 2 lakh, or sign the self-declaration below it."},
        {"name": "File", "text": "Attach it to the RFD-01 refund application."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YI complete")
