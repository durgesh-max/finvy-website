# -*- coding: utf-8 -*-
"""Batch AF: Round 16 - deadline pages for Oct-Dec 2026 (AOC-4, MGT-7, belated/revised ITR, ITR-U, disqualification, strike-off, NRI missed ITR)."""
from build_lib import page, write_page
from itr_corrections import build_af

CONTACT = "Email info@bharatquantumprospera.com or WhatsApp +91 78018 87130 with your PAN or CIN, the deadline or notice you are facing and the documents you already have. We reply with the scope and the next steps."
UPDATED = "<p><em>Last updated: 28 November 2026. Statutory dates can be extended by MCA or CBDT notification; check the latest circular before relying on a date.</em></p>"


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def ol(*items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def steps(*pairs):
    return [{"name": n, "text": t} for n, t in pairs]


PAGES = [
    dict(
        slug="aoc-4-filing-deadline-30-october-2026-late-fee-india",
        title="AOC-4 Filing Deadline 30 October 2026: Late Fee and Penalty",
        em="what to file, what it costs to be late.",
        kicker="/ MCA Deadline &middot; AOC-4 &middot; Updated 2026-10-25",
        lead="AOC-4 (financial statements) is due within 30 days of the AGM. For companies that held their AGM on the last permitted date, 30 September 2026, that means 30 October 2026. Missing it adds INR 100 per day in MCA additional fees with no upper limit, and three continuing years of non-filing disqualifies every director for five years.",
        sections=[
            ("/ Who files and when", "AOC-4, AOC-4 XBRL, AOC-4 CFS.",
             ul("<strong>AOC-4</strong>: standalone financial statements of most companies. Due within 30 days of the AGM.",
                "<strong>AOC-4 XBRL</strong>: listed companies and their Indian subsidiaries, and companies with paid-up capital of INR 5 crore or more or turnover of INR 100 crore or more.",
                "<strong>AOC-4 CFS</strong>: consolidated statements where the company has a subsidiary, associate or joint venture.",
                "<strong>One Person Company</strong>: within 180 days of the financial year end (27 September 2026 for FY 2025-26), since an OPC holds no AGM.",
                "<strong>AGM adjourned or not held</strong>: file within 30 days of the date the AGM should have been held, with reasons attached.")),
            ("/ Cost of filing late", "Fees and penalties are separate.",
             ul("<strong>MCA additional fee</strong>: INR 100 per day of delay on top of the normal filing fee, with no cap.",
                "<strong>Section 137(3) penalty</strong>: INR 10,000 on the company plus INR 100 per day of continuing default, up to INR 2 lakh; INR 10,000 plus INR 100 per day on the managing director/CFO/responsible director, up to INR 50,000.",
                "<strong>Section 164(2) disqualification</strong>: if financial statements or annual returns are not filed for three continuing financial years, every director is disqualified for five years from every company.",
                "<strong>Section 248 strike-off risk</strong>: the Registrar can treat persistent non-filers as not carrying on business.")),
            ("/ What you need ready", "Documents for AOC-4.",
             ul("Signed audited balance sheet, profit and loss account and cash flow statement.",
                "Auditor's report with CARO 2020 annexure (where applicable) and the board's report with annexures.",
                "AGM date and minutes, or the reason the AGM was not held.",
                "Active DSC of the signing director and the practising CA/CS certifying the form.",
                "Active DIN of the signing director. If DIR-3 KYC was missed on 30 September, the DIN is deactivated and must be reactivated first.")),
            ("/ How BQP handles it", "Fixed scope, fixed fee.",
             ul("Check the AGM date and compute your exact due date and current late fee.",
                "Reconcile the financial statements with the auditor's report and board's report before upload.",
                "Prepare and certify AOC-4 / AOC-4 XBRL / AOC-4 CFS, then file MGT-7 or MGT-7A in the same engagement.",
                "Where years are already missed, file the backlog and assess whether the Companies Fresh Start-type relief or a compounding application is the cheaper route.") + UPDATED),
        ],
        howto=dict(name="How to file AOC-4 for FY 2025-26", description="Steps to file AOC-4 with the MCA after the AGM.",
                   steps=steps(("Confirm due date", "Add 30 days to the AGM date (OPC: 180 days from 31 March)."),
                               ("Check DIN and DSC", "Make sure the signing director's DIN is active and DSC is valid."),
                               ("Prepare attachments", "Audited financials, auditor's report, board's report, AGM details."),
                               ("Fill and certify the form", "Complete AOC-4 on the MCA V3 portal; a practising professional certifies it."),
                               ("Pay fee and submit", "Pay the normal fee plus any additional fee and save the SRN."))),
        faqs=[
            ("What is the AOC-4 due date for FY 2025-26?", "Within 30 days of the AGM. If the AGM was held on 30 September 2026, AOC-4 is due on 30 October 2026. One Person Companies file within 180 days of 31 March, which is 27 September 2026."),
            ("What is the late fee for AOC-4?", "INR 100 per day of delay as an additional MCA fee, with no maximum. Penalties under Section 137(3) can be levied separately on the company and its officers."),
        ("Which companies must file AOC-4 in XBRL?", "Under rule 3 of the Companies (Filing of Documents and Forms in XBRL) Rules, 2015: companies listed in India and their Indian subsidiaries, companies with paid-up capital of Rs 5 crore or more, companies with turnover of Rs 100 crore or more, and companies required to follow Ind AS. Banking, insurance, non-banking financial and housing finance companies are excluded. Once a company has filed in XBRL, it continues to file in XBRL even if it later falls below the thresholds. Other companies file the standard AOC-4."),
            ("Can directors be disqualified for not filing AOC-4?", "Yes. Under Section 164(2), failure to file financial statements or annual returns for three continuing financial years disqualifies all directors for five years."),
            ("My director's DIN is deactivated. Can I still file AOC-4?", "No. The signing director needs an active DIN. File DIR-3 KYC with the INR 5,000 fee first; the DIN is usually reactivated within a few working days."),
            ("Does BQP file AOC-4 for foreign-owned Indian subsidiaries?", "Yes, including AOC-4 XBRL and CFS, with signatures arranged remotely for directors outside India. " + CONTACT),
        ],
        related=[("dir-3-kyc-deactivated-mca-filings-blocked-urgent-india.html", "DIN deactivated? Reactivate first"),
                 ("mgt-7-mgt-7a-annual-return-29-november-2026-india.html", "MGT-7 annual return due 29 November")],
        cta_h="AOC-4 due 30 October 2026?",
        cta_b="We file AOC-4 and MGT-7 together, including late filings. " + CONTACT,
        keywords="AOC-4 due date 2026, AOC-4 late fee, AOC-4 filing FY 2025-26, AOC-4 30 October 2026, financial statement filing MCA",
        desc="AOC-4 due date for FY 2025-26 is 30 days after the AGM (30 October 2026 if the AGM was on 30 September). Late fee INR 100/day, Section 137 penalties, Section 164(2) disqualification, documents and filing steps.",
    ),
    dict(
        slug="mgt-7-mgt-7a-annual-return-29-november-2026-india",
        title="MGT-7 and MGT-7A Annual Return Due 29 November 2026",
        em="the second MCA deadline of the season.",
        kicker="/ MCA Deadline &middot; MGT-7 &middot; Updated 2026-10-25",
        lead="The annual return is due within 60 days of the AGM. For an AGM on 30 September 2026, MGT-7 or MGT-7A is due on 29 November 2026. The late fee is INR 100 per day with no cap, and the same three-year non-filing rule that disqualifies directors applies here as well.",
        sections=[
            ("/ Which form", "MGT-7 or MGT-7A.",
             ul("<strong>MGT-7A</strong>: One Person Companies and small companies (paid-up capital up to INR 10 crore and turnover up to INR 100 crore, as revised with effect from 1 December 2025).",
                "<strong>MGT-7</strong>: all other companies, including most foreign-owned subsidiaries above the small-company limits.",
                "Listed companies and companies with paid-up capital of INR 10 crore or more or turnover of INR 50 crore or more need MGT-8 certification by a practising company secretary.")),
            ("/ What the return reports", "Information that must match MCA records.",
             ul("Shareholding pattern at year end, including foreign holders and their percentages.",
                "Changes in shareholding and transfers during the year, which must match FC-GPR/FC-TRS filings for foreign holders.",
                "Directors and KMP, board and general meeting dates and attendance.",
                "Remuneration of directors and KMP, penalties and compounding during the year.",
                "Indebtedness and the number of members, debenture holders and other security holders.")),
            ("/ Cost of filing late", "Fees and penalties.",
             ul("<strong>MCA additional fee</strong>: INR 100 per day of delay, no cap.",
                "<strong>Section 92(5) penalty</strong>: INR 10,000 on the company plus INR 100 per day, up to INR 2 lakh; INR 10,000 plus INR 100 per day on each officer in default, up to INR 50,000.",
                "<strong>Section 164(2)</strong>: three continuing years of non-filing disqualifies directors for five years.")),
            ("/ Common rejections and how to avoid them", "Where filings go wrong.",
             ul("Shareholding in MGT-7 does not match the register of members or the demat position under Rule 9B.",
                "Share allotments during the year without a matching PAS-3 on record.",
                "Foreign shareholder changes without the corresponding FEMA filing, which then shows up in buyer due diligence.",
                "Signing director's DIN deactivated after a missed DIR-3 KYC.") + UPDATED),
        ],
        howto=dict(name="How to file MGT-7 / MGT-7A for FY 2025-26", description="Steps to file the annual return after the AGM.",
                   steps=steps(("Pick the form", "Small companies and OPCs file MGT-7A; others file MGT-7."),
                               ("Reconcile the registers", "Match shareholding, allotments and transfers with PAS-3, demat records and FEMA filings."),
                               ("Get MGT-8 if required", "Needed for listed and larger companies."),
                               ("File within 60 days of AGM", "Upload on the MCA V3 portal with DSC and pay the fee."))),
        faqs=[
            ("What is the MGT-7 due date for FY 2025-26?", "Within 60 days of the AGM. For an AGM on 30 September 2026, the due date is 29 November 2026."),
            ("What is the difference between MGT-7 and MGT-7A?", "MGT-7A is a shorter return for One Person Companies and small companies. All other companies file MGT-7."),
            ("What is the late fee for MGT-7?", "INR 100 per day as an additional MCA fee, with no maximum, plus possible penalties under Section 92(5)."),
            ("Do foreign-owned Indian companies file MGT-7?", "Yes. Most foreign subsidiaries exceed the small-company limits and file MGT-7. Foreign shareholdings must match the FEMA filings on record."),
            ("Can BQP file MGT-7 along with AOC-4?", "Yes. We usually file both in one engagement and reconcile them against each other. " + CONTACT),
        ],
        related=[("aoc-4-filing-deadline-30-october-2026-late-fee-india.html", "AOC-4 due 30 October"),
                 ("pas-6-half-year-september-2026-due-29-november.html", "PAS-6 also due 29 November")],
        cta_h="MGT-7 due 29 November 2026?",
        cta_b="Annual return filed and reconciled with your registers and FEMA records. " + CONTACT,
        keywords="MGT-7 due date 2026, MGT-7A due date, annual return filing MCA, MGT-7 late fee, 29 November 2026",
        desc="MGT-7 / MGT-7A annual return for FY 2025-26 is due within 60 days of the AGM (29 November 2026 for a 30 September AGM). Which form applies, what it reports, late fee INR 100/day, Section 92(5) penalties and common rejections.",
    ),
    dict(
        slug="director-disqualified-section-164-2-din-deactivated-fix-india",
        title="Director Disqualification Under Section 164(2) (2026): Disqualified Directors List, DIN Deactivation and How to Fix It",
        em="non-filing, disqualification and the way back.",
        kicker="/ MCA &middot; Director Disqualification &middot; Updated 2026-10-25",
        lead="If a company does not file its financial statements or annual returns for three continuing financial years, every director of that company is disqualified for five years under Section 164(2). The disqualification follows the director to every other company where they sit on the board. The fix is to bring the defaulting company's filings up to date and, where needed, approach the Registrar or the High Court.",
        sections=[
            ("/ What disqualification does", "The consequences.",
             ul("The director cannot be appointed or reappointed to any company for five years.",
                "The director vacates office in other companies under Section 167(1)(a), except in the defaulting company itself.",
                "The DIN is flagged on the MCA portal, which shows up in investor and lender due diligence.",
                "Foreign parents often find out when they try to appoint a nominee director to a new Indian entity.")),
            ("/ The way back", "Options in order of preference.",
             ol("File every overdue AOC-4 and MGT-7 for the defaulting company, with additional fees.",
                "Apply for compounding of the Section 137 and Section 92 defaults where appropriate.",
                "Once filings are current, request removal of the disqualification and DIN reactivation from the Registrar, supported by the filing SRNs.",
                "Where the company has already been struck off, apply to the NCLT under Section 252 to restore it so the filings can be made.",
                "Where the Registrar's action was procedurally defective, a writ petition before the High Court is available.")),
            ("/ Prevention", "Avoid it next year.",
             ul("Calendar AOC-4 (30 days after AGM), MGT-7 (60 days after AGM) and DIR-3 KYC (every three years, by 30 June) for every company where you are a director.",
                "Close dormant companies properly through STK-2 or apply for dormant status, rather than letting filings lapse.",
                "If you are a nominee director for a foreign parent, ask for a compliance certificate each year.") + UPDATED),
        ],
        howto=None,
        faqs=[
            ("When is a director disqualified under Section 164(2)?", "When a company has not filed financial statements or annual returns for three continuing financial years, or has failed to repay deposits or debentures for a year or more. All directors are disqualified for five years."),
        ("How do I check if I am on the disqualified directors list?", "Check the status of your DIN on the MCA website. A director disqualified under section 164(2) shows that status against the DIN, along with the company whose non-filing triggered it, and the same status appears for every company where the person is a director. Lists of disqualified directors are also published by the Registrars from time to time. Keep two things apart: a DIN marked 'Deactivated' because DIR-3 KYC was not filed is not a disqualification and is fixed by filing the KYC with the late fee, while a section 164(2) disqualification needs the defaulting company's filings brought up to date and a removal request. WhatsApp +91 78018 87130 with your DIN and the names of the companies where you are or were a director, and we check the status and tell you which company caused it and what the fix is."),
        ("Is DIN deactivation the same as director disqualification?", "No. Deactivation happens when DIR-3 KYC is not filed; the DIN comes back once the KYC is filed with the INR 5,000 late fee. Disqualification under section 164(2) follows a company's failure to file financial statements or annual returns for three continuing financial years (or to repay deposits or debentures), lasts five years, and needs the defaulting company's filings cleared before removal. Send your DIN on WhatsApp +91 78018 87130 and we tell you which one applies."),
            ("Does disqualification affect my other companies?", "Yes. You vacate office in other companies under Section 167(1)(a), and you cannot be appointed anywhere for five years."),
            ("Can the disqualification be removed?", "Usually by bringing all overdue filings up to date and applying to the Registrar for removal, or through the NCLT if the company was struck off, or a High Court writ where the action was defective."),
            ("How long does it take to fix?", "Backlog filings can be completed in two to six weeks depending on how many years are missing. Restoration through the NCLT takes longer."),
            ("Can BQP handle backlog filings and removal?", "Yes, end to end, including for foreign nominee directors. " + CONTACT),
        ],
        related=[("aoc-4-filing-deadline-30-october-2026-late-fee-india.html", "AOC-4 deadline and fees"),
                 ("company-struck-off-section-248-notice-revival-india.html", "Company struck off? Restoration")],
        cta_h="Director disqualified or DIN flagged?",
        cta_b="We clear the filing backlog and apply for removal. " + CONTACT,
        keywords="director disqualified Section 164(2), DIN disqualified, remove director disqualification, Section 167 vacation of office",
        desc="Director disqualification under Section 164(2) for three years of non-filing: five-year bar, vacating other directorships, and how to fix it through backlog filings, Registrar removal, NCLT restoration or High Court writ.",
    ),
    dict(
        slug="company-struck-off-section-248-notice-revival-india",
        title="Company Struck Off in India (2026): Section 248 Notice, Reply, and How to Revive or Restore It Through the NCLT (Section 252)",
        em="respond to STK-1 or restore through the NCLT.",
        kicker="/ MCA &middot; Strike-Off &middot; Updated 2026-10-25",
        lead="The Registrar can strike a company off the register under Section 248 if it has not started business within a year of incorporation, or has not carried on business or operations for two years without applying for dormant status. It starts with a notice (STK-1). If you miss that window, the company is dissolved and can only be restored through the NCLT under Section 252.",
        sections=[
            ("/ The notice stage", "STK-1 and the 30-day window.",
             ul("The Registrar sends a notice to the company and its directors and publishes it.",
                "The company has 30 days to show cause, usually by proving it is in business and filing all overdue returns.",
                "If there is no satisfactory reply, the name is struck off and published in the Official Gazette.")),
            ("/ After strike-off", "What it means.",
             ul("The company is dissolved. Its bank accounts are frozen and it cannot contract or sue.",
                "Directors' liability continues, and they may face Section 164(2) disqualification.",
                "Assets of a dissolved company can vest in the government.")),
            ("/ Restoration under Section 252", "The way back.",
             ul("Any person aggrieved by the Registrar's order can appeal to the NCLT within three years.",
                "The company, a member, creditor or workman can apply within 20 years of the strike-off publication if the company was carrying on business or it is otherwise just.",
                "The NCLT usually orders restoration on condition that all overdue filings are made and costs are paid.",
                "After the order, file it with the Registrar in INC-28 within 30 days.")),
            ("/ Voluntary strike-off (STK-2)", "If you want to close.",
             ul("If the company is genuinely inactive, a voluntary strike-off is cleaner than waiting for STK-1.",
                "Requires no liabilities, consent of 75% of members by value, and filings up to the date the company stopped operating.") + UPDATED),
        ],
        howto=None,
        faqs=[
            ("Why would the Registrar strike off my company?", "If it did not start business within a year of incorporation, or has not carried on business for two years and has not applied for dormant status."),
            ("How long do I have to respond to an STK-1 notice?", "Usually 30 days from the notice. Reply with evidence of business and file all overdue returns."),
            ("Can a struck-off company be restored?", "Yes, through the NCLT under Section 252: within three years by an aggrieved person, or within 20 years by the company, a member, a creditor or a workman."),
        ("How do I revive a struck-off company?", "File a petition (appeal) with the NCLT under section 252 with the Registrar as a party, showing the company was carrying on business or that restoration is just. If the tribunal agrees, it orders the name restored, usually on condition that all overdue financial statements and annual returns are filed with the fees and any costs it sets. The order is then filed with the Registrar in Form INC-28 within 30 days, the overdue forms are filed, and the company becomes active again."),
        ("What should I send to restore a struck-off company?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with the CIN, the STK-1 notice or the gazette notification of strike-off, the last financial statements and annual returns filed, the directors' DINs and their status, bank statements or invoices showing the business continued, and why you want the company back (bank account, property, contracts, tax refunds). We check whether section 252(1) or 252(3) applies and prepare the overdue filings and the petition with counsel."),
            ("What happens to the bank account after strike-off?", "It is frozen. It can be operated again only after the NCLT restoration order is filed with the Registrar."),
            ("Can BQP handle restoration?", "Yes. We prepare the overdue filings and coordinate the NCLT petition with counsel. " + CONTACT),
        ],
        related=[("director-disqualified-section-164-2-din-deactivated-fix-india.html", "Director disqualification fix"),
                 ("aoc-4-filing-deadline-30-october-2026-late-fee-india.html", "AOC-4 overdue filings")],
        cta_h="Received a strike-off notice?",
        cta_b="Reply within 30 days, or restore through the NCLT. " + CONTACT,
        keywords="Section 248 strike off notice, STK-1 reply, company struck off restoration, Section 252 NCLT revival, STK-2 voluntary strike off",
        desc="Section 248 strike-off: STK-1 notice and 30-day reply, consequences of dissolution, restoration through the NCLT under Section 252 (3 or 20 years), INC-28 filing, and voluntary strike-off through STK-2.",
    ),
]

build_af()
for p in PAGES:
    html = page(
        slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"],
        hero_kicker=p["kicker"], hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>',
        hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
        related=[(h, "Related", t) for h, t in p["related"]],
        cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"],
    )
    write_page(p["slug"], html)

print(f"Batch AF complete: {len(PAGES) + 4} deadline pages")
