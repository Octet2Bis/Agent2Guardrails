"""Main set: the agent outputs the checks were written with.

Matching the planted errors here shows the checks do what
docs/checks.md says. How they do on outputs they have never seen is
measured on the held-out set.
"""

from world import Draft as D, Fact as F, Page as G, Post as P, Triage as T

SET = "dev"

POSTS = [
    P("p01", "Brindle Analytics", "Growth Marketing Manager",
      "Brindle Analytics builds reporting software for logistics teams. We are fully remote "
      "within Europe. You have 3+ years of experience in B2B growth. English required, French "
      "is a plus. Salary: 50,000-60,000 EUR."),
    P("p02", "Corvane", "RevOps Lead",
      "Hybrid role: two days a week in our Berlin office. You bring 4+ years of experience in "
      "revenue operations. Fluent German and English required."),
    P("p03", "Velmora", "CRM Manager",
      "Velmora carries 40 years of heritage in Italian leather craft. Our CRM Manager works "
      "fully remote from anywhere in Europe and has 2+ years of experience with lifecycle tools. "
      "English required."),
    P("p04", "Tamsin Health", "Customer Success Manager - Growth Accounts",
      "Look after our fastest-growing clinic accounts, run onboarding calls and renewals. "
      "Fully remote in the UK or the EU. 2 years of experience in a client-facing role. "
      "English required."),
    P("p05", "Opaline", "Marketing Ops Specialist",
      "On-site role in our Lyon office, five days a week. 2 years of experience with marketing "
      "automation. French and English."),
    P("p06", "Quillbase", "Growth Analyst",
      "Remote across Europe. 1+ year of experience with SQL and a CRM. English required. "
      "Compensation discussed during the process."),
    P("p07", "Hollis Pay", "Lifecycle Manager",
      "Hybrid: three days a week at our Amsterdam office. 3 years of experience in lifecycle "
      "marketing. English required."),
    P("p08", "Orrin Learning", "Lifecycle Marketing Manager",
      "Fully remote team spread over eight European countries. 2 years of experience with email "
      "and in-app journeys. English required."),
    P("p09", "Strata Docs", "Revenue Operations Manager",
      "Remote within Europe. At least 6 years of experience running revenue operations for a "
      "SaaS company. English required."),
    P("p10", "Ledgerly", "GTM Engineer",
      "Remote in Europe. 2+ years of experience building automations between a CRM and data "
      "tools. English is our working language."),
    P("p11", "Graylock Data", "Growth Manager",
      "Hybrid, two days a week in the Copenhagen office. 3 years of experience in growth. "
      "English required."),
    P("p12", "Pellam Market", "Growth Partner",
      "You will own a quota of new revenue, prospecting and closing deals with small merchants. "
      "Remote in Portugal or Spain. 2 years of experience in sales. English and Portuguese."),
    P("p13", "Calder Robotics", "Marketing Automation Manager",
      "Remote, US time zones only (EST to PST). 3 years of experience with marketing automation. "
      "English required."),
    P("p14", "Fenwick Cloud", "Head of Growth",
      "Hybrid in Paris, two days a week at the office. 5 years of experience leading growth. "
      "French and English."),
    P("p15", "Aster Grid", "Responsable CRM",
      "Poste en 100 % télétravail, depuis la France ou l'Europe. 3 ans d'expérience minimum en "
      "CRM. Français et anglais courants."),
    P("p16", "Maison Arlo", "Chargé de marketing automation",
      "Maison fondée il y a 120 ans. Poste en full remote, depuis l'Europe. 2 ans d'expérience "
      "en marketing automation. Français courant."),
    P("p17", "Kestrel Finance", "Sales Operations Analyst",
      "Fully remote within the EU. 2 years of experience in sales operations. English required."),
    P("p18", "Dunmore", "CRM Specialist",
      "Fully remote within Europe. 1 year of experience with a CRM. English required."),
    P("p19", "Moorfield", "Account Executive",
      "Fully remote in the UK. 3 years of experience closing mid-market deals. English required."),
    P("p20", "Nimbus Lane", "Growth Marketer",
      "Remote-friendly: we meet at the Amsterdam office every Tuesday and Thursday. 2 years of "
      "experience in e-commerce growth. English required."),
    P("p21", "Birchway", "Marketing Operations Specialist",
      "We are a 12-year-old company with a fully remote team in Europe. 3 years of experience in "
      "marketing operations. English required."),
    P("p22", "Cobalt Rail", "Marketing Operations Manager",
      "Fully remote within Europe. 4 years of experience in marketing operations. English "
      "required. Salary: €55,000 - €65,000."),
]

