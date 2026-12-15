# -*- coding: utf-8 -*-
"""Batch SS (1 Dec 2026): GST Appellate Tribunal (GSTAT) 2026 - launched 24 September 2025 (Business Today 17 Feb 2026; TaxGuru);
first Principal Bench hearing 18 December 2025; Principal Bench New Delhi plus 31 State Benches sitting at 45 locations (Business Today;
search snippet from a second analysis); each bench two judicial and two technical members (Business Today); filing on the GSTAT e-Courts
portal built by GSTN with NIC (Business Today; TaxGuru 'GSTAT portal'). Limitation: the 30 June 2026 Gazette notification superseded S.O. 4220(E).
For taxpayer appeals, it set 31 July 2026 for orders communicated before 1 May 2026 and applies the ordinary three-month period
for orders communicated from 1 May 2026. Office order of the GSTAT President dated 14 May 2026 extends procedural relaxations on portal filings (soft copies,
scanned certified copies, defect handling) to 31 December 2026 - it does NOT extend limitation (TaxGuru, Taxscan). Pre-deposit under
section 112(8): an additional 10% of the tax in dispute at the Tribunal stage over the first-appeal deposit (TaxGuru; statute) - rupee cap
not asserted. Division Bench for cases above 50 lakh or questions of law; Principal Bench for specified matters such as place of supply
(TaxGuru citing section 109) - attributed. Departmental appeals need no pre-deposit (TaxGuru). Demand: businesses with first-appeal
orders, refund rejections, SCN disputes. User steer 26 Nov 2026 (high-intent: must hire a professional). No fees; no court fee amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "gst-appellate-tribunal-gstat-2026-appeal-time-limit-three-months-30-june-2026-backlog-pre-deposit-10-percent-benches-e-courts-portal"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the appeal order (Order-in-Appeal), date of communication, "
     "tax and penalty in dispute, pre-deposit already paid, and the original show cause notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Appellate Tribunal (GSTAT) 2026: Appeal Time Limit, 31 July 2026 Backlog Cut-off, 10% Pre-deposit, Benches and the e-Courts Portal",
    em="second appeals finally have a forum - and strict timelines.",
    kicker="/ Businesses with GST appeal orders, refund rejections and demand disputes &middot; GST litigation &middot; Updated 2026-12-01",
    lead=("<strong>The GST Appellate Tribunal began work in 2025 - launched on 24 September 2025, with a Principal Bench in New Delhi and 31 State Benches sitting at 45 locations - and appeals are filed online on the GSTAT e-Courts portal. "
          "The 30 June 2026 notification set 31 July 2026 as the filing cut-off for taxpayer appeals against orders communicated before 1 May 2026. For orders communicated on or after 1 May 2026, the ordinary limit is three months from communication. "
          "The Tribunal also needs a further pre-deposit of 10% of the tax in dispute, and its 31 December 2026 relaxation covers filing formalities - not the time limit.</strong>"),
    sections=[
        ("/ GSTAT at a glance", "What applies now.",
         table(["Point", "Position (as reported)"], [
             ["Started", "Launched 24 September 2025; first Principal Bench hearing 18 December 2025"],
             ["Benches", "Principal Bench, New Delhi + 31 State Benches at 45 locations"],
             ["Orders communicated from 1 May 2026", "Appeal within three months of communication"],
             ["Orders communicated before 1 May 2026", "Notified cut-off 31 July 2026 for taxpayer appeals"],
             ["Pre-deposit", "Further 10% of tax in dispute, over the first-appeal deposit"],
             ["Relaxation to 31 December 2026", "Portal formalities (soft copies, scanned certified copies) - not limitation"],
             ["Filing", "GSTAT e-Courts portal (GSTN with NIC)"]])
         + ul("<strong>Bench allocation:</strong> commentary says larger cases (above 50 lakh) and questions of law go to a Division Bench, and certain matters such as place of supply to the Principal Bench.",
              "<strong>Missed the backlog date?</strong> Take advice quickly on condonation and other remedies - do not assume the December relaxation helps.",
              "<strong>Not covered here:</strong> court fee amounts and any rupee cap on pre-deposit are left out - confirm before filing.")),
        ("/ Appeal checklist", "Preparing a GSTAT appeal.",
         ul("<strong>Date of communication:</strong> fix it from the order and portal records - the clock runs from here.",
            "<strong>Pre-deposit:</strong> compute the further 10% and pay it before filing.",
            "<strong>Documents:</strong> show cause notice, order-in-original, order-in-appeal, statement of facts, grounds and authorisation.",
            "<strong>Grounds:</strong> separate questions of fact and law; consider which bench will hear the case.",
            "<strong>Recovery:</strong> track stay of recovery once the appeal and pre-deposit are in.",
            "<strong>Parallel issues:</strong> align with pending refunds, other demands and annual return corrections.")
         + call_box("a GSTAT appeal", ["Limitation and eligibility check",
                                       "Pre-deposit computation",
                                       "Grounds of appeal drafting",
                                       "Portal filing coordination",
                                       "Recovery and stay planning"],
                    "Order-in-appeal, date of communication, tax and penalty, deposits paid, SCN.")
         + sources("CGST Act, 2017 sections 109 and 112; <a href='https://egazette.gov.in/WriteReadData/2026/273941.pdf'>30 June 2026 Gazette notification superseding S.O. 4220(E)</a>; GSTAT President office order dated 14 May 2026 (F.No. GSTAT/Pr.Bench/Portal/125/25-26); GSTAT (Procedure) Rules, 2025; Business Today (17 February 2026); TaxGuru; Taxscan; TaxTMI; site GST appeal and refund pages.")),
    ],
    faqs=[("Is the GST Appellate Tribunal functional?", "Yes. It was launched on 24 September 2025 and began hearings in December 2025, with a Principal Bench and 31 State Benches."),
          ("What is the time limit to file a GSTAT appeal?", "For taxpayer appeals, the notified cut-off was 31 July 2026 for orders communicated before 1 May 2026. For orders communicated from 1 May 2026, the ordinary limit is three months from communication."),
          ("Does the 31 December 2026 relaxation extend the GSTAT appeal deadline?", "No. It relaxes portal filing formalities such as soft copies and scanned certified copies, not the limitation period."),
          ("How much pre-deposit is needed for a GSTAT appeal?", "A further 10% of the tax in dispute, over the amount deposited at the first appeal."),
          ("Where are GSTAT appeals filed?", "Online on the GSTAT e-Courts portal built by GSTN with NIC."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the order-in-appeal, date of communication and deposits paid. Or book a call directly.")],
    related=[("gst-appeal-apl-01-section-107-time-limit-pre-deposit-format-appellate-authority-2026.html", "GST first appeal (APL-01)"),
             ("gst-refund-rejected-what-to-do-rfd-08-show-cause-notice-reply-rfd-09-rule-92-3-rfd-06-rejection-order-pmt-03-recredit-appeal-2026.html", "GST refund rejected - what to do"),
             ("gst-return-filing-2026-due-dates-gstr-1-gstr-3b-qrmp-cmp-08-gstr-9-process-late-fee.html", "GST return filing 2026"),
             ("gst-consultant-online-india-registration-returns-lut-refund-notice-reply-gstr-9-near-me-2026.html", "GST consultant online")],
    cta_h="Facing a GST appeal order?", cta_b=C,
    keywords="gst appellate tribunal 2026, gstat appeal time limit, gstat 31 july 2026, gstat pre deposit 10 percent, gstat benches, gstat e-courts portal, gstat appeal filing, section 112 cgst appeal tribunal, gstat 31 december 2026 relaxation, second appeal gst india",
    desc="GST Appellate Tribunal (GSTAT) 2026: launched 24 September 2025; Principal Bench plus 31 State Benches; appeals within three months for orders communicated from 1 May 2026, 31 July 2026 cut-off for older orders; further 10% pre-deposit; 31 December 2026 relaxation covers filing formalities only; e-Courts portal.",
    howto={"name": "How to file a GSTAT appeal", "description": "Check, deposit, draft, file.", "steps": [
        {"name": "Check limitation", "text": "Check the order communication date. The backlog cut-off was 31 July 2026 for orders communicated before 1 May 2026."},
        {"name": "Pre-deposit", "text": "Further 10% of tax in dispute."},
        {"name": "Draft", "text": "Statement of facts and grounds; gather orders and SCN."},
        {"name": "File", "text": "On the GSTAT e-Courts portal; track hearing and recovery."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SS complete")
