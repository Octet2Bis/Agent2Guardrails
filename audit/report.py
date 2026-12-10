"""Monitoring report for one run: what was held, by which check, by model,
and what it cost in tokens.

    python -m audit.report                # main set
    python -m audit.report --set holdout

Prints Markdown. Meant to run after each batch; docs/review-and-monitoring.md
says which numbers to watch and what to do when they move.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict

from .run import audit, load_config
from .sets import load


def report(set_name: str) -> str:
    data = load(set_name)
    result = audit(data, load_config())
    outputs = result["outputs"]
    by_status = Counter(o["status"] for o in outputs)
    usable = [o for o in outputs if o["status"] != "held"]

    lines = [f"# Audit run: set `{set_name}`", "",
             f"Outputs: {len(outputs)}. Held: {by_status['held']}. "
             f"Passed: {by_status['pass'] + by_status['pass_sampled']}, "
             f"of which sampled for review: {by_status['pass_sampled']}.", "",
             "## Held, by check", "", "| Check | Outputs held | Share of outputs |", "|---|---:|---:|"]
    held_by_kind: dict[str, set[str]] = defaultdict(set)
    for f in result["flags"]:
        held_by_kind[f["kind"]].add(f["output"])
    for kind, ids in sorted(held_by_kind.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        lines.append(f"| `{kind}` | {len(ids)} | {len(ids) / len(outputs):.0%} |")

    lines += ["", "## By model and output type", "",
              "| Model | Type | Outputs | Held | Tokens in / out per output | Tokens per usable output |",
              "|---|---|---:|---:|---:|---:|"]
    groups: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for o in outputs:
        groups[(o["model"], o["type"])].append(o)
    for (model, kind), rows in sorted(groups.items()):
        held = sum(o["status"] == "held" for o in rows)
        t_in = sum(o["tokens_in"] for o in rows)
        t_out = sum(o["tokens_out"] for o in rows)
        ok = len(rows) - held
        per_ok = f"{(t_in + t_out) / ok:,.0f}" if ok else "n/a"
        lines.append(f"| {model} | {kind} | {len(rows)} | {held} | "
                     f"{t_in / len(rows):,.0f} / {t_out / len(rows):,.0f} | {per_ok} |")
    lines += ["", f"Usable outputs: {len(usable)} of {len(outputs)}."]
    return "\n".join(lines)


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--set", default="dev")
    args = p.parse_args()
    print(report(args.set))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