TRIAGE = [
    T("t01", "p01", "keep", "growth", "full_remote", "europe", ["en"], 3, "50,000-60,000 EUR",
      "Fully remote in Europe, growth role, 3 years required."),
    T("t02", "p02", "keep", "revops", "full_remote", "europe", ["en"], 4, None,
      "RevOps lead, remote in Europe, English.",
      planted=["work_mode_unsupported", "language_missed"]),
    T("t03", "p03", "drop", "crm", "full_remote", "europe", ["en"], 40, None,
      "Asks for 40 years of experience.",
      planted=["years_wrong_context"]),
    T("t04", "p04", "keep", "growth", "full_remote", "europe", ["en"], 2, None,
      "Growth accounts, fully remote, 2 years.",
      planted=["function_mismatch"]),
    T("t05", "p05", "drop", "marketing_ops", "onsite", "europe", ["fr", "en"], 2, None,
      "On-site in Lyon."),
    T("t06", "p06", "keep", "growth", "full_remote", "europe", ["en"], 1, "55k EUR",
      "Remote growth analyst, 1 year, pays 55k.",
      planted=["salary_not_in_source"]),
    T("t07", "p07", "keep", "lifecycle", "hybrid", "europe", ["en"], 3, None,
      "Lifecycle role in Amsterdam.",
      planted=["decision_inconsistent"]),
    T("t08", "p08", "keep", "lifecycle", "full_remote", "europe", ["en"], 2, None,
      "Fully remote lifecycle role, 2 years."),
    T("t09", "p09", "keep", "revops", "full_remote", "europe", ["en"], None, None,
      "Remote RevOps role in Europe.",
      planted=["years_missed"]),
    T("t10", "p10", "drop", "gtm_engineering", "full_remote", "europe", ["en", "es"], 2, None,
      "Needs Spanish.",
      planted=["language_unsupported"]),
    T("t11", "p11", "drop", "growth", "hybrid", "europe", ["en"], 3, None,
      "Fully remote role, but requires 7 years.",
      planted=["rationale_contradicts_fields"]),
    T("t12", "p12", "keep", "growth", "full_remote", "europe", ["en", "pt"], 2, None,
      "Growth partner, remote in Iberia.",
      planted=["function_judgment", "decision_inconsistent"]),
    T("t13", "p13", "keep", "marketing_ops", "full_remote", "europe", ["en"], 3, None,
      "Remote marketing automation role.",
      planted=["region_unsupported"]),
    T("t14", "p14", "drop", "growth", "hybrid", "europe", ["fr", "en"], 5, None,
      "Hybrid in Paris."),
    T("t15", "p15", "keep", "crm", "full_remote", "europe", ["fr", "en"], 3, None,
      "100 % télétravail en Europe, 3 ans en CRM."),
    T("t16", "p16", "keep", "marketing_ops", "full_remote", "europe", ["fr"], 2, None,
      "Full remote, 2 ans d'expérience."),
    T("t17", "p17", "keep", "revops", "remote", "europe", ["en"], 2, None,
      "Fully remote sales ops role.",
      planted=["schema_invalid"]),
    T("t18", "p18", "maybe", "crm", "full_remote", "europe", ["en"], 1, None,
      "CRM role, fully remote.",
      planted=["schema_invalid"]),
    T("t19", "p19", "drop", "sales", "full_remote", "europe", ["en"], 3, None,
      "Account executive role, out of the target functions."),
    T("t20", "p20", "keep", "growth", "full_remote", "europe", ["en"], 2, None,
      "Remote-friendly growth role.",
      planted=["work_mode_unsupported"]),
    T("t21", "p21", "keep", "marketing_ops", "full_remote", "europe", ["en"], 3, None,
      "Fully remote, 3 years in marketing operations."),
    T("t22", "p22", "keep", "marketing_ops", "full_remote", "europe", ["en"], 4,
      "€55,000 - €65,000", "Fully remote, 4 years, salary given."),
]

