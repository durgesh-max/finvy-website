# -*- coding: utf-8 -*-
"""Batch YF (6 Dec 2026): QROPS India - transferring a UK pension to India - demand sweep ac348 (6 Dec) found 'qrops india list', '... withdrawal',
'... lic', '... calculator', '... funds' in all 7 markets; site had a returning-from-UK page and a Form 40 page but no QROPS page.
Verified: HMRC publishes a self-certified ROPS notification list, updated on the 1st and 15th of each month; listing is not a guarantee
(gov.uk overseas pensions guidance; CIPP); recent CIPP notices show Indian insurer pension plans being added and removed during 2026 (names not
restated - they change); overseas transfer charge 25% of the amount transferred, with exclusions such as the member being resident in the same
country as the receiving scheme (gov.uk OTC guidance; PTM102200; M&G; abrdn); from 6 April 2025 EEA schemes lost their separate treatment
(M&G; CIPP) - does not change India; the charge can still arise if circumstances change within five full UK tax years (HMRC guidance via
M&G / abrdn). India side: UK is a notified country for Form 40 relief (site page); FEMA receipt and residential status (site pages); Indian tax
on the transfer itself depends on facts - no position stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "qrops-india-2026-transfer-uk-pension-to-india-hmrc-rops-list-indian-schemes-overseas-transfer-charge-25-percent-india-tax-form-40"

P = {
    "uk": "returning-to-india-from-uk-isa-uk-pension-property-split-year-india-tax-2026.html",
    "form40": "form-40-foreign-retirement-account-401k-ira-uk-pension-rrsp-super-defer-tax-india.html",
    "fa": "fast-ds-uk-pension-isa-canada-rrsp-australia-super-schedule-fa.html",
    "rnor": "nri-residential-status-rnor-india.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with when you moved (or plan to move) to India, the type of UK pension "
     "(workplace, SIPP, defined benefit), the Indian scheme you are considering and your residence plans for the next five years. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="QROPS India (2026): Transferring a UK Pension to India - HMRC ROPS List, Indian Schemes, the 25% Overseas Transfer Charge, and Indian Tax",
    em="a transfer can work for people settling in India - but the list, the charge and the Indian tax all need checking first.",
    kicker="/ Returning NRIs and Indian residents with UK pensions &middot; Cross-border pensions &middot; Updated 2026-12-06",
    lead=("<strong>A UK pension can be moved to an Indian scheme only if that scheme is a qualifying recognised overseas pension scheme (QROPS) on HMRC's list, which is self-certified and updated on the 1st and 15th of every month - a few Indian insurer pension plans have been added and removed during 2026, so the live list decides. "
          "Transfers carry a 25% overseas transfer charge unless an exclusion applies, the main one being that you live in the same country as the receiving scheme - so a transfer to an Indian scheme while you are resident in India is usually outside the charge, but the charge can still arise if you move away within the following five full UK tax years. "
          "On the Indian side, residential status, how the receiving plan pays out and the Form 40 relief for UK pensions decide the tax - which is why this needs both a UK pension adviser and an Indian CA.</strong>"),
    sections=[
        ("/ The rules at a glance", "UK and Indian sides together.",
         table(["Point", "Position"], [
             ["Who can receive the transfer", "Only a scheme on HMRC's QROPS / ROPS list"],
             ["List updates", "1st and 15th of each month; self-certified, not a guarantee"],
             ["Indian schemes", "Some Indian insurer pension plans appear; names change - check the live list"],
             ["Overseas transfer charge", "25% of the amount transferred, unless an exclusion applies"],
             ["Main exclusion", "You are resident in the same country as the receiving scheme"],
             ["Change of residence later", "The charge can still arise within five full UK tax years"],
             ["Keeping the UK pension instead", "UK is a notified country for India's Form 40 deferral relief"]])
         + ul("<strong>Moving back from the UK:</strong> see " + L("uk", "returning to India from the UK - ISA, pension, property") + ".",
              "<strong>Keeping the pension in the UK:</strong> see " + L("form40", "Form 40 relief for foreign retirement accounts") + ".",
              "<strong>Reporting the pension:</strong> see " + L("fa", "Schedule FA for UK pensions, ISAs, RRSPs and super") + ".")),
        ("/ Before you transfer", "Questions to answer first.",
         ul("<strong>Is the scheme on the list today?</strong> Check HMRC's live list on the day of the request, not an old article.",
            "<strong>Will you stay in India?</strong> Moving away within five full UK tax years can bring the 25% charge back.",
            "<strong>Transfer or keep?</strong> Compare a QROPS with leaving the pension in the UK and using Form 40 relief in India.",
            "<strong>Indian tax on the plan:</strong> how the Indian scheme pays out - annuity or lump sum - drives the Indian tax.",
            "<strong>Residential status:</strong> NRI, RNOR or resident changes everything - see " + L("rnor", "NRI, RNOR and resident status") + ".",
            "<strong>Use regulated advice:</strong> UK rules require advice for some transfers; combine it with Indian tax advice.")
         + call_box("UK pensions and India", ["Residential status and timing",
                                              "QROPS vs keep-and-defer comparison (Indian tax side)",
                                              "Form 40 and Schedule FA filings",
                                              "Foreign tax credit and treaty review",
                                              "Coordination with your UK adviser"],
                    "Move date, pension type, scheme considered.")
         + sources("HMRC guidance on overseas pension transfers, the overseas transfer charge and the ROPS notification list (gov.uk; Pensions Tax Manual PTM102200); CIPP ROPS list notices 2026; M&amp;G and abrdn technical guides; Income-tax Act 2025 section 158 / Form 40 (site guide).")),
    ],
    faqs=[("Is there a QROPS in India?", "HMRC's self-certified list has included some Indian insurer pension plans during 2026, with additions and removals; check the live list on the day of transfer."),
          ("Do I pay the 25% overseas transfer charge moving my UK pension to India?", "Usually not if you are resident in India when the transfer is made to an Indian scheme, but the charge can still arise if you move away within five full UK tax years."),
          ("Is the HMRC QROPS list a guarantee?", "No - schemes self-certify, the list is updated on the 1st and 15th of every month, and appearing on it is not a guarantee."),
          ("Should I transfer or keep my UK pension?", "It depends on your residence plans and the Indian tax on the receiving plan; keeping it in the UK and using Form 40 relief in India is the main alternative."),
          ("How is a transferred UK pension taxed in India?", "It depends on your residential status and how the Indian plan pays out; get Indian tax advice before the transfer."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your move date and pension type. Or book a call directly.")],
    related=[(P["uk"], "Returning to India from the UK"),
             (P["form40"], "Form 40 relief for foreign retirement accounts"),
             (P["fa"], "Schedule FA for UK pensions and ISAs"),
             (P["rnor"], "NRI, RNOR and resident status")],
    cta_h="Thinking of moving your UK pension to India?", cta_b=C,
    keywords="qrops india, qrops india list, transfer uk pension to india, uk pension transfer india 2026, overseas transfer charge india, hmrc rops list india, qrops india withdrawal, qrops india lic, uk pension india tax, form 40 uk pension india",
    desc="QROPS India (2026): a UK pension can move only to a scheme on HMRC's self-certified ROPS list (updated 1st and 15th monthly; some Indian insurer plans listed); 25% overseas transfer charge unless resident in India, with a five-year look-back; Indian tax depends on status and payout; Form 40 is the keep-in-UK alternative.",
    howto={"name": "How to assess a UK pension transfer to India", "description": "List, charge, Indian tax, decision.", "steps": [
        {"name": "List", "text": "Check the Indian scheme on HMRC's live ROPS list on the day of the request."},
        {"name": "Charge", "text": "Confirm you are resident in India and plan to stay for five full UK tax years."},
        {"name": "Indian tax", "text": "Work out Indian tax on the plan's payouts for your residential status."},
        {"name": "Decision", "text": "Compare the transfer with keeping the pension and claiming Form 40 relief, with UK and Indian advice."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch YF complete")
