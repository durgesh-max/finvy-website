# -*- coding: utf-8 -*-
"""Batch TH (1 Dec 2026): Partnership firm dissolution in India - modes, settlement of accounts, Registrar notice, tax and closure checklist.
Statute text (Indian Partnership Act, 1932): dissolution by agreement (s.40), compulsory dissolution (s.41), on contingencies such as expiry of
term, completion of venture, death or insolvency of a partner (s.42), by notice for a partnership at will (s.43), by the court (s.44); partners
remain liable to third parties until public notice of dissolution (s.45); settlement of accounts (s.48); notice to the Registrar of Firms on
dissolution of a registered firm (s.63). Tax: old section 9B (deemed transfer when a partner receives a capital asset or stock-in-trade on
dissolution or reconstitution, at fair market value) corresponds to section 8 of the Income-tax Act, 2025 (Income Tax Department section 8
page; TaxTMI notes). Old 45(4) counterpart reported as section 67(10) in one ICAI branch presentation - not stated as a number; page says a
corresponding provision exists. GST closure via REG-16 / GSTR-10 per site page. No fees; no amounts."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 1 December 2026."
SLUG = "partnership-firm-dissolution-india-2026-section-40-44-partnership-act-settlement-of-accounts-registrar-notice-tax-section-8-old-9b-gst-closure"

P = {
    "reg": "partnership-firm-registration-india-online-documents-certificate-form-1-registrar-of-firms-2026.html",
    "tax": "partnership-firm-tax-rate-india-2026-30-percent-40b-remuneration-audit-limit-itr-5-due-date.html",
    "gst": "gst-registration-cancellation-reg-16-reg-19-gstr-10-revocation-reg-21-certificate-download-2026.html",
    "llp": "llp-vs-partnership-firm-india-2026-liability-tax-compliance-registration-fdi-conversion.html",
    "map": "income-tax-act-2025-section-mapping-old-vs-new-54-is-82-80c-is-123-nri.html",
    "closellp": "how-to-close-llp-india-strike-off-form-24-rule-37-not-carrying-business-one-year-pending-form-8-form-11-c-pace-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the partnership deed, the reason for dissolution, the latest "
     "balance sheet, the list of assets and liabilities, and GST / PAN / TAN details. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Partnership Firm Dissolution in India (2026): Modes under Sections 40 to 44, Settlement of Accounts, Registrar Notice, Tax under Section 8 (old 9B) and GST Closure",
    em="the deed ends the firm - the accounts, notices and tax decide whether it ends cleanly.",
    kicker="/ Partners in registered and unregistered firms &middot; Business closure &middot; Updated 2026-12-01",
    lead=("<strong>A partnership firm can be dissolved by agreement, compulsorily, on contingencies such as expiry of term or death of a partner, by notice where the partnership is at will, or by the court - sections 40 to 44 of the Indian Partnership Act, 1932. "
          "Accounts are then settled under section 48, a registered firm notifies the Registrar of Firms, and partners stay liable to outsiders until public notice is given. "
          "On the tax side, assets or stock given to partners are taxed as a deemed transfer at fair market value - old section 9B, now section 8 of the Income-tax Act, 2025.</strong>"),
    sections=[
        ("/ How a firm is dissolved", "Indian Partnership Act, 1932.",
         table(["Mode", "Section", "When"], [
             ["By agreement", "40", "All partners consent, or as the deed provides"],
             ["Compulsory", "41", "Insolvency of partners or the business becoming unlawful"],
             ["On contingencies", "42", "Expiry of term, completion of venture, death or insolvency of a partner (subject to contract)"],
             ["By notice", "43", "Partnership at will - written notice by a partner"],
             ["By the court", "44", "On a partner's suit, on grounds such as misconduct or losses"]])
         + ul("<strong>Public notice:</strong> partners remain liable to third parties until public notice of dissolution (section 45).",
              "<strong>Settlement of accounts:</strong> losses, then outside debts, then partner advances and capital (section 48).",
              "<strong>Registered firms:</strong> notify the Registrar of Firms of the dissolution (section 63) - see " + L("reg", "firm registration") + ".")),
        ("/ Tax and closure checklist", "Close every registration.",
         ul("<strong>Assets to partners:</strong> a capital asset or stock given to a partner is a deemed transfer at fair market value - section 8 of the 2025 Act (old 9B).",
            "<strong>Payments above capital:</strong> the old section 45(4) rule on amounts above a partner's capital balance has a corresponding provision in the 2025 Act - see " + L("map", "section mapping") + ".",
            "<strong>Final return:</strong> the firm files its return for the final year - see " + L("tax", "firm tax and ITR-5") + ".",
            "<strong>GST:</strong> cancel registration and file the final return - see " + L("gst", "GST cancellation") + ".",
            "<strong>TDS / TAN and PAN:</strong> file pending TDS returns, then surrender TAN and PAN.",
            "<strong>Banks and licences:</strong> close accounts and cancel shop, trade and professional tax registrations.")
         + call_box("dissolving a partnership firm", ["Dissolution deed drafting",
                                                      "Settlement of accounts",
                                                      "Deemed transfer tax computation",
                                                      "GST, TDS and PAN closure",
                                                      "Final return filing"],
                    "Deed, reason, balance sheet, assets, registrations.")
         + sources("Indian Partnership Act, 1932 sections 40 to 45, 48 and 63; Income-tax Act, 2025 section 8 (old section 9B, Income-tax Act, 1961); Income Tax Department section pages; TaxTMI, Taxmann commentary; site partnership, GST and closure pages.")),
    ],
    faqs=[("How can a partnership firm be dissolved in India?", "By agreement, compulsorily, on contingencies, by notice for a partnership at will, or by the court - sections 40 to 44 of the Indian Partnership Act, 1932."),
          ("How are accounts settled on dissolution?", "Under section 48: losses first, then outside debts, then partner advances and capital, with any surplus shared among partners."),
          ("Is tax payable when assets go to partners on dissolution?", "Yes. It is a deemed transfer at fair market value - section 8 of the Income-tax Act, 2025 (old section 9B)."),
          ("Do partners remain liable after dissolution?", "To third parties, until public notice of dissolution is given (section 45)."),
          ("Does a registered firm need to inform the Registrar?", "Yes, the dissolution is notified to the Registrar of Firms under section 63."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the deed, balance sheet and registrations. Or book a call directly.")],
    related=[(P["tax"], "Partnership firm tax rate and ITR-5"),
             (P["reg"], "Partnership firm registration"),
             (P["gst"], "GST registration cancellation"),
             (P["closellp"], "How to close an LLP")],
    cta_h="Dissolving a partnership firm?", cta_b=C,
    keywords="partnership firm dissolution india, dissolution of partnership firm procedure, section 40 to 44 partnership act, settlement of accounts section 48, dissolution deed, tax on dissolution of firm, section 9b section 8 income tax act 2025, partnership firm closure gst pan, registrar of firms dissolution notice, close partnership firm 2026",
    desc="Partnership firm dissolution in India: modes under sections 40-44 of the Partnership Act, settlement of accounts (section 48), Registrar notice (section 63), deemed transfer tax under section 8 of the 2025 Act (old 9B), GST, TDS and PAN closure checklist.",
    howto={"name": "How to dissolve a partnership firm", "description": "Agree, settle, notify, close.", "steps": [
        {"name": "Agree", "text": "Execute a dissolution deed or follow the mode that applies."},
        {"name": "Settle accounts", "text": "Realise assets, pay debts, settle partners under section 48."},
        {"name": "Notify", "text": "Registrar of Firms and public notice."},
        {"name": "Close registrations", "text": "Final return, GST, TDS, PAN, bank and licences."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch TH complete")
