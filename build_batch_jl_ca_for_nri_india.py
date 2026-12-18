"""One national guide with Gujarat record sources. Districts refer to property locations."""
from build_lib import page, write_page

SLUG = "ca-for-nri-in-india-nri-tax-consultant-online-pune-mumbai-delhi-bangalore-chennai-ahmedabad-hyderabad-2026"
TITLE = "NRI tax consultation in India | CA Durgesh Chavda, Gujarat"
DESC = "Prepare for an NRI tax consultation on property sales, rent, TDS and bank transfers. Find Gujarat land records and check which Indian tax documents to gather."
TAX = "nri-taxation-india-complete-guide"
GIFT = "nri-gift-indian-relatives-section-56-fema-2026"
REVENUE = "https://revenuedepartment.gujarat.gov.in/"
FORM = "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/form-141-faqs"
PORTAL = "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-0"
TASK = "What to prepare for an NRI tax consultation"
STEPS = [
    ("Establish the relevant year", "Record dates of travel, where you worked and when you moved. Keep a separate timeline for each tax year. Identify the country in which you filed a return."),
    ("Trace the income", "Match rent, interest or sale instalments to the underlying agreement and bank entries. For a jointly owned property, show each owner’s share and amounts received."),
    ("Reconcile the tax", "Compare the tax deducted at source (TDS) certificates with Form 26AS, the Annual Information Statement (AIS) and the return. Mark missing credits, notices and response dates."),
]
FAQS = [
    ("Which Gujarat record should I check for an inherited property?", "First identify the district, village or city survey area and property number. The Gujarat Revenue Department lists separate services for rural records of rights, property cards and document registration."),
    ("Does an Ahmedabad or Rajkot address decide my Indian tax residence?", "No. Check your travel dates and the rules for the relevant year. Use the property address to locate land and registration records."),
    ("What if the deed says Baroda but the government directory lists Vadodara?", "Look under Vadodara. Compare the survey or property number, owner and registration details before relying on a name match."),
    ("Do I have to send a PAN or bank statement in the first message?", "No. An initial summary can describe the country, year, district, issue and any deadline. Use a verified secure channel for documents after confirming the scope."),
]
RELATED = [
    (TAX, "NRI taxation in India"),
    ("durgesh", "CA Durgesh Chavda at Bharat Quantum Prospera"),
    (GIFT, "Money gifts to and from India"),
    ("which-itr-to-file-for-nri-ay-2026-27-itr-2-itr-3-refund-80c-deductions", "NRI return forms"),
    ("nri-india-property-ldc-lower-deduction-certificate", "Property withholding and lower deduction"),
    ("nri-income-tax-calculator-india-2026-27-new-old-regime-capital-gains-tds-refund", "Income and withholding examples"),
    ("repatriate-money-from-india-to-abroad-nro-usd-1-million-15ca-15cb-2026", "Remitting funds from an NRO account"),
    ("how-to-respond-to-income-tax-notice-india", "Responding to a tax notice"),
    ("what-is-dtaa", "How tax treaties work"),
    ("best-ca-nri-returning-india-rnor-planning", "Return to India planning"),
    ("ca-for-nri-tax-return-filing", "NRI return filing"),
    ("nri-income-tax-notice-india-why-nris-get-notices-how-to-reply-from-abroad-dubai-us-uk-2026", "NRI notices from abroad"),
]


