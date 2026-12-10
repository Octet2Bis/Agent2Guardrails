# ai-agent-audit

A control layer for AI agents in a go-to-market stack: nothing an agent returns reaches the CRM or a prospect before it is checked. Fixed checks in code catch what can be checked word for word; a stable review sample covers what needs judgment; each kind of error gets an owner: the agent, a fixed rule, or a person. Measured on planted errors in fictional data.

## Why

Sales and RevOps teams now let agents qualify records, research accounts and draft first emails. An agent rarely fails in a visible way: it fills every field, with confidence. A company that closed its Berlin office is said to be opening one, "40 years of heritage" becomes 40 years of experience, an office twice a week becomes fully remote, an email greets the wrong person or quotes a figure the company never published. Validating the output's format, the check most pipelines have, sees none of this. A wrong fact in a first email can cost the meeting; a wrong field sends a record to the wrong queue.

Two fictional agents are audited here, one of each kind found in an outbound stack:

- a **qualification agent** that reads a record and returns fields with a keep or drop decision. In the demo the records are job posts (function, work mode, region, languages, years of experience, salary); the same checks apply to leads or accounts: each field must come from the source, and the decision must follow from the fields;
- a **research and outreach agent** that reads a company page and returns a short dossier, each fact with the sentence it comes from, and a first email.

## How it works

```mermaid
flowchart TD
    A["<b>Agent output</b><br/>qualified record, or account dossier + first email"] --> B["<b>Fixed checks in code</b><br/>schema · quotes · numbers · names · language · length"]
    B -- "a check flags it" --> H["<b>Held</b><br/>back to the agent once with the reason,<br/>then to a person if still flagged"]
    B -- "no flag" --> P["<b>Passed</b><br/>a stable 20% sample is read by a person"]
    H -- "error found by a check" --> C["<b>Error catalogue</b><br/>each kind of error has an owner"]
    P -- "error seen in review" --> C
    C --> R["<b>Report after each batch</b><br/>held share by check and by model · tokens per usable output"]
    classDef key fill:#e3eefb,stroke:#2f6fd0,stroke-width:2px,color:#111
    classDef out fill:#f3f3f3,stroke:#999,color:#333
    class B key
    class H out
```

Who fixes what follows three questions: can code decide it exactly, does the error cost a lot if it slips through, does the agent make it often.

```mermaid
flowchart LR
    E["<b>A kind of error</b>"] --> Q["<b>Can code decide it<br/>word for word?</b>"]
    Q -- "yes" --> R["<b>Fixed rule</b><br/>schema, quotes, numbers, names,<br/>the decision computed from the fields"]
    Q -- "partly: wordings vary" --> A["<b>Agent, with a rule as a guard</b><br/>the agent quotes the sentence it used,<br/>the rule catches the known wordings"]
    Q -- "no: it needs judgment" --> P["<b>Person</b><br/>a meaning reversed, the tone,<br/>a title that hides another job"]
```

The full table, kind by kind, is in [docs/error-catalogue.md](docs/error-catalogue.md).

## Example output

Some of the planted errors in the main fictional set, and what the checks say:

| Output | What the agent wrote | What the source says | Flag |
|---|---|---|---|
| t03 | years of experience: 40 | "Velmora carries 40 years of heritage… 2+ years of experience with lifecycle tools" | `years_wrong_context` |
| t20 | work mode: fully remote | "we meet at the Amsterdam office every Tuesday and Thursday" | `work_mode_unsupported` |
| t06 | salary: "55k EUR" | the post gives no salary | `salary_not_in_source` |
| m02 | "Hi Lukas," | the contact is Jonas Weber | `wrong_name` |
| m04 | "Congratulations on raising 12 million euros" | the dossier says 10 million | `number_not_in_dossier` |
| m05 | quote: "we plan to double the sales team in 2027" | not on the company page | `quote_not_in_source` |
| m09 | "Congratulations on the new Berlin office" | "This year we closed our Berlin office" | none: the quote is real, only reading it shows the meaning was reversed; left to the review sample |

`python -m audit.run` prints each flag with the words that show it, and writes the review queue to `out/<set>/review_queue.csv`.

## Offline evaluation

A held-out set (16 qualification outputs, 12 dossiers with their email, 22 planted errors) was written and committed before the checks were first run on it. First run, against schema validation alone:

| Measure | Fixed checks | Schema check only |
|---|---:|---:|
| Planted errors a fixed check is meant to find, found | 14/20 | 1/20 |
| Outputs with an error that are held | 15/21 | 1/21 |
| Outputs without error that are held | 3/7 | 0/7 |

The misses and false flags of that run (numbers written in words, a German post, "Dear Ms Weber") were then fixed. The method, the full tables and each difference are in [docs/evaluation.md](docs/evaluation.md). The agent outputs are written by hand, so that what the checks should find is known in advance; the same person wrote the checks and the planted errors, and no model is called. Token counts in the fixtures are illustrative.

## Run

Requires Python 3.10 or later; no package to install.

```sh
python -m audit.run                 # run the checks on the main set, write out/dev/
python -m audit.run --set holdout   # same on the held-out set
python -m audit.evaluate            # compare the flags with the planted errors
python -m audit.report              # monitoring report for the run
python -m unittest discover -s tests -t .
```

The profile the keep or drop decision follows, the length limit and the banned phrases are in `audit/config.json` (default configuration).

## Layout

| Path | What it holds |
|---|---|
| `fixtures/` | how a source and an agent output are described (`world.py`), the main set (`dev.py`) and the held-out set (`holdout.py`) |
| `audit/text.py` | normalising text, reading numbers in figures or words, telling English from French |
| `audit/triage_checks.py`, `audit/draft_checks.py` | the fixed checks |
| `audit/run.py` | runs the checks, holds flagged outputs, samples the others for review |
| `audit/evaluate.py` | compares the flags with the planted errors |
| `audit/report.py` | the monitoring report |
| `docs/` | [checks](docs/checks.md), [error catalogue](docs/error-catalogue.md), [review and monitoring](docs/review-and-monitoring.md), [evaluation](docs/evaluation.md) |

All companies, people, posts and pages are fictional; domains end in `.example`.
