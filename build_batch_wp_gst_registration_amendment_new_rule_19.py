# -*- coding: utf-8 -*-
"""Batch WP (2 Dec 2026): GST registration amendment under the substituted rule 19 of the CGST Rules (from 1 November 2026). Verified from
2+ sources: Notification 05/2026-Central Tax dated 26 October 2026 substitutes rule 19 with effect from 1 November 2026, except sub-rule (3)
which commences separately - reported as 1 December 2026 (taxo.online; TaxGuru; TaxTMI; site December roundup citing India Briefing /
CalcGuru / Corpseed); GSTN advisory dated 1 November 2026 on the changed amendment process (taxo.online; TaxGuru); application in FORM GST
REG-14 within 15 days of the change with supporting documents (rule 19(1); taxo.online; TaxTMI); rule 19(2) sets timelines for approval,
clarification, rejection and deemed amendment (taxo.online); an unsatisfactory reply may lead to rejection in REG-05, and no reply within the
period to deemed rejection in REG-05A (taxo.online; TaxTMI); changes to the principal place of business continue to go to the proper
officer (taxo.online) - reported; rule 19(4) relaxation for certain other particulars - list not fully retrieved, NOT itemised. Day counts
for officer action NOT stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "gst-registration-amendment-new-rule-19-from-1-november-2026-notification-05-2026-reg-14-15-days-deemed-rejection-reg-05a-principal-place-of-business"

P = {
    "amend": "gst-registration-amendment-core-non-core-fields-reg-14-15-days-change-address-add-place-of-business-2026.html",
    "r20": "gst-registration-cancellation-new-rule-20-from-1-november-2026-notification-05-2026-central-tax-reg-16-30-days-pending-returns-automatic-cancellation-reg-34-to-reg-37-april-2027.html",
    "q257": "gst-registration-query-reg-03-circular-257-03-2026-officers-cannot-ask-documents-outside-list-reply-reg-04-7-working-days-physical-verification-30-days.html",
    "nov": "gst-changes-from-1-november-2026-57th-gst-council-cbic-circulars.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the change you need to make, its date and any "
     "clarification notice received. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="GST Registration Amendment Under the New Rule 19 (From 1 November 2026): Notification 05/2026, REG-14 Within 15 Days, Deemed Rejection in REG-05A If You Do Not Reply, and Principal Place of Business Changes",
    em="miss a clarification reply now and the amendment can be treated as rejected.",
    kicker="/ GST-registered businesses changing address, partners, directors or names &middot; GST registration &middot; Updated 2026-12-02",
    lead=("<strong>Notification 05/2026-Central Tax of 26 October 2026 substituted rule 19 of the CGST Rules with effect from 1 November 2026, with sub-rule (3) commencing separately (reported as 1 December 2026), and GSTN issued an advisory on the new process on 1 November 2026. "
          "Changes must be applied for in FORM GST REG-14 within 15 days, with supporting documents. The new rule sets timelines for approval, clarification, rejection and deemed amendment: an unsatisfactory reply can lead to rejection in REG-05, and no reply at all to deemed rejection in REG-05A. "
          "Changes to the principal place of business continue to go to the proper officer for examination.</strong>"),
    sections=[
        ("/ The new rule 19 at a glance", "What changed for amendments.",
         table(["Point", "Position"], [
             ["Legal basis", "Notification 05/2026-Central Tax, 26 October 2026 - rule 19 substituted"],
             ["Effective", "1 November 2026; sub-rule (3) separately (reported as 1 December 2026)"],
             ["Portal guidance", "GSTN advisory dated 1 November 2026"],
             ["Application", "FORM GST REG-14 within 15 days of the change"],
             ["Unsatisfactory reply", "Rejection in REG-05"],
             ["No reply", "Deemed rejection in REG-05A"],
             ["Online verification", "Most amendments now go through an OTP-based online verification; reports say the OTP must be completed within 3 days of filing or no ARN is generated"],
             ["Principal place of business", "Still examined by the proper officer"],
             ["Other particulars", "Rule 19(4) relaxes certain changes - check the advisory list"]])
         + ul("<strong>Core and non-core basics:</strong> see " + L("amend", "GST registration amendment") + ".",
              "<strong>Cancellation instead:</strong> see " + L("r20", "GST cancellation under the new rule 20") + ".",
              "<strong>Answering queries:</strong> see " + L("q257", "GST registration queries after Circular 257") + ".")),
        ("/ How to avoid a rejected amendment", "Practical points.",
         ul("<strong>Date the change:</strong> the 15-day window runs from the change itself, such as a move or a new director.",
            "<strong>Upload complete proof:</strong> rent agreements, consent letters and appointment documents should match the application.",
            "<strong>Complete the OTP step:</strong> finish the online verification promptly after filing - reports say an incomplete step within 3 days means no ARN.",
            "<strong>Watch for notices:</strong> check the portal and email regularly after filing REG-14.",
            "<strong>Always reply:</strong> a missed clarification can now mean deemed rejection in REG-05A.",
            "<strong>Moving premises:</strong> plan principal place changes early, since officer review continues.",
            "<strong>Other November changes:</strong> see " + L("nov", "GST changes from 1 November 2026") + ".")
         + call_box("GST registration amendments", ["Amendment eligibility check",
                                                   "REG-14 filing",
                                                   "Clarification replies",
                                                   "Principal place changes",
                                                   "Fresh application after rejection"],
                    "GSTIN, change, date, notices.")
         + sources("Notification 05/2026-Central Tax dated 26 October 2026; CGST Rules rule 19 as substituted; GSTN advisory dated 1 November 2026; taxo.online, TaxGuru, TaxTMI, India Briefing, CalcGuru, Corpseed.")),
    ],
    faqs=[("What changed in GST registration amendment from 1 November 2026?", "Rule 19 of the CGST Rules was substituted by Notification 05/2026-Central Tax, with new timelines for approval, clarification, rejection and deemed amendment."),
          ("How long do I have to apply for a GST registration amendment?", "Within 15 days of the change, in FORM GST REG-14 with supporting documents."),
          ("What happens if I do not reply to a clarification notice?", "The amendment can be treated as rejected, communicated in FORM GST REG-05A."),
          ("Does a change of principal place of business still need officer approval?", "Yes. Such changes continue to go to the proper officer for examination."),
          ("Is there an OTP step after filing a GST amendment?", "Yes. GSTN introduced online verification for most amendments; reports say the OTP must be completed within 3 days of filing, otherwise no ARN is generated."),
          ("When does sub-rule (3) of the new rule 19 apply?", "It commences separately and is reported to apply from 1 December 2026 - check the Gazette text."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN and the change. Or book a call directly.")],
    related=[(P["amend"], "GST registration amendment"),
             (P["r20"], "GST cancellation under rule 20"),
             (P["q257"], "GST registration queries"),
             (P["nov"], "GST changes from 1 November 2026")],
    cta_h="Changing your GST registration details?", cta_b=C,
    keywords="gst registration amendment new rule 19, notification 05/2026 rule 19, reg-14 15 days 2026, deemed rejection reg-05a, gst amendment rejected no reply, gstn advisory 1 november 2026 amendment, change principal place of business gst 2026, gst core field amendment 2026, add director gst registration, gst address change rule 19",
    desc="GST registration amendment under the new rule 19 from 1 November 2026: Notification 05/2026-Central Tax; REG-14 within 15 days; unsatisfactory reply leads to REG-05 rejection and no reply to deemed rejection in REG-05A; principal place of business changes still examined by the officer; sub-rule (3) separately.",
    howto={"name": "How to amend GST registration under the new rule 19", "description": "Date, file, reply, confirm.", "steps": [
        {"name": "Date", "text": "Note the date of the change - 15 days run from there."},
        {"name": "File", "text": "File REG-14 with complete supporting documents."},
        {"name": "Reply", "text": "Answer any clarification notice within time."},
        {"name": "Confirm", "text": "Check the amended certificate once approved."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WP complete")
