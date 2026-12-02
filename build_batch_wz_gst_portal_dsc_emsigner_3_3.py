# -*- coding: utf-8 -*-
"""Batch WZ (2 Dec 2026): DSC not working on the GST portal - emSigner version 3.3 for new DSC tokens issued from 21 September 2026.
Verified from 2+ sources: GSTN advisory dated 19 September 2026 (Taxscan; taxo.online; StudyCafe; SAG Infotech; a2ztaxcorp; Jurishour)
- DSC USB tokens issued or renewed on or after 21 September 2026 need emSigner version 3.3; older emSigner versions do not work with these
newly issued tokens (StudyCafe; Taxscan; taxo.online); existing valid DSCs that work normally can continue on the current version, and
version 3.3 is backward compatible with existing tokens (a2ztaxcorp; taxo.online; SAG Infotech); users facing signing errors or a
certificate not appearing are advised to upgrade (taxo.online; Taxscan); background - the Controller of Certifying Authorities moving fresh
token issuance from FIPS 140-2 to FIPS 140-3 compliant tokens (thetaxcorp; StudyCafe) - attributed; the advisory requires a 64-bit operating
system and lists minimum hardware (taxo.online; a2ztaxcorp) - hardware figures NOT restated. emSigner downloaded from the GST portal -
no menu path stated. No fees."""
import advisory_lib as A
from advisory_lib import ul, table, call_box, sources
from build_lib import page, write_page

A.UPDATED = "Last updated: 2 December 2026."
SLUG = "dsc-not-working-on-gst-portal-emsigner-3-3-new-dsc-token-issued-after-21-september-2026-fips-140-3-gstn-advisory-certificate-not-showing-fix"

P = {
    "rule19": "gst-registration-amendment-new-rule-19-from-1-november-2026-notification-05-2026-reg-14-15-days-deemed-rejection-reg-05a-principal-place-of-business.html",
    "returns": "gst-return-filing-2026-due-dates-gstr-1-gstr-3b-qrmp-cmp-08-gstr-9-process-late-fee.html",
    "gstr9": "gstr-9-gstr-9c-fy-2025-26-mandatory-optional-tables-notification-05-2026-due-31-december-2026.html",
    "twofa": "e-way-bill-and-e-invoice-portal-two-factor-authentication-2fa-mandatory-april-2025-otp-nic-gst-shield-sub-users-transporters-2026.html",
}
def L(k, t):
    return f'<a href="{P[k]}">{t}</a>'

C = ("WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, what you are trying to sign (return, "
     "registration amendment, refund or reply), when your DSC was issued and the error you see. Or book a call directly.")
