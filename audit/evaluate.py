"""Compare the flags with the errors planted in a set.

    python -m audit.evaluate                    # main set (dev): the outputs the checks were written with
    python -m audit.evaluate --set holdout      # a held-out set
    python -m audit.evaluate --set holdout --write   # also write the tables into docs/evaluation.md

A planted error is found when a check flags the same output with the
same kind. Kinds that need judgment (no fixed check exists for them)
are counted apart: they are left to the review sample on purpose.
"""

from __future__ import annotations

import argparse
import re
import sys

from .run import audit, load_config
from .sets import ROOT, load

JUDGMENT_KINDS = {"function_judgment", "fact_misread", "tone_pushy"}


def evaluate(set_name: str) -> str:
    data = load(set_name)
    config = load_config()
    full = audit(data, config)
    schema = audit(data, config, schema_only=True)
    outputs = data["triage"] + data["drafts"]
    planted = {o["id"]: set(o["planted"]) for o in outputs}

    def found(result: dict) -> set[tuple[str, str]]:
        return {(f["output"], f["kind"]) for f in result["flags"]}

    pairs = {(oid, k) for oid, kinds in planted.items() for k in kinds}
    fixed = {p for p in pairs if p[1] not in JUDGMENT_KINDS}
    judgment = pairs - fixed
    with_error = {oid for oid, kinds in planted.items() if kinds}
    clean = {oid for oid, kinds in planted.items() if not kinds}

    def held(result: dict) -> set[str]:
        return {o["id"] for o in result["outputs"] if o["status"] == "held"}

    def sampled(result: dict) -> set[str]:
        return {o["id"] for o in result["outputs"] if o["status"] == "pass_sampled"}

    f_full, f_schema = found(full), found(schema)
    h_full, h_schema = held(full), held(schema)
    extra = sorted(found(full) - pairs)
    escapes = sorted(with_error - h_full)

    lines = [
        f"Set `{set_name}`: {len(data['triage'])} triage outputs, {len(data['drafts'])} drafts; "
        f"{len(pairs)} planted errors in {len(with_error)} outputs, {len(clean)} outputs without error.",
        "",
        "| Measure | Fixed checks | Schema check only |",
        "|---|---:|---:|",
        f"| Planted errors a fixed check is meant to find, found | {len(fixed & f_full)}/{len(fixed)} | {len(fixed & f_schema)}/{len(fixed)} |",
        f"| Planted errors that need judgment, found | {len(judgment & f_full)}/{len(judgment)} | {len(judgment & f_schema)}/{len(judgment)} |",
        f"| Outputs with an error that are held | {len(with_error & h_full)}/{len(with_error)} | {len(with_error & h_schema)}/{len(with_error)} |",
        f"| Outputs without error that are held | {len(clean & h_full)}/{len(clean)} | {len(clean & h_schema)}/{len(clean)} |",
        f"| Flags that match no planted error | {len(extra)} | {len(found(schema) - pairs)} |",
        "",
        "By kind:",
        "",
        "| Kind | Planted | Found |",
        "|---|---:|---:|",
    ]
    kinds = sorted({k for _, k in pairs} | {k for _, k in extra})
    for k in kinds:
        n = sum(1 for p in pairs if p[1] == k)
        got = sum(1 for p in pairs if p[1] == k and p in f_full)
        mark = " (judgment)" if k in JUDGMENT_KINDS else ""
        lines.append(f"| `{k}`{mark} | {n} | {got} |")

    if extra:
        lines += ["", "Flags that match no planted error:", "", "| Output | Kind | Detail |", "|---|---|---|"]
        details = {(f["output"], f["kind"]): f["detail"] for f in full["flags"]}
        lines += [f"| `{o}` | `{k}` | {details[(o, k)]} |" for o, k in extra]

    missed_fixed = sorted(fixed - f_full)
    if missed_fixed:
        lines += ["", "Planted errors a fixed check should have found and did not:", ""]
        lines += [f"- `{o}`: `{k}`" for o, k in missed_fixed]

    if escapes:
        s = sampled(full)
        lines += ["", "Outputs with an error that pass the fixed checks:", "",
                  "| Output | Planted | In the review sample |", "|---|---|---|"]
        lines += [f"| `{o}` | {', '.join(f'`{k}`' for k in sorted(planted[o]))} | "
                  f"{'yes' if o in s else 'no'} |" for o in escapes]
    return "\n".join(lines)


def write_section(set_name: str, text: str) -> None:
    path = ROOT / "docs" / "evaluation.md"
    doc = path.read_text(encoding="utf-8")
    start, end = f"<!-- results:{set_name}:start -->", f"<!-- results:{set_name}:end -->"
    block = f"{start}\n{text}\n{end}"
    if start in doc:
        doc = re.sub(re.escape(start) + r".*?" + re.escape(end), lambda _: block, doc, flags=re.S)
    else:
        doc = doc.rstrip("\n") + "\n\n" + block + "\n"
    path.write_text(doc, encoding="utf-8")


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--set", default="dev")
    p.add_argument("--write", action="store_true")
    args = p.parse_args()
    text = evaluate(args.set)
    print(text)
    if args.write:
        write_section(args.set, text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
