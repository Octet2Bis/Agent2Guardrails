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
