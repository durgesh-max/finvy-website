# -*- coding: utf-8 -*-
"""Batch ZZZZB (8 Dec 2026): Social Security tax for H-1B workers from India - can it be refunded on leaving the US, when a refund is possible
(Form 843 / Form 8316 for F, J, M nonresident aliens wrongly taxed), no India-US totalization agreement, 40 credits for benefits.
Priority sweep ac405 (8 Dec) found 'social security tax refund for h1b visa holders' (coverage 0.43), 'ssn benefits for h1b' (0.33), 'social
security benefits for h1b' (0.50) in all 7 markets; site has US social security taxation in India, social security agreements list, F-1 FICA
and H-1B returnee pages, but no page on H-1B FICA refunds and credits (user priority: US taxation, NRI taxation).
Verified / sourced: IRS 'Taxation of alien individuals by immigration status - H-1B' and university / Sprintax guidance - H-1B workers are
subject to Social Security and Medicare taxes from the first day of employment, resident or nonresident; IRS 'Social Security tax / Medicare
tax and self-employment' - F-1, J-1, M-1 nonresident alien students generally exempt; if taxes withheld in error, ask the employer for a refund
first, then claim from the IRS on Form 843 with Form 8316 (IRS Form 8316; GWU, UT Austin, Emory guides); no US-India totalization agreement in
force (SSA agreements list; f1jobs, nriglobe, visaverge 2026); 40 credits generally needed for US retirement benefits. Correctly withheld tax
generally not refunded on leaving. Payment of benefits abroad depends on SSA rules - not stated; rates 6.2% / 1.45% are statutory. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "social-security-tax-refund-for-h1b-leaving-usa-india-2026-fica-no-totalization-agreement-40-credits-form-843-8316-f1-opt-wrongly-withheld"

P = {
    "h1b": "h1b-holders-returning-to-india-tax-rnor-401k-2026.html",
    "ssind": "us-social-security-taxable-in-india-dtaa-article-20-returning-nri.html",
    "agree": "india-social-security-agreements-list-2026-uk-double-contributions-convention-us-totalization-certificate-of-coverage.html",
    "f1": "f1-student-india-us-tax-treaty-article-21-standard-deduction-form-8843-fica-indian-tax-2026.html",
    "5071": "irs-letter-5071c-identity-verification-for-nris-and-h1b-returnees-2026-cp5071-4883c-5747c-5447c-verify-from-india-what-to-keep-ready-did-not-file.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your visa history (F-1, OPT, H-1B, green card), years worked in the US, "
     "Forms W-2 and the date you left or plan to leave. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Social Security Tax Refund for H-1B Workers Leaving the USA (2026): Can Indians Get FICA Back, and What Happens to the Credits?",
    em="Correctly withheld H-1B Social Security tax is generally not refunded on leaving; only tax withheld in error is.",
    kicker="/ H-1B workers, F-1 / OPT students and returning NRIs &middot; US taxation &middot; Updated 2026-12-08",
    lead=("<strong>H-1B workers are subject to US Social Security tax (6.2% of wages) and Medicare tax (1.45%) from their first day of work, whether they are resident or nonresident aliens for income tax, and correctly withheld amounts are generally not refunded when they leave the US. "
          "There is no US-India totalization agreement in force, so Indian H-1B workers cannot use a certificate of coverage to stay out of US Social Security, and US and Indian credits cannot be combined. US retirement benefits generally need 40 credits (about 10 years of covered work); credits already earned stay on the record if you leave. "
          "A refund is possible when tax was withheld in error - for example from an F-1, J-1 or M-1 student, including on OPT, who was still a nonresident alien. The IRS route is to ask the employer first, then file Form 843 with Form 8316 directly with the IRS, not with the tax return. "
          "CA Durgesh Chavda's team reviews visa history and W-2s, prepares FICA refund claims where tax was wrongly withheld, and plans the India-side tax for H-1B returnees.</strong>"),
    sections=[
        ("/ Refund or no refund", "Per IRS guidance on aliens and Social Security / Medicare tax.",
         table(["Situation", "FICA owed?", "Refund route"], [
             ["H-1B worker (resident or nonresident)", "Yes", "None for correct withholding"],
             ["F-1 / J-1 / M-1 student, nonresident alien (incl. OPT)", "Generally no", "Employer, then Form 843 + Form 8316"],
             ["Student who has become a resident alien", "Yes", "None for correct withholding"],
             ["Two employers, total over the annual wage base", "Excess withheld", "Credit on the US return"],
             ["Green card holder", "Yes", "None for correct withholding"],
             ["Left the US before 40 credits", "Paid", "No refund; credits stay on record"]])
         + ul("<strong>Student years:</strong> see " + L("f1", "F-1 students, treaty and FICA") + ".",
              "<strong>No India-US agreement:</strong> see " + L("agree", "India social security agreements") + ".",
              "<strong>Leaving the US:</strong> see " + L("h1b", "H-1B holders returning to India") + ".")),
        ("/ Practical points before and after you leave", "Records, credits and India tax.",
         ul("<strong>Check your record:</strong> create a my Social Security account while you still have US access and save your earnings statement.",
            "<strong>Keep W-2s and pay slips:</strong> they prove withholding if a refund or correction is needed later.",
            "<strong>Wrong withholding on OPT:</strong> ask the employer first, then claim from the IRS within the refund time limits.",
            "<strong>Benefits from abroad:</strong> whether US benefits can be paid while living in India depends on SSA rules for your citizenship - check the SSA Payments Abroad Screening Tool before relying on them.",
            "<strong>India tax on US Social Security:</strong> see " + L("ssind", "US Social Security taxation in India") + ".",
            "<strong>IRS letters after you leave:</strong> see " + L("5071", "IRS identity verification letters") + ".")
         + call_box("H-1B and FICA help", ["Visa history and FICA status check",
                                          "Form 843 + Form 8316 refund claims",
                                          "Excess withholding from two employers",
                                          "Final US return before leaving",
                                          "India residency and tax planning"],
                    "Visa history, W-2s, dates.")
         + sources("IRS - Taxation of alien individuals by immigration status (H-1B); IRS - Social Security tax / Medicare tax and self-employment (aliens); IRS Form 8316; SSA - international social security agreements; university international office guides (GWU, UT Austin, Emory) on FICA refunds; f1jobs, VisaVerge and NRI Globe on H-1B and totalization (2026).")),
    ],
    faqs=[("Can H-1B workers get Social Security tax refunded when they leave the US?", "Generally no. H-1B wages are subject to Social Security and Medicare tax, and correctly withheld amounts are not refunded on leaving."),
          ("Is there a US-India totalization agreement?", "No agreement is in force, so Indian workers cannot use a certificate of coverage to avoid US Social Security tax or combine US and Indian credits."),
          ("How many credits are needed for US Social Security benefits?", "Generally 40 credits, about 10 years of covered work. Credits already earned stay on the record after you leave."),
          ("When can FICA be refunded?", "When it was withheld in error, for example from an F-1, J-1 or M-1 student who was a nonresident alien. Ask the employer first, then file Form 843 with Form 8316."),
          ("Are F-1 OPT students exempt from FICA?", "Generally yes, while they are nonresident aliens under the student rules; once they become resident aliens or move to H-1B, FICA applies."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with visa history, years worked in the US and Forms W-2. Or book a call directly.")],
    related=[(P["h1b"], "H-1B holders returning to India"),
             (P["agree"], "India social security agreements"),
             (P["f1"], "F-1 students, treaty and FICA"),
             (P["ssind"], "US Social Security taxed in India")],
    cta_h="Worked on H-1B and wondering about FICA?", cta_b=C,
    keywords="social security tax refund for h1b visa holders, h1b social security refund when leaving usa, ssn benefits for h1b, social security benefits for h1b, fica refund h1b, us india totalization agreement, 40 credits social security, form 843 form 8316, f1 opt fica refund, social security for indians leaving us",
    desc="H-1B Social Security tax (2026): generally not refunded on leaving; no US-India totalization agreement; 40 credits for benefits; F-1 / J-1 / M-1 FICA withheld in error refunded via employer, then Form 843 + Form 8316.",
    howto={"name": "How to check whether H-1B or OPT FICA can be refunded", "description": "Status, records, claim, plan.", "steps": [
        {"name": "Status", "text": "List each year by visa and residency status: F-1, OPT, H-1B, resident or nonresident alien."},
        {"name": "Records", "text": "Collect W-2s and pay slips and save your Social Security earnings statement."},
        {"name": "Claim", "text": "If tax was withheld in error, ask the employer first, then file Form 843 with Form 8316 with the IRS."},
        {"name": "Plan", "text": "Note credits earned and plan India residency and tax on return."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZZZB complete")
