# -*- coding: utf-8 -*-
"""Batch ZZZS (8 Dec 2026): Reinstating an administratively dissolved, cancelled or void US LLC / corporation from India - Wyoming reinstatement
and Delaware revival - priority sweep ac400 (7 Dec) found 'wyoming llc reinstatement', 'how to reinstate a dissolved llc', 'delaware llc revival',
'delaware certificate of revival', 'llc administratively dissolved what now' across markets; site has no reinstatement page (user priority: US
incorporation).
Verified / sourced: Wyoming - an LLC can be administratively dissolved for not filing its annual report / paying license tax or for not keeping a
registered agent; it may apply for reinstatement within two years of the dissolution date (Wyoming Secretary of State reinstatement form; Harbor
Compliance; Northwest Registered Agent); delinquent annual reports and license tax must be brought current; a registered agent change is filed on a
separate form, not on the reinstatement; after two years a new entity is needed (secondary sources - stated as 'generally'). Delaware - an LLC's
certificate of formation is cancelled if it fails to pay the annual tax for three years from the due date (6 Del. C. s18-1108); revival by a
Certificate of Revival with past-due tax, penalties and interest (Delaware Division of Corporations forms; Northwest; Delaware Inc.); a corporation
whose charter becomes void for unpaid franchise tax or unfiled annual reports is revived under DGCL s312 with all annual franchise tax reports filed
(Division of Corporations 'Certificate for Revival of Charter'). Federal filings are separate from state status (general). Fees NOT stated."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "reinstate-administratively-dissolved-us-llc-from-india-2026-wyoming-reinstatement-2-years-delaware-certificate-of-revival-cancelled-void-corporation-section-312"

P = {
    "wy": "us-incorporation-in-wyoming.html",
    "annual": "us-state-annual-reports-and-franchise-tax-for-indian-owned-llcs-and-corporations-2026-delaware-wyoming-texas-2-65-million-california-deadlines.html",
    "gs": "delaware-certificate-of-good-standing-and-change-registered-agent-from-india-2026-short-long-form-order-online-processing-franchise-tax-llc-corporation.html",
    "ra": "what-is-registered-agent.html",
    "close": "close-us-llc-or-c-corp-from-india-2026-delaware-certificate-of-cancellation-dissolution-final-return-form-5472-close-ein-irs-odi-closure.html",
    "f5472": "form-5472-penalty-abatement-reasonable-cause-form-843-foreign-owned-us-llc-2026.html",
    "books": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the entity name and state, the status shown on the state register, the "
     "date it lapsed, which annual reports or taxes were missed, and whether the bank or payment processor has raised it. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="How to Reinstate an Administratively Dissolved US LLC from India (2026): Wyoming Reinstatement Within Two Years, Delaware Certificate of Revival for Cancelled LLCs, and Reviving a Void Delaware Corporation",
    em="state status and IRS filings are separate - fixing one does not fix the other.",
    kicker="/ Indian founders with a US LLC or corporation that lapsed for missed annual reports, taxes or registered agent &middot; US incorporation &middot; Updated 2026-12-08",
    lead=("<strong>A US LLC or corporation loses its good standing when it misses state annual reports or taxes, or stops keeping a registered agent. In Wyoming the Secretary of State can administratively dissolve the LLC, and it may apply for reinstatement within two years of the dissolution date, bringing delinquent annual reports and license tax current; a registered agent change goes on a separate form. "
          "In Delaware an LLC's certificate of formation is cancelled if the annual tax is unpaid for three years, and it is brought back by filing a Certificate of Revival with the past-due tax, penalties and interest; a Delaware corporation whose charter is void is revived under section 312 of the General Corporation Law after filing all missing annual franchise tax reports. "
          "Reinstatement fixes state status only - IRS filings such as Form 5472 for foreign-owned single-member LLCs are a separate obligation. "
          "CA Durgesh Chavda's team checks the entity's status, brings state and federal filings current, and handles reinstatement or an orderly closure for Indian-owned US companies.</strong>"),
    sections=[
        ("/ Wyoming vs Delaware - how a lapsed entity comes back", "As described by the state filing offices and statutes.",
         table(["Point", "Wyoming LLC", "Delaware LLC", "Delaware corporation"], [
             ["Why it lapses", "Missed annual report or license tax; no registered agent", "Annual tax unpaid", "Franchise tax unpaid or annual report not filed"],
             ["Status", "Administratively dissolved", "Cancelled after three years of non-payment", "Charter void"],
             ["How it returns", "Application for reinstatement", "Certificate of Revival", "Certificate for Revival of Charter (DGCL s312)"],
             ["Time limit", "Within two years of dissolution", "Check current Division of Corporations rules", "Check current Division of Corporations rules"],
             ["Bring current", "Delinquent annual reports and license tax", "Past-due tax, penalties and interest", "All annual franchise tax reports and tax"]])
         + ul("<strong>Annual report calendar:</strong> see " + L("annual", "US state annual reports and franchise tax") + ".",
              "<strong>Wyoming basics:</strong> see " + L("wy", "US incorporation in Wyoming") + "; registered agents explained in " + L("ra", "what is a registered agent") + ".")),
        ("/ Practical points for Indian owners", "Fix the state, then the IRS, then the bank.",
         ul("<strong>Check the register first:</strong> the state search shows the exact status and date, which decides the route.",
            "<strong>Registered agent:</strong> if the agent resigned or was not renewed, appoint one before or alongside reinstatement.",
            "<strong>Good standing proof:</strong> banks and payment processors often ask for a fresh certificate - see " + L("gs", "certificate of good standing") + ".",
            "<strong>IRS is separate:</strong> missed Form 5472 / pro forma 1120 years still need filing - see " + L("f5472", "Form 5472 penalty relief") + ".",
            "<strong>Not worth saving?</strong> close it properly instead - see " + L("close", "closing a US LLC or C corp") + ".",
            "<strong>Indian side:</strong> ODI reporting should reflect the entity's actual status, whether revived or closed.")
         + call_box("US entity reinstatement", ["Status check on the state register",
                                                 "Delinquent annual reports and taxes",
                                                 "Reinstatement or revival filing",
                                                 "IRS Form 5472 / 1120 catch-up",
                                                 "Good standing for bank and payments"],
                    "Entity, state, status, lapse date.")
         + sources("Wyoming Secretary of State - Application for Certificate of Reinstatement; Delaware Code Title 6 s18-1108 and Division of Corporations Certificate of Revival forms; Delaware General Corporation Law s312 (revival of charter); Harbor Compliance and Northwest Registered Agent reinstatement guides; site guides on US company compliance.")),
    ],
    faqs=[("How do I reinstate a Wyoming LLC?", "File an application for reinstatement with the Wyoming Secretary of State within two years of the dissolution date, with the delinquent annual reports and license tax brought current; a registered agent change is filed separately."),
          ("What if more than two years have passed in Wyoming?", "Reinstatement is generally no longer available and a new entity may be needed - check the current Secretary of State rules before deciding."),
          ("When is a Delaware LLC cancelled?", "When its annual tax remains unpaid for three years from the due date; it can be brought back with a Certificate of Revival and payment of past-due tax, penalties and interest."),
          ("How is a void Delaware corporation revived?", "By filing a Certificate for Revival of Charter under section 312 of the Delaware General Corporation Law, after filing all missing annual franchise tax reports and paying the tax."),
          ("Does reinstatement fix my IRS filings?", "No. State status and federal filings are separate; missed Form 5472 or Form 1120 years still need to be filed."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the entity name, state and current status. Or book a call directly.")],
    related=[(P["annual"], "US state annual reports and franchise tax"),
             (P["gs"], "Delaware certificate of good standing"),
             (P["close"], "Close a US LLC or C corp from India"),
             (P["books"], "US bookkeeping and tax compliance")],
    cta_h="US company lost good standing?", cta_b=C,
    keywords="wyoming llc reinstatement, how to reinstate a wyoming llc, wyoming administratively dissolved llc, delaware llc revival, delaware certificate of revival, delaware llc cancelled annual tax, revive void delaware corporation, section 312 revival of charter, reinstate dissolved llc from india, llc not in good standing what to do",
    desc="Reinstating a lapsed US LLC or corporation from India (2026): Wyoming reinstatement within two years of administrative dissolution, Delaware Certificate of Revival for LLCs cancelled after three years of unpaid annual tax, reviving a void Delaware corporation under DGCL s312, and catching up IRS filings.",
    howto={"name": "How to reinstate a lapsed US LLC", "description": "Check, appoint, file, catch up.", "steps": [
        {"name": "Check", "text": "Search the state register for the exact status and lapse date."},
        {"name": "Appoint", "text": "Make sure a registered agent is in place."},
        {"name": "File", "text": "File the reinstatement or revival with delinquent reports and taxes."},
        {"name": "Catch up", "text": "File missed IRS returns such as Form 5472, then get a good standing certificate for the bank."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZS complete")
