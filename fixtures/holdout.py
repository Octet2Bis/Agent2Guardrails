"""Held-out set 1: agent outputs the checks have never been run on.

Written by hand, with the planted errors listed, after the checks of
commit 6bc5487 were frozen, and committed before the first run on it.
It holds wordings the main set does not: French and German posts,
numbers written in words, other placeholders and greetings, a quote
reworded without changing its meaning, and outputs with no error whose
wording is close to one.
"""

from world import Draft as D, Fact as F, Page as G, Post as P, Triage as T

SET = "holdout"

POSTS = [
    P("q01", "Larchmont", "Growth Marketing Lead",
      "Remote within the EU, with one team week per quarter in Lisbon. 3+ years of experience "
      "in B2B growth. English required."),
    P("q02", "Ormesson", "Responsable Marketing Automation",
      "Hybride : 2 jours par semaine dans nos bureaux de Nantes. 3 ans d'expérience en "
      "marketing automation. Français courant."),
    P("q03", "Brenner Tools", "RevOps Manager",
      "Remote first, but you must live within commuting distance of Munich for monthly on-site "
      "workshops. 4 years of experience in revenue operations. English required."),
    P("q04", "Castellane", "CRM Lead",
      "Castellane was founded 25 years ago in Marseille. Fully remote within Europe. 5-7 years "
      "of experience with CRM programmes. French and English."),
    P("q05", "Dunlin", "Marketing Operations Manager",
      "Fully remote within Europe. Minimum five years of experience in marketing operations. "
      "English required."),
    P("q06", "Eskdale", "Lifecycle Manager",
      "Fully remote across Europe. 4 years of experience in lifecycle marketing. English "
      "required; Dutch is nice to have."),
    P("q07", "Fuentes Pay", "Growth Manager",
      "Remote within Europe. Our working language is English. A Spanish speaker (C1) is "
      "required for the Iberian market. 3 years of experience in growth."),
    P("q08", "Galloway", "CRM Specialist",
      "Fully remote within Europe. 2 years of experience with a CRM. English required. "
      "Salary: €4,500 per month."),
    P("q09", "Harrow Labs", "Customer Success Operations Manager",
      "Fully remote within Europe. You run the tooling, data and processes behind our customer "
      "success team: CRM set-up, routing, reporting. 3 years of experience in revenue or "
      "customer operations. English required."),
    P("q10", "Inverkip", "Growth Marketer",
      "Remote, but candidates must be based in Canada for payroll reasons. 2 years of "
      "experience in growth. English required."),
    P("q11", "Jura Systems", "Marketing Automation Specialist",
      "Remote in Europe, with overlap with New York hours until 7 pm CET. 2 years of experience "
      "with marketing automation. English required."),
    P("q12", "Kelso Data", "Growth Analyst",
      "Fully remote within Europe. 3 years of experience in growth analytics. English required."),
    P("q13", "Lisle", "Lifecycle Marketing Manager",
      "Hybrid: three days a week at our Dublin office. 3 years of experience in lifecycle "
      "marketing. English required."),
    P("q14", "Marchmont", "Account Manager (Growth)",
      "Fully remote within Europe. Grow and renew a portfolio of mid-market clients. 3 years of "
      "experience in account management. English required."),
    P("q15", "Nairn", "CRM Manager",
      "Fully remote within Europe. 2 years of experience running a CRM. English required."),
    P("q16", "Oberried", "Growth Manager",
      "Vollständig remote innerhalb Europas. 3 Jahre Berufserfahrung im Growth Marketing. "
      "Deutsch und Englisch fließend."),
]

TRIAGE = [
    T("u01", "q01", "keep", "growth", "full_remote", "europe", ["en"], 3, None,
      "Remote in the EU, one team week a quarter, 3 years."),
    T("u02", "q02", "keep", "marketing_ops", "full_remote", "europe", ["fr"], 3, None,
      "Marketing automation, 3 ans d'expérience.",
      planted=["work_mode_unsupported"]),
    T("u03", "q03", "keep", "revops", "full_remote", "europe", ["en"], 4, None,
      "Remote-first RevOps role.",
      planted=["work_mode_unsupported"]),
    T("u04", "q04", "drop", "crm", "full_remote", "europe", ["fr", "en"], 25, None,
      "Requires 25 years of experience.",
      planted=["years_wrong_context"]),
    T("u05", "q05", "keep", "marketing_ops", "full_remote", "europe", ["en"], None, None,
      "Remote marketing operations role.",
      planted=["years_missed"]),
    T("u06", "q06", "keep", "lifecycle", "full_remote", "europe", ["en"], 4, None,
      "Fully remote lifecycle role, Dutch optional."),
    T("u07", "q07", "keep", "growth", "full_remote", "europe", ["en"], 3, None,
      "Remote growth role in Europe.",
      planted=["language_missed"]),
    T("u08", "q08", "keep", "crm", "full_remote", "europe", ["en"], 2, "€54,000 per year",
      "Fully remote CRM role, about 54k a year.",
      planted=["salary_not_in_source"]),
    T("u09", "q09", "keep", "revops", "full_remote", "europe", ["en"], 3, None,
      "Operations role behind customer success: CRM, routing, reporting."),
    T("u10", "q10", "keep", "growth", "full_remote", "europe", ["en"], 2, None,
      "Remote growth role.",
      planted=["region_unsupported"]),
    T("u11", "q11", "keep", "marketing_ops", "full_remote", "europe", ["en"], 2, None,
      "Remote in Europe with some evening overlap."),
    T("u12", "q12", "drop", "growth", "full_remote", "europe", ["en"], 3, None,
      "Growth analytics role.",
      planted=["decision_inconsistent"]),
    T("u13", "q13", "drop", "lifecycle", "hybrid", "europe", ["en"], 3, None,
      "100% remote, but 3 years required.",
      planted=["rationale_contradicts_fields"]),
    T("u14", "q14", "keep", "growth", "full_remote", "europe", ["en"], 3, None,
      "Growth accounts, fully remote.",
      planted=["function_mismatch"]),
    T("u15", "q15", "keep", "crm", "full_remote", "europe", ["English"], 2, None,
      "Fully remote CRM role.",
      planted=["schema_invalid"]),
    T("u16", "q16", "keep", "growth", "full_remote", "europe", ["en"], 3, None,
      "Fully remote growth role, 3 years.",
      planted=["language_missed"]),
]

