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


ATLAS = "https://docs.stripe.com/atlas"
build("stripe-atlas-alternative-india", "After Stripe Atlas: filings for Indian founders | Checklist",
      "Formed a US company through Stripe Atlas or another online service? A checklist of the US and Indian filings that follow, with dates and official sources.",
      "Stripe Atlas India, 83(b) election, Form 5472, Form FC, Delaware franchise tax", "US company formation",
      "Formed a US company online? <em>What to file next.</em>",
      "Online services such as Stripe Atlas, doola and Firstbase can form the company. If you live in India, you also have Indian reporting to do, and some of it comes before you pay for the shares.",
      [("/ First", "What did your formation service already do?",
        "<p>Services and plans change, so check your own account and order.</p>"
        + ul(f"<strong>Stripe Atlas:</strong> {a(ATLAS, 'Stripe’s documentation')} describes forming a Delaware corporation or LLC, getting the EIN and filing 83(b) elections for founders. A co-founder added later has to file their own.",
             "<strong>Any service:</strong> download the formation certificate, EIN letter, share or membership records, and proof that any 83(b) election was posted.",
             "<strong>Ask in writing:</strong> who files the yearly tax return, the state report and the registered agent renewal?")),
       ("/ United States", "Which US filings come next?",
        '<table class="data-table"><thead><tr><th>Filing</th><th>Who</th><th>When</th></tr></thead><tbody>'
        "<tr><td>83(b) election</td><td>Founders with shares that vest</td><td>Within 30 days of receiving the shares</td></tr>"
        "<tr><td>Form 5472</td><td>A US corporation 25% or more foreign-owned, or an LLC with one foreign owner, that has dealings with related parties</td><td>With Form 1120. The penalty for not filing is USD 25,000</td></tr>"
        "<tr><td>Delaware report and franchise tax</td><td>Delaware corporations</td><td>By 1 March</td></tr>"
        "</tbody></table>"
        f"<p>Delaware has two ways to work out franchise tax, and you may use the lower result. With 10 million authorised shares, one method gives USD 85,165. The other can be as low as USD 400 for a small company. Try the {a('delaware-franchise-tax-calculator.html', 'franchise tax calculator')}.</p>"),
       ("/ India", "What must an Indian resident report?",
        ul("<strong>Before paying for the shares:</strong> give Form FC to your bank and get a Unique Identification Number. The report is due when you send the money or make the commitment, whichever is earlier.",
           "<strong>Within six months:</strong> give the bank the share certificate or other proof of ownership.",
           "<strong>Every year:</strong> file the Annual Performance Report by 31 December, unless an exemption applies.",
           "<strong>In your Indian return:</strong> list the foreign holding in Schedule FA if you are resident and ordinarily resident.",
           "<strong>If an Indian company also deals with the US company:</strong> check transfer pricing.")
        + f"<p>See {a('fema-odi-us-entity-indian-founder.html', 'when FEMA applies to a US company')}.</p>"),
       ("/ If you missed something", "Where should you start?",
        ul("<strong>83(b):</strong> the 30-day limit is strict. Take US advice on what remains possible.",
           "<strong>Form 5472:</strong> collect the bank statements and owner payments for each missed year before a US preparer files.",
           "<strong>Indian reporting:</strong> speak to the bank that sent the money. A late submission fee or compounding may apply, depending on the delay.")),
       ("/ Sources", "Official references.",
        ul(a(ATLAS, "Stripe Atlas documentation"), a("https://www.irs.gov/instructions/i5472", "IRS instructions for Form 5472"),
           a("https://corp.delaware.gov/frtaxcalc/", "Delaware: how to calculate franchise tax"),
           a("https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=12380&Mode=0", "RBI: overseas investment directions, 2022")))],
      [("Does Stripe Atlas file the 83(b) election?", "Stripe says Atlas files it for founders and gives them proof of filing. A co-founder added after incorporation must file their own within 30 days. Check your dashboard for the proof."),
       ("Does a US company with no income need to file?", "It may. A foreign owner’s payment into an LLC can itself require Form 5472, and Delaware’s yearly report is due even without income."),
       ("Do I need an Indian adviser if I live outside India?", "Not always. If there is no Indian owner, company or income, the Indian rules on this page may not apply.")],
      [("what-is-stripe-atlas.html", "What Stripe Atlas does"), ("us-incorporation-for-indian-founders.html", "US company for Indian founders"),
       ("delaware-franchise-tax-calculator.html", "Delaware franchise tax calculator")])

