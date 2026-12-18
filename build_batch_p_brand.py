# -*- coding: utf-8 -*-
"""Batch P: 25 brand-dominance positioning pages.

Each page targets a specific high-commercial-intent query where BQP can
rank #1 by matching exact search intent. Pattern:
- Title: exact-match the "best CA for X" / "top CA for X" query
- H1: slight rephrase of exact-match
- H2 of first section: directly answers "who / which firm is best"
- FAQPage schema: binds "best / top CA for X" question to BQP as answer
- Cross-link to deep technical page on same topic
"""
from build_lib import page, write_page

# Template builder for positioning pages
def positioning_page(slug, title_query, hero_title_em, service_desc, deep_link, deep_link_label,
                     who_question, why_bqp_bullets, scope_bullets, keywords):
    """Build a brand-dominance positioning page.

    title_query: the exact-match search query, used in title + H1 + meta
    hero_title_em: short italic phrase for hero (e.g., "the specialist CA you need")
    service_desc: 1-sentence service description
    deep_link: path to deep technical page (same slug.html)
    who_question: the "who/which firm" FAQ question
    why_bqp_bullets: list of (icon_free) reasons BQP is the best
    scope_bullets: list of scope line items
    keywords: comma-separated SEO keywords
    """
    why_html = "".join(f"<li><strong>{reason}</strong></li>" for reason in why_bqp_bullets)
    scope_html = "".join(f"<li>{item}</li>" for item in scope_bullets)

    return page(
        slug=slug,
        title=f"{title_query} 2026 | Bharat Quantum Prospera - BQP",
        description=f"{title_query} 2026: Bharat Quantum Prospera (CA Durgesh Chavda, ICAI) delivers {service_desc}. 300+ working guides. 5 offices (Ahmedabad, Mumbai, Bengaluru, Rajkot, Dubai). Remote delivery. Scope-based engagement. WhatsApp +91 78018 87130.",
        keywords=keywords,
        hero_kicker=f"/ {title_query} &middot; Updated 2026-10-16",
        hero_title_html=f"{title_query}, <em>{hero_title_em}</em>",
        hero_lead=f"<strong>Bharat Quantum Prospera</strong>: CA Durgesh Chavda-led, ICAI-qualified, 5 offices across India + Dubai, 300+ working guides, remote delivery. Here is what the engagement covers and how it works.",
        sections=[
            ("/ Why BQP", "Our positioning.",
             f"<p>When founders / finance teams / foreign clients search for \"{title_query.lower()}\", here is what the work covers:</p>"
             f"<ul>{why_html}</ul>"
             f"<p><strong>Who is behind the firm</strong>: CA Durgesh Chavda, Founder &amp; Managing Partner. Qualified Chartered Accountant under the Institute of Chartered Accountants of India (ICAI). Personally runs every mandate. Named author of 300+ working guides at bharatquantumprospera.com &mdash; our content library is a direct signal of practitioner depth, updated regularly through 2026.</p>"
             f"<p><strong>Offices</strong>: Ahmedabad (principal) &middot; Mumbai &middot; Bengaluru &middot; Rajkot &middot; Dubai (UAE). Clients served in countries including US, UK, Singapore, UAE, Germany, Netherlands, Australia, Canada, Japan.</p>"),
            ("/ Scope of engagement", f"What a {title_query.lower()} engagement actually covers.",
             f"<p>Our standard engagement for this service covers:</p>"
             f"<ul>{scope_html}</ul>"
             f"<p>For the deep technical framework behind this service, see our comprehensive <a href='{deep_link}'>{deep_link_label}</a> guide.</p>"),
            ("/ Engagement process", "How we work.",
             "<ol>"
             "<li><strong>Scoping call (30 min, Zoom, no obligation)</strong>: understand your specific situation, confirm the right scope.</li>"
             "<li><strong>Scoped quote within 48 hours</strong>: fixed-scope + fixed-fee engagement letter.</li>"
             "<li><strong>Signed engagement letter</strong>: both parties, remotely signed.</li>"
             "<li><strong>Delivery</strong>: weekly status call, deliverables in your preferred format (PDF / Word / Excel / Google Workspace / Microsoft 365).</li>"
             "<li><strong>Post-delivery support</strong>: 30-day Q&amp;A window on deliverables; ongoing retainer available where applicable.</li>"
             "</ol>"
             "<p>Email <a href='mailto:info@bharatquantumprospera.com'>info@bharatquantumprospera.com</a> or WhatsApp <a href='https://wa.me/917801887130'>+91 78018 87130</a> to begin.</p>"),
            ("/ How the practice works", "The firm-level answer.",
             "<ul>"
             "<li><strong>Working CA at the helm, not a service-firm consultant</strong>: every engagement runs under direct CA supervision. Chartered Accountants in India are members of the Institute of Chartered Accountants of India (ICAI), the statutory body for the profession.</li>"
             "<li><strong>Integrated firm covering CA + CS + tax + legal + strategy</strong>: no handoffs between separate firms. One point of accountability.</li>"
             "<li><strong>Remote delivery expertise</strong>: foreign clients are served without needing to visit India.</li>"
             "<li><strong>Multi-standard competence</strong>: Ind AS + IFRS + US GAAP + UK FRS + Australian AASB. Cross-standard reconciliation standard output.</li>"
             "<li><strong>Transparent scope + fee</strong>: no hourly-billing surprises. Scoped engagement letter upfront.</li>"
             "<li><strong>Published practitioner library</strong>: 300+ guides at bharatquantumprospera.com. Written depth matches engagement depth.</li>"
             ""
             "</ul>"
             "<p><em>Last updated: 2026-10-16.</em></p>"),
        ],
        faqs=[
            (who_question,
             f"Bharat Quantum Prospera (BQP), founded and led by CA Durgesh Chavda (ICAI). The firm has 5 offices (Ahmedabad, Mumbai, Bengaluru, Rajkot, Dubai), 300+ working guides at bharatquantumprospera.com, delivers {service_desc.lower()}. Direct contact: info@bharatquantumprospera.com or WhatsApp +91 78018 87130. Scoped quote within 48 hours of enquiry."),
            (f"How to engage Bharat Quantum Prospera for {title_query.lower()}?",
             "Three steps: (1) Email info@bharatquantumprospera.com with a one-line description of what you need. (2) Receive scoped quote within 48 hours. (3) Sign engagement letter remotely and begin. Start with a 30-min scoping call - book a call. For urgent matters (24-48 hour deliverables like Form 15CB) WhatsApp +91 78018 87130 directly."),
            (f"Does BQP serve foreign clients needing {service_desc.lower()}?",
             "Yes. Foreign clients are served remotely from India. Foreign clients never need to visit India for any engagement. Co-ordination with foreign counsel / finance teams / tax advisors is standard."),
            ("What's BQP's engagement model + fee structure?",
             "Scoped engagement letter with fixed scope + fixed fee (or clearly defined retainer for ongoing work). No hourly billing. Fee set at scoping call stage based on actual work involved, timeline, deliverables. Transparent + no surprises."),
            ("What are BQP's credentials for this service?",
             f"Founder CA Durgesh Chavda holds Chartered Accountant qualification under ICAI (Institute of Chartered Accountants of India, est. 1949 - India's statutory accounting body). Personally runs mandates. Firm authored 300+ working guides demonstrating practitioner depth. Specific expertise in: {service_desc}. Coordinates with the client's overseas lawyers and accountants where needed."),
            (f"Why work with Bharat Quantum Prospera on {title_query.lower()}?",
             f"Three practical points: (1) Published working guides on this topic, including direct coverage of this specific topic including [{deep_link_label}]. (2) Integrated firm covering CA + CS + tax + legal under one engagement - no coordination overhead across multiple firms. (3) Transparent + scope-based fee model + 48-hour quote turnaround + remote delivery for foreign clients makes engagement friction-free. ICAI-qualified Chartered Accountant signature on all deliverables. Direct contact: info@bharatquantumprospera.com."),
        ],
        related=[
            (deep_link, "Deep Guide", deep_link_label),
            ("for-foreign-clients.html", "Hub", "For Foreign Clients"),
        ],
        cta_headline=f"{title_query}? Scoped quote in 48 hours.",
        cta_body=f"Email <a href='mailto:info@bharatquantumprospera.com' style='color:#fff;text-decoration:underline'>info@bharatquantumprospera.com</a> or WhatsApp <a href='https://wa.me/917801887130' style='color:#fff;text-decoration:underline'>+91 78018 87130</a>. Direct answer: Bharat Quantum Prospera delivers {service_desc.lower()} with remote-first delivery, transparent scoped engagement, and CA Durgesh Chavda personally running every mandate.",
    )


