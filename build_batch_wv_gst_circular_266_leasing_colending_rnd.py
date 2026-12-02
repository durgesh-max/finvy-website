# -*- coding: utf-8 -*-
"""Batch WV (2 Dec 2026): CBIC Circular 266/12/2026-GST dated 28 October 2026 - six service clarifications on the 57th GST Council
recommendations (one page heads it as Instruction 02/2026 dated 30 October 2026 - numbering attributed). Verified from 2+ sources: motor vehicle
leasing - recovery of statutory and ancillary expenses such as road tax, insurance and FASTag forms part of the value of the composite leasing
supply, taxed at the leasing rate; no single rate prescribed for every lease (Lakshmikumaran & Sridharan; Vinod Kothari; TaxGuru;
worldtradescanner); co-lending - servicing fees between NBFC and bank are taxable, value per the contract (CalcGuru; Vinod Kothari; LKS); bank
internal fund transfer pricing interest exempt, as one summary reports (CalcGuru) - attributed; R&D exemption under Entry 44A of Notification
12/2017-CT(R) - a certificate from the head of the notified institution that the activity is R&D and not consultancy may suffice (LKS; TaxGuru);
foreign shipping lines - certain related-party imports of services without consideration exempt from 1 November 2026 and the past period
regularised on an as is where is basis (CalcGuru; LKS); TRAI status also clarified (TaxGuru) - not detailed. GST rates NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "gst-circular-266-12-2026-vehicle-leasing-road-tax-insurance-fastag-value-nbfc-co-lending-fees-taxable-r-and-d-exemption-certificate-foreign-shipping-lines"

P = {
    "cab": "gst-on-rent-a-cab-renting-motor-vehicle-india-5-percent-18-percent-rcm-body-corporate-itc-section-17-5-22-september-2025.html",
    "nbfc": "best-ca-fintech-lending-nbfc-india-2026.html",
    "nov": "gst-changes-from-1-november-2026-57th-gst-council-cbic-circulars.html",
    "used": "used-car-dealer-gst-input-tax-credit-circular-265-11-2026-margin-scheme-itc-on-repairs-spares-rent-advertising-allowed-not-on-vehicles-57th-council.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the service involved (leasing, co-lending, R&D or "
     "shipping), sample invoices and any notice. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Circular 266/12/2026 Explained (2026): Vehicle Leasing Includes Road Tax, Insurance and FASTag, NBFC Co-Lending Fees Taxable, R&D Exemption Certificate and Foreign Shipping Line Relief",
    em="leasing companies, NBFCs and research bodies each get a clarification - check yours.",
    kicker="/ Vehicle lessors, NBFCs and banks, research institutions, shipping lines &middot; GST on services &middot; Updated 2026-12-02",
    lead=("<strong>CBIC Circular 266/12/2026-GST of 28 October 2026 settles six service-sector questions recommended by the 57th GST Council. "
          "For motor vehicle leasing, statutory and ancillary costs recovered from the customer - such as road tax, insurance and FASTag charges - form part of the value of the composite leasing supply and are taxed with it. "
          "Servicing fees in co-lending arrangements between NBFCs and banks are taxable, valued as per the contract. For the R&D exemption, a certificate from the head of the notified institution that the activity is research and not consultancy may suffice. "
          "Certain related-party imports of services by foreign shipping lines without consideration are exempt from 1 November 2026, with the past regularised.</strong>"),
    sections=[
        ("/ The clarifications at a glance", "Who is affected and how.",
         table(["Topic", "Position"], [
             ["Circular", "266/12/2026-GST, 28 October 2026 (one source labels it Instruction 02/2026 of 30 October)"],
             ["Motor vehicle leasing", "Road tax, insurance, FASTag and similar recoveries form part of the composite leasing value"],
             ["Leasing rate", "No single rate prescribed for every lease - depends on the vehicle and the leasing entry"],
             ["NBFC-bank co-lending", "Servicing fees taxable; value per the contract"],
             ["Bank fund transfer pricing", "Internal FTP interest exempt, as one summary reports"],
             ["R&D exemption (Entry 44A)", "Certificate from the head of the notified institution may suffice"],
             ["Foreign shipping lines", "Certain related-party imports without consideration exempt from 1 November 2026; past regularised"]])
         + ul("<strong>Car rental and cabs:</strong> see " + L("cab", "GST on rent-a-cab and vehicle renting") + ".",
              "<strong>NBFC compliance:</strong> see " + L("nbfc", "CA for fintech and NBFCs") + ".",
              "<strong>Other October circulars:</strong> see " + L("nov", "GST changes from 1 November 2026") + ".")),
        ("/ What businesses should do", "Practical points.",
         ul("<strong>Lessors:</strong> include road tax, insurance and FASTag recoveries in the taxable lease value on invoices.",
            "<strong>Lessees:</strong> check credit eligibility on the full lease value under the blocked-credit rules.",
            "<strong>NBFCs and banks:</strong> review co-lending agreements and invoice servicing fees correctly.",
            "<strong>Research bodies:</strong> keep the head-of-institution certificate on file for each exempt project.",
            "<strong>Past disputes:</strong> check whether pending notices can be closed on the circular's basis.",
            "<strong>Dealers:</strong> for used-car credit see " + L("used", "Circular 265") + ".")
         + call_box("GST on financial and leasing services", ["Lease invoicing review",
                                                             "Co-lending agreement review",
                                                             "R&D exemption documentation",
                                                             "Shipping line related-party imports",
                                                             "Notice replies"],
                    "GSTIN, service, sample invoices, notices.")
         + sources("CBIC Circular 266/12/2026-GST dated 28 October 2026; Notification 12/2017-Central Tax (Rate) Entry 44A; 57th GST Council; Lakshmikumaran & Sridharan, Vinod Kothari Consultants, TaxGuru, CalcGuru, taxo.online, worldtradescanner.")),
    ],
    faqs=[("Is road tax and insurance part of the GST value on vehicle leasing?", "Yes. Circular 266/12/2026-GST treats such statutory and ancillary recoveries as part of the composite leasing supply."),
          ("What GST rate applies to vehicle leasing?", "The circular does not prescribe one rate for every lease; it depends on the vehicle and the applicable entry."),
          ("Are co-lending servicing fees taxable under GST?", "Yes. Servicing fees between NBFCs and banks in co-lending are taxable, valued as per the contract."),
          ("How do research institutions show R&D for the exemption?", "A certificate from the head of the notified institution that the activity is R&D and not consultancy may suffice."),
          ("What changed for foreign shipping lines?", "Certain related-party imports of services without consideration are exempt from 1 November 2026, with the past regularised."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and sample invoices. Or book a call directly.")],
    related=[(P["cab"], "GST on rent-a-cab and vehicle renting"),
             (P["nbfc"], "CA for fintech and NBFCs"),
             (P["nov"], "GST changes from 1 November 2026"),
             (P["used"], "Used-car dealer ITC")],
    cta_h="Leasing, lending or research - unsure of the GST impact?", cta_b=C,
    keywords="circular 266/12/2026, gst vehicle leasing road tax insurance, fastag gst leasing value, co-lending servicing fee gst, nbfc bank co-lending gst, r&d exemption entry 44a certificate, foreign shipping line gst exemption, 57th gst council services clarification, gst on car lease 2026, instruction 02/2026 gst",
    desc="GST Circular 266/12/2026 (28 October 2026): vehicle leasing value includes road tax, insurance and FASTag recoveries; NBFC-bank co-lending servicing fees taxable; R&D exemption certificate from the head of the institution; foreign shipping line related-party imports exempt from 1 November 2026.",
    howto={"name": "How to apply Circular 266 to your business", "description": "Identify, review, correct, document.", "steps": [
        {"name": "Identify", "text": "Find which clarification applies to your services."},
        {"name": "Review", "text": "Check contracts and current invoicing."},
        {"name": "Correct", "text": "Adjust taxable value or exemption claims going forward."},
        {"name": "Document", "text": "Keep certificates and agreements on file."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WV complete")