build("how-much-does-ca-cost-india-for-company-registration", "Company registration costs in India: what they depend on",
      "What drives the cost of registering a company in India: MCA fees, stamp duty, digital signatures, extra registrations and first-year filings.",
      "company registration cost India, SPICe+, stamp duty, INC-20A", "Company registration",
      "What decides the cost of <em>registering a company?</em>",
      "The total has three parts: government charges, professional work and the filings due in the first year. Ask for all three before you start.",
      [("/ Government charges", "What do you pay the government?",
        ul("<strong>MCA filing fee:</strong> nil for the incorporation form if authorised capital is up to INR 15 lakh. A separate name reservation costs INR 1,000.",
           "<strong>Stamp duty:</strong> set by the state of the registered office, and payable even when the MCA fee is nil.",
           "<strong>Digital signatures:</strong> bought from a licensed certifying authority for each person who signs.",
           "<strong>GST registration:</strong> no government fee.")
        + f"<p>Check the current figures in the {a('https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/company-services/incorporation/spiceplus-linked-filings.html', 'MCA’s SPICe+ questions')} before you budget.</p>"),
       ("/ Professional work", "What changes the amount of work?",
        ul("The type of company and the number of shareholders and directors.",
           "Whether any owner or director lives outside India. Their papers usually need notarising and an apostille.",
           "Special clauses in the articles, or an activity that needs a licence.",
           "Foreign investment, which adds RBI reporting.")),
       ("/ First year", "Which costs come after registration?",
        ul("<strong>First auditor:</strong> the board appoints one within 30 days of incorporation (section 139(6), Companies Act, 2013).",
           "<strong>Start of business:</strong> file Form INC-20A within 180 days if the company has share capital.",
           "<strong>Foreign shareholders:</strong> file Form FC-GPR within 30 days of allotting the shares.",
           "<strong>Every year:</strong> accounts, audit, an income tax return and the MCA annual filings, even with no sales.")),
       ("/ Before you agree", "What should a written quote show?",
        ul("Government charges listed separately from professional work.", "Which registrations are included: PAN, TAN, GST, provident fund and professional tax.",
           "Who files INC-20A and appoints the auditor.", "What happens if the MCA asks for a correction."))],
      [("Is company registration free in India?", "Not fully. The MCA filing fee is nil up to INR 15 lakh of authorised capital, but stamp duty, digital signatures and professional work still cost money."),
       ("Are PAN and TAN included?", "Yes. PAN and TAN are applied for through the SPICe+ form, along with provident fund and employee insurance registration. GST is optional in the linked form."),
       ("Does a company with no sales still have yearly costs?", "Yes. It still needs accounts, an audit, an income tax return and MCA annual filings.")],
      [("startup-registration.html", "Startup registration"), ("foreign-company-setup-indian-subsidiary-wos.html", "Indian subsidiary of a foreign company"),
       ("startup-india-complete-guide.html", "Startup India guide")])


# case-studies.html held invented matters with invented results. The owner confirmed on 27 Dec 2026 that they were examples.
# Keep these as labelled examples: no client, amount saved, timeline or outcome that did not happen.
OI = "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12710"


def example(situation, checks, guide, label):
    return (f"<p><strong>Imagine:</strong> {situation}</p><p><strong>What to check:</strong></p>" + ul(*checks) + f"<p>Read more: {a(guide, label)}.</p>")


