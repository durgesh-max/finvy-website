# -*- coding: utf-8 -*-
"""Batch D: 6 NRI Taxation pages. Big SEO cluster for 'NRI tax', 'NRI returning India', 'NRE NRO FCNR'."""
from build_lib import page, write_page

from returning_nri_guides import build_tax, build_status, build_move

build_tax()
build_status()
build_move()

# 4. NRI Selling Indian Property
write_page("nri-selling-indian-property-capital-gains", page(
    slug="nri-selling-indian-property-capital-gains",
    title="NRI Capital Gains Tax on Property in India 2026: 12.5% Rate, No Indexation, Section 54 Exemption, Buyer TDS, TDS Refund and Repatriation - BQP",
    description="NRI selling Indian property: capital gains calculation, Section 195 TDS 12.5% + surcharge, Section 54 / 54F / 54EC reinvestment, repatriation USD 1M, Form 15CA/CB. Working CA guide.",
    keywords="NRI sell Indian property, NRI capital gains property, Section 195 TDS NRI, Section 54 NRI, NRI property repatriation, Form 15CA 15CB NRI, Lower Deduction Certificate NRI",
    hero_kicker="/ NRI tax &middot; Property sale",
    hero_title_html="NRI selling Indian property, <em>the full tax &amp; repatriation stack.</em>",
    hero_lead="The sale of Indian real estate by an NRI involves five distinct workstreams: capital gains computation, Section 195 TDS by the buyer, reinvestment exemptions (Section 54 / 54F / 54EC), Form 15CA / 15CB for repatriation, and the USD 1M annual repatriation cap. Each needs to be sequenced correctly or the sale closes with the wrong number.",
    sections=[
        ("/ Capital gains computation", "LTCG vs STCG, cost base, indexation.",
         "<p><strong>Holding period:</strong> property held 24+ months is long-term; less is short-term. The relevant date is the date of acquisition (purchase deed / allotment letter / RERA registration), not possession.</p>"
         "<p><strong>Long-Term Capital Gain (LTCG) rate:</strong> post-July 2024, 12.5% without indexation. Pre-July 2024 purchases retain the option of 20% with indexation. The lower of the two is the taxable rate. For inherited property, the holding period and cost base roll back to the previous owner's acquisition.</p>"
         "<p><strong>Short-Term Capital Gain (STCG) rate:</strong> slab rate for the NRI &mdash; typically 30% + surcharge + cess for higher-income NRIs.</p>"
         "<p><strong>Fair Market Value (FMV):</strong> for properties acquired before 1 April 2001, FMV as on 1 April 2001 is the cost base (grandfathering).</p>"
         "<p><strong>Indexed cost of acquisition:</strong> cost &times; (CII of sale year / CII of acquisition year). CII for FY 2024-25 is 363; FY 2001-02 is 100.</p>"),
        ("/ Section 195 TDS", "The buyer's withholding obligation.",
         "<p>Section 195 requires the buyer to deduct TDS on any payment to a non-resident. For NRI property sale, the applicable rate (post-July 2024) is <strong>12.5% + surcharge + cess</strong> of the <strong>sale consideration</strong> (not the gain) unless an LDC (Lower Deduction Certificate) is obtained.</p>"
         "<p>Surcharge rates for NRIs on LTCG above INR 50 lakh: 10% to 25% depending on income bracket.</p>"
         "<p>Effective TDS rate on sale consideration above INR 1 crore (surcharge 15%): roughly 13.75% + 4% cess = ~14.3%. For sale consideration above INR 5 crore (surcharge 25%): ~15.625% + 4% cess = ~16.25%.</p>"
         "<p><strong>LDC (Lower Deduction Certificate):</strong> NRI files Form 13 with the Indian tax authority before the sale, requesting a lower TDS rate based on expected actual capital gains tax. The Assessing Officer issues a certificate specifying the lower rate &mdash; applied by the buyer at closing. Processing time varies, so apply early. Essential for high-value sales to avoid locking up large TDS amounts refundable only after ITR filing.</p>"),
        ("/ Reinvestment exemptions", "Section 54, 54F, 54EC.",
         "<p><strong>Section 54:</strong> LTCG on residential house property is exempt if reinvested in another residential property in India within 2 years (purchase) or 3 years (construction). Reinvestment cap effectively INR 10 crore post-2023. One residential property can be purchased; two are allowed where total LTCG is INR 2 crore or less (once-in-a-lifetime).</p>"
         "<p><strong>Section 54F:</strong> LTCG on any long-term capital asset (not just house) is exempt if the net consideration is reinvested in one residential house in India within 2 years. Exemption prorated if net consideration partially reinvested.</p>"
         "<p><strong>Section 54EC:</strong> LTCG on land or building reinvested in specified bonds (NHAI, REC, PFC, IRFC) within 6 months of sale is exempt. Cap: INR 50 lakh per financial year. Bonds carry 5.25% coupon, 5-year lock-in. Useful for NRIs who don't want to reinvest in physical property but want to defer gains.</p>"
         "<p><strong>Capital Gains Account Scheme (CGAS):</strong> if the reinvestment is not completed by the ITR filing due date, the LTCG amount is parked in a CGAS account at a public-sector bank. Reinvestment from CGAS within the specified timeline preserves the exemption; failure results in taxability of the un-reinvested amount in the year the timeline expires.</p>"),
        ("/ Repatriation of sale proceeds", "USD 1M cap, Form 15CA/CB.",
         "<p>Post-sale, net proceeds credit to the NRI's NRO account. Repatriation out of India through NRO is capped at <strong>USD 1 million per financial year</strong> per account holder.</p>"
         "<p>Required documentation:</p>"
         "<ul>"
         "<li><strong>Form 15CA</strong> &mdash; self-declaration filed electronically on the Indian tax portal by the NRI, detailing the remittance and tax position.</li>"
         "<li><strong>Form 15CB</strong> &mdash; CA certificate certifying the tax paid or treaty position; required for remittances exceeding INR 5 lakh.</li>"
         "<li><strong>Sale deed, buyer's TDS certificate (Form 16A), capital gains computation, proof of tax paid, property documents (CA pack).</strong></li>"
         "</ul>"
         "<p>Where sale proceeds exceed USD 1 million: NRI can spread repatriation across multiple financial years (USD 1M year 1 + USD 1M year 2 + ...), or apply to RBI for approval of larger single-year repatriation. The USD 1M limit is per account holder &mdash; joint owners each have their own USD 1M.</p>"
         "<p>Timing: Form 15CA / 15CB is generally filed in the same week as the actual bank remittance. Banks reject remittance requests without the Form 15CA acknowledgement attached.</p>"),
    ],
    faqs=[
        ("What TDS does the buyer deduct when buying property from an NRI?",
         "On a long-term sale, 12.5% plus surcharge and 4% cess on the sale price (not the gain) under section 393 of the 2025 Act (old 195): about 13% up to Rs 50 lakh, 14.3% up to Rs 1 crore and 14.95% above. A lower TDS certificate in Form 128 (old Form 13), obtained before the sale, lets the buyer deduct at a rate based on the expected tax on your actual gain."),
        ("If an NRI sells property in India, how much tax will they pay?", "The tax is on the gain, not the sale price. For property held more than 24 months, the long-term gain (sale price less purchase cost, improvement costs and transfer expenses, with no indexation for NRIs) is taxed at 12.5% plus surcharge (10% where income is above Rs 50 lakh, 15% above Rs 1 crore) and 4% cess; a short-term gain is taxed at slab rates. Section 54 or 54EC reinvestment can reduce or remove the tax. Illustration: a flat bought for Rs 40 lakh and sold for Rs 1 crore gives a gain of Rs 60 lakh; tax at 12.5% is Rs 7.5 lakh, plus 10% surcharge and 4% cess, about Rs 8.58 lakh. The buyer, however, deducts TDS on the full Rs 1 crore at about 14.3% - around Rs 14.3 lakh - so roughly Rs 5.7 lakh is over-deducted. That excess comes back by filing ITR-2 for the year, or can be avoided upfront with a Form 128 lower deduction certificate. WhatsApp +91 78018 87130 with the purchase deed, the sale agreement, the expected sale price and dates, and any reinvestment plan, and we work out your actual tax and whether a lower deduction certificate is worth applying for."),
        ("Can an NRI claim Section 54 exemption on an Indian property sale?",
         "Yes. Section 54 applies to any residential house capital gain, including NRI's. Reinvestment must be in Indian residential property within 2 years (purchase) or 3 years (construction). The reinvestment property can be held jointly with Indian relatives. INR 10 crore cap applies."),
        ("What is the capital gains tax rate for NRIs on property, and can they use indexation?", "Property held for more than 24 months is long-term: the gain is taxed at 12.5% plus surcharge and cess, without indexation. The option to pay 20% with indexation on land or buildings bought before 23 July 2024 is available only to resident individuals and HUFs, not to NRIs. Property held for 24 months or less is short-term and taxed at slab rates. The buyer deducts TDS on the sale price unless a lower deduction certificate is obtained."),
        ("How do I avoid locking up large TDS on an NRI property sale?",
         "Apply on TRACES for a lower TDS certificate in Form 128 (old Form 13) well before the sale. The certificate specifies a lower TDS rate based on the expected tax on your actual gain, and the buyer then withholds at that rate instead of up to 14.95% of the price. It matters most where the gain is small compared with the price."),
        ("Can an NRI claim a TDS refund on a property sale?", "Yes. The buyer deducts TDS on the whole price, but the tax is due only on the capital gain (12.5% on a long-term gain, without indexation, less any section 54 / 54EC exemption). The difference comes back as a refund when you file an Indian return (ITR-2) for the year of the sale, credited to a pre-validated Indian bank account, usually NRO, with interest at 0.5% a month where it applies. For a sale in FY 2025-26, a belated return can still be filed until 31 December 2026. A lower TDS certificate before the next sale avoids locking the money up in the first place."),
        ("What should I send to claim back excess TDS on my property sale?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with: the sale deed, the buyer's TDS certificate (Form 131, old 16A) or your Form 168 (old 26AS) / AIS, your purchase deed and stamp duty receipt, bills for improvements, details of any reinvestment (new house, 54EC bonds or a Capital Gains Account Scheme deposit), your days in India for the year and the Indian bank account for the refund. We compute the actual tax, prepare ITR-2 claiming the excess and track the refund."),
        ("Can I repatriate more than USD 1M from an Indian property sale?",
         "The default cap is USD 1M per financial year from NRO. For sale proceeds above that, you can spread across multiple financial years (USD 1M + USD 1M + ...), apply to RBI for a larger single-year repatriation, or split ownership across multiple family members each with their own USD 1M cap. Advance planning is essential &mdash; the cap is calendar-financial-year, so timing of sale and documentation matter."),
        ("Does the buyer need a TAN to buy property from an NRI?", "Not from 1 October 2026. A resident individual buying from an NRI can deposit the TDS using Form 141 under their own PAN, without a TAN. The NRI seller still needs a PAN, and the buyer still deducts TDS at the non-resident rates."),
        ("How long does an NRI property sale take from a tax point of view?", "Plan for the lower deduction certificate first: apply in Form 128 before the sale deed, since the certificate must be in hand when the buyer pays. After the sale, the TDS shows in Form 26AS, the NRI files an Indian return for the year to claim any excess back, and the bank needs Forms 145 and 146 (formerly 15CA and 15CB) to send the money abroad."),
        ("Is tax payable in my home country when I sell property in India?", "Often yes. Residents of the US, UK, Canada and Australia are taxed on worldwide gains and usually get credit for Indian tax under the treaty. UAE residents pay no personal income tax at home, so the Indian tax is the only tax."),
        ("What if I buy another Indian property within 2 years of sale?",
         "Section 54 exemption applies: the LTCG on the sold property is exempt to the extent reinvested in the new residential property in India. Reinvestment within 2 years from the date of sale (purchase) or 3 years (construction). If reinvestment is partial, exemption is prorated."),
        ("Does BQP handle NRI property sales?",
         "Yes. Lower TDS certificate application (Form 128, old Form 13), capital-gains computation, buyer co-ordination, Forms 145 / 146 (old 15CA / 15CB) for repatriation, section 54 / 54EC / 54F planning and the ITR claiming any excess TDS back. WhatsApp +91 78018 87130 with the sale agreement or deed, your purchase deed and improvement bills, and the expected sale date."),
    ],
    related=[
        ("nri-taxation-india-complete-guide.html", "Pillar", "NRI Taxation Pillar"),
        ("nri-mutual-funds-india-tax.html", "Guide", "NRI Mutual Funds Tax"),
        ("nre-nro-fcnr-account-tax-rules.html", "Guide", "NRE / NRO / FCNR Rules"),
    ],
    cta_headline="Selling Indian property as an NRI? LDC filing is the first move.",
    cta_body="Without a Lower Deduction Certificate, the buyer withholds up to 14.95% of the full sale consideration on a long-term sale (more on a short-term sale) &mdash; often many multiples of your actual capital gains tax. Any excess comes back only after the return for that year is filed and processed, which can be a year or more after the deduction. We apply for a lower TDS certificate (Form 128, old Form 13) on TRACES well before registration and co-ordinate the full sale pack.",
))

