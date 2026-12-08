# -*- coding: utf-8 -*-
"""Batch ZA8 (8 Dec 2026): IRS Notice CP2000 (underreported income) for Indians in the US, US citizens in India and NRIs with US
income - what it is (a proposal, not a bill), why it arrives (W-2 / 1099-B / 1099-INT / 1099-K mismatch, RSU cost basis missing),
response window (30 days, 60 days if living outside the US), agree / partly agree / disagree, Document Upload Tool, how to spot a scam,
what happens if you ignore it (CP3219A notice of deficiency, 90 days / 150 days if addressed outside the US to petition the Tax Court),
and paying through an IRS payment plan (short-term up to 180 days; long-term online for individuals owing USD 50,000 or less).
Priority sweep ac419 (8 Dec) found 'irs notice cp2000 pay online' (0.40), 'irs cp2000 notice email / scam / sample', 'irs notice cp2000
meaning / extension', 'is irs notice cp2000 legit' and 'irs installment agreement' variants in all 7 markets; no site page mentions
CP2000 or installment agreements (Grep 0). User priority: US taxation.
Sourced: IRS Topic no. 652 (respond within 30 days of the notice date or 60 days if outside the US; Document Upload Tool, fax or mail);
IRS FS-2018-11 / 'IRS explains CP2000 notices' (proposal based on third-party information, not an audit); IRC 6213(a) (90 days, 150 days
if addressed outside the US) via Credit Karma / Greenback; IRS 'Payment plans installment agreements' and Online Payment Agreement page
(short-term up to 180 days; long-term online for individuals owing USD 50,000 or less in combined tax, penalties and interest). IRS user
fees deliberately not quoted. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 8 December 2026."
SLUG = "irs-notice-cp2000-underreported-income-2026-meaning-how-to-respond-from-india-30-or-60-days-is-it-a-scam-rsu-1099-b-mismatch-cp3219a-payment-plan"

P = {
    "notices": "irs-notices-for-indian-owned-us-companies-and-nris-2026-cp14-cp504-cp161-cp2100-cp2100a-b-notice-cp575-what-they-mean-how-to-respond-from-india.html",
    "x": "form-1040-x-amended-tax-return-2026-instructions-where-to-mail-from-india-e-file-wheres-my-amended-return-deadline-1040-nr-amend-f1-h1b-indians.html",
    "f1116": "form-1116-foreign-tax-credit-for-indian-taxes-2026-who-must-file-300-600-election-passive-vs-general-india-april-march-year-mismatch-accrual-carryover-us-citizens-green-card.html",
    "uscit": "us-citizen-living-in-india-taxes-2026-file-in-both-countries-feie-132900-foreign-tax-credit-fbar-fatca-pfic-schedule-fa-rnor.html",
    "nra": "who-is-a-nonresident-alien-for-us-tax-purposes-2026-substantial-presence-test-183-days-green-card-test-f1-j1-exempt-form-8843-8840-dual-status-1040-nr-indians.html",
    "h1b": "h1b-holders-returning-to-india-tax-rnor-401k-2026.html",
    "dual": "ca-for-nri-us-citizen-dual-tax-india-us-coordinated.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with a scan of the CP2000 (all pages), the return for that year, "
     "and the forms it lists (W-2, 1099-B, 1099-INT, 1099-K, brokerage statements). Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="IRS Notice CP2000 (2026): What It Means and How to Respond from India or the US",
    em="it is a proposed change, not a bill or an audit - but silence turns it into one.",
    kicker="/ Indians in the US, US citizens in India and NRIs with US income &middot; US taxation &middot; Updated 2026-12-08",
    lead=("<strong>An IRS CP2000 is a notice of underreported income: the IRS matched your return against information sent by employers, banks and brokers (W-2, 1099-INT, 1099-DIV, 1099-B, 1099-K and similar) and proposes extra tax, interest and possibly penalties because something does not match. "
          "It is not a bill and not an audit. You respond on the enclosed response form - agreeing, partly agreeing or disagreeing with documents - within 30 days of the notice date, or 60 days if you live outside the United States, through the IRS Document Upload Tool, fax or mail. "
          "A common trigger for Indian professionals is a stock sale reported on Form 1099-B without the correct cost basis, such as RSU shares already taxed through the W-2. "
          "If you do not respond, the IRS can issue a statutory notice of deficiency (CP3219A); after that you have 90 days, or 150 days if the notice is addressed outside the US, to petition the Tax Court before the tax is assessed. "
          "A genuine CP2000 arrives by post, not email or text. CA Durgesh Chavda's team reviews CP2000 notices, prepares the response with supporting documents and, where tax is due, aligns it with any foreign tax credit and the Indian return.</strong>"),
    sections=[
        ("/ What a CP2000 is and how to respond", "Read it, check it, answer it on time.",
         table(["Step", "What to do", "Watch for"], [
             ["Confirm it is genuine", "A CP2000 comes by post with your name and the tax year; check it in your IRS online account if needed", "IRS does not start contact by email, text or social media about a CP2000"],
             ["Check every line", "Compare each item the IRS lists with your return and source documents", "Income reported twice, wrong cost basis, income belonging to someone else"],
             ["Agree", "Sign the response form and pay, or set up a payment plan", "Interest keeps running until paid"],
             ["Partly agree or disagree", "Explain line by line and attach evidence (broker cost-basis statements, corrected forms)", "Send copies, not originals"],
             ["Respond on time", "30 days from the notice date, 60 days if living outside the US", "Deadline runs from the printed date, not when the post reaches India"],
             ["Need more time", "Contact the number on the notice before the deadline", "Note the date, name and what was agreed"]])
         + ul("<strong>Not an audit:</strong> the IRS describes the CP2000 as a proposal based on third-party information; an accepted explanation closes it.",
              "<strong>Do not file a 1040-X</strong> for the same items unless the notice tells you to - respond to the CP2000 instead. For other errors on the same year, see " + L("x", "Form 1040-X amended return") + ".",
              "<strong>Related notices:</strong> CP2000 deals with mismatched income; balance-due and collection notices (CP14, CP504) and EIN notices are explained in " + L("notices", "IRS notices for NRIs and Indian-owned US companies") + ".")),
        ("/ Common triggers for Indians, ignoring it, and paying", "Where mismatches come from and what follows.",
         ul("<strong>RSU and ESPP sales:</strong> brokers often report a zero or missing cost basis on Form 1099-B for shares already taxed as wages, so the IRS treats the full sale price as gain. The fix is evidence of the correct basis, not extra tax.",
            "<strong>Interest and dividends:</strong> 1099-INT or 1099-DIV income from a US account left open after returning to India - see " + L("h1b", "H-1B holders returning to India") + ".",
            "<strong>Residency status:</strong> a nonresident who filed the wrong return type can face mismatches - see " + L("nra", "who is a nonresident alien") + ".",
            "<strong>Foreign tax already paid:</strong> if extra US tax is due on Indian-source income, check whether a credit is available - see " + L("f1116", "Form 1116 foreign tax credit for Indian taxes") + ".",
            "<strong>If you ignore it:</strong> the IRS can send a statutory notice of deficiency (CP3219A). You then have 90 days to petition the US Tax Court, or 150 days if the notice is addressed to you outside the US (IRC 6213(a)); after that the tax is assessed and collection notices follow.",
            "<strong>Paying:</strong> pay online, or apply for an IRS payment plan - a short-term plan gives up to 180 days, and individuals owing USD 50,000 or less in combined tax, penalties and interest can generally apply for a long-term plan online. Penalties and interest continue until the balance is paid.")
         + call_box("IRS CP2000 notice", ["Whether the proposed change is right", "Cost basis and RSU / ESPP evidence", "Response letter and documents", "Extension and deadlines from India", "Payment plan or foreign tax credit if tax is due"],
                    "All pages of the CP2000, the return for that year, W-2s, 1099s and brokerage statements.")
         + sources("IRS Topic no. 652, Notice of underreported income - CP2000 (respond within 30 days of the notice date or 60 days if living outside the US; IRS Document Upload Tool, fax or mail); IRS fact sheet FS-2018-11 and 'IRS explains CP2000 notices' (proposal based on third-party information returns, not an audit); IRC section 6213(a) (90 days, or 150 days if addressed outside the US, to petition the Tax Court after a notice of deficiency) as summarised by Credit Karma and Greenback; IRS Payment plans (installment agreements) and Online Payment Agreement pages (short-term plan up to 180 days; long-term online plan for individuals owing USD 50,000 or less).")),
    ],
    faqs=[
        ("What is an IRS CP2000 notice?", "It is a notice of underreported income. The IRS compared your return with W-2, 1099 and similar forms from third parties and proposes changes because something does not match. It is a proposal, not a bill and not an audit."),
        ("How long do I have to respond to a CP2000?", "Respond within 30 days of the date on the notice, or 60 days if you live outside the United States. If you need more time, contact the IRS at the number on the notice before the deadline."),
        ("Is a CP2000 a scam if it comes by email?", "A genuine CP2000 is sent by post. The IRS does not start contact about a CP2000 by email, text or social media, so treat those messages as suspicious and check your IRS online account."),
        ("Why did I get a CP2000 after selling RSUs?", "Brokers often report a zero or missing cost basis on Form 1099-B for shares already taxed as wages. The IRS then treats the whole sale price as gain. Respond with evidence of the correct basis."),
        ("What happens if I ignore a CP2000?", "The IRS can issue a statutory notice of deficiency (CP3219A). You then have 90 days to petition the Tax Court, or 150 days if the notice is addressed outside the US, after which the tax is assessed and collection follows."),
        ("How do I start?", C),
    ],
    related=[(P["notices"], "IRS notices for NRIs and Indian-owned US companies"), (P["x"], "Form 1040-X amended return"), (P["f1116"], "Form 1116 foreign tax credit"), (P["dual"], "CA for US citizen NRIs")],
    cta_h="Answer a CP2000 before it becomes a bill",
    cta_b="CA Durgesh Chavda's team checks the IRS figures, prepares the response with evidence and handles deadlines from India.",
    keywords="irs notice cp2000, cp2000 meaning, how to respond to cp2000, cp2000 scam, cp2000 60 days outside us, rsu cost basis 1099-b cp2000, cp3219a notice of deficiency, irs installment agreement, irs payment plan, ca durgesh chavda",
    desc="IRS CP2000 notice 2026: what underreported income means, responding in 30 days (60 if outside the US), RSU 1099-B cost basis mismatches, spotting scams, CP3219A and Tax Court deadlines, and IRS payment plans.",
    howto={"name": "How to respond to an IRS CP2000 notice", "description": "Verify, compare, respond, follow up.", "steps": [
        {"name": "Verify", "text": "Confirm the notice is genuine (sent by post) and note the response date - 30 days, or 60 days if living outside the US."},
        {"name": "Compare", "text": "Check each item the IRS lists against your return, W-2s, 1099s and broker cost-basis statements."},
        {"name": "Respond", "text": "Agree, partly agree or disagree on the response form, attach evidence and send it by the Document Upload Tool, fax or mail."},
        {"name": "Follow up", "text": "Pay or set up a payment plan if tax is due, and act at once on any CP3219A notice of deficiency."}]},
)]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZA8 complete")