def build():
    checklist = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name,text in STEPS)
    sections = [
        ("/ Gujarat property", "Where can I find property records from abroad?",
         f'<p>Start with the <a href="{REVENUE}collectorate">Gujarat district directory</a>. For property in Rajkot, Ahmedabad, Vadodara (Baroda), Anand or Jamnagar, use the district where the property is registered. Keep the village, taluka or city survey details alongside the district name.</p>'
         f'<p>The <a href="{REVENUE}">Gujarat Revenue Department</a> lists three useful online services.</p>'
         '<ul><li><strong>AnyRoR.</strong> Look for the rural record of rights, including a 7/12 extract where applicable. Start with the village and survey number.</li>'
         '<li><strong>e-Milkat.</strong> For a property card, check the city survey details against the deed.</li>'
         '<li><strong>GARVI.</strong> Check document registration information and Jantri rates. Keep the actual sale agreement and payment evidence separately.</li></ul>'
         '<p lang="gu"><strong>ગુજરાતમાં મિલકતના દસ્તાવેજો ક્યાંથી મળે?</strong> ગ્રામ્ય જમીનના ૭/૧૨ના ઉતારા માટે AnyRoR, પ્રોપર્ટી કાર્ડ માટે e-Milkat અને દસ્તાવેજ નોંધણી તથા જંત્રી માટે GARVI તપાસો.</p>'),
        ("/ Consultation checklist", TASK, f"<ol>{checklist}</ol>"),
        ("/ Worked example", "An inherited home in Anand is being sold. What comes first?",
         '<p>Suppose two siblings inherit a home and one lives overseas. Before the buyer pays an advance, assemble the previous purchase deed, evidence of succession, updated ownership record and proposed payment schedule. Match each seller to their share and check their residence separately.</p>'
         f'<p>For transactions from 1 October 2026, the <a href="{FORM}">Income Tax Department’s Form 141 FAQs</a> distinguish resident sellers from non-resident sellers. For an eligible purchase from a non-resident, only a resident individual or resident Hindu undivided family can use Schedule E. Other buyers need to check the applicable TAN-based reporting route.</p>'
         '<p>Keep the later remittance file separate. It should connect the sale deed, the buyer’s payments, tax credits and bank balance. A property record alone cannot establish the taxable gain, title or amount available to remit.</p>'),
        ("/ Indian returns", "What if the issue is an ITR refund or notice?",
         f'<p>For AY 2026–27, check the <a href="{PORTAL}">department’s non-resident return guidance</a>. Identify the return actually filed and its verification status. For a short credit, compare the deductor, payment date and amount against the certificate. For a notice, preserve the full communication and deadline.</p>'
         f'<p>See the <a href="{TAX}.html">NRI tax residence and income guide</a> for the annual calculation. The location of an Indian bank branch or family home alone does not establish tax residence.</p>'),
        ("/ About the firm", "CA Durgesh Chavda and Bharat Quantum Prospera",
         '<p><a href="durgesh.html">CA Durgesh Chavda</a> is the founder of Bharat Quantum Prospera. The firm lists offices in Ahmedabad and Rajkot in Gujarat. The district directory above identifies public authorities for property records.</p>'
         '<p>For an initial enquiry, a short summary of the country, tax year, location, question and next deadline is enough. Keep identity documents, account numbers and unredacted notices private.</p>'),
    ]
    article = page(slug=SLUG, title=TITLE, description=DESC,
        keywords="NRI taxation, Gujarat property records, NRI tax consultation, property sale TDS, CA Durgesh Chavda",
        hero_kicker="/ Bharat Quantum Prospera &middot; Updated 18 December 2026",
        hero_title_html="NRI tax consultation <em>India and Gujarat property records</em>",
        hero_lead="For a property sale, check the seller’s residence and the payment dates before the first instalment. For rent or interest, start with bank entries and TDS certificates. For a notice, start with the response date.",
        sections=sections, faqs=FAQS, related=[(s+".html","Related",t) for s,t in RELATED],
        cta_headline="", cta_body="", educational=True,
        howto={"name":TASK,"description":DESC,"steps":[{"name":n,"text":t} for n,t in STEPS]})
    article = article.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    article = article.replace("Prepared with AI assistance for general information.",
                              'Prepared with AI assistance in research and drafting. General information only. <a href="durgesh.html">Founder profile of CA Durgesh Chavda</a>.')
    write_page(SLUG,article,newline="\n")


if __name__ == "__main__":
    build()
