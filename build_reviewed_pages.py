# -*- coding: utf-8 -*-
"""Four pages rewritten after the duplicate page review of 27 December 2026.
Educational layout: no fees, comparisons or claims about the firm. Check the linked sources before changing a figure."""
from build_lib import page, write_page

D = "2026-12-27"
UP = "Updated 27 December 2026"
MOVE = "repatriate-money-from-india-to-abroad-nro-usd-1-million-15ca-15cb-2026.html"


def ul(*x):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>"


def a(h, t):
    return f'<a href="{h}">{t}</a>'


def build(slug, title, desc, kw, kicker, h1, lead, sections, faqs, related):
    write_page(slug, page(slug=slug, title=title, description=desc, keywords=kw, hero_kicker=f"/ {kicker} &middot; {UP}",
                          hero_title_html=h1, hero_lead=lead, sections=sections, faqs=faqs,
                          related=[(h, "Related", t) for h, t in related], cta_headline="", cta_body="", educational=True), modified=D)


build("ca-firm-ahmedabad", "Chartered accountants in Ahmedabad | Bharat Quantum Prospera",
      "Bharat Quantum Prospera’s Ahmedabad office: address, hours, what to bring and Gujarat guides on property records, professional tax and GIFT City.",
      "chartered accountant Ahmedabad, Judges Bunglow Road, Gujarat professional tax, GIFT City", "Ahmedabad",
      "Our <em>Ahmedabad office.</em>",
      "Bharat Quantum Prospera’s principal office is on Judges Bunglow Road, Ahmedabad. You can meet us there by appointment or work with us by phone, email and video.",
      [("/ Visit", "Address and hours.",
        "<p>421, Shivalik Shilp 2, Judges Bunglow Road, Ahmedabad 380015, Gujarat.</p>"
        "<p>Monday to Saturday, 9:30 am to 6:30 pm India time. Please agree a time before you travel. Phone or WhatsApp +91 78018 87130, or email info@bharatquantumprospera.com.</p>"
        f"<p>Our other offices are in Mumbai, Bengaluru, Rajkot and Dubai. See {a('contact.html', 'all office addresses')}.</p>"),
       ("/ First meeting", "What should you bring?",
        ul("<strong>A notice:</strong> the full notice, the date you received it and the return for that year.",
           "<strong>A property sale:</strong> the purchase deed, the proposed price, each owner’s residential status and the payment dates.",
           "<strong>A new business:</strong> the activity, who will own it, where the owners live and where the work will be done.",
           "<strong>A family member abroad:</strong> their country, days spent in India and a list of Indian accounts and property.")
        + "<p>Do not send PAN, passport or bank details in your first message.</p>"),
       ("/ Gujarat", "Local rules people ask about.",
        ul(f"<strong>Employers and shops:</strong> professional tax and shop registration are state matters. See {a('professional-tax-and-shop-establishment-registration-gujarat-ahmedabad-2026.html', 'Gujarat professional tax and shop act')}.",
           "<strong>Property records:</strong> start with the <a href=\"https://revenuedepartment.gujarat.gov.in/collectorate\" target=\"_blank\" rel=\"noopener\">Gujarat district directory</a> for the district where the property is located.",
           f"<strong>GIFT City:</strong> the financial services centre in Gandhinagar has its own regulator and tax rules. See {a('gift-city.html', 'GIFT City')}.",
           f"<strong>NRI families:</strong> see {a('ca-for-nri-in-india-nri-tax-consultant-online-pune-mumbai-delhi-bangalore-chennai-ahmedabad-hyderabad-2026.html', 'NRI tax and Gujarat property records')}."))],
      [("Can I meet a chartered accountant at the Ahmedabad office?", "Yes, by appointment. Tell us the subject first so the right person and documents are ready."),
       ("Do I need to visit the office?", "Usually not. Most tax and company filings are made online. Some documents still need an original signature, notarisation or a registered office visit."),
       ("Which other places do you have offices in?", "Mumbai, Bengaluru, Rajkot and Dubai. The addresses are on the contact page.")],
      [("contact.html", "All offices"), ("durgesh.html", "CA Durgesh Chavda"), ("services.html", "Services")])

