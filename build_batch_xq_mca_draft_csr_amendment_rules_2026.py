# -*- coding: utf-8 -*-
"""Batch XQ (4 Dec 2026): MCA draft Companies (Corporate Social Responsibility Policy) Second Amendment Rules 2026 and replacement Schedule VII -
DRAFT ONLY. Verified from 2+ sources: MCA Public Notice 05/05/2026-CSR-MCA dated 11 November 2026 inviting comments (MCA on X; TaxGuru;
corplawupdates; CalcGuru); comments via MCA e-consultation module by 11 December 2026 (corplawupdates; thecsruniverse; CalcGuru) - one source
says 30 November - attributed; draft would exclude corpus grants, one-off events and in-kind distribution of a company's own products from CSR
(CalcGuru; thecsruniverse; corplawupdates); impact assessment would become voluntary (TaxGuru; corplawupdates; Worldonomics); changes in CSR-1
particulars to be reported within 30 days, with Section 8 companies exempt (TaxGuru; corplawupdates); Schedule VII reorganised - number of items
differs across sources - NOT stated; changes apply only after final notification (corplawupdates). Government-scheme exclusion single source -
NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 4 December 2026."
SLUG = "mca-draft-csr-amendment-rules-2026-schedule-vii-revamp-corpus-one-off-events-excluded-impact-assessment-voluntary-csr-1-30-days-comments-11-december"

P = {
    "csr": "best-ca-csr-section-135-companies-act-india-2026.html",
    "bill": "corporate-laws-amendment-bill-2026-csr-changes-net-profit-10-crore-unspent-90-days-small-company-20-crore-jpc-report-status.html",
    "s8": "section-8-company-registration-india-non-profit-licence-12a-80g-csr-1-compliance-2026.html",
    "dbi": "doing-business-in-india-2026-guide-for-foreign-companies-entity-tax-fdi-compliance-repatriation.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your company's CSR obligation, current projects, implementing "
     "agencies and any corpus or event-based spends. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="MCA Draft CSR Amendment Rules 2026: Schedule VII Revamp, Corpus and One-Off Events Excluded, Voluntary Impact Assessment - Comments by 11 December",
    em="a draft that could change what counts as CSR spend - check your projects now.",
    kicker="/ Companies with CSR obligations, foreign subsidiaries, NGOs and Section 8 companies &middot; Company law &middot; Updated 2026-12-04",
    lead=("<strong>The Ministry of Corporate Affairs issued Public Notice 05/05/2026-CSR-MCA on 11 November 2026 inviting comments on draft Companies (Corporate Social Responsibility Policy) Second Amendment Rules 2026 and a replacement Schedule VII. "
          "Reported proposals: corpus grants, one-off events and in-kind distribution of a company's own products would not count as CSR; impact assessment would become voluntary; and changes in an implementing agency's CSR-1 particulars would have to be reported within 30 days, with Section 8 companies exempt. "
          "Comments are reported as due by 11 December 2026 on the MCA e-consultation module (one source says 30 November). "
          "This is a draft - nothing changes until the final rules are notified - but it is the time to review CSR plans for the rest of the year.</strong>"),
    sections=[
        ("/ The draft at a glance", "What is proposed.",
         table(["Point", "Position"], [
             ["Instrument", "Draft CSR Policy Second Amendment Rules 2026 and replacement Schedule VII"],
             ["Notice", "Public Notice 05/05/2026-CSR-MCA, 11 November 2026"],
             ["Comments", "By 11 December 2026 on MCA e-consultation, as most sources report"],
             ["Not CSR (proposed)", "Corpus grants, one-off events, in-kind distribution of own products"],
             ["Impact assessment", "Proposed to become voluntary"],
             ["CSR-1 changes", "To be reported within 30 days; Section 8 companies exempt, as reported"],
             ["Schedule VII", "Reorganised list of activities"],
             ["Status", "Draft - applies only after final notification"]])
         + ul("<strong>CSR basics:</strong> see " + L("csr", "CSR under section 135") + ".",
              "<strong>Changes in the Bill:</strong> see " + L("bill", "Corporate Laws Amendment Bill 2026 CSR changes") + ".",
              "<strong>Implementing agencies:</strong> see " + L("s8", "Section 8 companies and CSR-1") + ".")),
        ("/ What companies should do now", "Practical points.",
         ul("<strong>Map current spends:</strong> flag any corpus contributions, events or own-product giving in this year's plan.",
            "<strong>Check agencies:</strong> confirm implementing agencies' CSR-1 registration and particulars are current.",
            "<strong>Review Schedule VII mapping:</strong> check each project against the proposed list.",
            "<strong>Comment if affected:</strong> submit views on the MCA e-consultation module before the deadline.",
            "<strong>Board and CSR committee:</strong> brief them before approving new projects.",
            "<strong>Foreign subsidiaries:</strong> see the " + L("dbi", "doing business in India guide") + ".")
         + call_box("CSR compliance", ["CSR obligation computation",
                                       "Project and Schedule VII review",
                                       "Implementing agency checks",
                                       "Unspent amount and reporting",
                                       "Board and committee documentation"],
                    "CSR obligation, projects, agencies.")
         + sources("Companies Act 2013 section 135 and Schedule VII; Companies (CSR Policy) Rules 2014; MCA Public Notice 05/05/2026-CSR-MCA (11 November 2026); TaxGuru, corplawupdates, CalcGuru, The CSR Universe, Worldonomics.")),
    ],
    faqs=[("What has MCA proposed on CSR in November 2026?", "Draft CSR Policy Second Amendment Rules 2026 and a replacement Schedule VII, under Public Notice 05/05/2026-CSR-MCA dated 11 November 2026."),
          ("What would no longer count as CSR?", "Reported proposals exclude corpus grants, one-off events and in-kind distribution of a company's own products."),
          ("Is impact assessment still mandatory?", "The draft proposes making it voluntary - the current rules apply until final notification."),
          ("When are comments due?", "By 11 December 2026 on the MCA e-consultation module, as most sources report; one source says 30 November."),
          ("Are these rules in force?", "No - they are a draft and apply only once the final rules are notified."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your CSR obligation and projects. Or book a call directly.")],
    related=[(P["csr"], "CSR under section 135"),
             (P["bill"], "Corporate Laws Amendment Bill 2026 CSR"),
             (P["s8"], "Section 8 company and CSR-1"),
             (P["dbi"], "Doing business in India guide")],
    cta_h="Reviewing your CSR plan for 2026-27?", cta_b=C,
    keywords="draft csr amendment rules 2026, csr policy second amendment rules 2026, schedule vii revamp 2026, csr corpus not allowed, csr one-off events excluded, csr impact assessment voluntary, csr-1 changes 30 days, mca public notice csr november 2026, csr comments 11 december 2026, csr rules changes india",
    desc="MCA draft CSR amendment rules 2026 (Public Notice 05/05/2026-CSR-MCA, 11 November 2026): proposals exclude corpus grants, one-off events and own-product giving from CSR, make impact assessment voluntary, require CSR-1 changes within 30 days; comments by 11 December 2026. Draft only.",
    howto={"name": "How to prepare for the draft CSR changes", "description": "Map, check, review, comment.", "steps": [
        {"name": "Map", "text": "Identify corpus, event and own-product CSR spends."},
        {"name": "Check", "text": "Confirm implementing agencies' CSR-1 particulars."},
        {"name": "Review", "text": "Map projects against the proposed Schedule VII."},
        {"name": "Comment", "text": "Submit views on MCA e-consultation before the deadline."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch XQ complete")