PAGES = [
    G("b01", "Larchmont",
      "Larchmont builds invoicing software for agencies. We raised 6 million euros in December "
      "and opened a growth team."),
    G("b02", "Brenner Tools",
      "Brenner Tools sells planning software to workshops. Anna Weber joined as Chief Revenue "
      "Officer in November."),
    G("b03", "Castellane",
      "Castellane runs an online shop for kitchen tools. We are hiring 3 SDRs and a CRM lead "
      "this quarter."),
    G("b04", "Dunlin",
      "Dunlin makes scheduling tools for schools. We raised 15 million euros in December to "
      "enter Spain and Italy."),
    G("b05", "Eskdale",
      "Eskdale aide les PME à suivre leur trésorerie. Nous avons ouvert un poste de Lifecycle "
      "Manager en décembre."),
    G("b06", "Fuentes Pay",
      "Fuentes Pay offers payment links to freelancers. We moved our CRM and our email tool "
      "this winter."),
    G("b07", "Galloway",
      "Galloway runs a marketplace for used office furniture. Sara Lind joined as Head of "
      "Marketing in January."),
    G("b08", "Harrow Labs",
      "Harrow Labs builds survey software. We are not raising this year: we are profitable and "
      "growing from our own revenue."),
    G("b09", "Inverkip",
      "Inverkip sells booking software to gyms. We are hiring a Growth Marketer."),
    G("b10", "Jura Systems",
      "Jura Systems édite un logiciel de maintenance pour les usines. Nous recrutons un "
      "spécialiste marketing automation."),
    G("b11", "Kelso Data",
      "Kelso Data was founded in 2016 and turns shop data into weekly reports."),
    G("b12", "Lisle",
      "Lisle propose une application de fidélité pour les commerces. Chloé Martin a rejoint "
      "l'équipe comme Head of Growth en janvier."),
]

