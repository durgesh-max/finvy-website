# -*- coding: utf-8 -*-
"""Batch QO (30 Nov 2026): Income certificate by a CA for visa in India - a CA-attested statement of income for specified financial
years, used for visa files (tourist, student sponsor, family, work), banks and other bodies; issued as a special-purpose certificate under
ICAI's Guidance Note on Reports or Certificates for Special Purposes (Revised 2016), with the ICAI handbook on certificates (October 2025
edition) giving illustrative formats (net worth certificate for visa and others); must carry the CA's signature, membership number and
UDIN so it can be verified (UDIN start date not stated - sources conflict); contents typically: name and PAN, financial years covered,
income by head (salary, business / profession, house property, capital gains, other sources), total income tied to filed ITRs, basis
and documents examined; embassies commonly ask ITR acknowledgements for recent years (2-3 years quoted - check the consulate / VFS
checklist), Form 16, bank statements; sponsor / parents' income certificate for student visas; self-employed and business owners rely
on it most because they have no salary slips; salaried applicants usually use Form 16 (now Form 130) and salary slips and may add a CA
certificate; pair with net worth certificate. ICAI-safe: the CA certifies from records - no inflated or estimated income.
Demand: sweep ac326 (30 Nov 2026) gap list 'salary / income certificate for visa'; site has net worth and turnover certificate pages but
no income certificate page. Visa applicants (self-employed, sponsors) need a CA. User steer 26 Nov 2026.
Facts (verified by web search 30 Nov 2026 - ICAI posts on guidance notes and the Guidance Note on Reports or Certificates for Special
Purposes, Taxscan on ICAI certificate checklist and the October 2025 handbook, Taxguru on ITR for visa applications, Atlys on ITR for
visa (Schengen VFS checklist two assessment years; three years advised), TaxTMI). No prices or fees; no portal menu paths; no
embassy-specific rule asserted as fixed. advisory_lib.contact() is not used."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 30 November 2026."
SLUG = "income-certificate-by-ca-for-visa-india-format-itr-based-income-proof-self-employed-sponsor-parents-student-visa-udin-icai-2026"

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the visa type and country, the consulate or VFS "
     "checklist, the financial years needed, your ITR acknowledgements and computations, Form 16 or business accounts, and whose "
     "income is to be certified (you, a parent or a sponsor). Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="Income Certificate by a CA for Visa in India (2026): Format, ITR-Based Income Proof, Self-Employed and Sponsor / Parents' Certificates, UDIN",
    em="income proof an embassy can verify.",
    kicker="/ Visa applicants, self-employed, business owners, parents and sponsors &middot; CA certificates &middot; Updated 2026-11-30",
    lead=("<strong>An income certificate by a CA is a signed statement of your income for specified financial years, used in visa files, especially by self-employed people, business owners and sponsors who have no salary slips. "
          "It is issued as a special-purpose certificate under ICAI guidance, tied to your filed income tax returns, and carries the CA's membership number and UDIN so the embassy can verify it. "
          "Most consulates also ask for ITR acknowledgements for recent years - check your visa checklist for the exact list.</strong>"),
    sections=[
        ("/ What the certificate covers", "Contents and supporting papers.",
         table(["Item", "What to expect"], [
             ["Whose income", "Applicant, parent or sponsor - name and PAN"],
             ["Period", "Financial years asked for in the visa checklist"],
             ["Income by head", "Salary, business or profession, house property, capital gains, other sources"],
             ["Basis", "Filed ITRs, computations, Form 16 (now Form 130), accounts and bank statements examined"],
             ["Verification", "CA signature, membership number and UDIN"],
             ["Often paired with", "Net worth certificate, ITR acknowledgements, bank statements"]])
         + ul("<strong>ICAI framework:</strong> the certificate follows ICAI's Guidance Note on Reports or Certificates for Special Purposes; ICAI's handbook on certificates gives illustrative formats, including a net worth certificate for visa.",
              "<strong>Years of ITR:</strong> consulates commonly ask for the last two or three years - the VFS or embassy checklist for your country is the final word.")),
        ("/ Practical points", "Get a certificate that holds up.",
         ul("<strong>File ITRs first:</strong> the certificate should match filed returns - file pending or belated returns before applying.",
            "<strong>Self-employed and business owners:</strong> keep accounts, GST returns and bank statements ready; the income shown should reconcile with them.",
            "<strong>Students:</strong> parents' or sponsors' income certificates and net worth certificates support the funding proof.",
            "<strong>Salaried applicants:</strong> Form 16 and salary slips are the main proof; a CA certificate helps where income has several sources.",
            "<strong>No estimates:</strong> a CA certifies from records - unverified or inflated figures risk refusal and professional consequences.",
            "<strong>Translation and attestation:</strong> some countries ask for notarised or apostilled copies - check the checklist.")
         + call_box("Visa income certificate help", ["Income certificate from ITRs and accounts",
                                                    "Parents' / sponsor certificates for student visas",
                                                    "Net worth certificate alongside",
                                                    "Pending ITR filing before the visa file",
                                                    "Reconciliation with bank statements"],
                    "Visa checklist, years, ITRs, accounts, whose income.")
         + sources("ICAI Guidance Note on Reports or Certificates for Special Purposes (Revised 2016); ICAI handbook on certificates by chartered accountants (October 2025 edition) as reported by Taxscan; Taxguru and Atlys notes on ITR for visa applications; TaxTMI; site net worth certificate, turnover certificate and belated ITR pages.")),
    ],
    faqs=[("What is an income certificate by a CA for visa?", "A CA-signed statement of your income for specified financial years, based on filed ITRs and records, with the CA's membership number and UDIN so the embassy can verify it."),
          ("Who needs a CA income certificate for a visa?", "Mainly self-employed people, business owners and sponsors or parents of students, who have no salary slips. Salaried applicants usually rely on Form 16 and salary slips."),
          ("How many years of ITR are needed for a visa?", "Consulates commonly ask for the last two or three years. Check the embassy or VFS checklist for your country."),
          ("Can a CA certify income without ITRs?", "A CA certifies from records examined. Filing pending returns first makes the certificate consistent and stronger."),
          ("Is a net worth certificate different from an income certificate?", "Yes. The income certificate shows yearly income; the net worth certificate shows assets less liabilities on a date. Many visa files use both."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the visa checklist, years needed, ITRs, accounts and whose income is to be certified. Or book a call directly.")],
    related=[("net-worth-certificate-by-ca-india-format-for-individual-visa-tender-bank-loan-udin-icai-guidance-note-valuation-basis-2026.html", "Net worth certificate by a CA"),
             ("turnover-certificate-by-ca-for-gem-tender-provisional-balance-sheet-signed-by-ca-udin-compilation-gst-reconciliation-india-2026.html", "Turnover certificate by a CA"),
             ("belated-itr-31-december-2026-section-139-4-india.html", "Belated ITR by 31 December"),
             ("what-happens-if-i-dont-file-itr-india-belated-itr-u-late-fee-notice-prosecution-2026.html", "What if you don't file ITR")],
    cta_h="Need income proof for a visa?", cta_b=C,
    keywords="income certificate by ca for visa, ca certificate for visa, income certificate for visa india, itr for visa, income proof for visa self employed, parents income certificate student visa, sponsor income certificate, ca income certificate format, udin income certificate, salary certificate for visa",
    desc="Income certificate by a CA for visa: CA-signed income statement for specified years based on filed ITRs and records, under ICAI's special-purpose certificate guidance, with UDIN; for self-employed, business owners, parents and sponsors; ITR years per the consulate checklist; pair with net worth certificate.",
    howto={"name": "How to get a CA income certificate for a visa", "description": "Check, file, compile, certify.", "steps": [
        {"name": "Check the checklist", "text": "Note the years and documents the embassy or VFS asks for."},
        {"name": "File pending ITRs", "text": "Make sure returns for the years are filed."},
        {"name": "Compile records", "text": "ITRs, computations, Form 16 or accounts, bank statements."},
        {"name": "Get it certified", "text": "CA issues the certificate with signature, membership number and UDIN."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch QO complete")