# 5. NRI Mutual Funds Tax
write_page("nri-mutual-funds-india-tax", page(
    slug="nri-mutual-funds-india-tax",
    title="NRI Mutual Funds and SIP in India 2026: How to Invest, KYC, TDS, Tax and Repatriation - BQP",
    description="NRI investing in Indian mutual funds: KYC under FEMA, equity vs debt MF taxation, TDS by AMC, repatriable vs non-repatriable schemes, FATCA-CRS filing, ITR reporting. Working CA guide.",
    keywords="NRI mutual fund India, NRI MF taxation, NRI equity mutual fund tax, NRI debt mutual fund TDS, NRI MF repatriation, FATCA mutual fund NRI, US NRI mutual fund ban",
    hero_kicker="/ NRI tax &middot; Mutual funds",
    hero_title_html="NRI mutual funds in India, <em>tax, KYC and repatriation.</em>",
    hero_lead="NRIs can invest in Indian mutual funds under FEMA, but the practical workflow differs materially from resident investors &mdash; KYC with specific documents, repatriable vs non-repatriable scheme choice, TDS by the AMC at source, FATCA-CRS classification, and the complete ban some AMCs impose on US-NRI subscriptions.",
    sections=[
        ("/ KYC and account setup", "What NRIs need to invest.",
         "<p>NRIs can invest in Indian mutual funds through two routes under FEMA:</p>"
         "<ul>"
         "<li><strong>Repatriable basis:</strong> investment from NRE / FCNR account; sale proceeds and capital gains freely repatriable without USD 1M cap.</li>"
         "<li><strong>Non-repatriable basis:</strong> investment from NRO account or inward remittance; sale proceeds and gains credited to NRO, subject to USD 1M repatriation cap.</li>"
         "</ul>"
         "<p>KYC documents:</p>"
         "<ul>"
         "<li>Passport (plus visa / residence permit of host country).</li>"
         "<li>Overseas address proof (utility bill, bank statement, driver licence).</li>"
         "<li>Indian PAN (mandatory).</li>"
         "<li>Indian bank account (NRE / NRO / FCNR).</li>"
         "<li>FATCA + CRS self-declaration specifying tax residence country.</li>"
         "<li>Signature attestation (sometimes required by Indian consulate / notary / banker).</li>"
         "</ul>"
         "<p><strong>US NRI restrictions:</strong> many Indian AMCs (ICICI Prudential, SBI MF, HDFC MF historically) do not accept US-NRI subscriptions due to US SEC compliance costs (registration under Investment Advisers Act). Some AMCs accept US NRIs with additional documentation. Canada NRIs face similar restrictions. UK, UAE, Singapore, Australia NRIs are generally fully accepted.</p>"),
        ("/ Taxation of equity mutual funds", "LTCG 12.5%, STCG 20%.",
         "<p><strong>Equity-oriented mutual funds</strong> (65%+ equity exposure):</p>"
         "<ul>"
         "<li><strong>LTCG</strong> (held 12+ months): 12.5% post-July 2024 (previously 10%). INR 1.25 lakh exemption per year (previously INR 1 lakh).</li>"
         "<li><strong>STCG</strong> (held &lt;12 months): 20% post-July 2024 (previously 15%).</li>"
         "<li><strong>STT</strong> is paid at redemption on equity MFs, qualifying them for the above rates.</li>"
         "<li><strong>TDS by AMC:</strong> yes, deducted at source on redemption for NRIs (unlike for Indian residents). Rate matches the applicable LTCG / STCG rate; refund via ITR filing if excess.</li>"
         "</ul>"
         "<p><strong>DTAA override:</strong> most of India's treaties let India tax gains on <em>shares</em> of Indian companies, so the domestic rates usually apply to direct shares. Mutual fund units are not shares, however: tax tribunals have held that gains of UAE residents on Indian mutual fund units are taxable only in the UAE under Article 13(5) of the India-UAE treaty (Delhi ITAT, October 2024; Cochin ITAT, 2019), and similar rulings exist for Singapore residents. The fund house still deducts TDS; the refund is claimed in the Indian return with a tax residency certificate and Form 41 (formerly 10F). See <a href=\"india-uae-dtaa-for-nris-dubai-nro-interest-mutual-funds-property-trc-2026.html\">India-UAE DTAA for NRIs</a>. The tax department can contest this position.</p>"),
        ("/ Taxation of debt and hybrid mutual funds", "Post-April 2023 regime.",
         "<p><strong>Debt-oriented mutual funds</strong> (post-April 2023 purchases):</p>"
         "<ul>"
         "<li>Gains are taxed at the NRI's <strong>slab rate</strong>, regardless of holding period &mdash; the LTCG preferential rate was removed in Finance Act 2023 for debt MFs.</li>"
         "<li>Grandfathering: debt MF units purchased before 1 April 2023 retain the pre-amendment regime (LTCG 20% with indexation after 3-year holding) until sold.</li>"
         "</ul>"
         "<p><strong>Hybrid mutual funds:</strong> treated based on actual equity exposure. &ge;65% equity: equity MF treatment. Funds investing more than 65% in debt and money market instruments are &lsquo;specified mutual funds&rsquo; (section 50AA as amended by the Finance (No. 2) Act, 2024): gains taxed at slab rates whatever the holding period. Funds in between (more than 35% but less than 65% equity, and not more than 65% debt): long-term after 24 months, taxed at 12.5% without the INR 1.25 lakh exemption (which applies only to equity-oriented funds); short-term at slab rates.</p>"
         "<p><strong>TDS by AMC:</strong> deducted at source for NRIs at the applicable rate.</p>"),
        ("/ Repatriation and reporting", "What the NRI must file.",
         "<p><strong>Repatriable scheme sales:</strong> proceeds credit to NRE account; repatriable freely outside India without USD 1M cap.</p>"
         "<p><strong>Non-repatriable scheme sales:</strong> proceeds credit to NRO; repatriation up to USD 1M per financial year with Form 15CA + 15CB.</p>"
         "<p><strong>ITR filing:</strong> NRIs file ITR-2 (or ITR-3 if business income). Capital gains from Indian mutual funds are reported in Schedule CG. TDS deducted by the AMC is claimed as credit. Refund if excess TDS.</p>"
         "<p><strong>Section 115A election:</strong> NRIs can choose the concessional 20% rate on specific income heads (not applicable to equity MF capital gains, but relevant for debt-MF dividend income).</p>"
         "<p><strong>FATCA + CRS:</strong> the Indian AMC reports NRI holdings to the IRS (if US NRI) via FATCA, and to the host country tax authority via CRS (if UK / Singapore / Australia / UAE / Canada NRI). This means your Indian MF holdings become visible to your country of residence. US NRIs may face PFIC (Passive Foreign Investment Company) treatment on Indian MFs &mdash; the IRS taxes PFIC distributions and gains at punitive excess-distribution rates unless a QEF or MTM election is made annually. This is why many US NRIs avoid Indian MFs entirely.</p>"),
    ],
    faqs=[
        ("Can a US NRI invest in Indian mutual funds?",
         "Technically yes, but practically restricted. Most Indian AMCs (ICICI Prudential, SBI MF, Nippon India etc.) do not accept US-NRI subscriptions due to US SEC registration costs. Some AMCs accept with additional documentation. Even where accepted, US-NRIs face PFIC treatment under US tax law &mdash; typically making Indian MFs tax-inefficient from the US side."),
        ("How can an NRI start a SIP in India?", "Complete NRI KYC (passport, overseas address, PAN and the FATCA / CRS self-declaration), then register a SIP with the fund house or a platform using an NRE or NRO account for the auto-debit mandate. Investing from an NRE account keeps the investment repatriable; an NRO account is used for Indian income such as rent. Each SIP instalment is a separate purchase for capital gains, matched first in, first out, and the fund deducts TDS on redemption. NRIs in the US and Canada can invest only with fund houses that accept them."),
        ("Is TDS deducted on NRI mutual fund redemption?",
         "Yes. Unlike for Indian residents (where TDS is not deducted on MF redemption), the AMC deducts TDS at source for NRIs on redemption, at the applicable LTCG / STCG rate. Any excess over actual tax liability is refunded via ITR filing."),
        ("Are mutual fund redemptions taxable in India?", "Yes, the gain is taxable when you redeem, not the whole amount. Equity funds held over 12 months: 12.5% on gains above INR 1.25 lakh a year; held 12 months or less: 20%. Debt funds bought on or after 1 April 2023: gains taxed at slab rates whatever the holding period. For NRIs, the fund house deducts TDS on the gain at redemption."),
        ("What is the long-term capital gains tax on mutual funds for NRIs?", "For equity-oriented funds held more than 12 months, the long-term gain is taxed at 12.5% on gains above INR 1.25 lakh in the year, plus surcharge where it applies and 4% cess; units held 12 months or less give short-term gains taxed at 20%. Debt funds bought on or after 1 April 2023 have no long-term rate - the gain is taxed at slab rates however long they are held - while older debt-fund units held more than 24 months are taxed at 12.5% without indexation. For NRIs the fund house deducts TDS on redemption, usually without allowing the INR 1.25 lakh exemption or set-off of losses, so the excess comes back by filing ITR-2. Some tax treaties may change the result, which depends on the country and needs a tax residency certificate. WhatsApp +91 78018 87130 with your capital gains statement from the fund house or registrar and your country of residence, and we work out the tax and the refund."),
        ("How do I calculate short-term capital gain on a mutual fund?", "Take the redemption value of the units sold, minus their purchase cost (NAV at purchase times units). Units are matched first-in, first-out, so each SIP instalment has its own purchase date and cost. For equity funds, units held 12 months or less give short-term gain taxed at 20%; the capital gains statement from the fund house or registrar shows this unit by unit."),
        ("Can an NRI get back TDS deducted on mutual fund redemption?", "Yes, by filing an Indian income tax return. TDS is often deducted at the highest rate without allowing the INR 1.25 lakh exemption, set-off of losses or treaty relief, so the excess is refunded after the return is processed."),
        ("Are gains on Indian mutual funds repatriable for NRIs?",
         "Depends on the investment source: if invested from NRE / FCNR account (repatriable basis), yes freely. If invested from NRO (non-repatriable basis), repatriation is capped at USD 1M per financial year with Form 15CA + 15CB."),
        ("What is PFIC and why does it matter for US NRIs?",
         "PFIC (Passive Foreign Investment Company) is a US tax classification under IRC Section 1297. Indian mutual funds typically meet the PFIC definition (foreign corporation with 75%+ passive income). US-person holders face: punitive excess-distribution tax rates (highest US ordinary rate + interest), Form 8621 annual filing per fund, and limited remediation unless a QEF or MTM election is made. Practical effect: US NRIs often prefer US ETFs / mutual funds over Indian MFs."),
        ("Do debt mutual funds still have LTCG benefit for NRIs?",
         "No, for post-April-2023 purchases. The Finance Act 2023 removed the LTCG preferential rate on debt mutual funds &mdash; all gains are now taxed at the NRI's slab rate regardless of holding period. Pre-April-2023 holdings are grandfathered under the earlier 20%-with-indexation regime until sold."),
        ("Does BQP handle NRI mutual fund investment and ITR filing?",
         "Yes. NRI KYC with FATCA / CRS self-declaration, repatriable vs non-repatriable scheme setup, annual ITR filing with capital gains schedule, Form 15CA / 15CB for repatriation, PFIC advisory for US NRIs. Book a call to scope it."),
    ],
    related=[
        ("nri-taxation-india-complete-guide.html", "Pillar", "NRI Taxation Pillar"),
        ("nre-nro-fcnr-account-tax-rules.html", "Guide", "NRE / NRO / FCNR"),
        ("nri-selling-indian-property-capital-gains.html", "Guide", "NRI Property Sale"),
    ],
    cta_headline="NRI investing in Indian mutual funds? KYC + PFIC + repatriation need thought.",
    cta_body="For US / Canada NRIs the PFIC issue is often binding; for UK / UAE / Singapore NRIs the repatriable-vs-non-repatriable scheme choice drives post-sale flexibility. We handle KYC, FATCA-CRS classification, annual ITR, and repatriation flow.",
))

