# -*- coding: utf-8 -*-
"""Batch NC (29 Nov 2026): Share swaps in India - Indian company shares exchanged for foreign or Indian company shares; FEMA
rules after the August 2024 amendment (rule 9A of the FEM (Non-debt Instruments) Rules, 2019 permitting cross-border FDI-ODI
swaps), pricing and valuation, government approval for land-border-country investors, ODI-side compliance, and income tax
(a swap is a taxable transfer unless done through a tax-neutral amalgamation or demerger; full value of consideration, section
50CA and section 56(2)(x) fair value rules; treaty relief for non-residents).
Demand: sweep ac293 (29 Nov 2026), all 7 markets: 'share swap in india', 'share swap tax implications india', 'share swap tax
implications' (coverage 0.50). Swaps appear only in passing on flip, downstream investment and valuation pages. Founders doing
flips and reverse flips, foreign acquirers paying in stock, and Indian groups acquiring abroad need structuring help. User steer
19 Nov / 26 Nov 2026.
Facts (verified by web search 29 Nov 2026 - Nishith Desai note of 12 September 2024, AZB Partners note of 20 January 2025,
Majmudar & Partners 10 September 2024, AMSS, Deloitte 'cross-border share swaps simplified'): the August 2024 amendment inserted
rule 9A into the NDI Rules, allowing an Indian company to issue equity instruments to a non-resident against a swap of equity
capital of a foreign company, and allowing transfers of an Indian company's equity instruments between residents and
non-residents in exchange for swapped equity instruments; earlier, issue against swap was limited to shares of Indian companies;
swaps follow the NDI pricing guidelines with valuation by a SEBI-registered merchant banker or investment banker; investment from
an entity of a country sharing a land border with India, or whose beneficial owner is from such a country, needs government
approval, and other entry route and sectoral conditions apply; the ODI leg must comply with the Overseas Investment rules and
regulations, 2022; a share swap outside a tax-neutral merger or demerger is taxable in India, subject to treaty benefits for
foreign shareholders. Income-tax Act, 1961: exchange is a transfer (section 2(47)); unquoted shares - section 50CA fair market
value floor for the transferor and section 56(2)(x) for the recipient where consideration is below fair market value. The same
concepts continue in the Income-tax Act, 2025 under new section numbers. No court-case claims, no fees, no portal menu paths.
advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "share-swap-india-fema-rule-9a-fdi-odi-cross-border-swap-valuation-capital-gains-tax-50ca-56-2-x-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the companies involved and where each is "
     "incorporated, who holds the shares and their residence, the proposed swap ratio, the sectors involved, whether any investor "
     "is from a country sharing a land border with India, and the purpose (flip, reverse flip, acquisition or group "
     "restructuring). Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Share Swap in India (2026): FEMA Rule 9A Cross-Border FDI-ODI Swaps, Pricing and Valuation, Government Approval, and Tax Implications (Capital Gains, Section 50CA, Section 56(2)(x))",
    em="paying in shares instead of cash.",
    kicker="/ Founders doing flips or reverse flips, foreign acquirers paying in stock, Indian groups acquiring abroad &middot; FEMA and capital gains &middot; Updated 2026-11-29",
    lead=("<strong>A share swap pays for shares with other shares instead of cash. "
          "Since the August 2024 amendment (rule 9A of the FEMA Non-debt Instruments Rules, 2019), an Indian company can issue its shares to a non-resident in exchange for shares of a foreign company, and Indian company shares can be transferred between residents and non-residents against swapped shares - subject to pricing rules, a merchant banker valuation, sector and entry-route conditions, and government approval for investors linked to land-border countries. "
          "For tax, a swap is a transfer: capital gains arise on the value of the shares received, unless it is part of a tax-neutral amalgamation or demerger.</strong>"),
    sections=[
        ("/ FEMA rules for share swaps", "NDI Rules (rule 9A) and the Overseas Investment framework.",
         table(["Point", "Position"], [
             ["Indian shares for foreign shares", "Permitted since the August 2024 amendment (rule 9A)"],
             ["Transfers between residents and non-residents", "Permitted against swapped equity instruments"],
             ["Pricing", "NDI pricing guidelines apply"],
             ["Valuation", "By a SEBI-registered merchant banker or investment banker"],
             ["Land-border countries", "Government approval where the investor or its beneficial owner is from a country sharing a land border with India"],
             ["Other conditions", "Entry route, sectoral caps and reporting on the FDI side"],
             ["ODI leg", "Resident acquiring foreign shares must comply with the Overseas Investment rules and regulations, 2022"]])
         + ul("<strong>Before 2024:</strong> issue of shares against a swap was effectively limited to shares of Indian companies; cross-border swaps needed workarounds.",
              "<strong>Reporting:</strong> both the FDI and ODI legs have their own reporting forms and timelines - plan them together.")),
        ("/ Tax implications of a share swap", "Income-tax Act, 1961 and the Income-tax Act, 2025.",
         ul("<strong>A swap is a transfer:</strong> exchanging shares is a transfer, so the person giving up shares has capital gains based on the value of the shares received.",
            "<strong>Fair value floors:</strong> for unquoted shares, section 50CA can deem the consideration to be fair market value where it is lower, and section 56(2)(x) can tax the recipient where shares are received for less than fair market value.",
            "<strong>Tax-neutral alternatives:</strong> swaps carried out as part of a qualifying amalgamation or demerger can be exempt; a standalone swap generally is not.",
            "<strong>Non-resident shareholders:</strong> tax on gains from Indian shares may be reduced by a tax treaty, subject to the treaty's conditions and anti-abuse rules.",
            "<strong>Resident receiving foreign shares:</strong> the foreign shares must be reported in Schedule FA of the income tax return, and later dividends and gains are taxable in India.",
            "<strong>Cost for the future:</strong> the value used on the swap generally becomes the cost of the new shares for a later sale - document the valuation.")
         + call_box("share swaps and cross-border restructuring", ["FEMA rule 9A and ODI eligibility review",
                                                                  "Valuation coordination and pricing",
                                                                  "Capital gains, 50CA and 56(2)(x) analysis",
                                                                  "Treaty review for foreign shareholders",
                                                                  "FDI and ODI reporting"],
                    "Companies and countries, shareholders and residence, swap ratio, sectors, land-border link, purpose.")
         + sources("FEM (Non-debt Instruments) Rules, 2019 (rule 9A, inserted August 2024) and FEM (Overseas Investment) Rules and Regulations, 2022; Income-tax Act, 1961 (sections 2(47), 45, 50CA and 56(2)(x)) and the corresponding provisions of the Income-tax Act, 2025; Nishith Desai, AZB Partners, Majmudar & Partners and Deloitte notes on cross-border share swaps; site flip, reverse-flip, amalgamation and FEMA valuation pages.")),
    ],
    faqs=[("What is a share swap?", "A transaction where shares of one company are paid for with shares of another company instead of cash - for example, a foreign company issuing its shares to Indian shareholders in exchange for their shares in an Indian company."),
          ("Are cross-border share swaps allowed under FEMA?", "Yes. Since the August 2024 amendment, rule 9A of the Non-debt Instruments Rules allows an Indian company to issue equity instruments to a non-resident against a swap of a foreign company's shares, and allows transfers between residents and non-residents against swapped shares, subject to pricing, valuation, entry-route and sector conditions and the Overseas Investment rules."),
          ("Who values the shares in a share swap?", "Swaps follow the FEMA pricing guidelines, with valuation by a SEBI-registered merchant banker or investment banker."),
          ("Is a share swap taxable in India?", "Generally yes. Exchanging shares is a transfer, so capital gains arise on the value of the shares received. Swaps done as part of a qualifying amalgamation or demerger can be tax-neutral, and foreign shareholders may get treaty relief."),
          ("Do investors from neighbouring countries need approval for a share swap?", "Yes. Where the investor or its beneficial owner is from a country sharing a land border with India, government approval is needed."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the companies and countries, shareholders and their residence, the swap ratio, sectors, any land-border link and the purpose. Or book a call directly.")],
    related=[("ca-for-india-us-flip.html", "India-US flip support"),
             ("reverse-flip-india-fast-track-inbound-merger-section-233-rbi-tax-2026.html", "Reverse flip and inbound merger"),
             ("fema-valuation-report-india-foreign-investment-fair-value-validity-90-days-2026.html", "FEMA valuation report"),
             ("amalgamation-in-india-merger-of-companies-process-nclt-section-233-fast-track-tax-neutral-section-2-1b-47-vi-72a-losses-2026.html", "Amalgamation in India")],
    cta_h="Planning a share swap or flip?", cta_b=C,
    keywords="share swap in india, share swap tax implications india, share swap tax implications, cross border share swap india, fema rule 9a share swap, fdi odi swap, share swap valuation merchant banker, share swap capital gains, section 50ca share swap, section 56(2)(x) share swap, flip share swap",
    desc="Share swaps in India: FEMA rule 9A (August 2024) allows Indian shares to be issued or transferred against foreign company shares, with pricing, merchant banker valuation, entry-route and land-border approval rules; tax as a transfer with capital gains, section 50CA and 56(2)(x), and treaty relief.",
    howto={"name": "How to plan a share swap", "description": "Eligibility, valuation, tax, reporting.", "steps": [
        {"name": "Check FEMA eligibility", "text": "Rule 9A, entry route, sector caps, land-border approval and the ODI leg."},
        {"name": "Value the shares", "text": "Merchant banker or investment banker valuation under the pricing rules."},
        {"name": "Work out the tax", "text": "Capital gains on value received, 50CA and 56(2)(x), and treaty relief."},
        {"name": "Report", "text": "FDI and ODI reporting, and Schedule FA for residents holding foreign shares."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch NC complete")
