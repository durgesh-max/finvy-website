"""Individual broker and payer documentation. Rebuild both public guides together."""
from build_lib import page, write_page
from fastds_corrections import RETURNS
from employee_share_guides import STOCKS

SLUG = "w8-vs-w9-difference-which-form-indian-freelancer-nri-indian-company-us-llc-gives-us-client-2026-w-8ben-w-8ben-e-24-percent-backup-withholding"

P = {
    "w8ben": "what-is-form-w-8ben.html",
    "w8bene": "how-to-fill-form-w-8ben-e-for-indian-company-or-llp-2026-chapter-3-status-chapter-4-fatca-active-nffe-50-percent-test-india-us-treaty-claim-us-clients.html",
    "contractor": "us-company-paying-indian-contractor-w-8ben-no-1099-gst-lut-pe-risk-2026.html",
    "1042": "form-1042-vs-1042-s-difference-for-us-companies-paying-indian-shareholders-parents-licensors-2026-due-march-15-extensions-e-filing-w-8ben-treaty.html",
    "gc": "us-green-card-holder-india-tax-complete-2026.html",
}
P["ein"] = "ein-for-foreign-company-2026-does-an-indian-company-need-an-irs-ein-treaty-claim-w-8ben-e-us-tin-form-ss-4-by-phone-267-941-1099-fax-no-online-application.html"
P["llc"] = "do-llcs-get-a-1099-2026-llc-partnership-single-member-s-corp-c-corp-1099-nec-1099-misc-rules-attorney-medical-exception-w-9-2000-threshold-iris.html"
BEN = P["w8ben"][:-5]
TITLES = {
    BEN: "What is Form W-8BEN? PAN, line 6a and expiry for Indians",
    SLUG: "W-8 vs W-9 for Indian freelancers, companies and US LLCs",
}
IRS = "https://www.irs.gov/"
IW8 = IRS + "instructions/iw8ben"
IW9 = IRS + "instructions/iw9"
ENTITY = IRS + "instructions/iw8bene"
TAX = IRS + "individuals/international-taxpayers/"
PAN = "https://www.oecd.org/content/dam/oecd/en/topics/policy-issue-focus/aeoi/india-tin.pdf"
FAQ = "https://www.incometax.gov.in/iec/foportal/newdownloads/form1/of%20fast-ds-faq"
COMMON = [
    (P["contractor"], "US payments to contractors in India"),
    (P["1042"], "Form 1042 and Form 1042-S"),
    (P["w8bene"], "Form W-8BEN-E for Indian entities"),
]


def render(slug, desc, heading, lead, task, steps, sections, faqs, links):
    items = "".join(f"<li><strong>{name}.</strong> {text}</li>" for name, text in steps)
    article = page(
        slug=slug, title=TITLES[slug], description=desc, keywords="W-8BEN, foreign TIN, W-8BEN-E, W-9, India, US withholding",
        hero_kicker="/ US tax &middot; Updated 18 December 2026", hero_title_html=heading, hero_lead=lead,
        sections=[*sections[:2], ("/ Checklist", task, f"<ol>{items}</ol>"), *sections[2:]],
        faqs=faqs, related=[(href, "Related", text) for href, text in links + COMMON],
        cta_headline="", cta_body="", educational=True,
        howto={"name": task, "description": desc, "steps": [{"name": n, "text": t} for n,t in steps]},
    )
    article = article.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    article = article.replace("Prepared with AI assistance for general information.",
                              "Prepared with AI assistance in research and drafting. General information only.")
    if slug == BEN:
        # The original glossary entry predates Article markup. Preserve its first release.
        article = article.replace('"datePublished":"2026-10-06"', '"datePublished":"2026-06-26"')
    write_page(slug, article, newline="\n")


