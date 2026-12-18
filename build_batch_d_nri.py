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
from nri_bank_accounts import build_bank
build_bank()

print("Batch D complete: 6 NRI taxation pages written")
