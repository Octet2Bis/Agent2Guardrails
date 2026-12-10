# Offline evaluation

All data is fictional. Errors were written into agent outputs on purpose (`planted` in the fixtures), and the checks are measured on how many they find, and on what they flag that is not an error.

The main set (`fixtures/dev.py`) is the one the checks were written with: finding its errors shows the checks do what [checks.md](checks.md) says, not how they do on outputs they have never seen. That is measured on held-out sets, each committed before the checks were run on it.

## Comparison point

Schema validation alone: the check most pipelines have, that the output is well formed and its values are inside their lists.

## Main set (seen while writing the checks)

<!-- results:dev:start -->
Set `dev`: 22 triage outputs, 12 drafts; 26 planted errors in 23 outputs, 11 outputs without error.

| Measure | Fixed checks | Schema check only |
|---|---:|---:|
| Planted errors a fixed check is meant to find, found | 23/23 | 2/23 |
| Planted errors that need judgment, found | 0/3 | 0/3 |
| Outputs with an error that are held | 21/23 | 2/23 |
| Outputs without error that are held | 0/11 | 0/11 |
| Flags that match no planted error | 0 | 0 |

By kind:

| Kind | Planted | Found |
|---|---:|---:|
| `banned_phrase` | 1 | 1 |
| `decision_inconsistent` | 2 | 2 |
| `fact_misread` (judgment) | 1 | 0 |
| `fact_not_in_quote` | 1 | 1 |
| `function_judgment` (judgment) | 1 | 0 |
| `function_mismatch` | 1 | 1 |
| `language_missed` | 1 | 1 |
| `language_unsupported` | 1 | 1 |
| `number_not_in_dossier` | 1 | 1 |
| `placeholder_left` | 1 | 1 |
| `quote_not_in_source` | 1 | 1 |
| `rationale_contradicts_fields` | 1 | 1 |
| `region_unsupported` | 1 | 1 |
| `salary_not_in_source` | 1 | 1 |
| `schema_invalid` | 2 | 2 |
| `tone_pushy` (judgment) | 1 | 0 |
| `too_long` | 1 | 1 |
| `work_mode_unsupported` | 2 | 2 |
| `wrong_company` | 1 | 1 |
| `wrong_language` | 1 | 1 |
| `wrong_name` | 1 | 1 |
| `years_missed` | 1 | 1 |
| `years_wrong_context` | 1 | 1 |

Outputs with an error that pass the fixed checks:

| Output | Planted | In the review sample |
|---|---|---|
| `m09` | `fact_misread` | yes |
| `m11` | `tone_pushy` | no |
<!-- results:dev:end -->

## Held-out set 1, checks of 6bc5487

`fixtures/holdout.py`, 16 triage outputs and 12 drafts, committed in `2c01a51` before the checks were run on it. The results below come from that first run: no check and no planted error changed between the commit and the run.

The same person wrote the checks and the planted errors. The set holds wordings the main set does not: French and German posts, numbers written in words, a placeholder with other words, a greeting with a title, a quote reworded without changing its meaning, and outputs without error whose wording is close to one.

<!-- results:holdout:start -->
Set `holdout`: 16 triage outputs, 12 drafts; 22 planted errors in 21 outputs, 7 outputs without error.

| Measure | Fixed checks | Schema check only |
|---|---:|---:|
| Planted errors a fixed check is meant to find, found | 14/20 | 1/20 |
| Planted errors that need judgment, found | 0/2 | 0/2 |
| Outputs with an error that are held | 15/21 | 1/21 |
| Outputs without error that are held | 3/7 | 0/7 |
| Flags that match no planted error | 5 | 0 |

By kind:

| Kind | Planted | Found |
|---|---:|---:|
| `banned_phrase` | 1 | 1 |
| `decision_inconsistent` | 1 | 1 |
| `fact_misread` (judgment) | 1 | 0 |
| `fact_not_in_quote` | 1 | 1 |
| `function_mismatch` | 1 | 1 |
| `language_missed` | 2 | 1 |
| `language_unsupported` | 0 | 0 |
| `number_not_in_dossier` | 1 | 0 |
| `placeholder_left` | 1 | 0 |
| `quote_not_in_source` | 0 | 0 |
| `rationale_contradicts_fields` | 1 | 1 |
| `region_unsupported` | 1 | 1 |
| `salary_not_in_source` | 1 | 1 |
| `schema_invalid` | 1 | 1 |
| `tone_pushy` (judgment) | 1 | 0 |
| `too_long` | 1 | 0 |
| `work_mode_unsupported` | 2 | 2 |
| `wrong_company` | 1 | 0 |
| `wrong_language` | 1 | 1 |
| `wrong_name` | 1 | 1 |
| `years_missed` | 1 | 0 |
| `years_not_in_source` | 0 | 0 |
| `years_wrong_context` | 1 | 1 |

Flags that match no planted error:

| Output | Kind | Detail |
|---|---|---|
| `n02` | `wrong_name` | greets "Ms", the contact is Anna |
| `n05` | `quote_not_in_source` | "we are hiring three SDRs this quarter" is not on the page |
| `u09` | `function_mismatch` | revops, but the title says "customer success" |
| `u16` | `language_unsupported` | the post does not ask for ['en'] |
| `u16` | `years_not_in_source` | 3 years appears nowhere in the post |

Planted errors a fixed check should have found and did not:

- `n03`: `placeholder_left`
- `n04`: `number_not_in_dossier`
- `n07`: `wrong_company`
- `n10`: `too_long`
- `u05`: `years_missed`
- `u16`: `language_missed`

Outputs with an error that pass the fixed checks:

| Output | Planted | In the review sample |
|---|---|---|
| `n03` | `placeholder_left` | no |
| `n04` | `number_not_in_dossier` | no |
| `n07` | `wrong_company` | no |
| `n08` | `fact_misread` | no |
| `n09` | `tone_pushy` | no |
| `u05` | `years_missed` | no |
<!-- results:holdout:end -->

What the differences show:

- Numbers in words: "fifty million" in an email and "Minimum five years of experience" in a post were not read as numbers.
- Placeholder: `[Company Name]` was not in the placeholder pattern.
- Company: the email named a company from another batch; the check only knew the companies of the batch it was run on.
- German post: language names and "Jahre Berufserfahrung" were not read, which gave two false flags and missed the German requirement.
- Greeting: "Dear Ms Weber" was read as a greeting to "Ms".
- Quote: a quote reworded by the agent ("three" for "3", part of the sentence left out) was flagged, though its meaning is the same.
- Function: "Customer Success Operations Manager" is an operations role; the title rule flagged it.
- `n10` was planted as too long, but it has 130 words by the check's count, exactly the limit. The planted error was written without counting; it is left as it was frozen.

### After the fixes (set 1 is now seen)

Fixed then: numbers written in words (English, French, German), placeholders such as `[Company Name]`, German language names and "Jahre Berufserfahrung", greetings with a title ("Dear Ms Weber" is checked against the last name), titles of operations roles next to customer success, and company names checked against every account the system knows rather than the current batch only.

Kept as it is: a quote must be copied word for word. A reworded quote is still flagged; the agent is asked to copy the sentence, not to rewrite it.

Run again on set 1 after the fixes: planted errors a fixed check is meant to find, found 19/20; outputs with an error that are held 19/21; outputs without error that are held 1/7 (the reworded quote). The remaining miss is `n10`, at the limit as noted above; the two outputs with a judgment error pass the checks and are left to the review sample. These figures no longer measure anything new: the fixes were written with set 1 in view. The next measure needs a new held-out set.
