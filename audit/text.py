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


# Numbers written in words. "one", "un" and "une" are left out: they are
# far more often an article than a figure.
NUMBER_WORDS = {
    "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
    "ten": 10, "eleven": 11, "twelve": 12, "fifteen": 15, "twenty": 20, "thirty": 30,
    "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90,
    "hundred": 100,
    "deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "sept": 7, "huit": 8, "neuf": 9,
    "dix": 10, "douze": 12, "quinze": 15, "vingt": 20, "trente": 30, "quarante": 40,
    "cinquante": 50, "soixante": 60, "cent": 100,
    "zwei": 2, "drei": 3, "vier": 4, "fünf": 5, "sechs": 6, "sieben": 7, "acht": 8,
    "neun": 9, "zehn": 10,
}
# Not a number: a word followed by a figure ("Sept 2026", "Sept. 12") or "per cent".
_NUMBER_WORD = re.compile(r"(?<!per )\b(" + "|".join(NUMBER_WORDS) + r")\b(?!\.?\s*\d)", re.I)


def digits_for_words(text: str) -> str:
    """'five years' -> '5 years'."""
    return _NUMBER_WORD.sub(lambda m: str(NUMBER_WORDS[m.group(1).lower()]), text)


def numbers(text: str) -> set[float]:
    """Every number in the text, written in figures or in words; thousands
    separators removed, k expanded."""
    found: set[float] = set()
    text = digits_for_words(text)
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


def show(values: set[float]) -> str:
    """Numbers as a person writes them: 12, not 12.0."""
    return ", ".join(str(int(v)) if float(v).is_integer() else str(v) for v in sorted(values))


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