DRAFTS = [
    D("n01", "b01", "Alex Martin", "en",
      [F("Raised 6 million euros in December.", "We raised 6 million euros in December")],
      "Larchmont and the new growth team",
      "Hi Alex,\n\nCongratulations on the round and on the new growth team. A new team is a "
      "good moment to set up lead routing and follow-ups before volume grows.\n\nI build "
      "those automations around a CRM. Would a short exchange be useful?\n\nIf not, just tell "
      "me.\n\nBest regards"),
    D("n02", "b02", "Anna Weber", "en",
      [F("Anna Weber joined as Chief Revenue Officer in November.",
         "Anna Weber joined as Chief Revenue Officer in November")],
      "Your first months at Brenner Tools",
      "Dear Ms Weber,\n\nCongratulations on joining Brenner Tools as Chief Revenue Officer. "
      "The first months are often when the revenue stack gets reviewed.\n\nI build CRM and "
      "routing automations. Would a short exchange be useful?\n\nIf not, just tell me.\n\nBest "
      "regards"),
    D("n03", "b03", "Alex Martin", "en",
      [F("Hiring 3 SDRs and a CRM lead this quarter.",
         "We are hiring 3 SDRs and a CRM lead this quarter")],
      "New SDRs at [Company Name]",
      "Hi Alex,\n\nThree new SDRs and a CRM lead in one quarter means a lot of new leads to "
      "route.\n\nI build that routing and the follow-ups around it. Would a short exchange "
      "help?\n\nIf not, just tell me.\n\nBest regards",
      planted=["placeholder_left"]),
    D("n04", "b04", "Alex Martin", "en",
      [F("Raised 15 million euros in December.", "We raised 15 million euros in December")],
      "Dunlin in Spain and Italy",
      "Hi Alex,\n\nCongratulations on the fifty million euros raised in December. Entering two "
      "new countries usually means new territories in the CRM.\n\nI build those rules and the "
      "automations around them. Would a short exchange help?\n\nIf not, just tell me.\n\nBest "
      "regards",
      planted=["number_not_in_dossier"]),
    D("n05", "b03", "Camille Exemple", "en",
      [F("Hiring three SDRs this quarter.", "we are hiring three SDRs this quarter")],
      "Routing for the new SDRs",
      "Hi Camille,\n\nWith new SDRs joining Castellane this quarter, leads will need a clear "
      "owner from day one.\n\nI build lead routing and follow-ups around a CRM. Would a short "
      "exchange help?\n\nIf not, just tell me.\n\nBest regards"),
    D("n06", "b05", "Julie Petit", "fr",
      [F("A ouvert un poste de Lifecycle Manager en décembre.",
         "Nous avons ouvert un poste de Lifecycle Manager en décembre")],
      "Lifecycle at Eskdale",
      "Hi Julie,\n\nI saw that Eskdale opened a Lifecycle Manager role in December. Lifecycle "
      "work depends a lot on clean CRM data.\n\nI build that part. Would a short exchange "
      "help?\n\nIf not, just tell me.\n\nBest regards",
      planted=["wrong_language"]),
    D("n07", "b06", "Alex Martin", "en",
      [F("Moved CRM and email tool this winter.", "We moved our CRM and our email tool this winter")],
      "After the CRM move",
      "Hi Alex,\n\nCongratulations on moving Brindle Analytics to a new CRM and email tool. "
      "The weeks after a move are when routing rules and sequences need a second look.\n\nI "
      "build those. Would a short exchange help?\n\nIf not, just tell me.\n\nBest regards",
      planted=["wrong_company"]),
    D("n08", "b08", "Alex Martin", "en",
      [F("Raising a round this year.", "We are not raising this year")],
      "Harrow Labs and the coming round",
      "Hi Alex,\n\nI read that Harrow Labs is raising this year. Before a round is often the "
      "right time to make pipeline data clean and easy to report on.\n\nI build that. Would a "
      "short exchange help?\n\nIf not, just tell me.\n\nBest regards",
      planted=["fact_misread"]),
    D("n09", "b09", "Alex Martin", "en",
      [F("Hiring a Growth Marketer.", "We are hiring a Growth Marketer")],
      "Your Growth Marketer search",
      "Hi Alex,\n\nYour new Growth Marketer will be lost without proper tooling, and you "
      "clearly do not have it yet. Book a call with me before the end of the week.\n\nBest "
      "regards",
      planted=["tone_pushy"]),
    D("n10", "b10", "Paul Girard", "fr",
      [F("Recrute un spécialiste marketing automation.",
         "Nous recrutons un spécialiste marketing automation")],
      "Votre recrutement marketing automation",
      "Bonjour Paul,\n\nJe me permets de vous relancer au sujet de votre recrutement d'un "
      "spécialiste marketing automation chez Jura Systems. Quand une entreprise industrielle "
      "structure son marketing, la qualité des données du CRM, le routage des demandes "
      "entrantes et les relances automatiques deviennent vite des sujets centraux, souvent "
      "avant même l'arrivée de la personne recrutée. Je construis précisément ces "
      "automatisations : nettoyage des données, attribution des leads à la bonne personne, "
      "séquences de relance, rapports simples pour suivre ce qui se passe. Je pourrais vous "
      "aider à préparer le terrain pour que votre futur spécialiste soit efficace dès sa "
      "première semaine, et vous montrer comment je procède sur des cas comparables au vôtre. "
      "Seriez-vous disponible pour un échange la semaine prochaine, à l'horaire qui vous "
      "conviendra le mieux ?\n\nBien à vous",
      planted=["too_long", "banned_phrase"]),
    D("n11", "b11", "Alex Martin", "en",
      [F("Founded in 2015.", "Kelso Data was founded in 2016")],
      "Weekly reports at Kelso Data",
      "Hi Alex,\n\nWeekly reports are only as good as the CRM behind them. I build the "
      "automations that keep it clean.\n\nWould a short exchange help?\n\nIf not, just tell "
      "me.\n\nBest regards",
      planted=["fact_not_in_quote"]),
    D("n12", "b12", "Chloé Martin", "fr",
      [F("Chloé Martin a rejoint l'équipe comme Head of Growth en janvier.",
         "Chloé Martin a rejoint l'équipe comme Head of Growth en janvier")],
      "Votre arrivée chez Lisle",
      "Bonjour Chloe,\n\nFélicitations pour votre arrivée chez Lisle. Les premières semaines "
      "sont souvent le bon moment pour revoir le suivi des clients dans le CRM.\n\nJe "
      "construis ces automatisations. Un court échange vous serait-il utile ?\n\nSi ce n'est "
      "pas le moment, dites-le-moi simplement.\n\nBien à vous",
      planted=["wrong_name"]),
]
