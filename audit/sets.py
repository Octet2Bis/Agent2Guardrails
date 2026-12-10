"""Load a fixture set (fixtures/<name>.py) as plain dictionaries."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

from dataclasses import asdict

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "fixtures"


def load(name: str) -> dict:
    if str(FIXTURES) not in sys.path:
        sys.path.insert(0, str(FIXTURES))
    path = FIXTURES / f"{name}.py"
    if not path.exists():
        raise SystemExit(f"no fixture set {name!r} ({path})")
    spec = importlib.util.spec_from_file_location(f"fixture_set_{name}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    data = {
        "name": module.SET,
        "posts": {p.id: asdict(p) for p in module.POSTS},
        "triage": [asdict(t) for t in module.TRIAGE],
        "pages": {g.account: asdict(g) for g in module.PAGES},
        "drafts": [asdict(d) for d in module.DRAFTS],
    }
    ids = [o["id"] for o in data["triage"] + data["drafts"]]
    if len(ids) != len(set(ids)):
        raise SystemExit(f"duplicate output ids in set {name!r}")
    for t in data["triage"]:
        if t["post"] not in data["posts"]:
            raise SystemExit(f"{t['id']}: unknown post {t['post']}")
    for d in data["drafts"]:
        if d["account"] not in data["pages"]:
            raise SystemExit(f"{d['id']}: unknown page {d['account']}")
    return data


def without_answers(output: dict) -> dict:
    """The output as the checks see it: the planted errors are removed."""
    return {k: v for k, v in output.items() if k != "planted"}


def known_companies() -> list[str]:
    """Every company the system knows, across all sets: a stand-in for the
    CRM's account list. An email naming one of them for another account is
    flagged, whatever batch it came from."""
    names: set[str] = set()
    for path in sorted(FIXTURES.glob("*.py")):
        if path.stem in {"world", "__init__"}:
            continue
        data = load(path.stem)
        names |= {g["company"] for g in data["pages"].values()}
        names |= {p["company"] for p in data["posts"].values()}
    return sorted(names)
