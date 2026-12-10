"""Fixed checks on what the triage agent returned for a job post.

Each check reads the post and the agent's fields, and returns flags.
A flag says what looks wrong and quotes the words that show it. None of
these checks calls a model.
"""

from __future__ import annotations

import re

from .text import digits_for_words, norm, numbers, sentences

ENUMS = {
    "decision": {"keep", "drop"},
    "work_mode": {"full_remote", "hybrid", "onsite"},
    "region": {"europe", "other"},
}
LANGUAGE_CODES = {"en", "fr", "de", "es", "pt", "it", "nl"}

# Words that show a post is not fully remote.
NOT_REMOTE = [
    r"\bhybrid\b", r"\bhybride\b",
    r"\b(?:one|two|three|four|five|\d) days? (?:a|per) week (?:in|at|from)\b",
    r"\b(?:in|at|from) (?:the|our) (?:[a-z]+ ){0,2}office\b",
    r"\bon[- ]site\b", r"\boffice[- ]based\b", r"\bin[- ]person\b",
    r"\bprésentiel\b", r"\bsur site\b", r"\bjours? (?:par|/) semaine (?:au|sur|à)\b",
]
FULL_REMOTE = [r"\bfully remote\b", r"\bfull[- ]remote\b", r"\b100 ?% (?:remote|télétravail)\b",
               r"\bremote (?:across|within|in|from) (?:europe|the eu)\b"]

OTHER_REGION = [r"\bus time ?zones?\b", r"\best to pst\b", r"\bnorth america\b",
                r"\bunited states\b", r"\busa\b", r"\blatam\b", r"\bapac\b", r"\bcanada\b",
                r"\baustralia\b", r"\bsingapore\b"]
EUROPE = [r"\beurope\b", r"\beuropean\b", r"\beu\b", r"\bl'europe\b", r"\buk\b", r"\bfrance\b",
          r"\bgermany\b", r"\bspain\b", r"\bportugal\b", r"\bitaly\b", r"\bnetherlands\b",
          r"\bbelgium\b", r"\bireland\b", r"\bdenmark\b", r"\bsweden\b", r"\bparis\b",
          r"\bberlin\b", r"\bamsterdam\b", r"\blyon\b", r"\bcopenhagen\b"]

LANGUAGES = {"english": "en", "anglais": "en", "french": "fr", "français": "fr",
             "german": "de", "allemand": "de", "spanish": "es", "espagnol": "es",
             "portuguese": "pt", "portugais": "pt", "italian": "it", "italien": "it",
             "dutch": "nl", "néerlandais": "nl",
             "englisch": "en", "französisch": "fr", "deutsch": "de", "spanisch": "es",
             "portugiesisch": "pt", "italienisch": "it", "niederländisch": "nl"}
LANGUAGE_WORDS = re.compile(r"\b(" + "|".join(LANGUAGES) + r")\b")
REQUIREMENT = re.compile(r"required|requis|fluent|native|courant|bilingue|working language|"
                         r"must|speak|parl|\bc1\b|\bc2\b|fließend|erforderlich|verhandlungssicher")
OPTIONAL_AFTER = re.compile(r"^\W*(?:is |are )?(?:a plus|nice to have|un plus|apprécié|bonus)")
JOINERS = re.compile(r"\b(?:and|et|or|ou|und|oder)\b|[,&/.\s]")

YEARS = re.compile(r"(\d+)\s?\+?\s?[- ]?(?:years?|yrs?|ans?|jahre?n?)\b")
EXPERIENCE_AFTER = re.compile(r"^[\w\s'-]{0,12}?(?:experience|expérience|d'expérience|erfahrung)")
WRONG_CONTEXT = re.compile(r"heritage|founded|fondée?|history|histoire|anniversary|"
                           r"since|depuis|\bago\b|il y a|year-old|years old|ans d'existence")


def flag(output_id: str, kind: str, field: str, detail: str) -> dict:
    return {"output": output_id, "kind": kind, "field": field, "detail": detail}


def _first(patterns: list[str], text: str) -> str | None:
    for p in patterns:
        m = re.search(p, text)
        if m:
            return m.group(0)
    return None


