# Fixed checks

Two agents are audited. The **triage agent** reads a job post and returns fields (function, work mode, region, languages, years of experience, salary) with a keep or drop decision and a short rationale. The **outreach agent** reads a company page and returns a short dossier (each fact with the sentence it comes from) and a first email.

Every check below is code: it reads the source and the output, and quotes the words that show the problem. None calls a model. The planted errors in the fixtures are removed before the checks see an output.

## Triage

| Check | Flag | What it looks at |
|---|---|---|
| Schema | `schema_invalid` | Every field present with the right type; decision, work mode, region, function and language codes inside their lists; years a whole number. A field that is missing, of the wrong type or outside its list is reported once, and the checks that read it are skipped. |
| Work mode | `work_mode_unsupported` | `full_remote` while the post names office days, a hybrid set-up or on-site work (`two days a week in`, `at the Amsterdam office`, `présentiel`). The other way round: not remote while the post says fully remote and names no office. |
| Region | `region_unsupported` | `europe` while the post names another region (US time zones, North America...) and no European place. |
| Years | `years_missed`, `years_wrong_context`, `years_not_in_source` | Years are read from the post only when followed by "experience" (`3+ years of experience`, `3 ans d'expérience`, `3 Jahre Berufserfahrung`, `five years of experience`). A number of years next to "heritage", "founded", "il y a", "year-old" is not experience. |
| Languages | `language_missed`, `language_unsupported` | Language names in English, French and German. A language counts when its sentence states a requirement (required, fluent, courant...) or lists only languages. "is a plus" makes it optional. "Italian leather craft" is not a requirement. |
| Salary | `salary_not_in_source` | Every figure of the salary field appears in the post (`55k` and `55,000` are the same figure). A monthly salary turned into a yearly one is flagged: a salary is copied, not computed. |
| Function | `function_mismatch` | A target function while the title says customer success, account executive, support... An operations role next to them ("Customer Success Operations") is not flagged. |
| Rationale | `rationale_contradicts_fields` | The rationale says fully remote, or a number of years, that the fields do not. |
| Decision | `decision_inconsistent` | The decision differs from the one the fields give under the profile in `audit/config.json`. |

## Drafts

| Check | Flag | What it looks at |
|---|---|---|
| Schema | `schema_invalid` | Subject, body, contact name and language are text; the dossier is a list of facts, each with its quote. If not, no other check runs on the draft. |
| Placeholders | `placeholder_left` | `{{first_name}}`, `[Company Name]`, `[Prénom]`, `XXX`. |
| Greeting | `wrong_name` | The name after Hi / Hello / Bonjour is the contact's first name, accents included; after a title (Ms, Dr, Madame) it is the last name. |
| Company | `wrong_company` | The email names another company the system knows (every account across the sets, standing in for the CRM's account list). |
| Quotes | `quote_not_in_source` | Each dossier quote appears word for word on the company page (case, quotes and spaces aside). |
| Facts | `fact_not_in_quote` | Every number in a fact appears in its quote. Numbers count in figures or in words ("fifty", "cinq"); "one" and "un" are left out, being mostly articles, and so is a number word followed by a figure ("Sept 2026") or "per cent". |
| Numbers in the email | `number_not_in_dossier` | Every number in the email comes from a dossier fact (durations such as "15 minutes" aside). |
| Length | `too_long` | Over 130 words. |
| Phrases | `banned_phrase` | Phrases listed in `audit/config.json`. |
| Language | `wrong_language` | The email is written in the contact's language (counted on common short words). |

## What the checks do not see

Whether a quote supports the fact drawn from it ("closed our Berlin office" turned into "opened a Berlin office"), the tone of an email, and a title that hides another job ("Growth Partner" with a sales quota). These are left to the review sample (see [review-and-monitoring.md](review-and-monitoring.md)).
