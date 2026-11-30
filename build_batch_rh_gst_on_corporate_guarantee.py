# -*- coding: utf-8 -*-
"""Batch RH (30 Nov 2026): GST on corporate guarantee between related parties - rule 28(2) of the CGST Rules (from 26 October 2023) deems
the value of a corporate guarantee given to a related person (such as a parent guaranteeing a subsidiary's bank loan) at 1% of the
guaranteed amount, or the actual consideration if higher; Circular 204/16/2023-GST (27 October 2023) said rule 28(2) applies irrespective of
the recipient's ITC eligibility and clarified that personal guarantees by directors to banks without consideration are not taxable
(commonly cited); Notification 12/2024 (10 July 2024) amended rule 28(2) retrospectively from 26 October 2023 with a proviso - where the
recipient is eligible for full ITC, the invoice value is deemed acceptable; Circular 225/19/2024-GST (11 July 2024) - 1% is per annum;
guarantees issued before 26 October 2023 are valued under rule 28 (rule 28(2) is valuation, not levy); guarantees issued or renewed on or after
26 October 2023 valued under amended rule 28(2); rule 28(2) does not apply to export of corporate guarantee services to related persons
abroad (Indian parent guaranteeing a foreign subsidiary); Gujarat High Court upheld 1% valuation from 26 October 2023 but held levy under
rule 28(2) on guarantees furnished before that date violative of Articles 14 and 19(1)(g); foreign parent guaranteeing an Indian
subsidiary's loan - import of service treatment and valuation to be checked (not settled in sources); transfer pricing - guarantee fee
benchmarking; Companies Act / FEMA - guarantee approvals and ODI reporting for outbound guarantees (site pages).
Demand: sweep ac335 (30 Nov 2026), all 7 markets: 'gst on corporate guarantee to related party', 'gst on corporate guarantee supreme court',
'gst on corporate guarantee bombay high court' (0.33-0.40); site mentions corporate guarantees only on FEMA and TP pages. Groups with
Indian subsidiaries and Indian groups with foreign subsidiaries need advice. User steer 19 and 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - GST Council copy of Circular 225/2024, Taxmann on corporate guarantees under GST and on the CBIC
clarification, Trilegal update on valuation rule changes, EY alert on 53rd GST Council notifications, Taxguru on the Gujarat High Court
ruling, Metalegal, Grant Thornton). No prices or fees; no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "gst-on-corporate-guarantee-related-party-rule-28-2-one-percent-per-annum-full-itc-invoice-value-circular-225-2024-foreign-subsidiary-export-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the list of guarantees given or received within the group "
     "(amount, date, renewal, beneficiary and lender), whether any guarantee fee is charged, the recipient's ITC position, and any GST "
     "notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Corporate Guarantee to a Related Party (2026): Rule 28(2), 1% a Year, the Full-ITC Invoice Value Proviso, Circular 225/2024 and Foreign Subsidiaries",
    em="1% a year by default - but full ITC changes the answer.",
    kicker="/ Group companies, CFOs, foreign-owned subsidiaries, Indian groups with overseas subsidiaries &middot; GST &middot; Updated 2026-11-30",
    lead=("<strong>From 26 October 2023, GST treats a corporate guarantee given to a related company as a supply valued at 1% of the guaranteed amount a year, or the actual fee if higher. "
          "A July 2024 amendment, applied back to 26 October 2023, accepts the invoice value where the recipient can claim full input tax credit, and Circular 225/2024 says the rule does not apply to guarantees exported to related parties abroad. "
          "The Gujarat High Court has upheld the 1% rule going forward but struck down its use for guarantees given before 26 October 2023.</strong>"),
    sections=[
        ("/ The rules", "Valuation and timing.",
         table(["Point", "Position"], [
             ["Rule 28(2) (from 26 October 2023)", "1% of guaranteed amount, or actual consideration if higher"],
             ["Full-ITC proviso (Notification 12/2024)", "Invoice value deemed acceptable where the recipient is eligible for full ITC - retrospective from 26 October 2023"],
             ["Period", "1% is per annum (Circular 225/19/2024)"],
             ["Guarantees before 26 October 2023", "Valued under rule 28 generally; Gujarat HC held rule 28(2) levy on them invalid"],
             ["Export to related party abroad", "Rule 28(2) not applicable (Circular 225/19/2024)"],
             ["Directors' personal guarantees", "Not taxable where no consideration - Circular 204/16/2023"]])
         + ul("<strong>Foreign parent guaranteeing an Indian subsidiary:</strong> import-of-service treatment and valuation are less settled - review with the full-ITC proviso in mind.",
              "<strong>Litigation:</strong> High Court rulings continue - check the latest position for your state and period.")),
        ("/ Practical points", "Map, value, document.",
         ul("<strong>Map guarantees:</strong> list every intra-group guarantee with issue and renewal dates - renewals after 26 October 2023 fall under the amended rule.",
            "<strong>Full ITC recipients:</strong> where the borrower can claim full ITC, an invoice at the agreed value is accepted - document eligibility.",
            "<strong>Exempt or partial-ITC borrowers:</strong> the 1% a year value applies - budget the cost.",
            "<strong>Outbound guarantees:</strong> guarantees for foreign subsidiaries are exports outside rule 28(2), but FEMA reporting applies - see the ODI pages.",
            "<strong>Transfer pricing:</strong> guarantee fees between associated enterprises need benchmarking.",
            "<strong>Notices:</strong> reply with the amended rule, Circular 225 and High Court rulings for the relevant period.")
         + call_box("Corporate guarantee help", ["Guarantee map and GST exposure review",
                                                 "Invoicing under the full-ITC proviso",
                                                 "Replies to GST notices on guarantees",
                                                 "Transfer pricing guarantee fee",
                                                 "FEMA / ODI reporting for outbound guarantees"],
                    "Guarantee list, fees, ITC position, notices.")
         + sources("CGST Rules rule 28(2) and Notification 12/2024-Central Tax; CBIC Circulars 204/16/2023-GST and 225/19/2024-GST; Gujarat High Court ruling on rule 28(2) as reported by Taxguru; Taxmann, Trilegal, EY, Metalegal and Grant Thornton analyses; site transfer pricing, related party transactions and FEMA ODI pages.")),
    ],
    faqs=[("Is GST payable on a corporate guarantee to a related company?", "Yes, from 26 October 2023 it is treated as a supply. Value is 1% of the guaranteed amount a year or the actual fee if higher - unless the recipient can claim full ITC, in which case the invoice value is accepted."),
          ("Is the 1% per year or one time?", "Per annum, as clarified in Circular 225/19/2024."),
          ("What about guarantees given before 26 October 2023?", "They are valued under rule 28 generally, and the Gujarat High Court held the rule 28(2) levy on pre-26 October 2023 guarantees invalid."),
          ("Does GST apply to a guarantee for a foreign subsidiary?", "Rule 28(2) does not apply to export of corporate guarantee services to related parties abroad, per Circular 225/19/2024. FEMA reporting still applies."),
          ("Are personal guarantees by directors taxable?", "Circular 204/16/2023 clarified that personal guarantees by directors to banks without consideration are not taxable."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the guarantee list, fees, ITC position and any notice. Or book a call directly.")],
    related=[("transfer-pricing-safe-harbour-vs-apa-india-2026-15-5-percent-it-services-form-49-advance-pricing-agreement.html", "Transfer pricing safe harbour and APA"),
             ("related-party-transactions-section-188-companies-act-approval-arms-length-aoc-2-wholly-owned-subsidiary-2026.html", "Related party transactions"),
             ("gst-on-secondment-of-employees-india-foreign-group-company-northern-operating-systems-circular-210-2024-nil-value-full-itc-pe-tds-transfer-pricing-2026.html", "GST on secondment"),
             ("ca-for-fema-odi-compliance.html", "FEMA ODI compliance")],
    cta_h="Group guarantees on your books?", cta_b=C,
    keywords="gst on corporate guarantee, gst on corporate guarantee to related party, rule 28(2) corporate guarantee, 1 percent corporate guarantee gst, circular 225/19/2024, circular 204/16/2023, corporate guarantee full itc invoice value, gst corporate guarantee foreign subsidiary, gujarat high court corporate guarantee gst, corporate guarantee before 26 october 2023",
    desc="GST on corporate guarantee to related parties: rule 28(2) from 26 October 2023 - 1% a year or actual fee; full-ITC proviso accepts invoice value (Notification 12/2024, retrospective); Circular 225/2024 - per annum, pre-October 2023 guarantees, export to foreign subsidiaries outside rule; Gujarat HC ruling; directors' guarantees.",
    howto={"name": "How to handle GST on group guarantees", "description": "Map, value, invoice, respond.", "steps": [
        {"name": "Map guarantees", "text": "List issue, renewal dates, amounts and beneficiaries."},
        {"name": "Value", "text": "1% a year or fee; invoice value where recipient has full ITC; exports outside rule."},
        {"name": "Invoice and pay", "text": "Raise invoices and pay GST where due."},
        {"name": "Respond", "text": "Use amended rule, Circular 225 and HC rulings in notice replies."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch RH complete")