build("us-incorporation-for-indian-founders", "US company for Indian founders | Structure, FEMA and yearly filings",
      "What an Indian founder should settle before forming a US company: LLC or corporation, FEMA overseas investment reporting, Form 5472, dividends and yearly filings.",
      "US company Indian founder, Delaware C-Corp India, US LLC India, Form 5472, FEMA ODI, Form FC", "US company formation",
      "Forming a US company <em>from India.</em>",
      "Forming the company is the quick part. Before you file, settle three things: whether you need a US company, whether Indian overseas investment rules allow the structure, and who will handle the yearly filings in both countries.",
      [("/ Do you need one?", "Reasons that usually hold up.",
        ul("<strong>US investors:</strong> venture investors often ask for a Delaware corporation.",
           "<strong>US customers or payments:</strong> some customers and payment providers need a US entity. Check their written requirement first.",
           "<strong>Neither applies:</strong> an Indian company can invoice US customers and may be simpler to run.")),
       ("/ Structure", "Corporation or LLC?",
        "<table><thead><tr><th>Question</th><th>Delaware corporation</th><th>LLC with one owner</th></tr></thead><tbody>"
        "<tr><td>US federal tax</td><td>The company pays 21% on its taxable income</td><td>Usually looked through to the owner, unless it elects to be taxed as a corporation</td></tr>"
        "<tr><td>Yearly federal form</td><td>Form 1120, and Form 5472 where it is 25% or more foreign-owned and has reportable dealings</td><td>A pro forma Form 1120 with Form 5472 where a foreign owner has reportable dealings</td></tr>"
        "<tr><td>Money to an Indian owner</td><td>Dividends face US withholding. The India&ndash;US treaty caps it at 25%, or 15% for a company holding at least 10% of the voting stock</td><td>Distributions are not dividends. Whether the profit is taxed in the US depends on where and how the work is done</td></tr>"
        "<tr><td>Outside investors</td><td>Usual choice for share classes and stock options</td><td>Less common for venture funding</td></tr></tbody></table>"
        '<p>The penalty for not filing Form 5472 is USD 25,000 (<a href="https://www.irs.gov/instructions/i5472" target="_blank" rel="noopener">IRS instructions</a>).</p>'),
       ("/ India side", "Check FEMA before you pay.",
        "<p>An Indian resident who takes founder shares in an unlisted foreign company is generally making an overseas direct investment, even for a small stake.</p>"
        + ul("<strong>Before the money or shares move:</strong> get a Unique Identification Number through your bank with Form FC.",
             "<strong>Individual limit:</strong> the general limit under the Liberalised Remittance Scheme is USD 250,000 in an April&ndash;March year, across all permitted uses.",
             "<strong>US parent with an Indian subsidiary:</strong> a resident individual who controls the foreign company generally cannot use the usual route if it has a subsidiary. Settle this before flipping an existing Indian company.",
             "<strong>Every year:</strong> file the Annual Performance Report by 31 December, and list the foreign holding in Schedule FA of the Indian return if you are resident and ordinarily resident.")
        + f"<p>See {a('fema-odi-us-entity-indian-founder.html', 'when FEMA applies to a US LLC')} for the rules and official references.</p>"),
       ("/ Example", "One founder, one LLC, one missed form.",
        "<p>Asha lives in Pune and pays USD 2,000 into her own Wyoming LLC. The LLC earns nothing in its first year. This is an illustration, not a client case.</p>"
        + ul("<strong>US:</strong> the USD 2,000 contribution is a dealing between the LLC and its foreign owner. Form 5472 can be due even with no income.",
             "<strong>India:</strong> the payment is an overseas investment, so Form FC comes first. A quiet year does not remove the yearly report.",
             "<strong>Indian return:</strong> the LLC interest goes in Schedule FA if she is resident and ordinarily resident."))],
      [("Can an Indian resident own all of a US company?", "US law allows it. The Indian resident must also meet the overseas investment rules and report through an authorised bank."),
       ("Do I need a US visa or address to form a company?", "Ownership does not need a visa. The company needs a registered agent in its state. Working in the US is a separate immigration question."),
       ("Can I get an EIN without a Social Security number?", "Yes. A founder without one can apply on Form SS-4. Processing times vary."),
       ("Must a US-formed company file a beneficial ownership report?", "Under FinCEN’s March 2025 rule, companies formed in the US are exempt. Companies formed abroad and registered in a US state may still need to report. Check the current rule before relying on this.")],
      [("fema-odi-us-entity-indian-founder.html", "FEMA and US companies"), ("how-to-incorporate-in-delaware.html", "Delaware formation steps"),
       ("how-to-flip-indian-company-to-us.html", "Moving an Indian company under a US parent"), ("us-bookkeeping-accounting-tax-compliance-for-indian-founders-2026-us-llc-c-corp-form-1120-5472-delaware-franchise-tax-quickbooks-month-end.html", "US bookkeeping and tax filings")])

