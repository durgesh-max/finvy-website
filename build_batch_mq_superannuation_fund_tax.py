# -*- coding: utf-8 -*-
"""Batch MQ (29 Nov 2026): Tax on an Indian employer-sponsored approved superannuation fund - employer contributions and the
INR 7.5 lakh combined limit, when withdrawals are exempt under section 10(13), what is taxable (refunds outside the exempt
cases, including on leaving the job), annuity / pension taxation, and transfer to NPS.
Demand: sweep ac282 (29 Nov 2026), all 7 markets: 'superannuation fund withdrawal taxability india' (coverage 0.25), 'superannuation
tax india', 'is superannuation in india taxable', 'is superannuation taxable' (0.50). No page on the site. Employees leaving jobs,
retiring or moving abroad need to plan withdrawals. User steer 26 Nov 2026: more call bookings.
Facts (verified by web search 29 Nov 2026 - Taxmann superannuation fund explainer (1961 and 2025 Acts), Business Today on the
INR 7.5 lakh limit, Income Tax Department exempt income / Fourth Schedule pages, BankBazaar, CAclubindia; matched to the site's
VRS page): employer contributions to a recognised provident fund, NPS and an approved superannuation fund are taxable as a
perquisite to the extent the aggregate exceeds INR 7.5 lakh in a year (from Budget 2020), with accretions on the excess also
taxable; payments from an approved superannuation fund are exempt under section 10(13) only in specified cases - on the death of
the beneficiary, to an employee in lieu of or commutation of an annuity on retirement at or after the specified age or on
incapacitation, a refund of contributions on death, and transfer of the balance to the employee's NPS account; other payments,
such as a refund of the employer's contributions and interest during the employee's lifetime outside those cases, are taxable and
the trustees deduct tax; the annuity (pension) received is taxable. The same rules continue in the Income-tax Act, 2025 under new
section numbers. No fees, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "superannuation-fund-tax-india-withdrawal-taxability-section-10-13-commutation-transfer-to-nps-7-5-lakh-limit-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the superannuation fund statement, your employer "
     "and service dates, whether you are retiring, resigning or moving abroad, the options the fund offers (commutation, "
     "annuity, transfer to NPS), and your Form 16. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Superannuation Fund Tax in India (2026): Is Withdrawal Taxable, Section 10(13) Exemptions, Commutation on Retirement, Transfer to NPS and the INR 7.5 Lakh Limit",
    em="the reason you withdraw decides the tax.",
    kicker="/ Employees with an employer superannuation fund - retiring, resigning or moving abroad &middot; Retirement benefits tax &middot; Updated 2026-11-29",
    lead=("<strong>Withdrawals from an approved superannuation fund are tax-free only in the cases section 10(13) lists - on death, a commuted lump sum on retirement or incapacity, and a transfer to your NPS account. "
          "Other withdrawals, such as taking back the employer's contributions and interest when you leave a job, are taxable, and the fund deducts tax. "
          "On the way in, employer contributions to PF, NPS and superannuation above INR 7.5 lakh a year in total are taxed as a perquisite.</strong>"),
    sections=[
        ("/ When is superannuation taxable?", "Section 10(13) of the Income-tax Act, 1961.",
         table(["Situation", "Tax"], [
             ["Payment on the employee's death", "Exempt"],
             ["Commuted lump sum on retirement at the specified age, or on incapacity", "Exempt"],
             ["Refund of contributions on death", "Exempt"],
             ["Transfer of the balance to your NPS account", "Exempt"],
             ["Refund of employer contributions and interest in other cases (for example on resigning)", "Taxable; the fund deducts tax"],
             ["Annuity or pension received", "Taxable"]])
         + ul("<strong>Contributions:</strong> employer contributions to PF, NPS and an approved superannuation fund above INR 7.5 lakh in a year in total are taxed as a perquisite, along with returns on the excess.",
              "<strong>New Act:</strong> the same rules continue in the Income-tax Act, 2025 from tax year 2026-27, under new section numbers.")),
        ("/ Choosing the right option", "Resigning, retiring or moving abroad.",
         ul("<strong>Changing jobs:</strong> transferring the balance to the new employer's fund, or to your NPS account, avoids the tax that a cash refund triggers.",
            "<strong>Retiring:</strong> compare the tax-free commuted lump sum with the taxable annuity, and the annuity providers on offer.",
            "<strong>Moving abroad:</strong> check the fund rules on non-residents, the tax on any refund, and whether a transfer to NPS keeps the money tax-efficient.",
            "<strong>Plan with other benefits:</strong> gratuity, leave encashment and VRS compensation in the same year change the overall tax picture.",
            "<strong>Check the deduction:</strong> confirm the tax deducted by the fund appears in your Form 26AS and AIS before filing.")
         + call_box("superannuation and retirement benefits", ["Withdrawal vs transfer vs annuity",
                                                               "Tax on refunds on leaving a job",
                                                               "INR 7.5 lakh perquisite computation",
                                                               "Exit-year planning with gratuity and VRS",
                                                               "NRI and moving-abroad options"],
                    "Fund statement, employer and dates, reason for exit, fund options, Form 16.")
         + sources("Income-tax Act, 1961 (sections 10(13) and 17(2)(vii)) and the corresponding provisions of the Income-tax Act, 2025; Income-tax Rules and the Fourth Schedule on approved superannuation funds; site VRS and retirement benefits, gratuity, leave encashment and foreign retirement account pages.")),
    ],
    faqs=[("Is superannuation fund withdrawal taxable in India?", "It depends on why you withdraw. Payments on death, a commuted lump sum on retirement or incapacity, and a transfer to your NPS account are exempt under section 10(13). Other withdrawals, such as a refund of the employer's contributions and interest when you leave a job, are taxable."),
          ("Is superannuation taxable when I resign?", "A cash refund of the employer's contributions and interest on resigning is outside the exempt cases, so it is taxable and the fund deducts tax. Transferring the balance to your new employer's fund or to your NPS account avoids that."),
          ("Is the superannuation pension taxable?", "Yes. The annuity or pension you receive is taxable. The commuted lump sum taken on retirement is exempt."),
          ("Are employer contributions to superannuation taxable?", "Only to the extent that employer contributions to PF, NPS and an approved superannuation fund together exceed INR 7.5 lakh in a year; the excess and the returns on it are taxed as a perquisite."),
          ("Can I transfer my superannuation fund to NPS?", "Yes, where the fund allows it, and the transfer is exempt from tax under section 10(13)."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the fund statement, employer and service dates, reason for exit, the fund's options and your Form 16. Or book a call directly.")],
    related=[("vrs-compensation-tax-india-5-lakh-exemption-section-10-10c-commuted-pension-gratuity-retirement-benefits-2026.html", "VRS compensation and retirement benefits tax"),
             ("gratuity-calculator-new-labour-codes-2026.html", "Gratuity calculator and tax-free limit"),
             ("leave-encashment-tax-exemption-section-10-10aa-25-lakh-new-regime-retirement-resignation-2026.html", "Leave encashment tax"),
             ("form-40-foreign-retirement-account-401k-ira-uk-pension-rrsp-super-defer-tax-india.html", "Foreign retirement accounts and Form 40")],
    cta_h="Leaving a job or retiring with a superannuation balance?", cta_b=C,
    keywords="superannuation fund withdrawal taxability india, superannuation tax india, is superannuation in india taxable, section 10(13) superannuation, superannuation on resignation tax, superannuation transfer to nps, employer contribution 7.5 lakh perquisite, superannuation pension tax",
    desc="Superannuation fund tax in India: withdrawals exempt under section 10(13) only on death, commuted lump sum on retirement or incapacity, or transfer to NPS; refunds on resigning taxable; pension taxable; employer contributions above INR 7.5 lakh (with PF and NPS) taxed as a perquisite.",
    howto={"name": "How to decide what to do with a superannuation balance", "description": "Reason, options, tax, file.", "steps": [
        {"name": "Identify the trigger", "text": "Retirement, resignation, incapacity or moving abroad."},
        {"name": "List the fund's options", "text": "Commutation, annuity, transfer to a new fund or NPS, refund."},
        {"name": "Compare the tax", "text": "Exempt routes vs a taxable refund; check the 7.5 lakh perquisite."},
        {"name": "File correctly", "text": "Match the fund's TDS in Form 26AS and AIS and report in your return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch MQ complete")
