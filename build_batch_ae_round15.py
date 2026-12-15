# -*- coding: utf-8 -*-
"""Batch AE: Round 15 - 10 hyper-local city+locality CA pages."""
from build_lib import page, write_page


def quick_page(slug, title, hero_em, lead, kicker, sections_pairs, faqs, related_pairs, cta_h, cta_b, keywords, desc):
    return page(
        slug=slug, title=title, description=desc, keywords=keywords,
        hero_kicker=kicker,
        hero_title_html=f"{title.split(' | ')[0]}, <em>{hero_em}</em>",
        hero_lead=lead,
        sections=sections_pairs, faqs=faqs,
        related=[(h, "Related", l) for h, _, l in related_pairs],
        cta_headline=cta_h, cta_body=cta_b,
    )


CITY_HUB = {
    "Ahmedabad": "ca-firm-ahmedabad.html", "Mumbai": "ca-firm-mumbai.html",
    "Bangalore": "ca-firm-bengaluru.html", "Pune": "best-ca-firm-pune-cross-border-tax.html",
    "Gurugram": "best-ca-haryana-state-registration-gurgaon-faridabad-manesar.html",
    "Hyderabad": "best-ca-telangana-state-registration-hyderabad-ranga-reddy.html",
    "Noida": "best-ca-uttar-pradesh-state-registration-noida-lucknow.html",
    "Chennai": "best-ca-tamil-nadu-state-registration-chennai-hosur.html",
    "Kolkata": "best-ca-west-bengal-state-registration-kolkata.html",
    "Jaipur": "best-ca-firm-jaipur-gift-city-ifsc.html",
}


def make_page(city, locality, industry_focus, metro_desc, specific_services, slug):
    return {
        "slug": slug,
        "title": f"Advisory for {industry_focus} businesses in {locality}, {city}",
        "hero_em": f"Bharat Quantum Prospera",
        "lead": f"Bharat Quantum Prospera offers remote consultations for businesses in {locality}, {city}. This page outlines topics that {industry_focus} businesses can discuss with CA Durgesh Chavda.",
        "kicker": f"/ {locality}, {city} &middot; Updated 2026-10-25",
        "sections_pairs": [
            (f"/ Local business context", f"The {industry_focus} concentration.",
             f"<ul>"
             f"<li>{locality} is {metro_desc}.</li>"
             f"<li>{industry_focus} businesses dominate the micro-market.</li>"
             f"<li>Specific client profile: {specific_services[0]} + {specific_services[1]} + {specific_services[2]}.</li>"
             f"</ul>"),
            (f"/ Services BQP delivers for {locality} businesses", "The scope.",
             "<ul>" + "".join(f"<li><strong>{s}</strong>: specific scope + specific deliverables + specific timing.</li>" for s in specific_services) + "</ul>"),
            (f"/ Remote-first delivery for {locality} + {city}", "Technology-driven.",
             "<ul>"
             "<li>Google Drive / Dropbox / shared workspace for all engagements.</li>"
             "<li>Video consultations (Zoom / Google Meet / Microsoft Teams).</li>"
             "<li>E-signing (DocuSign / specific) for engagement letters + specific deliverables.</li>"
             "<li>24-48 hour standard turnaround for routine matters (Form 15CB, specific advisory).</li>"
             "<li>On-site visit by appointment: Ahmedabad principal office + specific city coverage.</li>"
             "<li>WhatsApp +91 78018 87130 for urgent matters + specific client support.</li>"
             "<li>Email info@bharatquantumprospera.com for structured engagement.</li>"
             "</ul>"),
            ("/ BQP engagement model", "Scope-based.",
             "<ul>"
             "<li>Scope-based fixed-fee engagement (not hourly).</li>"
             "<li>48-hour quote: initial consultation call + specific scope + specific deliverables + specific timing + fixed fee.</li>"
             "<li>Specific engagement letter: scope + timing + fee + specific scope boundaries.</li>"
             "<li>Unlimited email + WhatsApp within scope.</li>"
             "<li>Specific scope creep: written change order + specific additional fee quoted + agreed before work.</li>"
             "</ul>"),
        ],
        "faqs": [
            (f"Does BQP serve {locality} + {city}?",
             f"Yes - BQP serves {locality} + entire {city} metro area with remote-first delivery + on-site visits by appointment. Consultations cover {industry_focus} and cross-border or domestic matters. Scope-based engagement + 48-hour quote. info@bharatquantumprospera.com | WhatsApp +91 78018 87130."),
            (f"What's typical {industry_focus} CA engagement in {locality}?",
             f"Specific scope: {', '.join(specific_services)}. Each engagement: scope-based fixed-fee + specific deliverables + specific timing. Bharat Quantum Prospera can discuss {industry_focus} end-to-end: incorporation + annual compliance + specific sector-specific regulatory + specific tax optimisation + cross-border advisory."),
            ("Can engagement be fully remote?",
             "Yes - BQP delivers 100% remote via Google Drive + video + e-signing + e-filing + specific portal. On-site visits by appointment for specific scenarios (closing + specific document execution + specific board meetings)."),
            ("How fast is standard turnaround?",
             "24-48 hours for routine matters (Form 15CB + specific advisory + specific quick deliverables). 2-4 weeks for ITR / audit / annual compliance. 4-6 weeks for incorporation. Scope-specific timing in engagement letter. BQP tracks delivery via specific project management + specific client visibility."),
            ("Does BQP engage with foreign-origin businesses in Indian cities?",
             "Yes. Foreign-subsidiary engagements across Indian cities. For US / UK / EU / Singapore / UAE / HK / Canada / Australia / Mauritius / Netherlands parents with Indian subsidiaries + specific city operations. Integrated with foreign CPA partners for integrated advisory. WhatsApp +91 78018 87130."),
        ],
        "related_pairs": [(CITY_HUB[city], "Related", f"CA in {city} Full"),
                          ("for-foreign-clients.html", "Related", "Foreign Clients Hub")],
        "cta_h": f"Contact Bharat Quantum Prospera",
        "cta_b": f"Email info@bharatquantumprospera.com or WhatsApp +91 78018 87130.",
        "keywords": f"{industry_focus}, {locality}, {city}, business advisory",
        "desc": f"Advisory topics for {industry_focus} businesses in {locality}, {city}. Remote consultations with Bharat Quantum Prospera.",
    }


