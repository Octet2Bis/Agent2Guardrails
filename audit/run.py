"""Run the fixed checks on a set of agent outputs and build the review queue.

    python -m audit.run                 # main set (dev)
    python -m audit.run --set holdout
    python -m audit.run --schema-only   # comparison point: schema validation alone

Writes out/<set>/flags.jsonl and out/<set>/review_queue.csv, and prints
a summary. An output with a flag is held: it is not used, and goes back
to the agent with the flag, or to a person (see docs/review-and-monitoring.md).
An output without a flag passes; a fixed share of those is sampled for
a person to read anyway.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path

from .draft_checks import check_draft
from .sets import ROOT, load, without_answers
from .triage_checks import check_schema, check_triage

CONFIG = ROOT / "audit" / "config.json"


def load_config() -> dict:
    return json.loads(CONFIG.read_text(encoding="utf-8"))


def sampled(output_id: str, rate: float) -> bool:
    """Stable sample: the same output is always in or always out."""
    h = int(hashlib.sha256(output_id.encode()).hexdigest()[:8], 16)
    return (h % 10_000) < rate * 10_000


def audit(data: dict, config: dict, schema_only: bool = False) -> dict:
    flags: list[dict] = []
    for t in data["triage"]:
        t = without_answers(t)
        post = data["posts"][t["post"]]
        flags += check_schema(t, config) if schema_only else check_triage(t, post, config)
    if not schema_only:
        companies = [g["company"] for g in data["pages"].values()]
        companies += [p["company"] for p in data["posts"].values()]
        companies = sorted(set(companies))
        for d in data["drafts"]:
            d = without_answers(d)
            flags += check_draft(d, data["pages"][d["account"]], companies, config)

    flagged = {f["output"] for f in flags}
    rate = config["review"]["sample_rate"]
    outputs = []
    for o in data["triage"] + data["drafts"]:
        if o["id"] in flagged:
            status = "held"
        elif sampled(o["id"], rate):
            status = "pass_sampled"
        else:
            status = "pass"
        outputs.append({"id": o["id"], "type": "triage" if "post" in o else "draft",
                        "model": o["model"], "tokens_in": o["tokens"][0],
                        "tokens_out": o["tokens"][1], "status": status})
    return {"flags": flags, "outputs": outputs}


def write(set_name: str, result: dict) -> Path:
    out = ROOT / "out" / set_name
    out.mkdir(parents=True, exist_ok=True)
    with (out / "flags.jsonl").open("w", encoding="utf-8") as f:
        for fl in result["flags"]:
            f.write(json.dumps(fl, ensure_ascii=False) + "\n")
    by_output: dict[str, list[dict]] = {}
    for fl in result["flags"]:
        by_output.setdefault(fl["output"], []).append(fl)
    with (out / "review_queue.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["output", "type", "status", "flags", "details"])
        for o in result["outputs"]:
            if o["status"] == "pass":
                continue
            fls = by_output.get(o["id"], [])
            w.writerow([o["id"], o["type"], o["status"],
                        ", ".join(sorted({x["kind"] for x in fls})),
                        " | ".join(x["detail"] for x in fls)])
    return out


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--set", default="dev")
    p.add_argument("--schema-only", action="store_true")
    args = p.parse_args()
    data = load(args.set)
    result = audit(data, load_config(), schema_only=args.schema_only)
    name = args.set + ("-schema-only" if args.schema_only else "")
    out = write(name, result)
    counts: dict[str, int] = {}
    for o in result["outputs"]:
        counts[o["status"]] = counts.get(o["status"], 0) + 1
    print(f"{len(result['outputs'])} outputs: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    for fl in result["flags"]:
        print(f"  {fl['output']:<5} {fl['kind']:<28} {fl['detail']}")
    print(f"written to {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