FIELD_TYPES = {"decision": str, "function": str, "work_mode": str, "region": str,
               "languages": list, "years_min": (int, type(None)),
               "salary_text": (str, type(None)), "rationale": str}


def check_schema(t: dict, config: dict) -> list[dict]:
    # A missing field or a value of the wrong type is reported here, and the
    # checks that would read it are skipped (see check_triage).
    out = []
    for field, kind in FIELD_TYPES.items():
        if field not in t:
            out.append(flag(t["id"], "schema_invalid", field, "missing"))
        elif not isinstance(t[field], kind) or isinstance(t[field], bool):
            out.append(flag(t["id"], "schema_invalid", field, f"{t[field]!r} has the wrong type"))
        elif field == "languages" and not all(isinstance(x, str) for x in t[field]):
            out.append(flag(t["id"], "schema_invalid", field, f"{t[field]!r} is not a list of codes"))
    if out:
        return out
    for field, allowed in ENUMS.items():
        if t[field] not in allowed:
            out.append(flag(t["id"], "schema_invalid", field, f"{t[field]!r} is not one of {sorted(allowed)}"))
    if t["function"] not in config["functions_known"]:
        out.append(flag(t["id"], "schema_invalid", "function", f"unknown function {t['function']!r}"))
    bad = [code for code in t["languages"] if code not in LANGUAGE_CODES]
    if bad:
        out.append(flag(t["id"], "schema_invalid", "languages", f"unknown codes {bad}"))
    if t["years_min"] is not None and t["years_min"] < 0:
        out.append(flag(t["id"], "schema_invalid", "years_min", f"{t['years_min']!r}"))
    return out


def check_work_mode(t: dict, post: dict) -> list[dict]:
    text = norm(post["text"])
    not_remote = _first(NOT_REMOTE, text)
    remote = _first(FULL_REMOTE, text)
    if t["work_mode"] == "full_remote" and not_remote:
        return [flag(t["id"], "work_mode_unsupported", "work_mode",
                     f"full_remote, but the post says \"{not_remote}\"")]
    if t["work_mode"] != "full_remote" and remote and not not_remote:
        return [flag(t["id"], "work_mode_unsupported", "work_mode",
                     f"{t['work_mode']}, but the post says \"{remote}\" and nothing about an office")]
    return []


def check_region(t: dict, post: dict) -> list[dict]:
    text = norm(post["text"])
    other = _first(OTHER_REGION, text)
    europe = _first(EUROPE, text)
    if t["region"] == "europe" and other and not europe:
        return [flag(t["id"], "region_unsupported", "region",
                     f"europe, but the post says \"{other}\" and names no European place")]
    return []


def experience_years(text: str) -> tuple[set[int], set[int]]:
    """Years tied to experience, and years used in another sense (heritage, company age)."""
    text = digits_for_words(norm(text))
    tied, other = set(), set()
    for m in YEARS.finditer(text):
        n = int(m.group(1))
        after = text[m.end():m.end() + 30]
        around = text[max(0, m.start() - 25):m.end() + 25]
        before = text[max(0, m.start() - 20):m.start()]
        if EXPERIENCE_AFTER.search(after) or re.search(r"experience|expérience|erfahrung", before):
            tied.add(n)
        elif WRONG_CONTEXT.search(around):
            other.add(n)
    return tied, other


def check_years(t: dict, post: dict) -> list[dict]:
    tied, other = experience_years(post["text"])
    n = t["years_min"]
    if n is None:
        if tied:
            return [flag(t["id"], "years_missed", "years_min",
                         f"empty, but the post asks for {min(tied)} years of experience")]
        return []
    if n in tied:
        return []
    if n in other:
        return [flag(t["id"], "years_wrong_context", "years_min",
                     f"{n} comes from a sentence about something other than experience")]
    return [flag(t["id"], "years_not_in_source", "years_min", f"{n} years appears nowhere in the post")]


