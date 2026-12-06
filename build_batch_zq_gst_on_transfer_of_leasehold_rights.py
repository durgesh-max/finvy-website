# -*- coding: utf-8 -*-
"""Batch ZQ (6 Dec 2026): GST on transfer / assignment of leasehold rights - demand sweep ac372 (6 Dec) found 'gst on transfer of leasehold rights',
'gst on transfer of leasehold land', 'gst on transfer of development rights' in all 7 markets; no site page mentioned leasehold rights.
Verified (2+ sources): Gujarat High Court (Gujarat Chamber of Commerce and Industry batch, 3 January 2025) held that assignment of leasehold rights
in a GIDC industrial plot with the building on it is a transfer of an interest in immovable property, not a supply of service liable to GST (EY
alert; Taxmann; SCC Online); Bombay High Court took the same view (Aerocom Cushions, MIDC plot) (Taxmann; Lakshmikumaran and Sridharan); the
Supreme Court dismissed the Revenue's SLPs - Bombay matter 22 May 2026, Gujarat batch 21 July 2026 - without a detailed merits ruling, and
declined to clarify a standalone transfer of development rights without land, leaving that question open (TaxGuru; Taxscan; CAclubindia;
Lakshmikumaran and Sridharan) - stated with the 'not a merits ruling' caveat. Fresh lease rent / premium from the lessor is a separate supply,
linked to site rent and real-estate pages, no rates restated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 6 December 2026."
SLUG = "gst-on-transfer-of-leasehold-rights-india-2026-gidc-midc-plot-assignment-not-taxable-supreme-court-dismisses-slp-development-rights-open"

P = {
    "re": "gst-on-real-estate-india-under-construction-flat-1-percent-5-percent-affordable-housing-land-deduction-completion-certificate-brokerage-2026.html",
    "rent": "gst-on-rent-residential-commercial-property-reverse-charge-18-percent-registered-tenant-landlord-2026.html",
    "dep": "gst-on-security-deposit-india-2026-refundable-rent-deposit-not-taxable-until-applied-section-2-31-adjusted-forfeited-deposit-circular-178.html",
    "hub": "gst-notices-and-litigation-hub-india-2026-drc-01c-asmt-10-audit-summons-74a-drc-07-128a-appeal-apl-01-gstat-stage-by-stage-guide.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the lease and assignment deed, the industrial corporation or lessor, the "
     "date of transfer, whether a building was included, and any GST notice or demand received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST on Transfer of Leasehold Rights in India (2026): Assignment of GIDC and MIDC Plots Not Taxable, Supreme Court Dismisses Revenue Appeals, and Development Rights Still Open",
    em="selling the lease is selling an interest in land - not supplying a service.",
    kicker="/ Factory owners, industrial plot holders, buyers of leasehold units and real estate investors &middot; GST &middot; Updated 2026-12-06",
    lead=("<strong>Assigning long-term leasehold rights in an industrial plot - typically a GIDC or MIDC plot, often with the factory building on it - is a transfer of an interest in immovable property, not a supply of service, and GST does not apply to the assignment. "
          "The Gujarat High Court held this on 3 January 2025 and the Bombay High Court agreed; the Supreme Court then dismissed the Revenue's appeals against both (22 May 2026 for the Bombay matter, 21 July 2026 for the Gujarat batch). "
          "Two cautions: a dismissal of an appeal is not a detailed ruling on the law, and the Supreme Court expressly left open whether a standalone transfer of development rights, without the land, is taxable. "
          "Rent or premium paid to the lessor itself under a lease is a separate question with its own rules.</strong>"),
    sections=[
        ("/ Where things stand", "As commonly reported.",
         table(["Transaction", "GST position"], [
             ["Assignment of leasehold rights in an industrial plot (GIDC / MIDC) with building", "Not a supply of service - no GST (Gujarat and Bombay High Courts)"],
             ["Revenue appeals to the Supreme Court", "Dismissed - 22 May 2026 (Bombay) and 21 July 2026 (Gujarat batch)"],
             ["Nature of the dismissal", "Not a detailed merits ruling - argue from the High Court reasoning"],
             ["Standalone transfer of development rights without land", "Left open by the Supreme Court"],
             ["Rent or lease premium paid to the lessor", "Separate supply - see GST on rent and real estate"],
             ["Old demands raised on assignments", "Can be challenged relying on these rulings"]])
         + ul("<strong>Rent and leasing:</strong> see " + L("rent", "GST on residential and commercial rent") + ".",
              "<strong>Real estate transactions:</strong> see " + L("re", "GST on real estate") + ".",
              "<strong>Deposits in leases:</strong> see " + L("dep", "GST on security deposit") + ".")),
        ("/ Practical steps", "For sellers, buyers and notice recipients.",
         ul("<strong>Deed wording:</strong> describe the transaction as an assignment of leasehold rights in land and building, matching the industrial corporation approval.",
            "<strong>Separate components:</strong> where the price also covers plant, machinery or stock, those parts may be taxable supplies of goods - split them clearly.",
            "<strong>Transfer fees to the corporation:</strong> charges paid to the lessor for approving the transfer are a separate question - review them on their own terms.",
            "<strong>Pending notices:</strong> cite the High Court rulings and the Supreme Court dismissals in replies and appeals - see the " + L("hub", "GST notices hub") + ".",
            "<strong>Development rights:</strong> do not assume the same answer for TDR or development rights without land.",
            "<strong>Income tax and stamp duty:</strong> the assignment still has capital gains and stamp duty consequences - plan them separately.")
         + call_box("leasehold transfers and GST", ["Deal structuring and deed review",
                                                    "Split of land, building and movable assets",
                                                    "Replies to GST demands on assignments",
                                                    "Capital gains on the assignment",
                                                    "Development rights advice"],
                    "Deed, lessor, date, components, notices.")
         + sources("Gujarat High Court, Gujarat Chamber of Commerce and Industry batch (3 January 2025); Bombay High Court, Aerocom Cushions (MIDC plot); Supreme Court orders dismissing Revenue SLPs (22 May 2026 and 21 July 2026) as reported by TaxGuru, Taxscan, CAclubindia, Taxmann and Lakshmikumaran and Sridharan; EY and SCC Online commentary; site GST guides.")),
    ],
    faqs=[("Is GST applicable on transfer of leasehold rights?", "Assignment of long-term leasehold rights in an industrial plot with building has been held to be a transfer of immovable property, not a supply - so no GST, per the Gujarat and Bombay High Courts."),
          ("Did the Supreme Court decide the leasehold GST issue?", "It dismissed the Revenue's appeals on 22 May 2026 and 21 July 2026, so the High Court rulings stand, but the dismissals are not detailed rulings on the law."),
          ("Is GST payable on transfer of development rights?", "That question was left open - the Supreme Court declined to clarify a standalone transfer of development rights without land."),
          ("What if I received a GST demand on a leasehold assignment?", "Reply or appeal relying on the High Court rulings and the Supreme Court dismissals, with the deed and corporation approvals."),
          ("Does this cover rent paid to the lessor?", "No. Rent or premium paid to the lessor under the lease is a separate supply with its own GST rules."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the deed and any notice. Or book a call directly.")],
    related=[(P["re"], "GST on real estate"),
             (P["rent"], "GST on rent"),
             (P["dep"], "GST on security deposit"),
             (P["hub"], "GST notices and litigation hub")],
    cta_h="Selling or buying a leasehold plot?", cta_b=C,
    keywords="gst on transfer of leasehold rights, gst on assignment of leasehold rights, gst on transfer of leasehold land, gidc leasehold transfer gst, midc plot transfer gst, supreme court leasehold rights gst slp dismissed, gujarat chamber of commerce gst leasehold, gst on transfer of development rights, leasehold assignment immovable property gst, gst demand leasehold assignment reply",
    desc="GST on transfer of leasehold rights (2026): assignment of GIDC / MIDC leasehold plots with building is a transfer of immovable property, not a supply - Gujarat and Bombay High Courts; Supreme Court dismissed Revenue appeals in May and July 2026; development rights left open.",
    howto={"name": "How to handle GST on a leasehold rights transfer", "description": "Document, split, defend, plan.", "steps": [
        {"name": "Document", "text": "Word the deed as an assignment of leasehold rights in land and building with lessor approval."},
        {"name": "Split", "text": "Separate any plant, machinery or stock, which may be taxable goods."},
        {"name": "Defend", "text": "Answer any GST demand citing the High Court rulings and Supreme Court dismissals."},
        {"name": "Plan", "text": "Work out capital gains and stamp duty on the assignment separately."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZQ complete")
