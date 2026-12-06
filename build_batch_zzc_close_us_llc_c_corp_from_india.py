# -*- coding: utf-8 -*-
"""Batch ZZC (7 Dec 2026): close a US LLC or C-corp from India - priority sweep ac379 (7 Dec) found 'steps to dissolve delaware llc', 'administrative
dissolution delaware llc', 'closing ein with irs', 'irs closing ein number', 'ein closing letter' in all 7 markets; no site page on closing a US
entity (user priority: US incorporation / US taxation).
Verified (2+ sources): a Delaware LLC is closed by filing a Certificate of Cancellation, and the Division of Corporations will not approve it while
annual tax is owed - the full year's tax must be paid first (Delaware Inc; LegalZoom; UpCounsel; Nolo; LLC University); a Delaware corporation files
a Certificate of Dissolution and must be current on franchise tax and annual reports (Delaware Inc; LegalZoom); the IRS does not cancel an EIN but
closes the business account on request after final returns, by a letter giving the legal name, EIN, address and reason (IRS closing a business
guidance; Delaware Inc / LegalZoom 'cancel the EIN') - stated as closing the account; final federal return marked final (Form 1120, or pro forma
1120 with Form 5472 for a foreign-owned single-member LLC; partnership return for multi-member LLC); corporations generally file Form 966 within 30
days of the resolution to dissolve - stated generally; abandoning the entity leaves annual taxes, penalties and filing duties running (Delaware Inc;
echai). India side ODI closure reporting stated generally. No fees or state amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 7 December 2026."
SLUG = "close-us-llc-or-c-corp-from-india-2026-delaware-certificate-of-cancellation-dissolution-final-return-form-5472-close-ein-irs-odi-closure"

P = {
    "books": "us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html",
    "f5472": "file-form-5472-foreign-owned-us-llc.html",
    "de": "delaware-franchise-tax-calculator.html",
    "boi": "boir-cta-us-llc-indian-owner.html",
    "odi": "best-ca-fema-odi-us-subsidiary-india.html",
    "ukclose": "uk-ltd-not-trading-make-it-dormant-or-strike-off-from-india-2026-dormant-accounts-confirmation-statement-hmrc-ds01-gazette-odi-closure.html",
    "inc": "us-company-registration-from-india-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your US entity type and state, formation date, which annual taxes and "
     "returns are up to date, bank and payment accounts still open, and your ODI filings in India. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Close a US LLC or C-Corp from India (2026): Delaware Certificate of Cancellation or Dissolution, Final Returns and Form 5472, Closing the EIN with the IRS, and ODI Closure",
    em="an abandoned US company keeps running up taxes and penalties - close it properly or keep it compliant.",
    kicker="/ Indian founders with a Delaware, Wyoming or other US LLC or C-corp they no longer need &middot; US company closure &middot; Updated 2026-12-07",
    lead=("<strong>Simply walking away from a US company does not close it - annual state taxes, reports and IRS filing duties keep accruing, and for a foreign-owned LLC a missed Form 5472 carries a USD 25,000 penalty. "
          "To close properly, bring state taxes and reports up to date, then file a Certificate of Cancellation for a Delaware LLC or a Certificate of Dissolution for a Delaware corporation (Delaware will not accept a cancellation while tax is owed). "
          "File the final federal return marked as final - Form 1120 for a C-corp, or the pro forma 1120 with Form 5472 for a foreign-owned single-member LLC - and corporations generally file Form 966 within 30 days of the decision to dissolve. "
          "Then ask the IRS to close the business account linked to the EIN, close US bank and payment accounts, and in India report the closure under the overseas investment rules. "
          "CA Durgesh Chavda's team runs the US closure filings and the Indian ODI reporting together.</strong>"),
    sections=[
        ("/ The closure checklist", "As commonly applied.",
         table(["Step", "What it involves"], [
             ["State taxes and reports", "Pay all annual tax and file reports due - Delaware will not cancel while tax is owed"],
             ["Delaware LLC", "File a Certificate of Cancellation"],
             ["Delaware corporation", "Board and stockholder approval, then a Certificate of Dissolution"],
             ["Final federal return", "Form 1120 (C-corp) or pro forma 1120 with Form 5472 (foreign-owned single-member LLC), marked final"],
             ["Corporations", "Form 966 generally within 30 days of the resolution to dissolve"],
             ["EIN", "IRS does not cancel the number but closes the business account on a written request"],
             ["Bank, Stripe, payroll, sales tax", "Close accounts and state registrations"],
             ["India (resident owners)", "Report closure / disinvestment to the AD bank under ODI rules"]])
         + ul("<strong>Catching up first:</strong> see " + L("books", "US bookkeeping and tax compliance") + " and " + L("f5472", "Form 5472 filing") + ".",
              "<strong>Delaware tax:</strong> see the " + L("de", "Delaware franchise tax calculator") + ".",
              "<strong>Beneficial ownership reporting:</strong> see " + L("boi", "BOI / CTA for Indian-owned LLCs") + ".")),
        ("/ Practical points", "From India.",
         ul("<strong>Do not just stop paying:</strong> the state can void or administratively dissolve the entity, but unpaid taxes and penalties remain.",
            "<strong>Collect and pay out:</strong> settle creditors and move remaining funds out before the bank account closes.",
            "<strong>Final books:</strong> close the books to the dissolution date so the final return is accurate.",
            "<strong>Keep records:</strong> state approvals, the final return and the IRS letter are your proof the entity is closed.",
            "<strong>India side:</strong> report the closure under the " + L("odi", "ODI rules") + " and reflect it in Schedule FA.",
            "<strong>Closing a UK company too?</strong> see " + L("ukclose", "UK Ltd dormant or strike off") + ".")
         + call_box("US company closure", ["Catch-up of missed state and IRS filings",
                                          "Delaware cancellation or dissolution",
                                          "Final Form 1120 / 5472 and Form 966",
                                          "Closing the IRS business account",
                                          "ODI closure reporting in India"],
                    "Entity, state, filing status, open accounts.")
         + sources("Delaware Division of Corporations practice as described by Delaware Inc, LegalZoom, UpCounsel, Nolo and LLC University (certificate of cancellation / dissolution, tax before cancellation); IRS guidance on closing a business account and final returns, Form 966; IRS Form 5472 instructions; site guides on US bookkeeping, Form 5472, BOI and ODI.")),
    ],
    faqs=[("How do I close a Delaware LLC from India?", "Pay all Delaware annual tax due, file a Certificate of Cancellation, file the final federal return and ask the IRS to close the business account; then report the closure in India under ODI rules."),
          ("Can I just stop paying and let the US company lapse?", "The state may void or dissolve it, but unpaid taxes, penalties and IRS filing duties remain - closing properly is safer."),
          ("How do I close an EIN?", "The IRS does not cancel an EIN, but it closes the business account linked to it when you send a letter with the legal name, EIN, address and reason, after final returns."),
          ("What final returns are needed?", "Form 1120 marked final for a C-corp, or the pro forma 1120 with Form 5472 for a foreign-owned single-member LLC; corporations generally also file Form 966."),
          ("What about India?", "Indian-resident owners report the closure or disinvestment to their AD bank under the overseas investment rules and update Schedule FA."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with entity, state and filing status. Or book a call directly.")],
    related=[(P["books"], "US bookkeeping and tax compliance"),
             (P["f5472"], "File Form 5472"),
             (P["odi"], "ODI for a US subsidiary"),
             (P["inc"], "US company registration from India")],
    cta_h="Need to close your US company?", cta_b=C,
    keywords="close us llc from india, dissolve delaware llc steps, delaware certificate of cancellation, dissolve delaware c corp, closing ein with irs, irs closing ein letter, final form 5472 pro forma 1120, form 966 corporate dissolution, administrative dissolution delaware llc, us company closure odi india",
    desc="Close a US LLC or C-corp from India (2026): pay Delaware tax, file a Certificate of Cancellation (LLC) or Dissolution (corporation), file final Form 1120 or pro forma 1120 with 5472, Form 966 for corporations, ask the IRS to close the EIN account, and report ODI closure in India.",
    howto={"name": "How to close a US company from India", "description": "Catch up, file, close, report.", "steps": [
        {"name": "Catch up", "text": "Pay state taxes and file any missed state and IRS filings."},
        {"name": "File", "text": "File the Delaware Certificate of Cancellation or Dissolution and the final federal return."},
        {"name": "Close", "text": "Ask the IRS to close the EIN account and close bank, payment and state accounts."},
        {"name": "Report", "text": "Report the closure under the Indian ODI rules and update Schedule FA."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch ZZC complete")
