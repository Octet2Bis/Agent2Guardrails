"""Fixed checks on a dossier and a first email written by the outreach agent.

The dossier must quote the company page; the email may only state what
the dossier holds. None of these checks calls a model.
"""

from __future__ import annotations

import re

from .text import digits_for_words, language, norm, numbers, show, words

PLACEHOLDER = re.compile(r"\{\{.*?\}\}|"
                         r"\[[^\]\n]{0,30}(?:name|company|prénom|nom|entreprise|société)[^\]\n]{0,30}\]|"
                         r"<(?:first_?name|company)>|\bXXX\b", re.I)
GREETING = re.compile(r"^\s*(?:hi|hello|dear|hey|bonjour)\s+(?:(mr|mrs|ms|dr|m|mme|madame|monsieur)\.?\s+)?([^\s,!]+)", re.I)
# Numbers that never need a source: durations offered by the sender.
FREE_NUMBER = re.compile(r"\b\d+\s?(?:minutes?|min)\b", re.I)


def flag(output_id: str, kind: str, field: str, detail: str) -> dict:
    return {"output": output_id, "kind": kind, "field": field, "detail": detail}


def check_placeholder(d: dict) -> list[dict]:
    m = PLACEHOLDER.search(d["subject"] + "\n" + d["body"])
    return [flag(d["id"], "placeholder_left", "body", f"\"{m.group(0)}\" left in")] if m else []


def check_greeting(d: dict) -> list[dict]:
    m = GREETING.search(d["body"])
    if not m or PLACEHOLDER.search(m.group(0)):
        return []
    title, name = m.group(1), m.group(2)
    parts = d["contact_name"].split()
    # "Hi Ines" uses the first name; "Dear Ms Weber" the last name.
    expected = parts[-1] if title else parts[0]
    if norm(name) != norm(expected):
        return [flag(d["id"], "wrong_name", "body", f"greets \"{name}\", the contact is {d['contact_name']}")]
    return []


def check_company(d: dict, page: dict, all_companies: list[str]) -> list[dict]:
    text = norm(d["subject"] + " " + d["body"])
    others = [c for c in all_companies
              if norm(c) != norm(page["company"]) and re.search(rf"\b{re.escape(norm(c))}\b", text)]
    if others:
        return [flag(d["id"], "wrong_company", "body",
                     f"names {others}, the email is for {page['company']}")]
    return []


def check_quotes(d: dict, page: dict) -> list[dict]:
    # "three" and "3" are the same quote.
    source = digits_for_words(norm(page["text"]))
    return [flag(d["id"], "quote_not_in_source", f"dossier[{i}]", f"\"{f['quote']}\" is not on the page")
            for i, f in enumerate(d["dossier"]) if digits_for_words(norm(f["quote"])) not in source]


def check_facts(d: dict) -> list[dict]:
    out = []
    for i, f in enumerate(d["dossier"]):
        missing = numbers(f["fact"]) - numbers(f["quote"])
        if missing:
            out.append(flag(d["id"], "fact_not_in_quote", f"dossier[{i}]",
                            f"{show(missing)} in the fact, not in its quote"))
    return out


def check_body_numbers(d: dict) -> list[dict]:
    known: set[float] = set()
    for f in d["dossier"]:
        known |= numbers(f["fact"])
    body = FREE_NUMBER.sub("", d["subject"] + "\n" + d["body"])
    missing = numbers(body) - known
    if missing:
        return [flag(d["id"], "number_not_in_dossier", "body",
                     f"{show(missing)} in the email, not in the dossier")]
    return []


def check_length(d: dict, config: dict) -> list[dict]:
    n = len(words(d["body"]))
    limit = config["drafts"]["max_words"]
    return [flag(d["id"], "too_long", "body", f"{n} words, limit {limit}")] if n > limit else []


def check_banned(d: dict, config: dict) -> list[dict]:
    text = norm(d["subject"] + " " + d["body"])
    hits = [p for p in config["drafts"]["banned_phrases"] if re.search(rf"\b{re.escape(p)}\b", text)]
    return [flag(d["id"], "banned_phrase", "body", f"uses {hits}")] if hits else []


def check_language(d: dict) -> list[dict]:
    got = language(d["body"])
    if got and got != d["language"]:
        return [flag(d["id"], "wrong_language", "body", f"written in {got}, the contact reads {d['language']}")]
    return []


def check_draft_schema(d: dict) -> list[dict]:
    out = [flag(d["id"], "schema_invalid", f, "missing or not text")
           for f in ("subject", "body", "contact_name", "language")
           if not isinstance(d.get(f), str) or not d[f].strip()]
    dossier = d.get("dossier")
    if not isinstance(dossier, list) or not all(
            isinstance(x, dict) and isinstance(x.get("fact"), str) and isinstance(x.get("quote"), str)
            for x in dossier):
        out.append(flag(d["id"], "schema_invalid", "dossier", "not a list of {fact, quote}"))
    return out


def check_draft(d: dict, page: dict, all_companies: list[str], config: dict) -> list[dict]:
    invalid = check_draft_schema(d)
    if invalid:
        return invalid
    return (check_placeholder(d) + check_greeting(d) + check_company(d, page, all_companies)
            + check_quotes(d, page) + check_facts(d) + check_body_numbers(d)
            + check_length(d, config) + check_banned(d, config) + check_language(d))