PAGES = [dict(
    slug=SLUG,
    title="DSC Not Working on the GST Portal? emSigner 3.3 for New DSC Tokens Issued From 21 September 2026 - GSTN Advisory Explained",
    em="a new or renewed DSC token needs the new signer - just before GSTR-9 season.",
    kicker="/ Companies, LLPs, directors and authorised signatories &middot; GST portal DSC signing &middot; Updated 2026-12-02",
    lead=("<strong>A GSTN advisory dated 19 September 2026 says DSC USB tokens issued or renewed on or after 21 September 2026 need emSigner version 3.3 to sign on the GST portal - older emSigner versions do not work with these newly issued tokens. "
          "Existing valid DSCs that already work can carry on, and version 3.3 is backward compatible with them. "
          "Reports link the change to fresh token issuance moving from FIPS 140-2 to FIPS 140-3 compliant tokens. "
          "Companies must sign GST returns with a DSC under rule 26 of the CGST Rules, so with GSTR-9 and GSTR-9C due on 31 December 2026, a signer problem now can hold up a filing.</strong>"),
    sections=[
        ("/ The advisory at a glance", "Who needs to act.",
         table(["Point", "Position"], [
             ["Advisory", "GSTN, 19 September 2026"],
             ["Who must upgrade", "Users with DSC tokens issued or renewed on or after 21 September 2026"],
             ["Older emSigner", "Does not work with these newly issued tokens"],
             ["Existing DSCs", "Valid working DSCs can continue on the current version"],
             ["Compatibility", "Version 3.3 is backward compatible with existing tokens"],
             ["Signing errors", "Users whose certificate does not appear or who cannot sign are advised to upgrade"],
             ["System", "The advisory requires a 64-bit operating system and lists minimum hardware - check it before installing"],
             ["Background", "Fresh token issuance moving from FIPS 140-2 to FIPS 140-3, as reported"]])
         + ul("<strong>Annual return:</strong> see " + L("gstr9", "GSTR-9 and GSTR-9C for FY 2025-26") + ".",
              "<strong>Registration changes:</strong> see " + L("rule19", "new rule 19 registration amendments") + ".",
              "<strong>E-way bill and e-invoice login:</strong> see " + L("twofa", "two-factor authentication") + ".")),
        ("/ What to check before a deadline", "Practical points.",
         ul("<strong>Check the issue date:</strong> if your DSC token was issued or renewed on or after 21 September 2026, install emSigner 3.3.",
            "<strong>Installation:</strong> if the new signer does not start, follow the installation steps in the advisory.",
            "<strong>Register the DSC:</strong> a new DSC usually has to be registered on the portal before it can sign.",
            "<strong>Test early:</strong> sign a small filing first rather than finding a problem on the due date.",
            "<strong>EVC where allowed:</strong> some taxpayers can file with EVC instead - check whether a DSC is compulsory for you.",
            "<strong>Returns calendar:</strong> see " + L("returns", "GST return due dates") + ".")
         + call_box("GST filings that need a DSC", ["GSTR-9 and GSTR-9C filing",
                                                   "Registration amendments",
                                                   "Refund applications",
                                                   "Notice replies",
                                                   "Authorised signatory changes"],
                    "GSTIN, filing, DSC issue date, error.")
         + sources("GSTN advisory dated 19 September 2026 on emSigner version 3.3; CGST Rules on signing with DSC or EVC; Taxscan, taxo.online, StudyCafe, SAG Infotech, a2ztaxcorp, Jurishour.")),
    ],
    faqs=[("Why is my new DSC not working on the GST portal?", "DSC tokens issued or renewed on or after 21 September 2026 need emSigner version 3.3; older versions do not work with them."),
          ("Do I need emSigner 3.3 if my old DSC works?", "No. Existing valid DSCs that work normally can continue, though version 3.3 is backward compatible with them."),
          ("What if my certificate does not appear when signing?", "The advisory suggests upgrading to emSigner version 3.3."),
          ("Why did GSTN change emSigner?", "Reports link it to fresh DSC tokens moving from FIPS 140-2 to FIPS 140-3 compliant hardware."),
          ("Does emSigner 3.3 need a 64-bit computer?", "Yes. The advisory requires a 64-bit operating system and lists minimum hardware."),
          ("What should I send to start?", "WhatsApp +91 78018 87130 or email info@bharatquantumprospera.com with your GSTIN, the filing and the error. Or book a call directly.")],
    related=[(P["gstr9"], "GSTR-9 and GSTR-9C for FY 2025-26"),
             (P["returns"], "GST return due dates"),
             (P["rule19"], "New rule 19 registration amendments"),
             (P["twofa"], "E-way bill and e-invoice 2FA")],
    cta_h="Stuck signing a GST filing with your DSC?", cta_b=C,
    keywords="dsc not working gst portal, emsigner 3.3, emsigner gst new dsc, gst portal dsc error 2026, dsc certificate not showing gst, fips 140-3 dsc token, new dsc token gst portal, gstn advisory emsigner, emsigner download gst, dsc signing failed gstr-9",
    desc="DSC not working on the GST portal: a GSTN advisory of 19 September 2026 requires emSigner 3.3 for DSC tokens issued or renewed from 21 September 2026; existing working DSCs continue; 3.3 is backward compatible; FIPS 140-3 token change; 64-bit system needed.",
    howto={"name": "How to fix DSC signing on the GST portal", "description": "Check, install, register, test.", "steps": [
        {"name": "Check", "text": "Note when your DSC token was issued or renewed."},
        {"name": "Install", "text": "Install emSigner 3.3 from the GST portal if the token is new."},
        {"name": "Register", "text": "Register the new DSC on the portal."},
        {"name": "Test", "text": "Sign a small filing before any due date."}]})]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'{p["title"]}, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], howto=p["howto"])
    write_page(p["slug"], html)
print("Batch WZ complete")
