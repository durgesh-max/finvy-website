# -*- coding: utf-8 -*-
"""Batch SU (1 Dec 2026): GST waiver scheme under section 128A - status in 2026. Section 128A (inserted by the Finance (No. 2) Act, 2024)
waives interest and penalty on demands under section 73 (non-fraud) for FY 2017-18 to 2019-20 if the full tax is paid by the notified
date - 31 March 2025 under Notification 21/2024-Central Tax dated 8 October 2024 (GST Council PDF, Bloomberg Tax, Taxmann, TaxGuru, EY).
Procedure in rule 164, inserted by Notification 20/2024 from 1 November 2024; application within three months of the notified date -
i.e. by 30 June 2025 (KPMG: three months from 31 March 2025 - date computed, attributed); application forms GST SPL-01 (notice /
statement) and SPL-02 (order) and rejection order SPL-07 (IndiaFilings, GSTN advisory, commentary). CBIC Circular 238/32/2024-GST
clarifies doubts. Appeal against an SPL-07 rejection lies under section 107 (APL-01), portal enabled per GSTN advisory (July 2025); scope
limited to 128A eligibility (commentary). 2026 rulings: Karnataka High Court (reported May 2026) - scheme timelines directory, rejection
only for delay quashed and remanded (Taxmann); one ruling upheld rejection where tax was not deposited (commentary); Madras High Court
2026 cases set aside rejections on their facts (TaxGuru); Gujarat High Court set aside a July 2025 rejection where tax was reduced to nil
(LiveLaw). Window now closed for new applications - page framed as what to do with rejections and pending cases. No fees; no amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "gst-section-128a-waiver-scheme-2026-status-spl-07-rejection-appeal-high-court-rulings-interest-penalty-fy-2017-18-to-2019-20"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your SPL-01 / SPL-02 application, payment challans, the "
     "SPL-07 order if rejected, the underlying notice or order, and any appeal already filed. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Section 128A Waiver Scheme in 2026: Window Closed, SPL-07 Rejections, Appeals and High Court Rulings for FY 2017-18 to 2019-20",
    em="the window has closed - but many rejections are being reversed.",
    kicker="/ Businesses with section 73 GST demands for 2017-18 to 2019-20 &middot; GST litigation &middot; Updated 2026-12-01",
    lead=("<strong>Section 128A waived interest and penalty on non-fraud GST demands under section 73 for FY 2017-18 to 2019-20, provided the full tax was paid by 31 March 2025 and an application (SPL-01 or SPL-02) was filed within three months. "
          "The window has now closed, but rejected applications (SPL-07) can be appealed under section 107. "
          "High Courts in 2026 have set aside several rejections - including one holding that the scheme's timelines are directory - while upholding a rejection where the tax itself was never paid.</strong>"),
    sections=[
        ("/ The scheme", "Section 128A at a glance.",
         table(["Point", "Position (as reported)"], [
             ["What is waived", "Interest and penalty on section 73 (non-fraud) demands"],
             ["Years covered", "FY 2017-18, 2018-19 and 2019-20"],
             ["Tax payment deadline", "31 March 2025 (Notification 21/2024-Central Tax)"],
             ["Application", "SPL-01 (notice / statement) or SPL-02 (order), within three months - by 30 June 2025"],
             ["Procedure", "Rule 164 (from 1 November 2024); Circular 238/32/2024-GST"],
             ["If rejected", "SPL-07 order - appeal under section 107 (APL-01)"]])
         + ul("<strong>Courts in 2026:</strong> the Karnataka High Court held the scheme timelines directory and quashed a rejection based only on delay; Madras and Gujarat High Court rulings set aside rejections on their facts.",
              "<strong>Tax payment is essential:</strong> at least one ruling upheld a rejection where the tax had not been deposited.",
              "<strong>Appeal scope:</strong> an appeal against SPL-07 is reported to be about eligibility for the waiver, not the merits of the original demand.")),
        ("/ What to do now", "If your case is still open.",
         ul("<strong>Rejected for delay?</strong> Recent High Court rulings may help - take advice promptly on appeal or writ.",
            "<strong>Rejected for non-payment?</strong> Check whether the full tax was actually paid in time - this is the hardest ground to overcome.",
            "<strong>Appeal timing:</strong> appeals under section 107 have strict time limits from the date of the SPL-07 order.",
            "<strong>Parallel appeals:</strong> align any appeal on the original demand with the waiver claim.",
            "<strong>Recovery:</strong> track recovery of interest and penalty while the appeal is pending.",
            "<strong>Later years:</strong> demands for FY 2024-25 onwards fall under section 74A - see the linked guide.")
         + call_box("a section 128A waiver case", ["Rejection review",
                                                   "SPL-07 appeal drafting",
                                                   "High Court remedy assessment",
                                                   "Payment proof reconciliation",
                                                   "Recovery management"],
                    "SPL application, challans, SPL-07 order, underlying notice or order.")
         + sources("CGST Act, 2017 section 128A (Finance (No. 2) Act, 2024); Notification 21/2024-Central Tax (8 October 2024); Notification 20/2024 inserting rule 164; CBIC Circular 238/32/2024-GST; GSTN advisory on SPL-07 appeals; Bloomberg Tax, Taxmann, TaxGuru, KPMG, EY, IndiaFilings, LiveLaw, TaxTMI; site GST appeal, 74A and GSTAT pages.")),
    ],
    faqs=[("What does section 128A waive?", "Interest and penalty on non-fraud section 73 demands for FY 2017-18 to 2019-20, if the full tax was paid by 31 March 2025."),
          ("Can I still apply under section 128A?", "No. Applications were due within three months of 31 March 2025 - by 30 June 2025."),
          ("What if my 128A application was rejected?", "An SPL-07 rejection can be appealed under section 107 in Form APL-01, within the appeal time limit."),
          ("Can a 128A rejection for delay be challenged?", "Yes. The Karnataka High Court held the scheme timelines directory and quashed a delay-only rejection in 2026."),
          ("Is paying the tax essential for the waiver?", "Yes. At least one ruling upheld a rejection where the tax had not been deposited."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the application, challans, SPL-07 order and the original demand. Or book a call directly.")],
    related=[("gst-section-74a-show-cause-notice-fy-2024-25-onwards-42-months-order-12-months-penalty-10-percent-fraud-15-25-50-percent-pay-within-60-days.html", "GST section 74A notices"),
             ("gst-appeal-apl-01-section-107-time-limit-pre-deposit-format-appellate-authority-2026.html", "GST first appeal (APL-01)"),
             ("gst-demand-order-drc-07-what-to-do-time-barred-unsigned-order-rectification-section-161-payment-drc-03a-appeal-2026.html", "GST demand order (DRC-07)"),
             ("gst-appellate-tribunal-gstat-2026-appeal-time-limit-three-months-30-june-2026-backlog-pre-deposit-10-percent-benches-e-courts-portal.html", "GST Appellate Tribunal 2026")],
    cta_h="Was your GST waiver rejected?", cta_b=C,
    keywords="section 128a gst waiver, gst amnesty scheme 2026, spl-07 rejection appeal, spl-01 spl-02 gst, gst waiver 31 march 2025, rule 164 cgst, circular 238 32 2024, gst amnesty high court 2026, interest penalty waiver fy 2017-18 2018-19 2019-20, gst waiver rejected delay",
    desc="GST section 128A waiver scheme in 2026: interest and penalty waiver on section 73 demands for FY 2017-18 to 2019-20; tax due by 31 March 2025, SPL-01 / SPL-02 by 30 June 2025 - window closed; SPL-07 rejections appealable; 2026 High Court rulings on delay and non-payment.",
    howto={"name": "How to handle a rejected section 128A waiver", "description": "Review, check, appeal, track.", "steps": [
        {"name": "Review the SPL-07", "text": "Identify the ground - delay, non-payment or other."},
        {"name": "Check payment proof", "text": "Confirm full tax was paid by 31 March 2025."},
        {"name": "Appeal", "text": "File APL-01 under section 107 within time; consider writ remedies."},
        {"name": "Track recovery", "text": "Manage interest and penalty recovery meanwhile."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch SU complete")
