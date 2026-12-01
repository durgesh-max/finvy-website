# -*- coding: utf-8 -*-
"""Batch VG (1 Dec 2026): Is poultry farming and fish farming income taxable? Verified: poultry and fish farming income is generally business
income, not agricultural income - mere connection with land not enough (IndiaFilings; BankBazaar; iPleaders; ITAT order treating fish
farming as business income; site agricultural income page) - one explainer (5paisa) is inconsistent - attributed as conflicting.
44AD presumptive per site shop page. GST: live poultry (0105), live fish and fresh or chilled fish (0301 / 0302 / 0304 fresh), and birds'
eggs in shell (0407) exempt under Notification 2/2017-Central Tax (Rate) (Taxmanagementindia; TaxGuru poultry article; taxheal;
Maharashtra GST consolidated notification); chicken meat entry amended by 42/2017 - position NOT stated. Section 23 - no registration if
only wholly exempt goods (statute; site dairy page). No fees, no amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "is-poultry-farming-fish-farming-income-taxable-india-2026-not-agricultural-income-business-income-44ad-gst-live-poultry-fresh-fish-eggs-exempt"

P = {
    "dairy": "is-dairy-farming-income-taxable-india-2026-milk-sale-not-agricultural-income-business-income-44ad-gst-fresh-milk-exempt-no-registration-ghee-paneer.html",
    "agri": "agricultural-income-tax-india-2026-exempt-partial-integration-5000-calculation-farmland-sale.html",
    "agst": "gst-on-agricultural-produce-india-farm-produce-exemption-warehousing-storage-transport-gta-definition-processing-agriculturist-2026.html",
    "shop": "income-tax-for-shop-owners-small-traders-india-section-44ad-8-percent-6-percent-digital-3-crore-limit-itr-4-upi-notice-gst-2026.html",
    "upi": "gst-notice-for-upi-transactions-small-traders-bank-receipts-registration-threshold-exempt-goods-how-to-reply-2026.html",
    "books": "books-of-accounts-for-sole-proprietorship-india-section-44aa-limits-2-5-lakh-25-lakh-specified-profession-rule-6f-retention-penalty-271a-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your yearly sales of birds, eggs or fish, buyer or integrator "
     "statements, bank statements, crop income details and any notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Is Poultry Farming and Fish Farming Income Taxable in India 2026? Not Agricultural Income - Business Income, Presumptive 44AD, and GST on Live Poultry, Fish and Eggs",
    em="poultry and fish farming are businesses - only crop income stays exempt.",
    kicker="/ Poultry farmers, egg producers, fish and prawn farmers &middot; Income tax and GST &middot; Updated 2026-12-01",
    lead=("<strong>Income from poultry farming and fish farming is generally taxable as business income in India, not exempt agricultural income - a mere connection with land does not make an activity agriculture, and a tax tribunal has treated fish farming as business income. "
          "Such income can be taxed under presumptive section 44AD (6% of digital and 8% of cash receipts as profit), now under new section numbers in the Income-tax Act, 2025. "
          "For GST, live poultry, live and fresh fish and eggs in shell are exempt under Notification 2/2017-Central Tax (Rate), so a farmer selling only these does not need GST registration.</strong>"),
    sections=[
        ("/ The rules at a glance", "How the income is treated.",
         table(["Topic", "Position"], [
             ["Poultry farming income", "Business income - not agricultural income"],
             ["Fish farming income", "Business income - treated so by a tax tribunal"],
             ["Conflicting view", "Some explainers list poultry under agricultural income - most sources and case law disagree"],
             ["Crop income", "Still exempt agricultural income, reported separately"],
             ["Presumptive tax", "44AD: 6% digital / 8% cash receipts; limit INR 2 crore, or INR 3 crore if cash is within 5%"],
             ["GST - live poultry", "Exempt"],
             ["GST - live and fresh fish", "Exempt (fresh or chilled; processed forms differ)"],
             ["GST - eggs in shell", "Exempt"],
             ["GST registration", "Not needed if you supply only wholly exempt goods (section 23)"]])
         + ul("<strong>Dairy is similar:</strong> see " + L("dairy", "is dairy farming income taxable") + ".",
              "<strong>Agricultural income rules:</strong> see " + L("agri", "agricultural income tax") + ".",
              "<strong>Processed products:</strong> dressed meat, frozen or processed fish can be taxed differently - check before you start selling them.")),
        ("/ What farmers should do", "Practical points.",
         ul("<strong>Separate the incomes:</strong> keep crop income and poultry or fish income records apart.",
            "<strong>Collect statements:</strong> buyer, trader or integrator statements show your sales.",
            "<strong>Use presumptive tax if it suits:</strong> see " + L("shop", "presumptive tax under 44AD") + "; if profit is lower, " + L("books", "maintain books") + ".",
            "<strong>Bank credits:</strong> large credits can trigger notices; reconcile them - see " + L("upi", "notices on bank receipts") + ".",
            "<strong>Farm services:</strong> GST on related services is covered in " + L("agst", "GST on agricultural produce") + ".",
            "<strong>File the return:</strong> show farm business income separately from exempt crop income.")
         + call_box("poultry and fish farming tax", ["Agricultural vs business income review",
                                                     "Presumptive income tax return",
                                                     "GST registration check",
                                                     "Notice replies on bank credits",
                                                     "Record-keeping setup"],
                    "Sales of birds, eggs or fish, buyer statements, bank statements, notices.")
         + sources("Income-tax Act, 1961 and Income-tax Act, 2025 (agricultural income, presumptive taxation); ITAT order on fish farming as business income; Notification 2/2017-Central Tax (Rate) as amended; CGST Act 2017 section 23; IndiaFilings, BankBazaar, iPleaders, TaxGuru, Taxmanagementindia, taxheal.")),
    ],
    faqs=[("Is poultry farming income agricultural income?", "Generally no. Poultry farming is treated as a business, so its income is taxable; crop income stays exempt."),
          ("Is fish farming income taxable in India?", "Yes. Fish farming income is generally business income, as a tax tribunal has held."),
          ("Can poultry or fish farmers use presumptive taxation?", "Yes. Section 44AD treats 6% of digital and 8% of cash receipts as profit, within the turnover limit."),
          ("Is GST payable on live chickens, fish and eggs?", "No. Live poultry, live and fresh fish and eggs in shell are exempt under Notification 2/2017-Central Tax (Rate)."),
          ("Does a poultry farmer need GST registration?", "Not if only wholly exempt goods are supplied; taxable products above the threshold need registration."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your sales statements and bank statements. Or book a call directly.")],
    related=[(P["dairy"], "Is dairy farming income taxable?"),
             (P["agri"], "Agricultural income tax"),
             (P["shop"], "Presumptive tax under 44AD"),
             (P["agst"], "GST on agricultural produce")],
    cta_h="Poultry or fish farmer?", cta_b=C,
    keywords="is poultry farming income taxable, poultry farm income tax india, fish farming income tax, fish farming agricultural income, prawn farming income tax, poultry income agricultural or business, gst on live chicken, gst on fresh fish, gst on eggs, poultry farmer 44ad",
    desc="Is poultry or fish farming income taxable in India 2026? Generally business income, not agricultural income (tribunal on fish farming; conflicting explainer attributed); presumptive 44AD 6% / 8%; live poultry, live and fresh fish and eggs in shell GST exempt under Notification 2/2017 - no registration if only exempt goods.",
    howto={"name": "How a poultry or fish farmer can file taxes", "description": "Separate, total, choose, file.", "steps": [
        {"name": "Separate", "text": "Split crop income from poultry or fish income."},
        {"name": "Total", "text": "Add sales from buyer statements and bank credits."},
        {"name": "Choose", "text": "Use 44AD presumptive tax or regular books."},
        {"name": "File", "text": "Report farm business income separately from exempt crop income."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch VG complete")