# 6. NRE / NRO / FCNR account tax
write_page("nre-nro-fcnr-account-tax-rules", page(
    slug="nre-nro-fcnr-account-tax-rules",
    title="NRI Fixed Deposit 2026: Is FD Interest Taxable for NRIs? NRE vs NRO vs FCNR FD and Account Tax Rules - BQP",
    description="NRI fixed deposits and accounts: NRE FD interest tax-free (now Schedule IV of the 2025 Act), 1-year minimum tenor, FCNR FDs in USD/GBP/EUR for 1-5 years with no currency risk, TDS on NRO FD interest, premature withdrawal, repatriation USD 1M, return to India.",
    keywords="NRE NRO FCNR difference, NRE account tax, NRO account tax, FCNR deposit tax, NRE account interest exemption Section 10(4)(ii), re-designate NRE on return, NRO repatriation USD 1 million",
    hero_kicker="/ NRI tax &middot; Banking accounts",
    hero_title_html="NRE, NRO, FCNR &mdash; <em>the three accounts and their tax.</em>",
    hero_lead="The NRE / NRO / FCNR account trio defines how an NRI holds money with respect to India. Each account has its own tax, repatriation and re-designation rules. Mix them up and you either pay unnecessary tax or face FEMA breach. Here is the full matrix.",
    sections=[
        ("/ The three account types", "What each is for.",
         "<p><strong>NRE (Non-Resident External) Account:</strong></p>"
         "<ul>"
         "<li>Rupee-denominated.</li>"
         "<li>Funded from foreign-currency inward remittances or transfers from another NRE / FCNR account.</li>"
         "<li>Interest is fully exempt from Indian income tax under Section 10(4)(ii) &mdash; a major incentive for NRIs.</li>"
         "<li>Principal and interest are fully repatriable (no USD 1M cap).</li>"
         "<li>Joint account only with another NRI (not with a Resident).</li>"
         "</ul>"
         "<p><strong>NRO (Non-Resident Ordinary) Account:</strong></p>"
         "<ul>"
         "<li>Rupee-denominated.</li>"
         "<li>Funded from India-source income (rent, dividend, pension, salary earned in India).</li>"
         "<li>Interest is fully taxable in India as interest income &mdash; TDS at 30% + surcharge + cess deducted by the bank at source.</li>"
         "<li>Repatriation capped at USD 1 million per financial year with Form 15CA + 15CB.</li>"
         "<li>Joint account allowed with Resident Indian relative.</li>"
         "</ul>"
         "<p><strong>FCNR (Foreign Currency Non-Resident) Deposit:</strong></p>"
         "<ul>"
         "<li>Foreign-currency denominated (USD, GBP, EUR, JPY, AUD, CAD) &mdash; no exchange risk for the NRI.</li>"
         "<li>Only term deposit (1 to 5 years); no FCNR savings account.</li>"
         "<li>Interest is exempt from Indian income tax for a non-resident or RNOR under section 10(15)(iv)(fa) of the 1961 Act (carried into the Income-tax Act, 2025), so it stays tax-free for a returning NRI until RNOR status ends.</li>"
         "<li>Principal and interest are fully repatriable (no USD 1M cap).</li>"
         "<li>Protects NRI corpus from INR depreciation.</li>"
         "</ul>"),
        ("/ Taxation summary table", "What India taxes.",
         "<p><strong>NRE Savings Account interest:</strong> Nil Indian tax (Section 10(4)(ii)).</p>"
         "<p><strong>NRE Fixed Deposit interest:</strong> Nil Indian tax (Section 10(4)(ii)). Important: this exemption applies only while the account holder is NRI. On becoming Resident, the exemption ends from the re-designation date.</p>"
         "<p><strong>NRO Savings Account interest:</strong> Fully taxable in India at the NRI's slab rate. The bank deducts TDS at 30% + surcharge + cess at source. If the actual slab rate is lower, refund via ITR filing.</p>"
         "<p><strong>NRO Fixed Deposit interest:</strong> Same as NRO Savings &mdash; fully taxable; TDS at 30% deducted at source.</p>"
         "<p><strong>FCNR interest:</strong> Nil Indian tax while you are non-resident or RNOR (section 10(15)(iv)(fa)). Foreign-currency protected.</p>"
         "<p><strong>DTAA relief on NRO interest:</strong> treaty rate (typically 10-15%) overrides 30% domestic withholding if TRC + Form 10F are filed with the bank in advance. Many NRIs miss this and pay 30% unnecessarily.</p>"),
        ("/ Repatriation rules", "What leaves India and how.",
         "<p><strong>From NRE:</strong> freely repatriable; no cap. Bank processes outward remittance to the NRI's overseas account on request. Form 15CA / 15CB generally not required (NRE funds are considered foreign-origin).</p>"
         "<p><strong>From NRO:</strong> up to USD 1 million per financial year (April to March). Form 15CA + Form 15CB required.</p>"
         "<p><strong>From FCNR:</strong> freely repatriable in the foreign currency of the deposit; no exchange, no cap.</p>"
         "<p><strong>Transfer between accounts:</strong> NRE to NRO is permitted (NRE loses its 'external' character once in NRO). NRO to NRE is permitted, but only within the USD 1 million per financial year repatriation limit, after tax is paid and with Forms 145/146 (formerly 15CA/15CB) and a FEMA declaration to the bank. NRE to FCNR and FCNR to NRE transfers are permitted.</p>"),
        ("/ On becoming Resident", "The re-designation step.",
         "<p>When the NRI returns to India permanently and becomes Resident:</p>"
         "<ul>"
         "<li>NRE and NRO accounts must be re-designated as Resident accounts immediately on return, as RBI directs; tell your bank as soon as you arrive.</li>"
         "<li>NRE Fixed Deposits can be converted to RFC (Resident Foreign Currency) deposits &mdash; useful if the NRI wants to retain the foreign-currency corpus but is now Resident.</li>"
         "<li>FCNR deposits can continue until maturity after you return; the interest stays exempt while you are RNOR and becomes taxable once you are ordinarily resident. NRE interest is different: it becomes taxable once you are resident.</li>"
         "<li>RFC Account (Resident Foreign Currency): allows Returning NRIs to continue holding foreign currency balances; interest taxable but useful for ongoing foreign-currency obligations.</li>"
         "</ul>"
         "<p>Failure to re-designate: FEMA breach; bank may freeze the account; penalty under FEMA Section 13 up to 3 times the amount involved.</p>"),
    ],
    faqs=[
        ("Can I open an NRE account without visiting India?",
         "Yes. Most Indian banks (SBI, HDFC, ICICI, Axis, Kotak) offer online NRE account opening with video KYC. Required: passport, visa / residence permit of host country, overseas address proof, Indian PAN, FATCA / CRS declaration. Processing time depends on the bank."),
        ("What is the full form of NRE account?", "NRE stands for Non-Resident External. It is a rupee account in India for NRIs and OCIs to hold income earned abroad; the balance and interest are fully repatriable, and interest is tax-free in India while the holder is non-resident. NRO stands for Non-Resident Ordinary (for income earned in India), and FCNR(B) is a foreign currency non-resident term deposit."),
        ("What is an NRI account?", "An NRI account is a bank account in India that a non-resident Indian or OCI cardholder may hold under FEMA. There are three main types: NRE (Non-Resident External, for foreign income, fully repatriable, interest tax-free in India), NRO (Non-Resident Ordinary, for Indian income such as rent or dividends, interest taxable, remittance abroad up to USD 1 million a financial year) and FCNR (B) (fixed deposits held in foreign currency). A resident savings account must be redesignated as NRO once you become an NRI."),
        ("How do I open an NRI bank account?", "Choose NRE (for money earned abroad) or NRO (for Indian income), then apply online or at a branch with your passport, visa, residence permit or OCI card, overseas address proof, PAN (or Form 60 if you have none), photographs and a FATCA / CRS declaration; KYC is done by video or with attested copies. Fund an NRE account from abroad. If you already have a resident savings account, ask the bank to redesignate it as NRO."),
        ("What is the full form of NRI?", "NRI stands for Non-Resident Indian: under FEMA, an Indian citizen who lives outside India. For income tax, residential status is decided separately by the number of days spent in India, so an NRI under FEMA can still be a resident for tax in some years."),
        ("Can an NRI keep a normal savings account in India?", "No. Under FEMA a resident savings account must be redesignated as an NRO account once you become an NRI; you can also open an NRE account for money earned abroad."),
        ("What is the interest rate on an NRE account?", "Each bank sets its own NRE savings and fixed deposit rates by tenure, and under RBI rules they generally cannot be higher than the bank's rates on comparable domestic rupee deposits, so check the bank's current rate card. The interest is exempt from Indian tax while you remain an NRI, but it may be taxable in your country of residence."),
        ("Is NRE Fixed Deposit interest tax-free in India and in my country of residence?",
         "In India: yes, under Section 10(4)(ii), provided NRI status is maintained. In your country of residence: depends. US NRIs report NRE interest as taxable income to the IRS under worldwide-income rules. UK NRIs report under self-assessment. UAE residents post-Corporate-Tax may report as business income if applicable. The tax-free Indian treatment is specifically an Indian rule, not an international one."),
        ("Is FD interest taxable for NRIs?", "It depends on the account. Interest on an NRE fixed deposit is exempt in India while you remain an NRI, and interest on an FCNR(B) deposit is exempt while you are a non-resident or not ordinarily resident. Interest on an NRO fixed deposit is taxable: the bank deducts TDS at 30% plus surcharge where it applies and 4% cess - 31.2% in most cases - regardless of your actual income. If your total Indian income is low, or your country's tax treaty caps interest at 10% to 15%, the excess comes back by filing ITR-2; giving the bank a tax residency certificate and Form 41 (old Form 10F) can get the treaty rate applied upfront. Your country of residence may also tax the interest, with credit for Indian tax. WhatsApp +91 78018 87130 with your NRO interest certificates or Form 168 (old 26AS) and your country of residence, and we tell you how much can be claimed back."),
        ("Which NRI fixed deposit is best: NRE, NRO or FCNR?", "It depends on where the money comes from and which currency you want. An NRE FD holds money earned abroad in rupees; interest is tax-free in India while you are an NRI and the deposit is fully repatriable, but you carry rupee exchange risk. An FCNR(B) FD holds the same foreign money in a foreign currency such as USD, GBP or EUR for 1 to 5 years, so there is no exchange risk, and interest is tax-free for non-residents. An NRO FD is for income earned in India, such as rent, dividends or pension; interest is taxable, with TDS at 30% plus surcharge and cess unless you give the bank a tax residency certificate for the treaty rate, and repatriation is capped at USD 1 million a year after tax. Interest rates differ by bank and tenure, so compare them on the post-tax figure, and remember your country of residence may tax the interest."),
        ("What fixed deposit schemes can an NRI open in India?", "Three: an NRE term deposit (rupees, from money earned abroad, minimum tenor one year, interest tax-free in India for non-residents, fully repatriable); an NRO term deposit (rupees, for Indian income such as rent or pension, interest taxable with TDS at 30% plus surcharge and cess unless a treaty rate applies, repatriable within the USD 1 million a year limit); and an FCNR(B) deposit (held in a foreign currency such as USD, GBP or EUR for 1 to 5 years, no exchange risk, interest tax-free for non-residents). Interest rates are set by each bank."),
        ("Under which section is NRE interest exempt for NRIs?", "For income up to FY 2025-26, section 10(4)(ii) of the Income-tax Act, 1961. From tax year 2026-27, the same exemption sits in section 11 read with Schedule IV of the Income-tax Act, 2025. The substance is unchanged: interest on an NRE account is exempt for a non-resident, and the exemption stops once you become resident."),
        ("What are the RBI rules for NRI bank accounts?", "Once you become an NRI, resident savings accounts must be converted to NRO accounts. Money earned abroad can go into NRE or FCNR accounts and is freely repatriable; Indian income such as rent, dividends and pension goes into an NRO account, from which up to USD 1 million a financial year can be sent abroad after tax. NRE accounts can be held jointly with a resident close relative on a former-or-survivor basis, and NRO accounts jointly with residents."),
        ("Can I withdraw an NRE fixed deposit before maturity?", "Yes. NRE term deposits of INR 1 crore or less held by individuals must offer premature withdrawal. But the RBI's minimum tenor for NRE term deposits is one year, so if you close one before 12 months no interest is paid at all. After one year, banks usually pay the rate for the period actually held minus a penalty, often around 1%, set by each bank's scheme."),
        ("Is interest on a prematurely closed NRE FD taxable?", "No, for a non-resident: NRE interest stays exempt from Indian tax whether the deposit runs to maturity or is closed early. It may be taxable in your country of residence. Once you become resident in India, NRE interest is no longer exempt."),
        ("Is it better to break an NRE FD or take a loan against it?", "If you need money for a short time, a loan against the deposit avoids losing interest for the period held and any penalty; banks lend against NRE deposits within RBI limits. If the money is needed permanently, or the remaining term is short, closing may cost less. Compare the penalty with the loan interest."),
        ("Can I transfer money from NRO to NRE account?",
         "Yes. Transfers from NRO to NRE are permitted within the USD 1 million per financial year repatriation limit (shared with remittances abroad from NRO), after tax is paid on the funds and with a FEMA declaration and Forms 145/146 (formerly 15CA/15CB) to the bank. It is not automatic. Many NRIs mistakenly assume NRO-to-NRE is free &mdash; it is not; the transaction is treated as outward remittance from NRO."),
        ("What happens to my NRE account when I return to India?",
         "RBI expects NRE accounts to be re-designated as resident accounts (or moved to an RFC account) immediately on your return; banks ask you to do it as soon as you arrive. Savings component converts to Resident Savings Account (interest fully taxable from conversion). Fixed Deposits can be converted to RFC (Resident Foreign Currency) Account to retain foreign-currency denomination, or to Resident Rupee Fixed Deposits. The Section 10(4)(ii) exemption ends on the re-designation date; interest earned before is retained tax-free."),
        ("Can I close my NRE or NRO account from abroad?", "Usually yes, without travelling. Most banks accept a signed closure request sent from abroad - through their NRI service channel, by courier, or with the signature verified at an overseas branch, an Indian embassy or a notary - together with passport and visa or OCI copies and any unused cheque book and debit card. Before closing: break or let mature any fixed deposits, stop standing instructions and SIP or loan mandates linked to the account, and tell the bank where the balance should go. An NRE balance can be sent abroad freely or moved to another NRE account; an NRO balance can go to another NRO account, or abroad within the USD 1 million a year limit with Form 145 (old 15CA) and, where needed, a CA's Form 146 (old 15CB). If the account was pre-validated on the income tax portal for refunds, pre-validate another Indian account first so a pending refund is not stuck. Joint accounts need every holder's signature or the bank's survivorship rules. WhatsApp +91 78018 87130 with the account type and where the money should go, or book a call."),
        ("Can I claim DTAA treaty rate on NRO interest instead of 30% domestic TDS?",
         "Yes. Submit TRC + Form 10F to the bank before the TDS cycle. Bank then deducts at the treaty rate (the rate depends on the treaty with your country of residence). Without it the bank deducts 30% plus cess; the excess can be claimed back through the ITR, but it comes back only after the return for that year is filed and processed, which can be a year or more after the deduction."),
        ("Does BQP handle NRE / NRO / FCNR setup and ongoing tax?",
         "Yes. Account setup co-ordination with Indian banks, FATCA / CRS declaration, DTAA Form 10F for reduced NRO TDS, annual ITR including NRO interest + NRE verification, Form 15CA / 15CB for repatriation, re-designation on return to India. Book a call to scope it."),
    ],
    related=[
        ("nri-taxation-india-complete-guide.html", "Pillar", "NRI Taxation Pillar"),
        ("nri-returning-india-tax-rnor-transition.html", "Guide", "Returning to India (RNOR)"),
        ("nri-residential-status-rnor-india.html", "Guide", "Residential Status Rules"),
    ],
    cta_headline="Running NRE, NRO and FCNR accounts correctly can cut the tax on your Indian interest.",
    cta_body="Many NRIs pay 30% TDS on NRO interest when a lower treaty rate was available with a TRC and Form 41 (old 10F). We fix the account setup, file the Form 10F stack, handle the DTAA rate claim, and co-ordinate repatriation. Setup + first-year filing is a one-time engagement.",
))

print("Batch D complete: 6 NRI taxation pages written")
