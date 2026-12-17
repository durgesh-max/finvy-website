"""GSTR-9 applicability and FY 2025-26 table instructions."""
from gst_annual_guides import (
    ACT, COMPLETE, CREDIT, DEADLINE_Q, MANUAL, NOTIFICATION, PAN, PORTAL,
    REVISE_Q, SCOPE, SHORTFALL, TABLES as SLUG, publish,
)


def build():
    publish(
        SLUG,
        "GSTR-9 and GSTR-9C for FY 2025-26 are due 31 December 2026. Check PAN turnover, multiple GSTINs, optional tables under Notification 05/2026 and late fees.",
        "GSTR-9 and GSTR-9C. <em>Who must file for FY 2025-26?</em>",
        "For regular taxpayers in scope, GSTR-9 applies above ₹2 crore of all-India aggregate turnover. Above ₹5 crore, GSTR-9C also applies. Check turnover across the PAN, then prepare the returns by GSTIN. The ordinary due date is 31 December 2026. GSTR-9C Table 14 and GSTR-9 Table 18 are optional.",
        [
            SCOPE, PAN,
            ("/ GSTR-9", "Which tables are optional for FY 2025-26?",
             f'<p><a href="{NOTIFICATION}">Notification 05/2026–Central Tax, paragraph 56</a>, continues specific reporting options. Keep the underlying reconciliation even when a field is optional.</p>'
             "<ul><li><strong>Tables 4 and 5.</strong> Separate supplies on which tax is payable from those on which it is not. Exempt and nil-rated supplies may be combined in 5D. Keep non-GST supplies separate in 5F. If using the net reporting option, reflect the adjustments covered by 5H to 5K in the relevant supply rows.</li>"
             "<li><strong>Tables 6 and 7.</strong> Reconcile total credit, prior-year claims and reclaims. For 6B to 6D, inputs and input services may be combined, with capital goods separate. In 6E, split imports of goods between inputs and capital goods. Show applicable reversals under the correct Table 7 rows.</li>"
             "<li><strong>Tables 8 to 13.</strong> Reconcile credit and tax paid. Check later amendments and earlier-year credit entries. Complete Tables 12 and 13 for applicable reversals and claims in the specified later period.</li>"
             "<li><strong>Tables 15 to 18.</strong> Tables 15, 16 and 18 have optional reporting, including the inward HSN summary in Table 18. Review the outward HSN summary in Table 17 separately. Split supplies by rate where the same HSN attracted different rates.</li></ul>"
             f'<p>Check the <a href="{MANUAL}">GST portal manual</a> for the table fields and filing validations.</p>'),
            ("/ GSTR-9C", "Is Table 14 mandatory?",
             f'<p><strong>Table 14 is optional for FY 2025-26.</strong> It reconciles input tax credit (ITC) by expense category. Where GSTR-9C applies, reconcile ITC in Table 12 and explain differences in Table 13 where applicable. See <a href="{NOTIFICATION}">Notification 05/2026, paragraph 57(ii)</a>.</p>'
             "<p>For turnover, paragraph 57(i) lists Tables 5B to 5F and 5H to 5N. When using the option, report the relevant adjustments in 5O. Keep a breakdown by adjustment and GSTIN to support the total.</p>"),
            CREDIT, COMPLETE,
            ("/ Late fee", "What does a delay cost?",
             f'<p>The central component follows <a href="{ACT}#page=50">section 47(2)</a> and <a href="https://gstcouncil.gov.in/sites/default/files/2024-05/07_eng.pdf">Notification 07/2023–Central Tax</a>. The combined examples below assume matching state or UT provisions and no additional waiver.</p>'
             "<ul><li><strong>Up to ₹5 crore, where filing is required.</strong> ₹25 central per day, or ₹50 combined per day. Combined cap of 0.04% of turnover in the state or UT.</li>"
             "<li><strong>Above ₹5 crore up to ₹20 crore.</strong> ₹50 central per day, or ₹100 combined per day. Combined cap of 0.04% of turnover in the state or UT.</li>"
             "<li><strong>Above ₹20 crore.</strong> ₹100 central per day, or ₹200 combined per day. Combined cap of 0.5% of turnover in the state or UT.</li></ul>"
             "<p>Use aggregate turnover to select the band. Use turnover in the state or UT for the cap. For four days at ₹100 combined per day the example fee is ₹400 before applying any cap or relief.</p>"),
            ("/ More checks", "What if the figures differ?",
             f'<p>Consult the <a href="{PORTAL}">GST portal FAQs</a> and <a href="{SHORTFALL}">shortfall guide</a>. For related filing deadlines, see the <a href="deadline-desk-20-november-2026-to-31-january-2027-income-tax-gst-roc-nri-foreign-companies.html">December and January calendar</a>.</p>'),
        ],
        "How to prepare GSTR-9 for FY 2025-26",
        [
            ("Determine scope", "Check taxpayer type, all-India turnover and the forms required for each GSTIN."),
            ("Reconcile the figures", "Compare books with GSTR-1, GSTR-3B and GSTR-2B. Document every material difference and the basis for any combined reporting."),
            ("Confirm completion", "Check the final draft, file the applicable forms and retain their acknowledgements. Confirm that any required GSTR-9C was also filed."),
        ],
        [
            DEADLINE_Q,
            ("Is GSTR-9 required at exactly ₹2 crore?", "The exemption covers aggregate turnover up to and including ₹2 crore. Check turnover across the PAN before applying it."),
            ("Is GSTR-9C required at exactly ₹5 crore?", "No. The threshold is exceeded only above ₹5 crore. A regular taxpayer in scope at exactly ₹5 crore generally files GSTR-9 alone."),
            ("Does each GSTIN get a separate ₹5 crore limit?", "No. Test aggregate turnover across India under the same PAN. Prepare the required filings using the figures for each applicable GSTIN."),
            ("Which GSTR-9 tables are optional for FY 2025-26?", "Tables 15, 16 and 18 are optional. Specific consolidation or net reporting choices apply to parts of Tables 5 and 6. Check Table 17 separately."),
            ("Is the inward HSN summary mandatory in GSTR-9?", "Table 18 for inward supplies is optional for FY 2025-26. The separate outward supply HSN summary belongs in Table 17."),
            ("Are Tables 12 and 13 of GSTR-9 mandatory?", "Complete them where the specified earlier-year ITC reversals or claims apply. An optional GSTR-9C expense schedule does not change that requirement."),
            ("Is Table 14 of GSTR-9C mandatory for FY 2025-26?", "Table 14 is optional for FY 2025-26. It compares the input tax credit (ITC) reported in GSTR-9 with credit on expenses booked in your accounts. If GSTR-9C applies, complete the main ITC reconciliation in Table 12 and explain any difference in Table 13 where applicable."),
            ("When does the GSTR-9 late fee stop?", "Where GSTR-9C is required, the annual filing is complete only when both forms have been furnished. The late fee runs to completion and is not charged twice."),
            REVISE_Q,
        ],
        [
            ("gst-return-filing-2026-due-dates-gstr-1-gstr-3b-qrmp-cmp-08-gstr-9-process-late-fee.html", "GST return filing"),
            ("dsc-not-working-on-gst-portal-emsigner-3-3-new-dsc-token-issued-after-21-september-2026-fips-140-3-gstn-advisory-certificate-not-showing-fix.html", "Digital signature troubleshooting"),
            ("gst-aato-aggregate-annual-turnover-wrong-on-gst-portal-automatic-updation-from-1-july-2026-amendment-window-fy-2025-26-e-invoice-gstr-9c-impact.html", "GST portal turnover differences"),
        ],
    )


if __name__ == "__main__":
    build()
