# ai-agent-audit

Work in progress. An audit of what two AI agents return: a triage agent that reads job posts and decides keep or drop, and an outreach agent that writes a short company dossier and a first email. Errors are planted in the agents' outputs; fixed checks in code look for them, a review sample covers what code cannot judge, and each kind of error gets an owner: the agent, a fixed rule, or a person.

Only fictional data is used in this repository. The agent outputs are written by hand, with their errors, so that what the checks should find is known in advance.

## Status

| Step | State |
|---|---|
| Fictional sources and agent outputs, errors planted and listed | done |
| Fixed checks on triage outputs and on dossiers and emails | done |
| Held outputs, review queue and a stable review sample | done |
| Error catalogue: agent, fixed rule or person | done ([docs/error-catalogue.md](docs/error-catalogue.md)) |
| Monitoring report: held share by check, by model, tokens per usable output | done |
| Offline evaluation on a held-out set, against schema validation alone | done: results and the differences found in [docs/evaluation.md](docs/evaluation.md) |

## Run

Requires Python 3.10 or later; no package to install.

```sh
python -m audit.run                 # run the checks on the main set, write out/dev/
python -m audit.run --set holdout   # same on the held-out set
python -m audit.evaluate            # compare the flags with the planted errors
python -m audit.report              # monitoring report for the run
python -m unittest discover -s tests -t .
```

The profile the triage decision follows, the length limit and the banned phrases are in `audit/config.json` (default configuration).

## Layout

- `fixtures/world.py`: how a source and an agent output are described
- `fixtures/dev.py`: the main set: job posts, company pages, agent outputs and their planted errors
- `fixtures/holdout.py`: the held-out set, kept apart for the evaluation
- `audit/text.py`: normalising text, reading numbers, telling English from French
- `audit/triage_checks.py`, `audit/draft_checks.py`: the fixed checks
- `audit/run.py`: runs the checks, holds flagged outputs, samples the others for review
- `audit/evaluate.py`: compares the flags with the planted errors
- `audit/report.py`: the monitoring report
- `docs/checks.md`: what each check looks at
- `docs/error-catalogue.md`: who should fix each kind of error, and why
- `docs/review-and-monitoring.md`: what happens to an output, what to watch, what to do
- `docs/evaluation.md`: how the evaluation is made, and the results