LOCATIONS = [
    ("Ahmedabad", "SG Highway", "startups + mid-market + jewelry",
     "Ahmedabad's primary growth corridor connecting Sarkhej, Vastrapur, Thaltej, Bopal with 500+ corporate offices + specific tech + jewelry + textiles + specific manufacturing concentration",
     ["Startup incorporation + DPIIT 80-IAC + MCA + GST", "Jewelry sector + specific gold stock + specific state registrations", "Mid-market audit + tax + MCA annual compliance", "ESOP + fundraising + specific VC due diligence"],
     "ca-in-sg-highway-ahmedabad-for-startups-mid-market"),
    ("Mumbai", "Bandra Kurla Complex", "banking + finance + MNC Indian HQ",
     "Mumbai's primary business district hosting most Indian banks + MNC Indian headquarters + specific fintech + specific legal + specific consulting firms",
     ["MNC Indian HQ compliance + specific transfer pricing + specific FEMA", "Banking + NBFC + specific RBI compliance", "ESOP + fundraising + specific VC due diligence", "Cross-border tax + Section 195 + Form 15CB + specific DTAA"],
     "ca-in-bandra-kurla-complex-mumbai-for-mnc-finance"),
    ("Bangalore", "Whitefield", "SaaS + IT services + GCC",
     "Bangalore's primary tech corridor concentration of SaaS startups + IT services companies + Global Capability Centers (GCC) of foreign MNCs",
     ["SaaS tax optimisation + Section 115BAA + specific export of services + LUT", "GCC transfer pricing + Safe Harbour Rules + Form 3CEB", "Software captive setup + FEMA FC-GPR + specific advisory", "US LLC Indian employee + ESOP + specific advisory"],
     "ca-in-whitefield-bangalore-for-saas-gcc"),
    ("Gurugram", "Cyber City", "MNC + consulting + fintech",
     "Gurugram's primary business district adjacent to Delhi airport with 300+ MNC offices + specific consulting + fintech + specific legal + specific IT services",
     ["MNC Indian subsidiary compliance + specific transfer pricing + specific FEMA", "Fintech + specific RBI compliance + specific state regulatory", "Consulting firm + specific partnership + LLP structuring", "Cross-border + specific DTAA + specific repatriation advisory"],
     "ca-in-cyber-city-gurugram-for-mnc-fintech"),
    ("Hyderabad", "Hitech City", "biopharma + IT services + specific tech",
     "Hyderabad's primary tech hub with concentration of biopharma + IT services + specific SaaS + specific pharma specific state advantages",
     ["Biopharma + specific R&D + Section 35 + specific IP structuring", "IT services + export of services + LUT + specific state incentives", "GCC + transfer pricing + specific Form 3CEB", "Specific state registrations + Telangana specific advisory"],
     "ca-in-hitech-city-hyderabad-for-biopharma-it"),
    ("Noida", "Sector 62", "IT services + mid-market + specific sector",
     "Noida's primary IT corridor adjacent to Delhi with concentration of IT services + specific manufacturing + specific state advantages + specific UP registrations",
     ["IT services + export + LUT + specific state advantages", "Mid-market audit + tax + MCA annual compliance", "Specific UP state registrations + specific sector", "Cross-border + specific DTAA + specific advisory"],
     "ca-in-sector-62-noida-for-it-mid-market"),
    ("Pune", "Hinjewadi", "IT + automotive + specific manufacturing",
     "Pune's primary tech corridor combining IT park concentration + specific automotive supplier concentration + specific manufacturing specific state advantages",
     ["IT services + export + LUT + specific state advantages", "Automotive supplier + specific GST + specific state advisory", "Manufacturing + specific Section 115BAB + specific capital subsidy", "Specific Maharashtra state registrations + specific sector"],
     "ca-in-hinjewadi-pune-for-it-automotive"),
    ("Chennai", "OMR", "automotive + IT services + specific manufacturing",
     "Chennai's primary IT + automotive corridor (Old Mahabalipuram Road / IT Expressway) with specific state advantages + specific Tamil Nadu registrations",
     ["Automotive + specific supplier compliance + specific GST", "IT services + export + LUT + specific state advantages", "Manufacturing + specific Section 115BAB + specific state advisory", "Specific Tamil Nadu state registrations + specific sector"],
     "ca-in-omr-chennai-for-automotive-it"),
    ("Kolkata", "Salt Lake", "trading + BPO + specific sector",
     "Kolkata's primary business district (Bidhannagar / Sector V) with specific trading + BPO + specific IT services + specific state advantages",
     ["Trading + specific GST + specific state advisory", "BPO + specific export + specific transfer pricing", "IT services + export + LUT + specific state advantages", "Specific West Bengal state registrations + specific sector"],
     "ca-in-salt-lake-kolkata-for-trading-bpo"),
    ("Jaipur", "Mansarovar", "gems + textiles + specific mid-market",
     "Jaipur's primary growth area with specific gems/jewelry + textiles + specific tourism + specific mid-market concentration + specific Rajasthan registrations",
     ["Gems/jewelry + specific export + specific GST advisory", "Textiles + specific sector advisory", "Mid-market audit + tax + MCA annual compliance", "Specific Rajasthan state registrations + specific sector"],
     "ca-in-mansarovar-jaipur-for-gems-textiles"),
]

PAGES = [make_page(*loc) for loc in LOCATIONS]

for p in PAGES:
    html = quick_page(
        slug=p["slug"], title=p["title"], hero_em=p["hero_em"], lead=p["lead"],
        kicker=p["kicker"], sections_pairs=p["sections_pairs"],
        faqs=p["faqs"], related_pairs=p["related_pairs"],
        cta_h=p["cta_h"], cta_b=p["cta_b"],
        keywords=p["keywords"], desc=p["desc"],
    )
    write_page(p["slug"], html)

print(f"Batch AE complete: {len(PAGES)} hyper-local city+locality CA pages")