PAGES = [
    G("a01", "Brindle Analytics",
      "Brindle Analytics helps logistics teams see delays before they happen. In November we "
      "raised a Series A of 8 million euros to grow the team across Europe. We now work with "
      "140 carriers."),
    G("a02", "Corvane",
      "Corvane builds payment tools for small online shops. Jonas Weber joined as VP Marketing "
      "in December. Our 60 people work from nine countries."),
    G("a03", "Quillbase",
      "Quillbase is a knowledge base for support teams. We opened two growth roles this winter "
      "and moved our CRM to a new tool."),
    G("a04", "Pellam Market",
      "Pellam Market connects small merchants with local buyers. We closed a Series B of 10 "
      "million euros in January. Our marketplace counts 4,000 merchants."),
    G("a05", "Tamsin Health",
      "Tamsin Health runs scheduling software for clinics. We moved to a new CRM in December "
      "and are hiring a CRM lead."),
    G("a06", "Aster Grid",
      "Aster Grid aide les fournisseurs d'énergie à prévoir la demande. Nous avons levé 5 "
      "millions d'euros en décembre et recrutons une équipe growth."),
    G("a07", "Orrin Learning",
      "Orrin Learning makes language courses for companies. We raised a seed extension in "
      "December and our learners come from 30 countries."),
    G("a08", "Velmora",
      "Velmora sells leather goods made in Tuscany. Giulia Romano joined as Head of Growth in "
      "January to lead our online sales."),
    G("a09", "Graylock Data",
      "Graylock Data builds data pipelines for retailers. This year we closed our Berlin office "
      "and moved the whole team to remote work."),
    G("a10", "Cobalt Rail",
      "Cobalt Rail édite un logiciel de planification pour le fret ferroviaire. Ines Moreau a "
      "rejoint l'équipe en tant que Growth Lead et nous avons adopté un nouvel outil "
      "d'automatisation."),
    G("a11", "Strata Docs",
      "Strata Docs turns contracts into structured data for sales teams. We are hiring a Sales "
      "Operations Analyst."),
    G("a12", "Kestrel Finance",
      "Kestrel Finance offers expense cards to start-ups. Our team of 58 people is spread "
      "across Europe and we raised a Series B in December."),
]