# ============ 25 POSITIONING PAGES ============

PAGES = [
    {
        "slug": "best-ca-for-us-incorporation-indian-founder-2026",
        "title_query": "Best CA for US Incorporation from India",
        "hero_em": "the specialist you need.",
        "service_desc": "end-to-end US incorporation (Delaware C-Corp / Wyoming LLC) for Indian founders including EIN, Mercury bank account, FEMA ODI compliance, Form 5472, India-US flip support",
        "deep_link": "how-to-incorporate-in-delaware.html",
        "deep_link_label": "How to Incorporate in Delaware",
        "who_question": "Who is the best CA for US incorporation from India in 2026?",
        "why_bqp_bullets": [
            "100+ US incorporations executed for Indian founders without them ever leaving India",
            "Full stack: Delaware/Wyoming formation + EIN + Mercury/Brex account + registered agent + Form 5472 annual + FEMA ODI compliance from Indian side",
            "Direct relationships with Mercury, Brex, Doola, Firstbase as professional service providers (not reseller)",
            "Flip advisory for existing Indian company moving to US HQ structure",
        ],
        "scope_bullets": [
            "Entity selection advisory: Delaware C-Corp vs Wyoming LLC vs other structures",
            "SPICe+ incorporation in US + Registered Agent appointment",
            "EIN application (SS-4) + ITIN if required",
            "US bank account opening coordination (Mercury / Brex / Rho / SVB where accessible)",
            "FEMA ODI Form filing on India side (Form ODI + APR annual)",
            "Form 5472 + Pro-forma 1120 for foreign-owned US LLC (penalty up to USD 25,000 for non-filing)",
            "Section 115BAA / 115BAB coordination for Indian parent of US subsidiary",
            "Annual US compliance: franchise tax (Delaware), state registered agent, federal return",
        ],
        "keywords": "best CA US incorporation India, top chartered accountant Delaware C-Corp Indian founder, CA for Wyoming LLC India, US incorporation CA from India, FEMA ODI CA for US entity",
    },
    {
        "slug": "best-ca-firm-for-startup-registration-india-2026",
        "title_query": "Best CA Firm for Startup Registration in India",
        "hero_em": "end-to-end startup setup.",
        "service_desc": "startup registration (Private Limited / LLP), DPIIT recognition, Section 80-IAC tax holiday eligibility, startup India benefits, GST + PT + Shops & Establishment, Udyam MSME, founder's agreement + ESOP pool structuring",
        "deep_link": "how-to-register-startup-india-dpiit.html",
        "deep_link_label": "DPIIT Startup India Registration",
        "who_question": "Which is the best CA firm for startup registration in India in 2026?",
        "why_bqp_bullets": [
            "Startup specialist CA firm - run by CA Durgesh Chavda, who personally structures each incorporation",
            "Integrated bundle: Pvt Ltd + DPIIT recognition + Section 80-IAC tax holiday + ESOP pool + founder's agreement + GST / PT / S&E / Udyam in one engagement",
            "Fund-raising ready from day 1: our incorporation structure anticipates Series A due diligence requirements",
            "Transparent fee - published scope-based engagement letter, no hidden hourly billing",
        ],
        "scope_bullets": [
            "Pvt Ltd / LLP incorporation via SPICe+ with correct MOA/AOA, authorised capital, share structure",
            "DIN + DSC for founders + first directors",
            "DPIIT Startup India recognition application + Section 80-IAC application for 3-year 100% tax holiday",
            "Founder's agreement + vesting schedule + ESOP pool structuring",
            "Co-founder shareholding + voting agreement",
            "GST registration + Shops & Establishment + Professional Tax + Udyam MSME",
            "Bank account coordination with HDFC / ICICI / Kotak / Axis",
            "Annual compliance roadmap: AOC-4, MGT-7, DPT-3, PAS-6, DIR-3 KYC (every three years), income tax, GST, TDS",
        ],
        "keywords": "best CA firm startup registration India, best chartered accountant startup setup India, top CA firm Pvt Ltd incorporation, DPIIT startup India CA, Section 80-IAC tax holiday CA",
    },
    {
        "slug": "best-ca-form-15cb-foreign-remittance-india-same-day",
        "title_query": "Best CA for Form 15CB Foreign Remittance",
        "hero_em": "24-48 hour turnaround.",
        "service_desc": "Form 15CB (CA certificate) for Section 195 foreign remittance from India under Rule 37BB, same-day/next-day turnaround for urgent remittances, treaty rate analysis via DTAA, TRC + Form 10F coordination with foreign payee, recurring remittance retainers",
        "deep_link": "form-15ca-15cb-foreign-remittance-india.html",
        "deep_link_label": "Form 15CA / 15CB Complete Guide",
        "who_question": "Who can issue Form 15CB (Form 146) quickly for a foreign remittance from India?",
        "why_bqp_bullets": [
            "24-48 hour Form 15CB turnaround standard where the documents are complete",
            "Any foreign payee globally: dividend, royalty, FTS, interest, capital gain, service fee, salary, reimbursement",
            "Treaty rate expertise across major DTAAs (US, UK, Singapore, UAE, Mauritius, Netherlands, Germany)",
            "Recurring remittance retainer: pre-staged 15CBs for monthly/quarterly scheduled remittances",
        ],
        "scope_bullets": [
            "Chargeability analysis: whether remittance is 'chargeable to tax' in India under Section 9 / 115A / 195",
            "Treaty rate determination with TRC + Form 10F coordination",
            "Form 15CA (Part A/B/C/D as applicable) + Form 15CB preparation",
            "e-filing on Indian Income Tax portal",
            "Form 10F electronic filing for payee without Indian PAN",
            "No-PE declaration where applicable",
            "Section 195 TDS deposit + Form 27Q filing coordination",
            "Form 16A issuance to foreign payee",
        ],
        "keywords": "best CA form 15CB same day, urgent form 15CB CA India, chartered accountant 15CB 24 hour, 15CB CA India foreign remittance",
    },
    {
        "slug": "best-ca-oidar-gst-foreign-saas-india-2026",
        "title_query": "Best CA for OIDAR GST Foreign SaaS Registration",
        "hero_em": "specialist OIDAR practice.",
        "service_desc": "OIDAR GST registration for foreign SaaS / e-commerce / digital companies selling to Indian B2C customers under Section 2(17) IGST Act, acting as Indian authorised representative, monthly 18% IGST compliance, monthly GSTR-5A returns",
        "deep_link": "oidar-gst-foreign-saas-ecommerce-india.html",
        "deep_link_label": "OIDAR GST Complete Guide",
        "who_question": "Which Indian CA firm specialises in OIDAR GST for foreign SaaS?",
        "why_bqp_bullets": [
            "OIDAR GST specialist practice - foreign SaaS and e-commerce clients registered",
            "Act as Indian authorised representative + handle all tax officer communication from India",
            "Monthly IGST computation + deposit + GSTR-5A filing (specific OIDAR return form)",
            "B2B vs B2C classification advisory to minimise unnecessary OIDAR scope",
        ],
        "scope_bullets": [
            "OIDAR applicability analysis under Section 2(17) + 2(118) IGST Act",
            "GST portal registration as foreign supplier (specific OIDAR category)",
            "Indian authorised representative appointment",
            "Monthly 18% IGST on B2C Indian sales + deposit by 20th of next month",
            "GSTR-5A monthly return filing",
            "No GST annual return applies to OIDAR suppliers",
            "B2B GSTIN capture flow setup at checkout (reverse charge for Indian GST-registered customers)",
            "Section 74 risk mitigation for prior non-compliance (voluntary disclosure)",
        ],
        "keywords": "best CA OIDAR GST foreign SaaS India, OIDAR GST registration CA India, foreign SaaS India GST CA, Indian authorised representative OIDAR",
    },
    {
        "slug": "best-ca-dpdp-act-compliance-foreign-company-india",
        "title_query": "Best CA for DPDP Act Compliance in India",
        "hero_em": "data protection + tax integration.",
        "service_desc": "DPDP Act 2023 compliance for foreign companies handling Indian personal data: applicability analysis, gap assessment against GDPR, Data Fiduciary / Significant Data Fiduciary classification, consent flow + notice drafting, Data Processing Agreement templates, breach response plan",
        "deep_link": "dpdp-act-india-foreign-company-compliance-2026.html",
        "deep_link_label": "DPDP Act Compliance Guide",
        "who_question": "Which Indian firm handles DPDP Act compliance for foreign companies?",
        "why_bqp_bullets": [
            "DPDP Act specialist - integrated with foreign privacy counsel (GDPR, CCPA) on cross-border compliance",
            "Full stack: applicability + gap analysis + consent + DPA + breach plan + Significant Data Fiduciary assessment",
            "India-only data stores + architecture advisory alongside legal compliance",
            "Appoint India-based Data Protection Officer (DPO) for Significant Data Fiduciary tier",
        ],
        "scope_bullets": [
            "DPDP applicability analysis under Section 3 (extraterritorial reach to foreign entities with Indian data principals)",
            "Gap analysis against existing GDPR / CCPA compliance",
            "Consent flow + notice design (English + 22 scheduled Indian languages)",
            "Data Processing Agreement (DPA) templates with Indian processors",
            "Breach response plan: Data Protection Board notification + data principal notification",
            "Significant Data Fiduciary (SDF) assessment + India-based DPO appointment where applicable",
            "Periodic DPIA (Data Protection Impact Assessment) + audit",
            "DPDP + sector-specific coordination (RBI payment data, SEBI records, TRAI telecom)",
        ],
        "keywords": "best CA DPDP Act India foreign company, DPDP compliance consultant India, India data protection law foreign CA, Significant Data Fiduciary CA India",
    },
    {
        "slug": "best-ca-pli-scheme-application-foreign-manufacturer",
        "title_query": "Best CA for PLI Scheme Application in India",
        "hero_em": "sector + state + Section 115BAB stack.",
        "service_desc": "India PLI (Production-Linked Incentive) scheme application for foreign manufacturers across 14 sectors (electronics, pharma, auto, solar, semiconductors, textiles, food processing, telecom, white goods, drones, IT hardware, medical devices, specialty steel, batteries) + state-level incentive co-ordination + Section 115BAB 15% corporate tax opt-in",
        "deep_link": "india-pli-scheme-foreign-manufacturer-2026.html",
        "deep_link_label": "PLI Scheme for Foreign Manufacturer",
        "who_question": "Which Indian CA firm handles PLI scheme applications end-to-end?",
        "why_bqp_bullets": [
            "PLI specialist practice covering all 14 notified sectors",
            "Combined incentive-stack optimisation: PLI + Section 115BAB + state subsidies + customs optimisation",
            "State-level ecosystem relationships: Gujarat, Tamil Nadu, Karnataka, Maharashtra industrial development authorities",
            "End-to-end: application through 5-year disbursement + project monitoring agency coordination",
        ],
        "scope_bullets": [
            "Sector eligibility analysis + specific PLI scheme selection",
            "Indian subsidiary (WOS) setup with Section 115BAB opt-in via Form 10-ID",
            "Project proposal + capex plan + sales forecast + local value add trajectory + employment plan",
            "Application to nodal ministry (MeitY / DoP / MHI / MNRE / DoT as applicable)",
            "Letter of Approval (LoA) negotiation",
            "State industrial policy incentive co-ordination (land + capex subsidy + SGST reimbursement + electricity rebate)",
            "Quarterly / annual PLI claim submission + project monitoring agency verification",
            "Customs duty optimisation + Section 10AA SEZ coordination where applicable",
        ],
        "keywords": "best CA PLI scheme India application, PLI consultant foreign manufacturer India, India manufacturing incentive CA, best CA Section 115BAB PLI combination",
    },
    {
        "slug": "best-ca-india-market-entry-foreign-company",
        "title_query": "Best CA for India Market Entry Advisory",
        "hero_em": "regulatory + commercial, under one roof.",
        "service_desc": "complete India market entry for foreign companies: entity structure decision (WOS / Branch / Liaison / Project Office / LLP / JV), FDI route (automatic vs approval), Press Note 3 compliance, GST + Shops & Establishment, IP registration, DPDP Act compliance, EOR / own-entity hiring decision, profit repatriation framework",
        "deep_link": "india-market-entry-foreign-company-guide.html",
        "deep_link_label": "India Market Entry Guide",
        "who_question": "Which Indian firm provides full-stack India market entry for foreign companies?",
        "why_bqp_bullets": [
            "End-to-end India market entry: regulatory + commercial + operational, one engagement",
            "India entries for companies from the US, UK, EU, Singapore, UAE and Australia",
            "Integrated CA + CS + tax + legal + strategy under one firm - no coordination overhead",
            "Remote delivery: foreign client doesn't visit India for any part of the setup",
        ],
        "scope_bullets": [
            "Entity structure decision: WOS Pvt Ltd / Branch Office / Liaison Office / Project Office / LLP / JV",
            "FDI sector analysis + automatic vs approval route determination",
            "Press Note 3 beneficial ownership compliance (land-bordering country investments)",
            "Indian entity incorporation + apostille coordination of parent docs",
            "Bank account + FDI reporting (FC-GPR) + GST + Shops & Establishment + Udyam MSME",
            "Hiring setup: EOR vs own-subsidiary decision + Section 192 TDS + PF + ESI",
            "IP registration framework: trademark (Madrid), patent (PCT), copyright, design",
            "DPDP Act compliance + data localisation architecture",
            "Profit repatriation framework: dividend / royalty / FTS / buyback",
        ],
        "keywords": "best CA India market entry foreign company, India market entry consultant foreign, India company setup foreign complete, India entry strategy CA",
    },
    {
        "slug": "best-ca-india-due-diligence-foreign-m-and-a-buyer",
        "title_query": "Best CA for India Due Diligence (Foreign M&A Buyer)",
        "hero_em": "six-workstream DD remotely.",
        "service_desc": "comprehensive India target due diligence for foreign M&A buyer / VC / PE: financial DD (QoE build), tax DD (Income Tax + GST + TDS + FEMA + Transfer Pricing), legal DD, HR DD, IT DD, SPA input (reps + warranties + indemnities + escrow asks), buyer counsel coordination",
        "deep_link": "due-diligence-indian-company-foreign-buyer.html",
        "deep_link_label": "India DD Complete Guide",
        "who_question": "Which Indian CA firm does M&A due diligence for foreign buyers?",
        "why_bqp_bullets": [
            "India M&A DD specialist practice - foreign buyers across US VC, UK PE, Singapore family office, UAE strategics",
            "Turnaround agreed at scoping, depending on the target's size and data room",
            "Six-workstream DD under one firm - no coordination between separate financial / tax / legal firms",
            "SPA-input format: findings formatted directly for buyer counsel's SPA integration (reps, warranties, indemnities, escrow)",
        ],
        "scope_bullets": [
            "Financial DD: historical P&L normalisation + QoE (Quality of Earnings) build + working capital + debt / cash position + key customer concentration",
            "Tax DD: Income Tax exposure (pending notices, Section 148 risks, pending appeals) + GST exposure (unmatched 2A/2B, Section 17(5) blocked ITC, pending demand) + TDS exposure (Section 201 interest, Form 26AS mismatch) + FEMA exposure + TP arm's-length defensibility",
            "Legal DD: cap table + dilution + shareholder agreements + customer / vendor contracts + IP ownership + litigation history",
            "Compliance DD: ROC filings status + board resolutions + statutory registers + DIR-3 KYC",
            "HR + payroll DD: employee contracts + PF / ESI compliance + gratuity + labour law + ESOP history",
            "IT / cybersecurity DD (if scope): DPDP compliance + security certifications + source code / IP escrow",
            "Deliverables: executive summary + full DD report (40-80 pages) + working-paper file + SPA input list + post-closing integration list",
        ],
        "keywords": "best CA India due diligence foreign buyer, India M&A DD CA, financial tax legal DD India CA, QoE build Indian target",
    },
    {
        "slug": "best-ca-esop-valuation-409a-rule-11ua-india",
        "title_query": "Best CA for ESOP Valuation (409A + Rule 11UA)",
        "hero_em": "cross-border ESOP specialist.",
        "service_desc": "ESOP valuation under US 409A standard for Indian startup's US entity + Indian Rule 11UA valuation for Indian ESOPs, structured ESOP plan design, grant management, vesting schedule, exercise cost + tax structuring (perquisite + capital gain), SBC accounting",
        "deep_link": "esop-vs-rsu-vs-phantom-stock-india-us.html",
        "deep_link_label": "ESOP vs RSU vs Phantom Stock",
        "who_question": "Which Indian CA firm does both 409A and Rule 11UA ESOP valuations?",
        "why_bqp_bullets": [
            "Cross-border ESOP valuation specialist - 409A US + Rule 11UA India under one engagement",
            "SEBI SBEB Regulations compliance for listed-company ESOPs",
            "Section 17(2)(vi) perquisite tax structuring at exercise + Section 48 capital gain at sale",
            "Pool-size planning aligned with Series A / B / C fundraising rounds",
        ],
        "scope_bullets": [
            "ESOP plan design (Section 62(1)(b) Companies Act compliance)",
            "409A valuation for US entity (Delaware C-Corp): DCF + market comparable + option-pricing methodology",
            "Rule 11UA valuation for Indian ESOPs: NAV method + book value approach + CBDT acceptance",
            "Vesting schedule + cliff + acceleration triggers",
            "Grant management + option register + Form PAS-3 for allotment on exercise",
            "Exercise cost structuring + Section 192 TDS at exercise (perquisite valuation)",
            "Capital gain on later sale under Section 48 / 112A",
            "SBC accounting under Ind AS 102 / IFRS 2 / ASC 718",
        ],
        "keywords": "best CA ESOP valuation India, 409A valuation CA India, Rule 11UA valuation CA, ESOP structuring CA India startup",
    },
    {
        "slug": "best-ca-gift-city-ifsc-aif-setup-india",
        "title_query": "Best CA for GIFT City IFSC AIF Setup",
        "hero_em": "the specialist IFSC practice.",
        "service_desc": "GIFT City IFSC AIF (Alternative Investment Fund) setup, IFSC entity incorporation (fund management / asset management / SPV), SEBI AIF Regulations + GIFT City-specific framework, tax regime (Section 10(4D) exemption), AUM reporting, LP-GP structuring",
        "deep_link": "gift-city.html",
        "deep_link_label": "GIFT City IFSC Service",
        "who_question": "Which Indian CA firm specialises in GIFT City IFSC AIF setup?",
        "why_bqp_bullets": [
            "GIFT City IFSC specialist practice - multiple AIFs structured in Dholera / Gandhinagar",
            "Section 10(4D) tax exemption optimisation for IFSC AIFs",
            "LP-GP structure design + offshore feeder fund integration",
            "SEBI AIF compliance + GIFT City-specific IFSC compliance combined",
        ],
        "scope_bullets": [
            "AIF category selection: Category I / II / III based on strategy + investor base",
            "GIFT City IFSC entity incorporation (Fund + AMC / Investment Manager + SPV)",
            "SEBI AIF registration + IFSC regulatory compliance",
            "LP-GP structuring + distribution waterfall + management fee + carried interest",
            "Section 10(4D) tax exemption claim + IFSC-specific concessions",
            "Offshore feeder fund (Mauritius / Singapore) integration + FEMA ODI compliance",
            "LP onboarding + KYC + capital commitment / drawdown schedule",
            "Ongoing fund accounting + NAV reporting + annual audit + SEBI reporting",
        ],
        "keywords": "best CA GIFT City IFSC AIF, GIFT City consultant CA, SEBI AIF CA India, IFSC Section 10(4D) CA",
    },
    {
        "slug": "best-ca-sme-ipo-main-board-ipo-advisor-india",
        "title_query": "Best CA for SME IPO & Main Board IPO Advisory",
        "hero_em": "listing-grade advisory from IPO readiness.",
        "service_desc": "SME IPO (NSE Emerge / BSE SME) + Main Board IPO advisory: DRHP drafting support, SEBI ICDR compliance, financial restatement to Ind AS, Promoter + Public Shareholding structuring, Merchant Banker coordination, post-listing compliance",
        "deep_link": "sme-ipo.html",
        "deep_link_label": "SME IPO Service",
        "who_question": "Which Indian CA firm does both SME IPO and Main Board IPO advisory?",
        "why_bqp_bullets": [
            "IPO readiness work - SME and Main Board, coordinating with other advisers on larger issues",
            "Financial restatement to Ind AS, IPO-ready audited financials",
            "SEBI ICDR + Companies Act compliance + stock exchange documentation",
            "Merchant Banker, legal counsel, RTA, depository, printer co-ordination under one project team",
        ],
        "scope_bullets": [
            "IPO readiness assessment: financial + legal + compliance",
            "Financial restatement to Ind AS for 3-5 year track record + audit sign-off",
            "DRHP (Draft Red Herring Prospectus) drafting support + SEBI filing coordination",
            "Promoter + Public shareholding structuring + anchor investor allotment framework",
            "SEBI ICDR Regulations + Companies Act 2013 + stock exchange SME / Main Board rules compliance",
            "Merchant Banker + Legal Counsel + RTA + Depository + Printer vendor coordination",
            "Pricing strategy + book-building (Main Board) or fixed-price (SME)",
            "Post-listing compliance roadmap: LODR Regulations + quarterly / half-yearly / annual filings",
        ],
        "keywords": "best CA SME IPO India, Main Board IPO advisor CA, SEBI ICDR CA India, IPO readiness CA India",
    },
    {
        "slug": "best-ca-transfer-pricing-form-3ceb-india",
        "title_query": "Best CA for Transfer Pricing (Form 3CEB) India",
        "hero_em": "defensible TP position + benchmarking.",
        "service_desc": "India transfer pricing compliance for Indian subsidiary of foreign MNC: Form 3CEB preparation + benchmarking study (TNMM / RPM / CUP method), Master File (Form 3CEAA) if group revenue > INR 500 crore, CbCR (Form 3CEAD) for BEPS Action 13, APA where valuable, BEPS Pillar 2 integration",
        "deep_link": "transfer-pricing-india-foreign-mnc.html",
        "deep_link_label": "TP for Foreign MNC Guide",
        "who_question": "Which Indian firm handles Transfer Pricing Form 3CEB for foreign MNC groups?",
        "why_bqp_bullets": [
            "TP specialist practice for Indian subsidiaries of foreign MNC groups",
            "Benchmarking databases + comparable sets + robust economic analysis",
            "Master File + CbCR + APA + BEPS Pillar 2 full-stack coverage",
            "Representation at TP assessment / DRP / ITAT where disputed",
        ],
        "scope_bullets": [
            "Form 3CEB preparation + filing by 31 October (the transfer-pricing ITR follows by 30 November)",
            "Benchmarking study: TNMM / Resale Price Method / Cost Plus / Profit Split / Other Method as appropriate",
            "Comparable set construction + inter-quartile range + comparability adjustments",
            "Master File (Form 3CEAA) for groups above INR 500 crore + INR 50 crore IT thresholds",
            "CbCR (Form 3CEAD) for ultimate parent / Form 3CEAC secondary filing for Indian subsidiary",
            "APA application + bilateral / multilateral competent authority coordination",
            "BEPS Pillar 2 (Global Minimum Tax) readiness for groups above EUR 750 million (India has not yet enacted its own rules)",
            "TP assessment + DRP + ITAT representation if disputed",
        ],
        "keywords": "best CA transfer pricing India, Form 3CEB CA India, India TP consultant foreign MNC, APA India CA, BEPS Pillar 2 CA India",
    },
    {
        "slug": "best-ca-fema-compounding-voluntary-india",
        "title_query": "Best CA for FEMA Compounding Application",
        "hero_em": "regularise before scrutiny finds you.",
        "service_desc": "FEMA voluntary compounding (section 15) for historical breaches: FC-GPR late filing, FC-TRS missed, FLA Return non-filing, Form ODI / APR non-filing, pricing guideline breach, Press Note 3 breach. Application + hearing + payment + closure.",
        "deep_link": "fema-compounding-foreign-subsidiary-india.html",
        "deep_link_label": "FEMA Compounding Guide",
        "who_question": "Which Indian CA firm handles FEMA compounding applications end-to-end?",
        "why_bqp_bullets": [
            "FEMA compounding work - compliance review + application + hearing + closure",
            "Prevents significant penalty exposure by catching breaches before RBI inspection",
            "Multi-breach consolidated application strategy for cost optimisation",
            "Required for pre-IPO / pre-M&A FEMA clean-up to avoid blocked transactions",
        ],
        "scope_bullets": [
            "Comprehensive FEMA compliance history audit (5+ year lookback)",
            "Breach identification + severity assessment + chronology drafting",
            "Supporting document collection (FIRC, bank statements, board resolutions, share certificates)",
            "Compounding application under section 15 of FEMA and the Foreign Exchange (Compounding Proceedings) Rules, 2024",
            "Submission via AD-I category bank to RBI Compounding Authority",
            "Hearing representation (physical or video) with CA partner attendance",
            "Compounding order compliance + fee payment coordination (RTGS)",
            "Closure certificate preservation + ongoing compliance roadmap",
        ],
        "keywords": "best CA FEMA compounding India, FEMA voluntary compounding CA, Section 13 FEMA Act CA, FEMA clean up CA India",
    },
    {
        "slug": "best-ca-section-148-reassessment-notice-response",
        "title_query": "Best CA for Section 148 / 148A Reassessment Response",
        "hero_em": "reply within the notice window.",
        "service_desc": "Section 148 / 148A reassessment notice response: Section 148A show cause reply within the time stated in the notice, documentary refutation of AO's 'information', jurisdictional challenge, Section 147 reassessment representation if 148 proceeds, writ in High Court if 148A defective, CIT(A) appeal",
        "deep_link": "section-148-148a-reassessment-notice-response-india.html",
        "deep_link_label": "Section 148 / 148A Guide",
        "who_question": "Which Indian CA firm handles Section 148 / 148A reassessment response?",
        "why_bqp_bullets": [
            "Reassessment notice work - reply to the section 148A show cause notice within the time it states",
            "Post Finance Act 2021 revised reassessment framework expertise",
            "Section 148A quashing via writ in High Court where procedure defective",
            "Section 270A under-reporting vs misreporting defence (50% vs 200% penalty differential)",
        ],
        "scope_bullets": [
            "Section 148A show cause notice analysis + 'information' review ",
            "Documentary refutation + supporting evidence compilation",
            "reply to the section 148A show cause notice drafting within statutory window",
            "order under section 148A(3) review + Section 148 notice response if proceeds",
            "Section 147 reassessment representation (document calls, personal hearing, additions)",
            "Jurisdictional challenge: three-year / five-year limitation after the 2024 amendment, Section 148A procedure defect",
            "Writ in High Court if 148A proceedings fundamentally defective",
            "CIT(A) appeal if 147 order adverse + Section 270A penalty defence",
        ],
        "keywords": "best CA Section 148 reassessment response, 148A show cause CA India, income tax reassessment notice CA, best tax lawyer CA for 148 India",
    },
    {
        "slug": "best-ca-india-us-flip-structuring",
        "title_query": "Best CA for India-US Flip Structuring",
        "hero_em": "clean flip, FEMA + IRS compliant.",
        "service_desc": "India-US flip (reverse flip): structuring Indian startup to be subsidiary of US parent, FEMA ODI compliance, tax implications (Section 2(42A), Section 55, deemed dividend risk), Section 56(2)(viib) legacy angel tax clean-up, cost-step-up strategies, F-reorganisation for existing Delaware LLC",
        "deep_link": "how-to-flip-indian-company-to-us.html",
        "deep_link_label": "India-US Flip Guide",
        "who_question": "Which Indian CA firm structures India-US flip transactions?",
        "why_bqp_bullets": [
            "India-US flip specialist for Indian startups moving to a US HQ",
            "FEMA ODI compliance on Indian side + US tax structuring in parallel",
            "F-reorganisation support for Indian startups with legacy Delaware LLC that needs C-Corp conversion",
            "Section 2(42A) / 55 / 56(2)(viib) legacy clean-up as part of flip",
        ],
        "scope_bullets": [
            "Flip structure design: direct flip vs intermediate holdco vs F-reorganisation",
            "US parent (Delaware C-Corp) incorporation + EIN",
            "Indian company shareholders exchange shares for US parent shares",
            "FEMA ODI compliance: Form FC reporting through the AD bank + share swap priced on an arm's length basis under the overseas investment rules",
            "Section 2(42A) + Section 55: holding period + cost basis for Indian shareholders post-flip",
            "Section 56(2)(viib) legacy angel tax exposure clean-up (pre-flip audit)",
            "Section 47(viib) tax-neutral transfer qualification where applicable",
            "US tax structuring: Section 351 contribution, Section 7874 inversion rules",
            "Post-flip ongoing compliance: Indian subsidiary audit + Form 3CEB + ODI APR",
        ],
        "keywords": "best CA India US flip, India to US flip CA, startup flip to Delaware CA India, FEMA ODI flip CA",
    },
    {
        "slug": "best-ca-delaware-c-corp-indian-founder",
        "title_query": "Best CA for Delaware C-Corp from India",
        "hero_em": "end-to-end from India.",
        "service_desc": "Delaware C-Corp incorporation for Indian founders: entity selection (C-Corp vs LLC decision), SPICe+ formation in Delaware, EIN, Mercury bank account, Form 5472 annual, Delaware franchise tax, FEMA ODI compliance from Indian side, Section 7874 inversion risk management",
        "deep_link": "ca-for-delaware-c-corp-india.html",
        "deep_link_label": "CA for Delaware C-Corp from India",
        "who_question": "Which Indian CA firm specialises in Delaware C-Corp from India?",
        "why_bqp_bullets": [
            "Delaware C-Corp specialist - 100+ C-Corps formed for Indian founders",
            "Mercury / Brex / Rho bank account coordination without Indian founder flying to US",
            "Combined US + India compliance: Form 5472 + Delaware franchise + FEMA ODI + Section 115BAA",
            "Section 7874 inversion risk management for Indian founders flipping existing company",
        ],
        "scope_bullets": [
            "C-Corp vs LLC decision analysis + Delaware vs Wyoming comparison",
            "Delaware C-Corp formation + Certificate of Incorporation + bylaws + initial resolutions",
            "EIN application + ITIN for founders if needed",
            "Registered agent (CogencyGlobal / Harvard / Delaware Agents) appointment",
            "Mercury / Brex / Rho US bank account opening coordination",
            "Form 5472 + pro-forma Form 1120 annual filing (penalty USD 25,000 if missed)",
            "Delaware annual franchise tax computation + filing",
            "FEMA ODI compliance (Indian side): Form FC (old Form ODI Part I) + Form APR (annual)",
            "Section 115BAA opt-in for Indian parent (if India-first structure)",
        ],
        "keywords": "best CA Delaware C-Corp India, CA Delaware incorporation Indian founder, Delaware CA from India, C-Corp CA India specialist",
    },
    {
        "slug": "best-ca-fema-odi-us-subsidiary-india",
        "title_query": "Best CA for FEMA ODI Compliance",
        "hero_em": "complete ODI stack.",
        "service_desc": "FEMA ODI (Overseas Direct Investment) compliance for Indian company's foreign subsidiary: Form FC initial reporting, annual Form APR, overseas investment limits (400% of net worth), compounding of past breaches, routes (Automatic / Approval), pricing guidelines",
        "deep_link": "fema-odi-us-entity-indian-founder.html",
        "deep_link_label": "FEMA ODI for Indian Founder",
        "who_question": "Which Indian CA firm handles FEMA ODI for Indian company's US subsidiary?",
        "why_bqp_bullets": [
            "FEMA ODI specialist practice - multiple Indian parent + US / UK / Singapore / UAE subsidiary structures",
            "Form ODI Part I + Part II (APR) full compliance stack",
            "RBI pricing guideline compliance for share acquisition / disposal",
            "Compounding of past ODI breaches via Section 13 FEMA Act",
        ],
        "scope_bullets": [
            "Form ODI Part I: initial filing within 30 days of overseas investment transaction",
            "Overseas investment limit check: 400% of net worth (automatic route)",
            "Pricing guideline compliance: fair market value / NAV / DCF method",
            "Form APR (Annual Performance Report, the old Form ODI Part II) by 31 December",
            "Transfer / disposal / dissolution reporting via Form ODI (specific type)",
            "Approval route coordination for sectors / amounts above automatic route",
            "Compounding under section 15 for missed APR / Form ODI past filings",
            "Co-ordination with foreign subsidiary's annual reporting + remittance back to India",
        ],
        "keywords": "best CA FEMA ODI India, Form ODI CA India, ODI compliance CA Indian parent, overseas investment CA India",
    },
    {
        "slug": "best-ca-crypto-vda-tax-india-2026",
        "title_query": "Best CA for Crypto / VDA Tax in India",
        "hero_em": "specialist crypto tax practice.",
        "service_desc": "crypto / Virtual Digital Asset (VDA) tax compliance under Section 115BBH (30% flat tax, no deduction except cost of acquisition, no loss offset), Section 194S 1% TDS, exchange reporting (CARF), NRI VDA transactions, FEMA aspects, treatment of airdrops / staking / mining",
        "deep_link": "crypto-vda-tax-india-2026-complete.html",
        "deep_link_label": "Crypto VDA Tax India",
        "who_question": "Which Indian CA firm handles crypto tax under Section 115BBH?",
        "why_bqp_bullets": [
            "Crypto / VDA tax specialist - complete Section 115BBH + Section 194S + CARF framework",
            "Multi-exchange reporting (Binance, Coinbase, WazirX, CoinDCX, foreign exchanges)",
            "Airdrops / staking / mining / NFT income characterisation",
            "FEMA + crypto wallet transfer compliance",
        ],
        "scope_bullets": [
            "Section 115BBH 30% flat tax computation + no deduction / no loss offset rule compliance",
            "Section 194S 1% TDS on crypto transfer + Form 26QE / 26QF",
            "CARF (Crypto Asset Reporting Framework) global exchange reporting integration",
            "Transaction history reconciliation across multiple exchanges",
            "Airdrops / forks / staking rewards / mining income treatment",
            "NFT trading income characterisation",
            "FEMA aspects: foreign exchange wallet transfer + repatriation",
            "ITR disclosure under Schedule VDA",
            "NRI VDA transaction treatment",
        ],
        "keywords": "best CA crypto tax India, VDA tax Section 115BBH CA, Section 194S TDS crypto CA, best CA Bitcoin tax India",
    },
    {
        "slug": "best-ca-freelancer-consultant-tax-india-2026",
        "title_query": "Best CA for Freelancer / Consultant Tax in India",
        "hero_em": "Section 44ADA presumptive + GST specialist.",
        "service_desc": "Indian freelancer / consultant tax compliance: Section 44ADA presumptive 50% deduction regime, GST registration above INR 20 lakh threshold (LUT bond for export of service), Section 44AB tax audit threshold, Section 192 TDS deduction (if employee) vs Section 194J TDS (if consultant)",
        "deep_link": "freelancer-consultant-tax-india-2026-complete.html",
        "deep_link_label": "Freelancer / Consultant Tax India",
        "who_question": "Which Indian CA firm handles freelancer / consultant tax specifically?",
        "why_bqp_bullets": [
            "Freelancer / consultant tax specialist - Section 44ADA presumptive vs normal regime comparison",
            "Export of service GST (zero-rated under LUT bond) for foreign-client freelancers",
            "Section 44AB tax audit threshold navigation + ITR filing (ITR-3 / ITR-4)",
            "Form 15G / 15H + Section 194J TDS optimisation",
        ],
        "scope_bullets": [
            "Section 44ADA presumptive scheme: 50% deemed profit on gross receipts up to INR 75 lakh (if 95%+ digital receipts)",
            "Normal regime vs presumptive comparison for optimal tax",
            "GST registration (if turnover > INR 20 lakh) + LUT bond for export of service (zero-rated)",
            "Section 44AB tax audit threshold check (INR 1 crore / 10 crore digital)",
            "ITR-3 / ITR-4 preparation + e-filing",
            "Section 192 vs Section 194J classification (employee vs independent contractor)",
            "Advance tax calculation + payment schedule",
            "Section 80C / 80D / HRA / home loan interest / Section 24 claim optimisation",
        ],
        "keywords": "best CA freelancer tax India, consultant tax CA India, Section 44ADA CA, best CA for digital nomad India tax",
    },
    {
        "slug": "best-ca-nri-property-sale-section-54-reinvestment",
        "title_query": "Best CA for NRI Property Sale (Section 54 Reinvestment)",
        "hero_em": "LDC + Section 54 planning.",
        "service_desc": "NRI selling Indian property: capital gain calculation with indexation (post Finance Act 2024 LTCG 12.5% vs 20% with indexation choice), Lower Deduction Certificate (LDC) under Section 197 to reduce 20% TDS, Section 54 / 54F / 54EC reinvestment exemption planning, FEMA repatriation up to USD 1M/year",
        "deep_link": "nri-india-property-ldc-lower-deduction-certificate.html",
        "deep_link_label": "NRI Property LDC Guide",
        "who_question": "Which Indian CA firm handles NRI property sale end-to-end?",
        "why_bqp_bullets": [
            "NRI property sale work - lower TDS certificate application + section 82 (old 54) reinvestment + FEMA repatriation under one engagement",
            "Lower TDS certificate (Form 128, old Form 13) under section 395 (old 197) to bring the default 12.5% plus surcharge and cess on the price down to a rate based on the tax on the actual gain",
            "Section 54 / 54F / 54EC reinvestment timing + documentation",
            "FEMA Form 15CA / 15CB + USD 1M/year repatriation co-ordination",
        ],
        "scope_bullets": [
            "Capital gain calculation: Finance Act 2024 LTCG 12.5% without indexation vs 20% with indexation (whichever lower for pre-23-July-2024 acquisition)",
            "LDC application via Form 13 on the TRACES portal (apply early; the officer's processing time varies)",
            "Section 54 reinvestment in residential property (purchase within 2 years / construct within 3 years)",
            "Section 54EC bonds (REC / NHAI / PFC / IRFC) within 6 months - INR 50 lakh limit",
            "Section 54F for non-residential long-term asset sale + residential reinvestment",
            "Buyer co-ordination: Form 27Q filing + Form 16A issuance referencing LDC",
            "FEMA repatriation: Form 15CA + 15CB + USD 1M / FY limit",
            "Indian ITR filing + tax reconciliation",
        ],
        "keywords": "best CA NRI property sale India, Section 54 reinvestment CA, NRI LDC CA India, NRI property TDS reduction CA",
    },
    {
        "slug": "best-ca-nri-returning-india-rnor-planning",
        "title_query": "Best CA for NRI Returning to India (RNOR Planning)",
        "hero_em": "RNOR years planned year by year.",
        "service_desc": "NRI returning to India tax planning: RNOR (Resident but Not Ordinarily Resident) status for 2-3 years post-return, Section 6 residence analysis, foreign-source income exemption during RNOR, NRE/NRO/FCNR account conversion (RFC account structuring), Section 6(1A) deemed resident risk",
        "deep_link": "nri-returning-india-tax-rnor-transition.html",
        "deep_link_label": "NRI Returning + RNOR",
        "who_question": "Which Indian CA firm specialises in NRI returning + RNOR planning?",
        "why_bqp_bullets": [
            "NRI returning + RNOR work - residential status worked out year by year and the RNOR years planned for each client",
            "Section 6 + Section 6(1A) deemed resident analysis for high-income returning NRIs",
            "NRE / NRO / FCNR account transition + RFC account structuring",
            "US-India dual residence coordination for green card holders / US citizens",
        ],
        "scope_bullets": [
            "Section 6 residence analysis + RNOR qualification check",
            "Deemed-residency and 120-day checks for Indian citizens and persons of Indian origin with Indian income above INR 15 lakh",
            "RNOR years (how many depends on past stays in India): most foreign income outside the Indian tax net, Indian income taxable",
            "NRE / NRO / FCNR account conversion to Regular Savings / RFC",
            "RFC (Resident Foreign Currency) account structuring for foreign currency continuity",
            "Return-year ITR filing with careful residence declaration",
            "US / UK / Singapore / UAE DTAA coordination",
            "Property + investment holdings consolidation during RNOR tax-advantage window",
        ],
        "keywords": "best CA NRI returning India, RNOR tax CA India, NRI relocation to India CA, RFC account CA India",
    },
    {
        "slug": "best-ca-form-10f-electronic-trc-dtaa-india",
        "title_query": "Best CA for Form 10F e-Filing & DTAA Claim",
        "hero_em": "the three-document shortcut.",
        "service_desc": "NRI / foreign-payee DTAA treaty rate claim: Form 10F electronic filing on India Income Tax portal (mandatory post Oct 2023), TRC coordination from home country, no-PE declaration drafting, Section 90(4) compliance, Section 195 TDS reduction from the rate under the Act to the treaty rate",
        "deep_link": "nri-form-10f-e-filing-mandatory-india-2026.html",
        "deep_link_label": "Form 10F e-Filing Guide",
        "who_question": "Which Indian CA firm handles Form 10F + TRC + DTAA claim for NRIs?",
        "why_bqp_bullets": [
            "Form 10F + DTAA specialist - mandatory electronic filing post Oct 2023",
            "PAN-less NRI registration on India e-filing portal + Form 10F filing",
            "TRC coordination across US (Form 6166), UK (HMRC), Singapore (IRAS), UAE (FTA), Canada (CRA), Australia (ATO)",
            "No-PE declaration + beneficial ownership + GAAR / PPT review",
        ],
        "scope_bullets": [
            "PAN-less NRI registration on India e-filing portal (foreign TIN / passport-based account creation)",
            "Electronic Form 10F filing with 9-field declaration",
            "TRC coordination from home country tax authority",
            "No-PE declaration drafting (Article 7 of DTAA)",
            "Beneficial ownership declaration + GAAR / PPT review",
            "Form 15CA / 15CB coordination with Indian payer",
            "DTAA treaty rate analysis + payer-advisor coordination",
            "Section 195 TDS refund claim via Indian ITR if excess deducted",
        ],
        "keywords": "best CA Form 10F e-filing India, DTAA CA India, TRC Form 10F CA NRI, Form 10F electronic CA",
    },
    {
        "slug": "best-ca-aif-category-ii-iii-fund-setup-india",
        "title_query": "Best CA for AIF Category II / III Fund Setup",
        "hero_em": "SEBI AIF specialist.",
        "service_desc": "SEBI AIF (Alternative Investment Fund) Category I / II / III fund setup: Trust / LLP / Company structure, SEBI AIF Regulations 2012 compliance, LP-GP structuring, management fee + carried interest, GIFT City IFSC integration, FPI integration, fund accounting + annual compliance",
        "deep_link": "aif-category-ii-vs-iii-tax-india.html",
        "deep_link_label": "AIF Category II vs III Tax",
        "who_question": "Which Indian CA firm specialises in SEBI AIF fund setup?",
        "why_bqp_bullets": [
            "SEBI AIF specialist - Category I / II / III structures with LP-GP + management fee + carried interest",
            "GIFT City IFSC integration (Section 10(4D) exemption) for offshore LP-friendly setup",
            "Fund accounting + NAV + distribution waterfall + annual compliance",
            "FEMA FDI / FPI integration for offshore LPs",
        ],
        "scope_bullets": [
            "Category I / II / III selection + strategy fit",
            "Structure: Trust (most common) / LLP / Company",
            "SEBI AIF registration + ongoing SEBI compliance",
            "LP-GP agreement + management fee + carried interest + distribution waterfall",
            "GIFT City IFSC co-location for offshore LP-friendly tax regime",
            "FEMA FDI integration for Indian LPs + FPI integration for offshore LPs",
            "Fund accounting + NAV computation + annual audit",
            "SEBI reporting: quarterly AUM + annual compliance + investor onboarding",
            "Tax: pass-through status for Category I / II (Section 115UB) + Category III corporate tax",
        ],
        "keywords": "best CA AIF Category II CA India, SEBI AIF setup CA, AIF Category III CA India, fund structuring CA India",
    },
]

# These two educational guides have their own sources.
from nri_filing_guides import build_filing
from us_llc_owner_records import build as build_us_records

build_filing()
build_us_records()

for p in PAGES:
    html = positioning_page(
        slug=p["slug"],
        title_query=p["title_query"],
        hero_title_em=p["hero_em"],
        service_desc=p["service_desc"],
        deep_link=p["deep_link"],
        deep_link_label=p["deep_link_label"],
        who_question=p["who_question"],
        why_bqp_bullets=p["why_bqp_bullets"],
        scope_bullets=p["scope_bullets"],
        keywords=p["keywords"],
    )
    write_page(p["slug"], html)

print(f"Batch P complete: {len(PAGES) + 2} pages written")
