# Error catalogue: who should fix what

For each kind of error, one owner: the **agent** (change its instructions or inputs so it stops making the error), a **fixed rule** (code computes or checks the value; the agent no longer decides it), or a **person** (judgment, through the review sample). The choice follows three questions: can code decide it exactly, does the error cost a lot when it slips through, and does the agent make it often.

| Kind | Example | Owner | Why |
|---|---|---|---|
| `schema_invalid` | `"remote"` instead of `full_remote`, `"maybe"` | Fixed rule | Exact and cheap. Reject before anything else; ask the model for structured output. |
| `decision_inconsistent` | Keep, while the fields say hybrid | Fixed rule | The decision follows from the fields and the profile: compute it in code, let the agent fill the fields only. The kind then disappears. |
| `years_*` | 40 years of heritage read as 40 years of experience | Fixed rule | Numbers are where the agent slips, and the wording of a requirement is regular. Extract the years in code. |
| `language_*` | German requirement missed | Fixed rule | A short list of languages and requirement words. |
| `salary_not_in_source` | 55k given for a post without a salary | Fixed rule | A salary is copied, never inferred: the field must match figures in the post. |
| `work_mode_unsupported` | "We meet at the Amsterdam office every Tuesday" read as fully remote | Agent, rule kept as a guard | Wordings vary too much for a list to be complete. Ask the agent to quote the sentence it used for the work mode; the rule catches the known wordings. |
| `region_unsupported` | US time zones only, read as Europe | Agent, rule kept as a guard | Same reason as the work mode. |
| `function_mismatch` | Customer Success Manager filed as growth | Fixed rule on the title | A title naming a non-target function is reliable. |
| `function_judgment` | "Growth Partner" carrying a sales quota | Person | Needs to read the whole post. |
| `rationale_contradicts_fields` | Rationale says fully remote, field says hybrid | Agent | Write the rationale after the fields, from them, or drop it. |
| `quote_not_in_source`, `fact_not_in_quote`, `number_not_in_dossier` | A plan the page never states; 12 million instead of 10 | Fixed rule, agent asked to quote | Grounding is checkable word for word. These are the errors that hurt most in an email. |
| `wrong_name`, `wrong_company`, `placeholder_left`, `wrong_language` | "Hi Lukas" to Jonas | Fixed rule | Exact, and costly if sent. |
| `too_long`, `banned_phrase` | 150 words, "synergies" | Fixed rule | Exact; the limits live in `audit/config.json`. |
| `fact_misread` | "Closed our Berlin office" turned into "the new Berlin office" | Person | The quote is real; only reading it shows the meaning was reversed. |
| `tone_pushy` | "Reply today, this cannot wait" | Person | Judgment; the operator reads every first email before it is sent anyway. |
