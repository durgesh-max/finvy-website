# -*- coding: utf-8 -*-
"""Batch ZG (6 Dec 2026): RBI (Non-resident Investment in Debt Instruments) Directions, 2026 - news, 4 December 2026.
Verified (RBI A.P. (DIR Series) Circular No. 31, RBI/2026-27/325, 4 December 2026, read in full; TaxGuru reproduction of the Directions
RBI/FMRD/2026-27/481): effective immediately; NRIs / OCIs may, on repatriation basis and without the need to register as an FPI, invest in all
corporate debt securities eligible for FPIs, without investment limits, in addition to instruments already permitted under the FEM (Debt
Instruments) Regulations 2019; 'corporate debt securities' excludes government securities and municipal bonds; individual PROIs other than NRIs /
OCIs may, on repatriation basis and without FPI registration, invest in debt instruments eligible for FPIs, not subject to investment limits;
single route for FPI investment in all corporate debt securities except money market instruments - the Single Access Route - with earlier
limits (15% of outstanding stock, issue-wise limit, minimum residual maturity) withdrawn; no further investment under the Voluntary Retention
Route, existing VRR investments continue until their retention periods end; Master Direction of 7 January 2025 and consolidated circulars
repealed. NOT stated: funding account (NRE / NRO / FCNR), non-repatriation changes, G-sec changes for NRIs - page says so. Tax treatment linked
to existing site page, no new rates stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "rbi-non-resident-investment-in-debt-instruments-directions-2026-nri-oci-corporate-bonds-without-fpi-registration-no-limits-single-access-route"

P = {
    "bonds": "can-nri-invest-in-bonds-india-government-securities-rbi-retail-direct-ncd-tax-free-bonds-2026.html",
    "options": "nri-investment-options-in-india-2026-schemes-nre-fd-fcnr-mutual-funds-shares-nps-bonds-gift-city-tax-repatriation.html",
    "ocd": "optionally-convertible-debentures-ocd-india-meaning-taxation-section-47-x-49-2a-50aa-fema-ecb-vs-ccd-2026.html",
    "news": "india-tax-nri-cross-border-news-december-2026.html",
    "dbg": "doing-business-in-india-2026-guide-for-foreign-companies-entity-tax-fdi-compliance-repatriation.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your residence country, NRI / OCI / foreign status, the bonds or NCDs "
     "you are considering, the Indian account you plan to use and whether you need to repatriate. Companies: send the proposed issue details. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="RBI Non-resident Investment in Debt Instruments Directions 2026 (4 December): NRIs and OCIs Can Buy All FPI-eligible Corporate Bonds Without FPI Registration or Limits",
    em="a direct route into Indian corporate bonds for NRIs, OCIs and foreign individuals.",
    kicker="/ NRIs, OCIs, foreign individual investors and Indian companies issuing bonds or NCDs &middot; FEMA news &middot; Updated 2026-12-06",
    lead=("<strong>On 4 December 2026 the RBI issued the Reserve Bank of India (Non-resident Investment in Debt Instruments) Directions, 2026 (A.P. (DIR Series) Circular No. 31), effective immediately. "
          "NRIs and OCIs can now, on repatriation basis and without registering as a foreign portfolio investor (FPI), invest in all corporate debt securities eligible for FPIs, with no investment limits - in addition to what they could already buy. "
          "Other individual non-residents can likewise invest in FPI-eligible debt instruments on repatriation basis without FPI registration. "
          "For FPIs, a single route - the Single Access Route - now covers all corporate debt securities except money market instruments, earlier limits are withdrawn, and no fresh investment is allowed under the Voluntary Retention Route. "
          "The 7 January 2025 Master Direction stands repealed.</strong>"),
    sections=[
        ("/ What changed", "From the RBI circular.",
         table(["Investor", "Position from 4 December 2026"], [
             ["NRIs and OCIs", "All FPI-eligible corporate debt securities, repatriation basis, no FPI registration, no investment limits"],
             ["Other individual non-residents", "FPI-eligible debt instruments, repatriation basis, no FPI registration, no limits"],
             ["FPIs", "Single Access Route for all corporate debt securities except money market instruments"],
             ["FPI limits withdrawn", "15% of outstanding corporate bond stock, issue-wise limit, minimum residual maturity"],
             ["Voluntary Retention Route", "No fresh investment; existing investments continue until their retention periods end"],
             ["Corporate debt securities", "Excludes government securities and municipal bonds"],
             ["Repealed", "Master Direction on non-resident debt investment dated 7 January 2025 and consolidated circulars"]])
         + ul("<strong>Not stated in the circular:</strong> which account (NRE, NRO or FCNR) must fund the purchase, any change to non-repatriation investment, or new rules for NRIs in government securities - confirm with your bank before investing.",
              "<strong>What NRIs could already buy:</strong> see " + L("bonds", "can an NRI invest in bonds") + " and " + L("options", "NRI investment options") + ".",
              "<strong>Other December updates:</strong> see " + L("news", "India tax and cross-border news, December 2026") + ".")),
        ("/ What it means in practice", "For investors and issuers.",
         ul("<strong>NRIs and OCIs:</strong> a wider range of listed and unlisted corporate bonds and NCDs, without the FPI registration process.",
            "<strong>Repatriation:</strong> investments made on repatriation basis can be repatriated subject to FEMA, so the funding trail matters.",
            "<strong>Tax:</strong> interest is taxable in India with TDS for non-residents, and treaty rates need a TRC and Form 10F - see " + L("bonds", "NRI bond tax") + ".",
            "<strong>Indian companies:</strong> a wider pool of non-resident individual subscribers for NCDs, alongside other routes such as " + L("ocd", "debentures and ECB") + ".",
            "<strong>Foreign companies in India:</strong> see the " + L("dbg", "doing business in India guide") + " for funding routes.",
            "<strong>Bank and depository:</strong> AD banks and custodians handle reporting; keep KYC and investment records ready.")
         + call_box("non-resident bond investment", ["Eligibility and repatriation check",
                                                    "TDS, DTAA rate and TRC / Form 10F",
                                                    "Return filing for interest and gains",
                                                    "Issuer-side FEMA review for NCDs",
                                                    "NRE / NRO account planning"],
                    "Status, bonds, account, repatriation need.")
         + sources("RBI A.P. (DIR Series) Circular No. 31 (RBI/2026-27/325) dated 4 December 2026 and the Reserve Bank of India (Non-resident Investment in Debt Instruments) Directions, 2026; TaxGuru reproduction of the Directions; FEM (Debt Instruments) Regulations, 2019; site guides on NRI bonds and investment options.")),
    ],
    faqs=[("Can NRIs invest in corporate bonds in India without FPI registration?", "Yes. From 4 December 2026, NRIs and OCIs can invest on repatriation basis in all corporate debt securities eligible for FPIs without FPI registration."),
          ("Are there investment limits for NRIs in corporate bonds now?", "No. The RBI circular says these NRI and OCI investments are without any investment limits."),
          ("Can a foreign individual who is not an NRI or OCI buy Indian bonds?", "Yes. Individual non-residents can invest on repatriation basis in debt instruments eligible for FPIs, without FPI registration and without limits."),
          ("What is the Single Access Route?", "A single route for FPI investment in all corporate debt securities except money market instruments, introduced by the 4 December 2026 Directions."),
          ("Does this change government securities for NRIs?", "The new permission covers corporate debt securities, which exclude government securities; existing NRI routes for G-secs continue."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your status and planned investment. Or book a call directly.")],
    related=[(P["bonds"], "Can an NRI invest in bonds"),
             (P["options"], "NRI investment options in India"),
             (P["news"], "India tax and cross-border news, December 2026"),
             (P["ocd"], "Debentures, OCDs and ECB")],
    cta_h="Investing in Indian bonds from abroad?", cta_b=C,
    keywords="rbi non-resident investment in debt instruments directions 2026, nri corporate bonds without fpi registration, oci invest corporate bonds india, single access route fpi, rbi circular 4 december 2026 debt, nri ncd investment 2026, foreign individual invest indian bonds, voluntary retention route discontinued, rbi a.p. dir circular 31 2026, nri bonds no limit",
    desc="RBI Debt Instruments Directions 2026 (4 Dec): NRIs and OCIs can buy all FPI-eligible corporate bonds on repatriation basis without FPI registration or limits; other individual non-residents too; Single Access Route for FPIs; VRR closed to new money.",
    howto={"name": "How an NRI can use the new corporate bond route", "description": "Check, fund, invest, report.", "steps": [
        {"name": "Check", "text": "Confirm NRI, OCI or other non-resident status and that the bond is FPI-eligible."},
        {"name": "Fund", "text": "Agree the funding account and repatriation basis with your bank."},
        {"name": "Invest", "text": "Buy through your broker, depository participant or the issue, with KYC in place."},
        {"name": "Report", "text": "Track TDS on interest, claim treaty rates where eligible and report in the return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZG complete")