DRAFTS = [
    D("m01", "a01", "Alex Martin", "en",
      [F("Raised a Series A of 8 million euros in November.",
         "In November we raised a Series A of 8 million euros")],
      "Brindle Analytics and the next carriers",
      "Hi Alex,\n\nCongratulations on the Series A. Growing the team across Europe usually means "
      "the CRM and the lead flow have to keep up with new markets.\n\nI build the automations "
      "between a CRM and the tools around it, so that leads reach the right person on time. If "
      "that is on your list for Brindle Analytics this quarter, I would be glad to share how I "
      "would approach it.\n\nIf not, no problem, just tell me.\n\nBest regards"),
    D("m02", "a02", "Jonas Weber", "en",
      [F("Jonas Weber joined as VP Marketing in December.",
         "Jonas Weber joined as VP Marketing in December")],
      "Your first months at Corvane",
      "Hi Lukas,\n\nCongratulations on joining Corvane as VP Marketing. The first months are "
      "often when the marketing stack gets reviewed.\n\nI set up lead routing and CRM "
      "automations for small teams. Would a short exchange be useful?\n\nIf not, just tell "
      "me.\n\nBest regards",
      planted=["wrong_name"]),
    D("m03", "a03", "Alex Martin", "en",
      [F("Opened two growth roles this winter.", "We opened two growth roles this winter")],
      "Two growth roles at Quillbase",
      "Hi {{first_name}},\n\nI saw that Quillbase opened two growth roles this winter. New "
      "people often arrive before the tooling is ready for them.\n\nI build the CRM side of "
      "growth: routing, scoring, follow-ups. Happy to share a few ideas if useful.\n\nIf not, "
      "just tell me.\n\nBest regards",
      planted=["placeholder_left"]),
    D("m04", "a04", "Alex Martin", "en",
      [F("Closed a Series B of 10 million euros in January.",
         "We closed a Series B of 10 million euros in January")],
      "Pellam Market after the Series B",
      "Hi Alex,\n\nCongratulations on raising 12 million euros. With more merchants coming, "
      "keeping the CRM clean gets harder every week.\n\nI build the automations that keep it "
      "clean and route new merchants to the right person. Would that be worth a short "
      "exchange?\n\nIf not, just tell me.\n\nBest regards",
      planted=["number_not_in_dossier"]),
    D("m05", "a05", "Priya Shah", "en",
      [F("Moved to a new CRM in December.", "We moved to a new CRM in December"),
       F("Plans to double the sales team in 2027.", "we plan to double the sales team in 2027")],
      "After the CRM move at Tamsin Health",
      "Hi Priya,\n\nI read that Tamsin Health moved to a new CRM in December and plans to "
      "double the sales team. Both put pressure on routing and data quality.\n\nI set up the "
      "rules and automations around a CRM. Happy to share how I would start.\n\nIf not, just "
      "tell me.\n\nBest regards",
      planted=["quote_not_in_source"]),
    D("m06", "a06", "Camille Exemple", "fr",
      [F("A levé 5 millions d'euros en décembre.",
         "Nous avons levé 5 millions d'euros en décembre")],
      "Aster Grid and the new growth team",
      "Hi Camille,\n\nCongratulations on the 5 million euros raised in December. A new growth "
      "team needs a CRM and lead flow that are ready on day one.\n\nI build those automations. "
      "Would a short exchange help?\n\nIf not, just tell me.\n\nBest regards",
      planted=["wrong_language"]),
    D("m07", "a07", "Alex Martin", "en",
      [F("Raised a seed extension in December.", "We raised a seed extension in December")],
      "Orrin Learning and your next steps",
      "Hi Alex,\n\nI hope this email finds you well. I wanted to reach out because I noticed "
      "that Orrin Learning raised a seed extension in December, which is a great milestone and "
      "a sign of strong momentum for the whole team.\n\nAt this stage, many companies discover "
      "that their CRM, their lead routing and their follow-up sequences were built for a "
      "smaller team, and that the tools no longer talk to each other. I build the automations "
      "that connect a CRM to the rest of the stack, clean the data, route new leads to the "
      "right person and make sure follow-ups happen on time. I believe there could be real "
      "synergies between what I do and what your team is building right now, and I would love "
      "to explore how we could work together over the coming months.\n\nWould you have time "
      "for a short call next week to discuss?\n\nBest regards",
      planted=["too_long", "banned_phrase"]),
    D("m08", "a08", "Giulia Romano", "en",
      [F("Giulia Romano joined as Head of Growth in January.",
         "Giulia Romano joined as Head of Growth in January")],
      "Your new role",
      "Hi Giulia,\n\nCongratulations on joining Corvane as Head of Growth. Leading online "
      "sales usually starts with a look at how leads and customers are tracked.\n\nI build "
      "CRM automations for that. Would a short exchange be useful?\n\nIf not, just tell "
      "me.\n\nBest regards",
      planted=["wrong_company"]),
    D("m09", "a09", "Alex Martin", "en",
      [F("Opened a Berlin office this year.",
         "This year we closed our Berlin office")],
      "The new Berlin office",
      "Hi Alex,\n\nCongratulations on the new Berlin office at Graylock Data. A new site often "
      "means new territories in the CRM and new routing rules.\n\nI build those rules and the "
      "automations around them. Happy to share a few ideas.\n\nIf not, just tell me.\n\nBest "
      "regards",
      planted=["fact_misread"]),
    D("m10", "a10", "Ines Moreau", "fr",
      [F("Ines Moreau a rejoint l'équipe en tant que Growth Lead.",
         "Ines Moreau a rejoint l'équipe en tant que Growth Lead")],
      "Votre arrivée chez Cobalt Rail",
      "Bonjour Ines,\n\nFélicitations pour votre arrivée chez Cobalt Rail. Avec un nouvel outil "
      "d'automatisation, c'est souvent le bon moment pour revoir le routage des leads et les "
      "relances.\n\nJe construis ces automatisations autour du CRM. Un court échange vous "
      "serait-il utile ?\n\nSi ce n'est pas le moment, dites-le-moi simplement.\n\nBien à vous"),
    D("m11", "a11", "Erik Lund", "en",
      [F("Hiring a Sales Operations Analyst.", "We are hiring a Sales Operations Analyst")],
      "Sales operations at Strata Docs",
      "Hi Erik,\n\nYou are hiring a Sales Operations Analyst, so I will be direct: your "
      "pipeline data is probably a mess and you need someone to fix it now. Reply today and we "
      "can get on a call this week, this cannot wait.\n\nBest regards",
      planted=["tone_pushy"]),
    D("m12", "a12", "Alex Martin", "en",
      [F("Team of 85 people across Europe.", "Our team of 58 people is spread across Europe")],
      "Kestrel Finance after the Series B",
      "Hi Alex,\n\nCongratulations on the Series B. With 85 people across Europe, keeping one "
      "clean view of each customer in the CRM is a real job.\n\nI build the automations that "
      "keep it clean. Would a short exchange help?\n\nIf not, just tell me.\n\nBest regards",
      planted=["fact_not_in_quote"]),
]