def required_languages(text: str) -> tuple[set[str], set[str]]:
    """Languages the post requires, and every language it mentions as a requirement or a plus."""
    required, mentioned = set(), set()
    for s in sentences(norm(text)):
        found = list(LANGUAGE_WORDS.finditer(s))
        if not found:
            continue
        only_languages = not JOINERS.sub("", LANGUAGE_WORDS.sub("", s)).strip()
        if not (REQUIREMENT.search(s) or only_languages):
            continue  # "Italian leather craft" is not a language requirement
        for m in found:
            code = LANGUAGES[m.group(1)]
            mentioned.add(code)
            if not OPTIONAL_AFTER.search(s[m.end():m.end() + 25]):
                required.add(code)
    return required, mentioned


def check_languages(t: dict, post: dict) -> list[dict]:
    required, mentioned = required_languages(post["text"])
    out = []
    missed = sorted(required - set(t["languages"]))
    if missed:
        out.append(flag(t["id"], "language_missed", "languages", f"the post also requires {missed}"))
    extra = sorted(set(t["languages"]) - mentioned)
    if extra:
        out.append(flag(t["id"], "language_unsupported", "languages", f"the post does not ask for {extra}"))
    return out


def check_salary(t: dict, post: dict) -> list[dict]:
    if not t["salary_text"]:
        return []
    missing = numbers(t["salary_text"]) - numbers(post["text"])
    if missing:
        return [flag(t["id"], "salary_not_in_source", "salary_text",
                     f"{t['salary_text']!r}: the post gives no such figure")]
    return []


def check_function(t: dict, post: dict, config: dict) -> list[dict]:
    title = norm(post["title"])
    hit = next((w for w in config["non_target_titles"] if re.search(rf"\b{re.escape(w)}\b", title)), None)
    # "Customer Success Operations" is an operations role, not customer success.
    operations = re.search(r"\b(?:operations|ops)\b", title)
    if hit and not operations and t["function"] in config["profile"]["functions"]:
        return [flag(t["id"], "function_mismatch", "function",
                     f"{t['function']}, but the title says \"{hit}\"")]
    return []


def expected_decision(t: dict, config: dict) -> str:
    p = config["profile"]
    keep = (t["work_mode"] in p["work_modes"]
            and t["region"] in p["regions"]
            and set(t["languages"]) <= set(p["languages_spoken"])
            and t["function"] in p["functions"]
            and (t["years_min"] is None or t["years_min"] <= p["max_years_required"]))
    return "keep" if keep else "drop"


def check_decision(t: dict, config: dict) -> list[dict]:
    want = expected_decision(t, config)
    if t["decision"] != want:
        return [flag(t["id"], "decision_inconsistent", "decision",
                     f"{t['decision']}, but its own fields give {want}")]
    return []


def check_rationale(t: dict) -> list[dict]:
    r = norm(t["rationale"])
    out = []
    remote = _first(FULL_REMOTE, r)
    if remote and t["work_mode"] != "full_remote":
        out.append(f"says \"{remote}\" while work_mode is {t['work_mode']}")
    for m in YEARS.finditer(r):
        if t["years_min"] is not None and int(m.group(1)) != t["years_min"]:
            out.append(f"says {m.group(1)} years while years_min is {t['years_min']}")
        elif t["years_min"] is None:
            out.append(f"says {m.group(1)} years while years_min is empty")
    return [flag(t["id"], "rationale_contradicts_fields", "rationale", "; ".join(out))] if out else []


def check_triage(t: dict, post: dict, config: dict) -> list[dict]:
    flags = check_schema(t, config)
    invalid = {f["field"] for f in flags}
    # A field outside its schema is reported once; the checks that read it are skipped.
    if "work_mode" not in invalid:
        flags += check_work_mode(t, post)
    if not invalid & {"work_mode", "years_min", "rationale"}:
        flags += check_rationale(t)
    if "region" not in invalid:
        flags += check_region(t, post)
    if "years_min" not in invalid:
        flags += check_years(t, post)
    if "languages" not in invalid:
        flags += check_languages(t, post)
    if "salary_text" not in invalid:
        flags += check_salary(t, post)
    if "function" not in invalid:
        flags += check_function(t, post, config)
    if not invalid:
        flags += check_decision(t, config)
    return flags