def build_individual():
    render(
        BEN, "Who gives W-8BEN to a US broker or client? Check PAN on line 6a, treaty claims, expiry of a 2023 form and what changes after a move.",
        "What is Form W-8BEN? <em>PAN and renewal dates</em>",
        "Form W-8BEN tells a broker or payer that an individual is a foreign beneficial owner for US tax purposes. It can also support a treaty claim. Give it to the requester. The IRS does not collect it directly from you.",
        "How to check a W-8BEN renewal",
        [
            ("Find the current certificate", "Use the broker’s secure tax documents section. Note the signature date, account and recorded expiry. Check each payer separately."),
            ("Check for changes", "Compare your current tax status, residence, address and income type with the signed certificate. Resolve any mismatch before certifying again."),
            ("Confirm acceptance", "Use the requester’s verified channel. If no renewal option appears, ask its tax support team whether it already holds a current form. Save the confirmation privately."),
        ],
        [
            ("/ Expiry", "Does a W-8BEN signed in 2023 expire in 2026?",
             f'<p>Usually, yes. Under the <a href="{IW8}">IRS instructions on expiration</a>, count to the end of the third calendar year after signing. A form signed on 10 July 2023 ordinarily runs through <strong>31 December 2026</strong>. A form signed in 2026 ordinarily runs through 31 December 2029.</p>'
             '<p>Some documentation stays valid indefinitely under specific conditions. If a change makes your certificate inaccurate, notify the requester within 30 days of the change and provide the appropriate replacement. A move to or from the US warrants a fresh status check.</p>'),
            ("/ Foreign tax ID", "Does my PAN go on line 6a?",
             f'<p>When India is your jurisdiction of tax residence and you need to supply its foreign tax identification number (FTIN), use your <a href="{PAN}">Permanent Account Number (PAN)</a> on line 6a. Line 5 is for a US Social Security number or individual taxpayer identification number.</p>'
             f'<p>The <a href="{IW8}">line 6a instructions</a> generally require an FTIN for a financial account at a US office of a financial institution receiving US income reportable on Form 1042-S, subject to exceptions. An FTIN can also support certain treaty claims.</p>'
             '<p>Line 6b covers eligible account holders with no legal requirement to obtain a foreign TIN. A missing PAN card or a failed validation does not establish that exception. Never post a PAN or a signed form in a public support thread.</p>'),
            ("/ Broker statement", "What might happen to a $100 US dividend?",
             f'<p>For an eligible individual resident in India under the treaty who beneficially owns an ordinary dividend from a US corporation, <a href="{IRS}pub/irs-trty/india.pdf#page=22">Article 10(2)(b)</a> generally caps US tax at 25%. At that rate, $25 is withheld and $75 remains before fees. Special distributions and business-connected holdings need separate checks.</p>'
             '<p>Line 9 identifies treaty residence. Line 10 is for additional conditions. The IRS generally does not require it for an ordinary dividend at the standard treaty rate. A form alone cannot establish entitlement.</p>'
             f'<p>Without valid documentation, <a href="{TAX}withholding-on-specific-income">30% withholding</a> can apply to certain US income. Rules vary by payment. A freelancer billing a US customer for work in India should first check <a href="{SLUG}.html">the service location and payee rules</a>.</p>'),
            ("/ Indian records", "What does the broker form leave open?",
             f'<p>Keep dividend statements, gross income, tax withheld and any Form 1042-S. Review Indian residence, credit and reporting separately. W-8BEN cannot correct a missing <a href="{STOCKS}.html">Schedule FA entry for US shares</a>.</p>'
             f'<p>For past omissions, separate the funds used to buy the shares from any unreported dividends. See <a href="{FAQ}">FAST-DS FAQs 5, 14 and 15</a> and the <a href="{RETURNS}.html">ordinary return options</a>. The Form 1 cutoff of 31 December 2026 is independent of a broker’s renewal date.</p>'),
        ],
        [
            ("Do I send W-8BEN directly to the IRS?", "Give it to the broker, payer or financial institution that requests it. Generally each withholding agent needs its own certificate."),
            ("Is PAN a US tax number?", "No. PAN is the Indian foreign TIN for line 6a when applicable. Line 5 is for a US SSN or ITIN."),
            ("Do I renew W-8BEN every January?", "Generally no. The usual period ends on 31 December of the third calendar year after signing. Exceptions and earlier changes can affect validity."),
            ("What if I become a US tax resident?", "Notify the requester within 30 days of a change that invalidates your certificate. A US person generally uses W-9. Resolve any dual-residence issue before signing."),
        ],
        [(SLUG + ".html", "W-8 or W-9 for a US client"), ("what-is-dtaa.html", "How tax treaties work"),
         ("global-taxation.html", "International tax"), ("us-incorporation.html", "US incorporation"),
         ("form-67-foreign-tax-credit-india-2026.html", "Foreign tax credits in India")],
    )


