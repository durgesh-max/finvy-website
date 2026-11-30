# -*- coding: utf-8 -*-
"""Batch RJ (30 Nov 2026): GST on liquidated damages, compensation, penalties and forfeiture - Circular 178/10/2022-GST (3 August 2022) on
the entry in Schedule II for 'agreeing to the obligation to refrain from an act, or to tolerate an act or a situation, or to do an act':
payments that are merely a flow of money to compensate for loss from breach (liquidated damages, compensation, penalties for breach) are not
consideration for a supply and not taxable unless there is a separate agreement to tolerate an act for a payment; cheque dishonour fine and
penalties for breach are among items clarified as not consideration; forfeiture of earnest money / deposits on breach treated as
compensation in widely published summaries; but some related charges remain taxable - cancellation charges (consideration for the
cancellation facility) and late payment fees / interest, which form part of the value of the main supply under section 15(2)(d) (as widely
summarised - check wording); notice pay recovery from employees not taxable (separate site page); Grant Thornton notes the clarification is
welcome but inconclusive on some issues; contracts should label payments accurately - substance over labels; income tax - compensation
received may be revenue or capital depending on facts.
Demand: sweep ac335 (30 Nov 2026), all 7 markets: 'gst on liquidated damages', 'is gst payable on liquidated damages', 'gst implications on
liquidated damages', 'gst on liquidated damages icai' (0.25-0.33); site mentions Circular 178 only on the insurance-claim page.
Contractors, EPC companies, procurement and legal teams need a CA. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - GST Council page for Circular 178/10/2022, KPMG flash news, EY alert, Khaitan ERGO and thought
leadership, Bar & Bench article on compensation not consideration, RSM newsflash, JSA Prism, Grant Thornton blog and compendium, Bloomberg
Tax). Power purchase agreement treatment not stated (unverified). No prices or fees; no portal menu paths. advisory_lib.contact() is not
used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-liquidated-damages-compensation-penalty-forfeiture-of-earnest-money-cheque-bounce-late-payment-interest-cancellation-charges-circular-178-2022"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the contract clauses on damages, penalties, forfeiture, "
     "cancellation and late payment, the invoices or debit notes raised, the GST treatment applied so far, and any notice received. "
     "Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Liquidated Damages, Compensation, Penalties and Forfeiture (2026): Circular 178/10/2022, Cheque Bounce Fines, Late Payment Interest and Cancellation Charges",
    em="compensation for a breach is not a supply - but some charges still are.",
    kicker="/ Contractors, EPC and infrastructure companies, procurement, legal and finance teams &middot; GST &middot; Updated 2026-11-30",
    lead=("<strong>Circular 178/10/2022 clarifies that liquidated damages, compensation and penalties paid for breach of contract are generally not consideration for a supply, so no GST applies - unless there is a genuine separate agreement to tolerate an act in return for payment. "
          "Cheque dishonour fines and similar penalties are covered by the same logic. "
          "But cancellation charges and late payment fees or interest are treated differently: they are generally taxable as consideration or as part of the main supply's value.</strong>"),
    sections=[
        ("/ What is and is not taxable", "Circular 178/10/2022 in practice.",
         table(["Payment", "GST position"], [
             ["Liquidated damages for breach", "Not consideration - not taxable (no separate agreement to tolerate)"],
             ["Compensation / penalty for breach", "Not taxable where it only compensates loss"],
             ["Cheque dishonour fine", "Not consideration - not taxable"],
             ["Forfeiture of earnest money / deposit on breach", "Treated as compensation in widely published summaries"],
             ["Late payment fee / interest", "Part of the value of the main supply - taxable at the supply's rate (section 15(2)(d))"],
             ["Cancellation charges", "Consideration for the cancellation facility - taxable"],
             ["Notice pay recovery from employees", "Not taxable - see the employee GST page"]])
         + ul("<strong>Test:</strong> is there a separate agreement where one party agrees to tolerate an act for a payment? If yes, GST may apply; if the payment only makes good a loss, it does not.",
              "<strong>Still open:</strong> commentators note some issues remain unsettled - check sector-specific contracts carefully.")),
        ("/ Practical points", "Contracts, invoices and notices.",
         ul("<strong>Draft clearly:</strong> describe damages as compensation for breach, not as a fee for allowing delay.",
            "<strong>Debit notes vs invoices:</strong> do not charge GST on pure damages; do charge it on late fees and cancellation charges.",
            "<strong>Past treatment:</strong> GST paid on non-taxable damages may be claimable as a refund - check time limits.",
            "<strong>Contractors:</strong> deductions by clients for delay are usually damages - align with the client's treatment.",
            "<strong>Income tax:</strong> compensation received can be revenue or capital - treatment depends on facts.",
            "<strong>Notices:</strong> cite the circular and contract terms in replies; audits often raise these items.")
         + call_box("Contract GST help", ["Contract clause review for GST",
                                          "Damages vs fee classification",
                                          "Refund of GST paid on damages",
                                          "Replies to audit observations",
                                          "EPC and infrastructure contracts"],
                    "Contract clauses, invoices / debit notes, past treatment, notices.")
         + sources("CGST Act Schedule II and section 15(2)(d); CBIC Circular 178/10/2022-GST (3 August 2022); KPMG, EY, Khaitan, RSM, JSA, Grant Thornton and Bar & Bench analyses; Bloomberg Tax report; site employee GST, insurance claim GST and GST notice reply pages.")),
    ],
    faqs=[("Is GST payable on liquidated damages?", "Generally no. Circular 178/10/2022 treats liquidated damages that only compensate for breach as not consideration, unless there is a separate agreement to tolerate an act for payment."),
          ("Is GST payable on a cheque bounce fine?", "No. The circular treats cheque dishonour fines as not consideration for a supply."),
          ("Is late payment interest taxable under GST?", "Generally yes - it forms part of the value of the main supply under section 15(2)(d) and is taxed at that supply's rate."),
          ("Are cancellation charges taxable?", "Yes. Cancellation charges are consideration for the cancellation facility and attract GST."),
          ("Is forfeiture of earnest money taxable?", "Widely published summaries treat forfeiture on breach as compensation, not consideration - review the contract terms."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the contract clauses, invoices or debit notes, past treatment and any notice. Or book a call directly.")],
    related=[("gst-on-notice-period-recovery-canteen-charges-gifts-to-employees-50000-perquisites-director-remuneration-reverse-charge-circular-178-172-140-2026.html", "GST on notice pay and employee items"),
             ("gst-on-insurance-claim-received-india-not-a-supply-motor-repair-circular-217-2024-itc-stock-loss-reversal-section-17-5-h-2026.html", "GST on insurance claims"),
             ("gst-notice-response-india-asmt-drc-gstr.html", "GST notice response"),
             ("gst-refund-rejected-what-to-do-rfd-08-show-cause-notice-reply-rfd-09-rule-92-3-rfd-06-rejection-order-pmt-03-recredit-appeal-2026.html", "GST refund rejected")],
    cta_h="Damages or penalties in your contracts?", cta_b=C,
    keywords="gst on liquidated damages, is gst payable on liquidated damages, circular 178/10/2022, gst on compensation, gst on penalty, gst on forfeiture of earnest money, gst on cheque bounce charges, gst on late payment interest, gst on cancellation charges, gst implications on liquidated damages",
    desc="GST on liquidated damages and compensation: Circular 178/10/2022 - damages, compensation and penalties for breach not consideration unless a separate agreement to tolerate an act; cheque dishonour fine not taxable; forfeiture treated as compensation; late payment fees part of value (15(2)(d)) and cancellation charges taxable.",
    howto={"name": "How to treat damages and penalties under GST", "description": "Read, classify, invoice, fix.", "steps": [
        {"name": "Read the clause", "text": "Is it compensation for breach or a fee for tolerating an act?"},
        {"name": "Classify", "text": "Damages, fines, forfeiture vs late fees and cancellation charges."},
        {"name": "Invoice correctly", "text": "No GST on pure damages; GST on late fees and cancellation charges."},
        {"name": "Fix the past", "text": "Claim refunds where GST was wrongly paid; reply to notices with the circular."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RJ complete")