build("indian-ca-for-clients-in-canada", "Indian tax for people living in Canada | Rent, property, T1135",
      "Indian income while living in Canada: which country taxes it first, treaty caps on interest and dividends, Form T1135, property sales and moving money.",
      "Indian income Canada, India Canada DTAA, T1135 Indian property, NRI Canada tax", "Living in Canada",
      "Indian income while you live <em>in Canada.</em>",
      "If you are resident in Canada, you usually report your worldwide income there. India can still tax income that arises in India. The work is to report each amount in both places, for the right year, and claim credit once.",
      [("/ Who taxes what", "Four common cases.",
        "<table><thead><tr><th>Income</th><th>India</th><th>Canada</th></tr></thead><tbody>"
        "<tr><td>Interest on an NRO account</td><td>Tax is deducted. The treaty cap is 15% if you give the bank a Canadian tax residency certificate and Form 41</td><td>Report it and claim credit within the treaty limit</td></tr>"
        "<tr><td>NRE or FCNR interest</td><td>Generally exempt while you are non-resident under Indian rules</td><td>The Indian exemption does not settle the Canadian treatment. Report it</td></tr>"
        "<tr><td>Rent from an Indian home</td><td>Taxable, and the tenant must deduct tax</td><td>Report rent and allowable costs in Canadian dollars</td></tr>"
        "<tr><td>Sale of Indian property</td><td>Taxable. The buyer deducts tax</td><td>Half the gain is generally taxable, with credit for Indian tax</td></tr></tbody></table>"
        f"<p>Rates and conditions are in the {a('india-canada-dtaa-tax-treaty-nri-rates-capital-gains-foreign-tax-credit-2026.html', 'India&ndash;Canada treaty guide')}.</p>"),
       ("/ Two calendars", "Why the certificates do not match.",
        "<p>Canada uses the calendar year for individuals. India uses April to March. An Indian certificate for 2026&ndash;27 therefore covers part of two Canadian years.</p>"
        "<p>For example, interest credited on 31 March 2027 falls in India’s 2026&ndash;27 year and Canada’s 2027 year. Keep the dated bank entries, not just the yearly total.</p>"),
       ("/ Form T1135", "Cost matters, not market value.",
        "<p>Form T1135 applies when the total cost of specified foreign property is more than CAD 100,000 at any time in the year. Indian deposits, shares and let property can count. A home kept mainly for personal use is generally outside the form.</p>"
        "<p>It is due on the same date as your income tax return. The late penalty is CAD 25 a day for up to 100 days. See the "
        '<a href="https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/information-been-moved/foreign-reporting/questions-answers-about-form-t1135.html" target="_blank" rel="noopener">CRA questions on T1135</a> and '
        '<a href="https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/information-been-moved/foreign-reporting/questions-answers-about-penalties.html" target="_blank" rel="noopener">penalties</a>.</p>'),
       ("/ Next step", "Pick the task in front of you.",
        ul(a("canadian-citizen-selling-property-in-india-tds-tax-repatriation-canada-capital-gains-2026.html", "Selling Indian property as a Canadian citizen"),
           a("send-money-canada-to-india-india-to-canada-nri-tax-2026.html", "Moving money between India and Canada"),
           a("inherit-money-property-from-india-living-in-uk-usa-canada-australia-2026.html", "Inheriting from India"),
           a("canadian-ulc-indian-software-exports-ca.html", "A Canadian company with an Indian software team"))
        + "<p>We advise on Indian tax and filings. Ask a Canadian adviser to confirm the Canadian return.</p>")],
      [("Do I file in India if tax was already deducted?", "Tax deducted is not always the final tax. Check whether you must file, and whether a return is needed to claim a refund."),
       ("Does staying under CAD 100,000 mean I need not report Indian interest in Canada?", "No. T1135 reports property. Income is reported separately, whatever the property cost."),
       ("Can the work be done without travelling to India?", "Usually. Returns are filed online. A property sale may need a power of attorney signed in Canada and accepted in India.")],
      [("india-canada-dtaa-tax-treaty-nri-rates-capital-gains-foreign-tax-credit-2026.html", "India–Canada treaty"), ("nri-dtaa-claim-practical-trc-form-10f.html", "Claiming treaty relief"), ("contact.html", "Contact")])