def build_comparison():
    render(
        SLUG, "US client asking for W-9? Check US tax status, where services were performed, the owner of a disregarded LLC and when W-8BEN-E may apply.",
        "W-8 or W-9? <em>When a US client asks</em>",
        "A US person generally provides W-9. A foreign individual who owns the income generally uses W-8BEN to certify foreign status. If a client offers only W-9, check the payee and ask for the correct onboarding process before signing.",
        "What to check before answering the client",
        [
            ("Confirm the payee", "Match the contract, invoice and account name. Identify any intermediary and check which person or entity owns the income for US tax purposes."),
            ("Separate the payments", "Distinguish service fees, royalties and dividends. Retain the work locations, travel dates and any agreement licensing intellectual property."),
            ("Resolve a mismatch", "Ask the verified payer to confirm the payee type and secure documentation channel. Keep a copy of the accepted certificate and record future changes."),
        ],
        [
            ("/ Individual", "Does living in India decide which form I use?",
             f'<p>A US citizen living in India generally provides <a href="{IW9}">Form W-9</a>. US tax residence can also arise under the green card or substantial presence tests. An Indian passport, NRI label, US bank account or dollar invoice cannot settle this question alone.</p>'
             f'<p>A nonresident alien working on their own account may receive a request for <a href="{BEN}.html">Form W-8BEN</a>. Check the <a href="{IW8}">IRS exclusions</a> first, especially for US work or income connected with a US trade or business. Resolve a treaty residence conflict before certifying.</p>'),
            ("/ Service income", "Where did the freelancer actually work?",
             f'<p>The <a href="{TAX}source-of-income-personal-service-income">IRS service income rules</a> generally look to where the work was performed. A nonresident consultant who performed all services in India for a US client generally has foreign-source service fees. The client may still ask for evidence of foreign status.</p>'
             '<p><strong>Mixed-location example.</strong> Assume a single $4,000 fee covers 20 equally paid workdays, including five in the US. A time allocation gives 5 ÷ 20 × $4,000 = $1,000 of US-source compensation. This figure measures the income allocated to US work. Tax and withholding require separate analysis.</p>'
             '<p>For a withholding exemption on compensation for personal services performed in the US, check Form 8233 or W-4 as applicable. A standard W-8BEN cannot make that claim.</p>'),
            ("/ Company or LLC", "What if the invoice comes from a business?",
             f'<p><strong>Indian company or LLP.</strong> A foreign corporation receiving its own income generally checks <a href="{ENTITY}">W-8BEN-E</a>. Establish the US classification of an LLP first. A foreign partnership may need W-8IMY and documentation for its partners. Treaty and hybrid entity exceptions need separate review.</p>'
             '<p><strong>US single-member LLC.</strong> If disregarded for US income tax, generally look through to its owner. A foreign individual owner may document status with W-8BEN. A US owner generally uses W-9, with the owner on line 1 and the disregarded business on line 2. An EIN alone cannot determine the answer.</p>'
             '<p><strong>Separate US taxpayer.</strong> A domestic corporation or partnership generally provides W-9. Check any election changing the LLC’s classification before relying on a prior form.</p>'),
            ("/ Withholding", "Will the payer deduct 24% or 30%?",
             f'<p><a href="{IRS}taxtopics/tc307">Backup withholding at 24%</a> applies to certain reportable payments in specified circumstances, including a missing required US taxpayer number. Separately, <a href="{TAX}withholding-on-specific-income">30% withholding</a> can apply to certain US-source payments to foreign persons, subject to exclusions and treaty relief.</p>'
             '<p>Neither percentage is a universal rate for an Indian contractor. Ask for the payment classification, gross amount, tax withheld and supporting statement before reconciling a short payment.</p>'),
        ],
        [
            ("My client only offers W-9. What should I ask?", "Ask whether the payer has classified you as a US person and whether a foreign payee workflow is available. Sign only a certification that matches your status."),
            ("Does a US EIN make a foreign owner a US person?", "No. Check the entity classification and the owner’s status separately."),
            ("Does an Indian LLP always use W-8BEN-E?", "No. The US classification, role of the entity and purpose of the documentation affect which certificate is appropriate."),
            ("Does receiving dollars make my consulting fee US-source?", "The place of performance generally controls for services. Separate US workdays and licensing payments before applying that rule."),
        ],
        [(P["w8ben"], "W-8BEN, PAN and expiry"), (P["gc"], "US green card holders in India"),
         (P["ein"], "EIN for a foreign company"), (P["llc"], "LLC information reporting")],
    )


if __name__ == "__main__":
    build_individual()
    build_comparison()
