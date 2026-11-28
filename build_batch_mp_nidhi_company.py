# -*- coding: utf-8 -*-
"""Batch MP (29 Nov 2026): Nidhi company in India - what it is, who can use it, what it can and cannot do, and the 2022
amendment (Central Government declaration in Form NDH-4 within 120 days, 200 members, net owned funds, paid-up capital, fit and
proper directors, no bank borrowing to lend).
Demand: sweep ac279 (29 Nov 2026), all 7 markets: 'nidhi company' (coverage 0.50), 'nidhi company examples', 'nidhi company
details' (0.33), 'nidhi company kya hai' (0.25), 'nidhi company full form' (0.50). No page on the site. Promoters of mutual-benefit
savings and lending companies need structuring and compliance help. User steer 26 Nov 2026: more call bookings.
Facts (verified by web search 29 Nov 2026 - PIB press release on the Nidhi (Amendment) Rules, 2022; Taxmann, IndiaFilings,
SCC Online, TaxGuru, ThePrint, Zee Business): a Nidhi is a public company declared under section 406 of the Companies Act, 2013
whose object is cultivating thrift and savings among its members and lending to and accepting deposits from members only, for
their mutual benefit, governed by the Nidhi Rules, 2014 and the Ministry of Corporate Affairs; the Nidhi (Amendment) Rules, 2022
(G.S.R. 301(E), 19 April 2022) require a public company incorporated as a Nidhi to apply for a Central Government declaration in
Form NDH-4 within 120 days of incorporation, with at least 200 members and net owned funds of INR 20 lakh or more, and promoters
and directors meeting fit and proper criteria; minimum net owned funds raised from INR 10 lakh to INR 20 lakh; minimum paid-up
equity share capital INR 10 lakh; a Nidhi may not raise loans from banks or financial institutions to lend to members; the
declaration requirement does not apply to companies incorporated before the amendment. Nidhis may not carry on chit fund, hire
purchase, leasing, insurance or securities acquisition business or accept deposits from or lend to non-members. No fees, no
portal menu paths. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 29 November 2026."
SLUG = "nidhi-company-india-what-is-nidhi-rules-2014-2022-amendment-ndh-4-declaration-200-members-net-owned-funds-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the proposed members and promoters, how the "
     "members are connected, the expected deposits and loans, the states you will operate in, and whether the company is "
     "already incorporated. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Nidhi Company in India (2026): What It Is, What It Can and Cannot Do, and the 2022 Rules - NDH-4 Declaration Within 120 Days, 200 Members and Net Owned Funds",
    em="a members-only savings and lending company.",
    kicker="/ Promoters of mutual-benefit savings and lending companies &middot; Nidhi Rules, 2014 as amended in 2022 &middot; Updated 2026-11-29",
    lead=("<strong>A Nidhi company is a public company that accepts deposits from and lends only to its own members, to build thrift and savings among them. "
          "It is regulated by the Ministry of Corporate Affairs under the Nidhi Rules, 2014. "
          "Since the 2022 amendment, a new Nidhi must apply for a Central Government declaration in Form NDH-4 within 120 days of incorporation, with at least 200 members and net owned funds of INR 20 lakh, and its promoters and directors must be fit and proper.</strong>"),
    sections=[
        ("/ The 2022 requirements", "Nidhi (Amendment) Rules, 2022.",
         table(["Requirement", "Position"], [
             ["Central Government declaration", "Apply in Form NDH-4 within 120 days of incorporation (companies incorporated after the 2022 amendment)"],
             ["Members", "At least 200 at the time of applying"],
             ["Net owned funds", "INR 20 lakh or more (raised from INR 10 lakh)"],
             ["Paid-up equity share capital", "Minimum INR 10 lakh"],
             ["Promoters and directors", "Must meet fit and proper criteria"],
             ["Borrowing to lend", "Not allowed from banks or financial institutions"]])
         + ul("<strong>Name:</strong> a Nidhi is a public limited company with Nidhi objects and the word Nidhi in its name.",
              "<strong>Older Nidhis:</strong> the declaration rule does not apply to companies incorporated before the amendment, but the higher net owned funds requirement does.")),
        ("/ What a Nidhi can and cannot do", "Members only.",
         ul("<strong>Allowed:</strong> accepting deposits from members and lending to members, within the ratios and limits in the Nidhi Rules.",
            "<strong>Not allowed:</strong> chit fund, hire purchase, leasing, insurance or buying securities, and accepting deposits from or lending to non-members.",
            "<strong>Not an NBFC licence:</strong> Nidhis are regulated by the Ministry of Corporate Affairs under the Nidhi Rules rather than licensed as NBFCs.",
            "<strong>Compliance:</strong> periodic returns under the Nidhi Rules, plus the normal company law filings, audit and income tax.",
            "<strong>Alternatives:</strong> for lending to the public, an NBFC route applies; for non-profit savings groups, a cooperative or Section 8 structure may fit better.")
         + call_box("Nidhi companies", ["Choosing between Nidhi, NBFC and cooperative structures",
                                         "Incorporation and NDH-4 declaration",
                                         "Members, net owned funds and capital planning",
                                         "Fit and proper documentation",
                                         "Ongoing Nidhi Rules and company law compliance"],
                    "Members and promoters, expected deposits and loans, states, incorporation status.")
         + sources("Companies Act, 2013 (section 406); Nidhi Rules, 2014 as amended by the Nidhi (Amendment) Rules, 2022 (G.S.R. 301(E), 19 April 2022); PIB press release on the 2022 amendment; site private limited company, OPC and Section 8 company pages.")),
    ],
    faqs=[("What is a Nidhi company?", "A public company declared under section 406 of the Companies Act, 2013 that accepts deposits from and lends only to its own members, to encourage thrift and savings among them. It is regulated by the Ministry of Corporate Affairs under the Nidhi Rules, 2014."),
          ("What changed for Nidhi companies in 2022?", "A new Nidhi must apply for a Central Government declaration in Form NDH-4 within 120 days of incorporation, with at least 200 members and net owned funds of INR 20 lakh; minimum paid-up equity capital is INR 10 lakh; promoters and directors must be fit and proper; and a Nidhi cannot borrow from banks or financial institutions to lend to members."),
          ("Can a Nidhi company accept deposits from the public?", "No. A Nidhi can accept deposits only from its members and lend only to its members."),
          ("Is a Nidhi company an NBFC?", "No. Nidhis are regulated by the Ministry of Corporate Affairs under the Nidhi Rules rather than licensed as NBFCs. A company that wants to lend to the public needs the NBFC route."),
          ("What business can a Nidhi company not do?", "Chit fund, hire purchase, leasing, insurance and buying securities, as well as accepting deposits from or lending to non-members."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the proposed members and promoters, expected deposits and loans, states and incorporation status. Or book a call directly.")],
    related=[("private-limited-company-registration-india-2026-spice-plus-name-check-documents-directors-process.html", "Private limited company registration"),
             ("section-8-company-registration-india-non-profit-licence-12a-80g-csr-1-compliance-2026.html", "Section 8 company"),
             ("opc-registration-india-2026-one-person-company-process-documents-nri-nominee-compliance.html", "One person company (OPC)"),
             ("loan-to-director-from-company-section-185-private-company-exemption-director-loan-deemed-dividend-2-22-e-2026.html", "Loans to directors (section 185)")],
    cta_h="Planning a Nidhi company?", cta_b=C,
    keywords="nidhi company, what is nidhi company, nidhi company details, nidhi company examples, nidhi rules 2014, nidhi amendment rules 2022, ndh-4 declaration, nidhi company 200 members, nidhi net owned funds 20 lakh, nidhi company full form",
    desc="Nidhi company in India: a public company that takes deposits from and lends only to members; 2022 rules - NDH-4 declaration within 120 days, 200 members, net owned funds of INR 20 lakh, paid-up capital of INR 10 lakh, fit and proper directors, no bank borrowing to lend.",
    howto={"name": "How to set up a Nidhi company", "description": "Plan, incorporate, declare, comply.", "steps": [
        {"name": "Check the fit", "text": "Members-only savings and lending - or would an NBFC or cooperative suit better?"},
        {"name": "Incorporate", "text": "Public company with Nidhi objects and minimum paid-up capital."},
        {"name": "Apply in NDH-4", "text": "Within 120 days, with 200 members and the required net owned funds."},
        {"name": "Comply", "text": "Nidhi Rules returns, company law filings, audit and income tax."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch MP complete")