DECL = "do-i-need-to-declare-indian-income-in-the-uk-2026-uk-resident-rent-interest-capital-gains-sa106-fig-regime-remittance-basis-ended-foreign-tax-credit-india-uk-dtaa.html"
build("indian-ca-for-clients-in-uk", "Indian tax for people living in the UK | Rent, property, HMRC",
      "Indian income while living in the UK: reporting to HMRC, the four-year regime for new arrivals, credit for Indian tax, property sales and moving money.",
      "Indian income UK, India UK DTAA, HMRC foreign income India, NRI UK tax", "Living in the UK",
      "Indian income while you live <em>in the UK.</em>",
      "If you are resident in the UK, you generally report Indian income there even if the money stays in India. India can tax the same income first. What you need is a dated record of each amount and the Indian tax actually paid.",
      [("/ Start here", "When did you arrive in the UK?",
        ul("<strong>Within your first four UK tax years, after ten years of non-residence:</strong> check whether you can claim relief for foreign income and gains. The claim is made year by year and can cost you UK allowances.",
           "<strong>Longer than that:</strong> Indian rent, interest, dividends and gains are generally reported each year.",
           "<strong>You used the remittance basis before 6 April 2025:</strong> trace the old income before you move it. A lower-rate facility runs until 5 April 2028.")
        + '<p>See <a href="https://www.gov.uk/guidance/check-if-you-can-claim-the-4-year-foreign-income-and-gains-regime" target="_blank" rel="noopener">HMRC’s eligibility guidance</a>.</p>'),
       ("/ Who taxes what", "Four common cases.",
        "<table><thead><tr><th>Income</th><th>India</th><th>UK</th></tr></thead><tbody>"
        "<tr><td>Interest on an NRO account</td><td>Tax is deducted</td><td>Report it and claim credit within the limit</td></tr>"
        "<tr><td>NRE or FCNR interest</td><td>Generally exempt while you are non-resident under Indian rules</td><td>Generally reportable. There may be no Indian tax to credit</td></tr>"
        "<tr><td>Rent from an Indian home</td><td>Taxable, and the tenant must deduct tax</td><td>Report rent and allowable costs in pounds</td></tr>"
        "<tr><td>Sale of Indian property</td><td>Taxable. The buyer deducts tax</td><td>Work out a separate gain in pounds, with credit for Indian tax</td></tr></tbody></table>"
        f"<p>More detail: {a(DECL, 'declaring Indian income in the UK')} and the {a('india-uk-tax-treaty-dtaa.html', 'India&ndash;UK treaty')}.</p>"),
       ("/ Dates", "Two tax years, five days apart.",
        "<p>India’s year runs from 1 April to 31 March. The UK year runs from 6 April to 5 April. The first five days of April fall in the new Indian year but the old UK year.</p>"
        "<p>For example, rent received on 3 April 2027 belongs to India’s 2027&ndash;28 year and the UK’s 2026&ndash;27 year.</p>"
        '<p>If you do not usually file a UK return, tell HMRC by 5 October after the tax year in which you had the income (<a href="https://www.gov.uk/tax-foreign-income/paying-tax" target="_blank" rel="noopener">GOV.UK</a>).</p>'),
       ("/ Next step", "Pick the task in front of you.",
        ul(a("uk-resident-british-citizen-selling-property-in-india-tds-tax-repatriation-uk-cgt-2026.html", "Selling Indian property from the UK"),
           a("send-money-uk-to-india-india-to-uk-nri-tax-fema-2026.html", "Moving money between India and the UK"),
           a("indian-mutual-funds-uk-resident-non-reporting-offshore-fund-hmrc-letter-2026-us-pfic-canada-australia.html", "Indian mutual funds held by UK residents"),
           a("uk-ltd-indian-subsidiary-psc-filing-ca.html", "A UK company with an Indian subsidiary"),
           a("india-social-security-agreements-list-2026-uk-double-contributions-convention-us-totalization-certificate-of-coverage.html", "Social security for staff moving between India and the UK"))
        + "<p>We advise on Indian tax and filings. Ask a UK adviser to confirm the UK return.</p>")],
      [("Do I report Indian income if it stays in India?", "Generally yes, if you are UK resident and do not qualify for a relief. Leaving the money in India does not remove the reporting duty."),
       ("Can I claim back all the Indian tax in the UK?", "Not always. UK credit is limited by the treaty and by the UK tax on the same income. Extra Indian tax may need an Indian refund claim."),
       ("Can the work be done without travelling to India?", "Usually. Returns are filed online. A property sale may need a power of attorney signed in the UK and accepted in India.")],
      [(DECL, "Declaring Indian income in the UK"), ("india-uk-tax-treaty-dtaa.html", "India–UK treaty"), ("contact.html", "Contact")])
