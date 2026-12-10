"""Text helpers shared by the checks: normalising, numbers, words, language."""

from __future__ import annotations

import re
import unicodedata

_SPACES = re.compile(r"[\s  ]+")
_QUOTES = str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"',
                         "–": "-", "—": "-"})


def norm(text: str) -> str:
    """Lower case, one kind of quote and dash, single spaces."""
    text = unicodedata.normalize("NFC", text).translate(_QUOTES).lower()
    return _SPACES.sub(" ", text).strip()


# A number as written in a page or an email: 8, 50,000, 50 000, 55.000, 2.5, 55k.
_NUMBER = re.compile(r"(?<![\w.])(\d{1,3}(?:[ ,.  ]\d{3})+|\d+(?:[.,]\d{1,2})?)(\s?[kK]\b)?")


def numbers(text: str) -> set[float]:
    """Every number written in the text, thousands separators removed, k expanded."""
    found: set[float] = set()
    for m in _NUMBER.finditer(text.translate(_QUOTES)):
        raw, k = m.group(1), m.group(2)
        if re.fullmatch(r"\d{1,3}(?:[ ,.  ]\d{3})+", raw):
            value = float(re.sub(r"[ ,.  ]", "", raw))
        else:
            value = float(raw.replace(",", "."))
        if k:
            value *= 1000
        found.add(value)
    return found


def words(text: str) -> list[str]:
    return re.findall(r"[\w'’-]+", text)


def sentences(text: str) -> list[str]:
    return [s for s in re.split(r"(?<=[.!?;:])\s+|\n+", text) if s.strip()]


_STOP = {
    "en": {"the", "and", "to", "of", "for", "you", "your", "we", "is", "with", "on", "in",
           "that", "if", "would", "be", "a", "it", "this", "just", "me"},
    "fr": {"le", "la", "les", "des", "et", "pour", "vous", "votre", "nous", "est", "avec",
           "sur", "dans", "pas", "une", "un", "du", "ce", "si", "moi", "de"},
}


def language(text: str) -> str | None:
    """'en' or 'fr' from common short words; None when it cannot tell."""
    counts = {lang: 0 for lang in _STOP}
    for w in words(norm(text)):
        for lang, stop in _STOP.items():
            if w in stop:
                counts[lang] += 1
    best = max(counts, key=counts.get)
    others = [c for lang, c in counts.items() if lang != best]
    if counts[best] < 3 or counts[best] < 2 * max(others):
        return None
    return best