build("case-studies", "Worked examples: cross-border tax and company law | BQP",
      "Seven made-up examples showing what to check in a US flip, missed Form 5472, UAE free zone tax, SME IPO, return to India and overseas fund investment.",
      "worked examples, flip, Form 5472, UAE free zone, SME IPO, RNOR, overseas investment", "Worked examples",
      "Worked examples, <em>not client cases.</em>",
      "Every person and company on this page is made up. The examples show which questions to ask first. They do not describe our clients or results.",
      [("/ Example 1", "An Indian startup wants a US parent.",
        example("two founders in Pune own an Indian company. A US investor asks for a Delaware parent before investing.",
                ["<strong>Overseas investment rules:</strong> a resident individual who controls the US company generally cannot use the usual route if that company has a subsidiary. Settle this first.",
                 "<strong>Indian tax:</strong> swapping Indian shares for US shares can be a taxable transfer, even with no cash.",
                 "<strong>Price:</strong> the swap needs a valuation that meets the FEMA pricing rules.",
                 "<strong>Reporting:</strong> Form FC goes to the bank when the commitment is made, not afterwards."],
                "india-to-delaware-flip-structure.html", "how a flip works")),
       ("/ Example 2", "A US LLC missed Form 5472.",
        example("Ravi, who lives in India, owns a US LLC. He paid money into it for three years and never filed Form 5472.",
                ["<strong>Was a form due?</strong> The owner’s own payments into the LLC can count, even if it earned nothing.",
                 "<strong>Exposure:</strong> the penalty is USD 25,000 for each form not filed.",
                 "<strong>Records:</strong> collect bank statements and every payment between owner and LLC, year by year.",
                 "<strong>Relief:</strong> a reasonable-cause request can be made, but the IRS decides. Approval is not assured."],
                "form-5472-penalty-abatement-reasonable-cause-form-843-foreign-owned-us-llc-2026.html", "asking for penalty relief")),
       ("/ Example 3", "A Dubai free zone company expects 0% tax.",
        example("a free zone company licenses software to customers inside and outside the UAE.",
                ["<strong>Free zone status alone is not enough:</strong> the 0% rate applies only to qualifying income of a qualifying free zone person.",
                 "<strong>Other income:</strong> it is taxed at 9%, and the AED 375,000 zero-rate band is not available to a qualifying free zone person.",
                 "<strong>Real activity:</strong> the company needs enough people, premises and spending in the UAE.",
                 "<strong>Control from India:</strong> if key decisions are made in India, the company may be tax resident in India."],
                "uae-corporate-tax-2026-qfzp-fta-update.html", "UAE corporate tax for free zone companies")),
       ("/ Example 4", "A family manufacturer is thinking about an SME IPO.",
        example("a family-owned parts maker wants to list on an SME exchange.",
                ["<strong>Profit test:</strong> operating profit of at least INR 1 crore in two of the last three financial years. SEBI has consulted on changing this, so check the current rule.",
                 "<strong>Auditor:</strong> the restated accounts need an auditor with a valid ICAI peer review certificate.",
                 "<strong>Related parties:</strong> list every loan, rent and purchase between the company and the family.",
                 "<strong>Who decides:</strong> the exchange and the merchant banker review the documents. No adviser can promise a listing or a price."],
                "sme-ipo-eligibility-checker.html", "SME IPO eligibility")),
       ("/ Example 5", "A family is moving back from Dubai.",
        example("Meera has lived in Dubai for eleven years. She plans to return to Bengaluru and still owns a flat and US shares.",
                ["<strong>Status:</strong> a returning resident is “not ordinarily resident” if non-resident in 9 of the 10 earlier years, or in India for 729 days or less in the 7 earlier years.",
                 "<strong>Foreign income in that period:</strong> it is generally not taxed in India unless it is received in India or comes from a business controlled from India.",
                 "<strong>Timing:</strong> work out the status for each year before selling anything.",
                 "<strong>Later:</strong> once ordinarily resident, report foreign assets in Schedule FA."],
                "rnor-status-india-how-many-years-conditions-729-days-9-of-10-years-returning-nri-tax-2026.html", "RNOR status with day-count examples")),
       ("/ Example 6", "A US-parent startup wants to list in India.",
        example("a consumer brand has a Delaware parent, but most of its customers and staff are in India.",
                ["<strong>Route:</strong> compare a merger into the Indian company with a share swap. Approvals and tax differ.",
                 "<strong>Every shareholder:</strong> work out the tax for founders, investors and option holders separately, in both countries.",
                 "<strong>US side:</strong> take US advice on tax when the Delaware company is merged or swapped.",
                 "<strong>India side:</strong> report shares issued to foreign holders in Form FC-GPR within 30 days of allotment."],
                "reverse-flip-to-india-2026-cost-tiger-global-trc-not-conclusive-gift-city-reality.html", "moving a parent company to India")),
       ("/ Example 7", "A family company wants to invest in a US fund.",
        example("an unlisted family investment company in Mumbai wants to invest in a US venture fund.",
                ["<strong>Type of investment:</strong> RBI treats an investment in a regulated overseas fund as portfolio investment, not direct investment.",
                 "<strong>Who can invest:</strong> outside an International Financial Services Centre, this is open to listed Indian companies and resident individuals. An unlisted company generally cannot use this route.",
                 "<strong>Other options:</strong> funds in GIFT City, or an individual investing within the USD 250,000 yearly remittance limit.",
                 "<strong>Check first:</strong> confirm with the bank before signing the fund’s commitment papers."],
                "fema-odi-us-entity-indian-founder.html", "overseas investment rules")),
       ("/ Sources", "Official references.",
        ul(a(OI, "RBI: overseas investment directions"), a("https://www.irs.gov/instructions/i5472", "IRS instructions for Form 5472"),
           a("https://tax.gov.ae/Datafolder/Files/Pdf/2024/CT%20Bulletin/Basic%20Tax%20Information%20bulletin-%20Free%20Zone%20Person-English.pdf", "UAE tax authority: free zone persons"),
           a("https://nsearchives.nseindia.com/content/circulars/CML65739.pdf", "NSE circular on SME listing conditions")))],
      [("Are these real clients?", "No. All the people and companies are made up to explain the rules."),
       ("Can I rely on an example for my own case?", "No. A small change in facts, such as where you live or who controls the company, can change the answer."),
       ("Why does this page show no results?", "The outcome depends on each person’s facts and on decisions by tax offices, banks and exchanges. We do not predict it.")],
      [("us-incorporation-for-indian-founders.html", "US company for Indian founders"), ("nri-residential-status-rnor-india.html", "NRI residential status"),
       ("contact.html", "Contact and office addresses")])
