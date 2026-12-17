"""Privacy notice for the website. Update alongside bqp-track.js and the contact forms."""
from build_lib import page, write_page

UPDATED = "Updated 17 December 2026."
SLUG = "privacy"


def table(head, rows):
    return ('<div style="overflow-x:auto"><table><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


CONTACT = ("Email info@bharatquantumprospera.com or WhatsApp +91 78018 87130 with any question about your information, "
           "or to ask for a copy, a correction or deletion.")
BTN = ('<p id="bqp-choice-status" role="status"></p>'
       '<p><button type="button" onclick="if(window.bqpConsent){window.bqpConsent.open();}" '
       'style="padding:10px 18px;border-radius:6px;border:1px solid #0E1116;background:#0E1116;color:#fff;font:600 14px/1 Inter,system-ui,sans-serif;cursor:pointer">'
       'Change my cookie choice</button></p>')

PAGES = [dict(
    slug=SLUG,
    title="Privacy and Cookie Notice | Bharat Quantum Prospera",
    em="what this website collects, why, and your choices.",
    kicker="/ Privacy &middot; Cookies &middot; Updated 2026-12-17",
    lead=("Bharat Quantum Prospera runs this website. Microsoft Clarity analytics and session recording are optional. "
          "We wait for you to accept before loading Clarity. You can decline and still use the guides, calculators and contact links."),
    sections=[
        ("/ Your choice", "Change your cookie choice",
         BTN + ul("<strong>Accept.</strong> On eligible pages, Microsoft Clarity can set analytics cookies and record how you use the site. We request that advertising storage remain off.",
                  "<strong>Decline.</strong> We keep your choice in this browser so that we can skip Clarity on future visits. We do not add search terms or tracking references to contact messages.",
                  "<strong>Withdraw permission.</strong> Use the button above and choose Decline. We stop sending our analytics events and signal withdrawal to Clarity. Reload any other open pages. You can also clear cookies and site data in your browser.",
                  "<strong>Re-enable analytics.</strong> Choose Accept. If you previously withdrew consent on this page, the new choice applies when you open the next eligible page.")),
        ("/ What we collect", "Information and recipients",
         table(["What", "When", "Who receives it"], [
             ["Your name, contact details and enquiry", "The quote, call-request and contact forms open a draft in WhatsApp or email. Review the text before sending. Opening a link can pass the draft to the selected app or service.", "Bharat Quantum Prospera, through WhatsApp (Meta) or your email provider"],
             ["US incorporation intake form answers", "When you submit that form", "Sent to our email through FormSubmit (formsubmit.co), a form-to-email service"],
             ["Page visits, contact-link clicks, scroll activity, device and browser type, and approximate location based on IP address", "Only after acceptance on eligible pages", "Microsoft Clarity. We mark the page body for masking before loading its script. We review aggregate activity. A click does not confirm that you sent a message."],
             ["Server logs, including your IP address", "On every visit", "GitHub Pages (GitHub, Inc.), which hosts the site"],
             ["A request for fonts, including your IP address", "On every visit", "Google Fonts (Google LLC)"],
             ["Client portal demo data", "Only if you try the client portal demo", "Stored in your own browser"]])
         + "<p>We skip Clarity on the client portal and US incorporation intake pages and on pages opened with a query string. "
           "The site removes its old bqp_attr referral record when the updated script runs. It no longer saves a copy of your search terms.</p>"
         + f"<p><em>{UPDATED}</em></p>"),
        ("/ Cookies and similar storage", "What is stored on your device",
         table(["Name", "Set by", "Purpose"], [
             ["_clck, _clsk", "Microsoft Clarity (first-party cookies)", "Recognise a returning browser and join page views into one visit"],
             ["CLID, ANONCHK, MR, MUID, SM", "Microsoft (third-party cookies on Microsoft domains)", "Clarity and Microsoft browser identification; see Microsoft&rsquo;s cookie list"],
             ["bqp_consent", "This site (local storage)", "Remembers whether you accepted or declined. If browser storage is blocked we may ask again."],
             ["bqp_accounts, bqp_files, bqp_session", "This site (local and session storage)", "Used only by the client portal demo, on your device"]])
         + "<p>We tell Clarity not to use advertising storage. Microsoft&rsquo;s own description of these cookies is in the "
           "<a href=\"https://learn.microsoft.com/en-us/clarity/setup-and-installation/clarity-cookies\" rel=\"noopener\" target=\"_blank\">Clarity cookie list</a>, "
           "and its handling of data is described in the <a href=\"https://www.microsoft.com/en-us/privacy/privacystatement\" rel=\"noopener\" target=\"_blank\">Microsoft Privacy Statement</a>.</p>"),
        ("/ How we use what you send us", "Enquiries and client information.",
         ul("<strong>Purpose:</strong> to reply to your enquiry and, if you engage us, to provide the professional services you ask for and meet our legal and professional obligations.",
            "<strong>Sharing:</strong> we do not sell your information. It is shared only where needed to do the work you ask for or where the law requires.",
            "<strong>Retention:</strong> we keep enquiries for as long as needed to deal with them. We keep client records for the periods that law and professional rules require.",
            "<strong>Where it is processed:</strong> we are based in India. WhatsApp, email, Microsoft, GitHub, Google and FormSubmit may process information in other countries, including the United States.",
            "<strong>Please do not send</strong> passwords, full card numbers or documents you would not want kept in a WhatsApp or email thread until we have agreed how to share them.")),
        ("/ Your rights and contact", "Access, correction, deletion and complaints.",
         ul("You can ask us what information we hold about you, and ask us to correct or delete it, subject to records we must keep by law.",
            "Depending on where you live, you may have further rights under laws such as India&rsquo;s Digital Personal Data Protection Act, 2023, the UK GDPR or the EU GDPR, including the right to object, to withdraw consent and to complain to your data protection authority.",
            "To use any of these rights, " + CONTACT[0].lower() + CONTACT[1:],
            "We will update this page when the website changes and show the date at the top.")),
    ],
    faqs=[("Will Clarity run before I make a choice?", "No. We wait for you to accept. An earlier decline is respected. Visitors with an older acceptance are asked again."),
          ("Can I decline cookies and still use the site?", "Yes. The guides, calculators and contact links work without analytics."),
          ("How do I change my choice?", "Use Change my cookie choice above and choose Accept or Decline. You can clear stored choices in your browser settings."),
          ("How do I ask for my information to be deleted?", CONTACT)],
    related=[("contact.html", "Contact"), ("about.html", "About the firm")],
    cta_h="", cta_b="",
    keywords="Bharat Quantum Prospera privacy notice, cookie notice, Microsoft Clarity cookies, data protection",
    desc="Privacy and cookie notice for bharatquantumprospera.com: what the website collects when you contact us, how Microsoft Clarity is used, the cookies set, how to accept or decline, and how to ask for access, correction or deletion.")]

for p in PAGES:
    html = page(slug=p["slug"], title=p["title"], description=p["desc"], keywords=p["keywords"], hero_kicker=p["kicker"],
                hero_title_html=f'Privacy and Cookie Notice, <em>{p["em"]}</em>', hero_lead=p["lead"], sections=p["sections"], faqs=p["faqs"],
                related=[(h, "Related", t) for h, t in p["related"]], cta_headline=p["cta_h"], cta_body=p["cta_b"], educational=True)
    html = html.replace("Prepared with AI assistance for general information.", "Prepared with AI assistance in drafting this notice.")
    html = html.replace('href="insights.html" class="back"', 'href="all-guides.html" class="back"')
    write_page(p["slug"], html, newline="\n")
print("Privacy page built")
