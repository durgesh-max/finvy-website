# -*- coding: utf-8 -*-
"""Batch ZZZZH (8 Dec 2026): Person resident in India vs person resident outside India under FEMA - section 2(v) and 2(w), the 182-day
preceding-year test, the purpose / intention exclusions, entities and branches, and why FEMA status differs from income-tax residence.
Priority sweep ac407 (8 Dec) found 'definition of person resident outside india under fema' in all 7 markets (coverage 0.33); several site
pages mention section 2(v) but none is a definition page (user priority: FEMA consultant, NRI taxation).
Verified / sourced: FEMA section 2(v)(i) - person residing in India for more than 182 days during the preceding financial year, excluding a
person who has gone out of or stays outside India for employment, business or vocation outside India, or any other purpose indicating an
intention to stay outside India for an uncertain period, and excluding a person who has come to or stays in India otherwise than for
employment, business or vocation in India or a purpose indicating intention to stay for an uncertain period; 2(v)(ii)-(iv) bodies corporate
registered in India and offices / branches / agencies; 2(w) person resident outside India means a person who is not resident in India (RBI FEMA
notification text; Taxmann; Income Tax Department 'Provisions of income tax law and FEMA useful for non-residents'; TaxGuru; Deutsche Bank NRI
page). Preceding-year test and intent-based immediate change (Taxmann; Business Standard via Magzter). Karnataka High Court July 2026 - purpose
of stay equally decisive (SCC Online summary; Mondaq). Income-tax residence under the Income-tax Act 2025 uses its own tests - no section
numbers stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "person-resident-outside-india-under-fema-definition-section-2w-vs-person-resident-in-india-2v-182-days-preceding-year-intention-test-nri-returning-2026"

P = {
    "work": "can-nri-work-in-india-fema-resident-on-arrival-tax-day-count-remote-work-oci-2026.html",
    "conv": "nri-nre-nro-conversion-returning-india-2026.html",
    "rules": "fema-rules-for-nri-2026-savings-account-nro-property-agricultural-land-investment-repatriation-penalty.html",
    "bank": "can-foreigner-open-bank-account-in-india-resident-nro-nre-snrr-oci-tourist-company-2026.html",
    "prop": "can-foreign-company-or-foreigner-buy-property-land-in-india-fema-rules-branch-subsidiary-lease-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your travel dates for the last two financial years, the purpose "
     "of moving (job, business, study, family), your passport or OCI status and the accounts or investments you hold in India. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Person Resident Outside India Under FEMA (2026): Section 2(w) Definition vs Person Resident in India - 182 Days, Preceding Year and Intention",
    em="FEMA looks at the previous financial year and at why you moved - so status can change the day you leave or arrive.",
    kicker="/ NRIs, returning Indians, OCI holders and foreign nationals &middot; FEMA and NRI advisory &middot; Updated 2026-12-08",
    lead=("<strong>Under section 2(w) of the Foreign Exchange Management Act, 1999, a person resident outside India is simply a person who is not resident in India. Section 2(v) defines a person resident in India: an individual who resided in India for more than 182 days during the preceding financial year - but not someone who has gone out of India, or stays outside India, for employment, business or vocation outside India, or for any other purpose indicating an intention to stay outside India for an uncertain period. Equally, a person who comes to India for a purpose other than employment, business or a stay of uncertain duration is not resident even after 182 days. "
          "Because the test uses the preceding year and the purpose of the move, a person who leaves India to take up a job abroad is generally treated as resident outside India from departure, and a returning NRI who comes back to settle is generally resident from arrival; the Karnataka High Court has held (July 2026, as summarised by SCC Online) that purpose of stay is as decisive as day count. "
          "Section 2(v) also covers companies and bodies registered in India and offices, branches and agencies, depending on where they are and who controls them. FEMA status is separate from income-tax residence, which uses its own tests. "
          "CA Durgesh Chavda's team determines FEMA and income-tax status together for NRIs, returning Indians, OCI holders and foreign nationals, and fixes bank accounts and investments to match.</strong>"),
    sections=[
        ("/ Section 2(v) and 2(w) in one table", "Per the FEMA text (RBI) and Income Tax Department guidance for non-residents.",
         table(["Who", "FEMA status", "Why"], [
             ["Leaves India for a job or business abroad", "Resident outside India, generally from departure", "Purpose shows stay outside India for uncertain period"],
             ["Returns to India to settle or work", "Resident in India, generally from arrival", "Purpose shows stay in India for uncertain period"],
             ["Visitor over 182 days, no settling purpose", "Can remain resident outside India", "Stay not for employment, business or uncertain period"],
             ["Company or body registered in India", "Resident in India", "Section 2(v)(ii)"],
             ["Indian office or branch controlled from abroad", "Resident in India", "Section 2(v)(iii)"],
             ["Foreign office or branch controlled from India", "Resident in India", "Section 2(v)(iv)"]])
         + ul("<strong>Working in India as an NRI:</strong> see " + L("work", "can an NRI work in India") + ".",
              "<strong>Accounts after a status change:</strong> see " + L("conv", "NRE / NRO conversion on return") + ".",
              "<strong>Foreign nationals:</strong> see " + L("bank", "bank accounts for foreigners") + " and " + L("prop", "property rules for foreigners") + ".")),
        ("/ FEMA status vs income-tax residence", "Two laws, two tests - the same person can fall differently under each.",
         ul("<strong>FEMA:</strong> preceding financial year day count plus purpose of the move; status can change on the day of departure or arrival.",
            "<strong>Income tax:</strong> the Income-tax Act 2025 applies its own day-count tests to the tax year, with categories such as resident but not ordinarily resident.",
            "<strong>Why it matters:</strong> FEMA status decides which bank accounts you may hold (resident, NRE, NRO), how you can invest and what you may repatriate.",
            "<strong>Common mismatch:</strong> a returning NRI can be resident under FEMA from arrival while still not ordinarily resident for income tax.",
            "<strong>Keep evidence:</strong> job offer or relocation letters, visa and travel records support the purpose test.",
            "<strong>NRI FEMA rules overview:</strong> see " + L("rules", "FEMA rules for NRIs") + ".")
         + call_box("FEMA status help", ["FEMA residential status opinion",
                                         "Income-tax status alongside",
                                         "NRE / NRO / resident account changes",
                                         "Investment and repatriation review",
                                         "Compounding if a lapse occurred"],
                    "Travel dates, purpose, accounts.")
         + sources("Foreign Exchange Management Act, 1999 - sections 2(v) and 2(w) (RBI FEMA notification text); Income Tax Department - Provisions of income tax law and FEMA useful for non-residents; Taxmann and TaxGuru on residential status under FEMA; Deutsche Bank NRI banking - FEMA residential status; SCC Online and Mondaq on the Karnataka High Court ruling on section 2(v) (July 2026); site guides on NRI accounts and FEMA rules.")),
    ],
    faqs=[("What is a person resident outside India under FEMA?", "Under section 2(w) of FEMA, a person resident outside India is a person who is not resident in India as defined in section 2(v)."),
          ("Who is a person resident in India under FEMA?", "An individual who resided in India for more than 182 days in the preceding financial year, excluding those who left or stay outside India for employment, business or an uncertain period, and excluding those in India without such a purpose; plus Indian-registered bodies and certain offices and branches."),
          ("Does FEMA status change when I leave India for a job?", "Generally yes - a person leaving India to take up employment abroad is treated as resident outside India from departure because of the purpose of the move."),
          ("When does a returning NRI become resident under FEMA?", "Generally from arrival, if the return is to take up employment, carry on business or stay for an uncertain period."),
          ("Is FEMA residence the same as income-tax residence?", "No. FEMA uses the preceding year and purpose; the Income-tax Act 2025 uses its own day-count tests, so status can differ."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with travel dates, purpose of the move and accounts held in India. Or book a call directly.")],
    related=[(P["work"], "Can an NRI work in India"),
             (P["conv"], "NRE / NRO conversion on return"),
             (P["rules"], "FEMA rules for NRIs"),
             (P["bank"], "Bank accounts for foreigners in India")],
    cta_h="Unsure of your FEMA status?", cta_b=C,
    keywords="person resident outside india under fema, definition of person resident outside india, section 2(w) fema, person resident in india fema section 2(v), fema residential status, 182 days fema preceding financial year, fema vs income tax residence, returning nri fema status, nri fema definition, uncertain period fema",
    desc="Person resident outside India under FEMA section 2(w) vs person resident in India under 2(v): 182 days in the preceding year, purpose and uncertain-period exclusions, entities and branches, and how it differs from income-tax residence (2026).",
    howto={"name": "How to work out FEMA residential status", "description": "Count, purpose, entity, align.", "steps": [
        {"name": "Count", "text": "Count days in India in the preceding financial year."},
        {"name": "Purpose", "text": "Check why you left or came: employment, business or a stay of uncertain duration."},
        {"name": "Entity", "text": "For businesses, check where the body, office or branch is and who controls it."},
        {"name": "Align", "text": "Match bank accounts, investments and repatriation to the status, and check income-tax status separately."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZH complete")
