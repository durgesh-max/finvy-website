# -*- coding: utf-8 -*-
"""Batch MU (29 Nov 2026): Benami property in India - what a benami transaction is under the Prohibition of Benami Property
Transactions Act, 1988 as amended in 2016, the family and fiduciary exceptions (known sources), consequences (attachment and
confiscation, prosecution), and practical points for property bought in a spouse's, child's or relative's name.
Demand: sweep ac286 (29 Nov 2026), all 7 markets: 'what is benami transaction in simple words' (coverage 0.25), 'what is benami
property transactions' (0.33), 'benami property act 2016', 'what is benami property', 'what is benami property in india',
'benami property act 1988' (0.40-0.50). No page on the site. Families buying property in relatives' names and people receiving
notices need advice. User steer 26 Nov 2026: more call bookings.
Facts (verified by web search 29 Nov 2026 - Taxmann benami explainer, PRS India copy of the Benami Transactions (Prohibition)
Amendment Act, 2016, ICAI knowledge base, LatestLaws, ITATonline): a benami transaction includes property held by or transferred
to one person while the consideration is provided or paid by another, held for the immediate or future benefit of the person who
paid (section 2(9)); exceptions for property held by a karta or member of an HUF for the HUF out of known sources, by a person in a
fiduciary capacity, by an individual in the name of a spouse or child paid out of the individual's known sources, and in the name
of a brother, sister or lineal ascendant or descendant held jointly with the individual and paid out of the individual's known
sources; the amendment came into force on 1 November 2016; benami property is liable to attachment and confiscation through the
initiating officer and adjudicating authority; punishment under section 53 is rigorous imprisonment of not less than one year,
which may extend to seven years, and a fine which may extend to 25% of the fair market value of the property. No court-case
claims, no stamp duty or fee figures, no portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "benami-property-india-what-is-benami-transaction-act-1988-2016-amendment-spouse-child-known-sources-exceptions-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whose name the property is in, who paid for it "
     "and from which accounts, your relationship, when it was bought, how it has been reported in tax returns, and any notice "
     "received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="What Is Benami Property in India? (2026) Benami Transactions Under the 1988 Act as Amended in 2016, Spouse and Child Exceptions, Known Sources, Confiscation and Penalties",
    em="whose name, whose money, whose benefit.",
    kicker="/ Families buying property in a spouse's, child's or relative's name, and people facing benami notices &middot; Benami law &middot; Updated 2026-11-29",
    lead=("<strong>A benami transaction is one where property is held in one person's name but paid for by someone else, for that payer's benefit. "
          "Since the 2016 amendment (in force from 1 November 2016), benami property can be attached and confiscated, and a benami transaction can lead to rigorous imprisonment of one to seven years and a fine of up to 25% of the property's fair market value. "
          "Buying in a spouse's or child's name, or jointly with a sibling or parent, is allowed if you pay from known sources.</strong>"),
    sections=[
        ("/ What counts as benami", "Section 2(9) of the Prohibition of Benami Property Transactions Act.",
         table(["Situation", "Benami?"], [
             ["Property in A's name, paid by B for B's benefit", "Yes - benami transaction"],
             ["Property in spouse's or child's name, paid from your known sources", "No - exception"],
             ["Property held jointly with brother, sister, parent or child, paid from your known sources", "No - exception"],
             ["Property held by a karta or member for an HUF from known sources", "No - exception"],
             ["Property held in a fiduciary capacity (trustee, agent, partner)", "No - exception"],
             ["Property held in a fictitious name, or owner unaware of ownership", "Yes - also benami"]])
         + ul("<strong>Known sources:</strong> the exceptions depend on the money coming from sources you can show - salary, business income, savings, loans or sale proceeds with a trail.",
              "<strong>In force:</strong> the amended law applies from 1 November 2016.")),
        ("/ Consequences and practical points", "Before buying and when a notice arrives.",
         ul("<strong>Attachment and confiscation:</strong> an initiating officer can provisionally attach property, and an adjudicating authority decides whether it is benami and can order confiscation.",
            "<strong>Prosecution:</strong> rigorous imprisonment of one to seven years and a fine of up to 25% of fair market value for a benami transaction.",
            "<strong>Income tax links:</strong> the same facts often trigger questions on the source of funds and unexplained investments under the Income-tax Act.",
            "<strong>Before buying in a relative's name:</strong> fit the case within an exception, pay from your own bank account, and keep the source trail and family records.",
            "<strong>On receiving a notice:</strong> respond within the time given with the payment trail, relationship proof and the tax returns that reported the funds.")
         + call_box("benami and property ownership", ["Checking whether a holding fits an exception",
                                                       "Source-of-funds documentation",
                                                       "Benami notice and attachment replies",
                                                       "Income tax questions on the same property",
                                                       "Structuring family property purchases"],
                    "Owner's name, who paid and from where, relationship, purchase date, tax reporting, any notice.")
         + sources("Prohibition of Benami Property Transactions Act, 1988 as amended by the Benami Transactions (Prohibition) Amendment Act, 2016 (sections 2(9) and 53); Taxmann and ICAI explainers; site loan-from-family, gift tax, clubbing and property-purchase notice pages.")),
    ],
    faqs=[("What is benami property in simple words?", "Property held in one person's name but paid for by someone else, for the payer's benefit. For example, B pays for a flat registered in A's name so that B can enjoy it. Such property can be confiscated under the benami law."),
          ("Can I buy property in my wife's or child's name?", "Yes. Property held in the name of a spouse or child is not benami if it is paid for out of your known sources of money. Keep the payment trail and remember that income from it may be clubbed with yours under income tax."),
          ("What is the punishment for a benami transaction?", "Rigorous imprisonment of not less than one year, which may extend to seven years, and a fine of up to 25% of the property's fair market value. The property itself can also be attached and confiscated."),
          ("When did the benami law change?", "The Benami Transactions (Prohibition) Amendment Act, 2016 came into force on 1 November 2016, strengthening the 1988 Act with attachment, confiscation and prosecution provisions."),
          ("Is joint property with a parent or sibling benami?", "Not if it is held jointly with you and paid for out of your known sources - that is one of the statutory exceptions."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with whose name the property is in, who paid and from where, your relationship, the purchase date, tax reporting and any notice. Or book a call directly.")],
    related=[("loan-from-family-relatives-taxable-india-section-68-69-69a-unexplained-cash-credit-269ss-gift-vs-loan-2026.html", "Is a loan from family taxable?"),
             ("income-tax-notice-for-property-land-purchase-why-you-got-it-how-to-reply-source-of-funds-2026.html", "Notice for property purchase"),
             ("clubbing-of-income-india-spouse-minor-child-section-64-gift-to-wife-1500-exemption-huf-2026.html", "Clubbing of income"),
             ("section-56-2-x-gift-tax-india-2026.html", "Gift tax under section 56(2)(x)")],
    cta_h="Property in a relative's name, or a benami notice?", cta_b=C,
    keywords="what is benami property, benami property act 2016, what is benami transaction, benami property in india, benami property act 1988, property in wife name benami, benami transaction punishment, benami property exceptions known sources",
    desc="What is benami property in India: property held in one name but paid for by another for the payer's benefit; exceptions for spouse, child, joint family holdings and HUFs paid from known sources; 2016 amendment in force 1 November 2016; confiscation, 1 to 7 years and fine up to 25% of fair market value.",
    howto={"name": "How to keep a family property purchase outside benami rules", "description": "Fit, pay, document, report.", "steps": [
        {"name": "Fit an exception", "text": "Spouse, child, joint holding with a close relative, or HUF."},
        {"name": "Pay from known sources", "text": "Use your own bank account; avoid cash and third-party payments."},
        {"name": "Keep the trail", "text": "Source of funds, relationship proof and registration documents."},
        {"name": "Report consistently", "text": "Tax returns and any clubbing should match the ownership."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch MU complete")
