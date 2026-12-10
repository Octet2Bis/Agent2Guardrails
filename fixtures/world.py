"""How a fictional source and an agent output are described.

Everything here is invented: companies, people, job posts, pages and
agent outputs. Domains end in .example, which never resolves.

Each agent output carries `planted`: the errors written into it on
purpose, with the field and the kind. The checks never read `planted`;
only the evaluation does.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Post:
    id: str
    company: str
    title: str
    text: str


@dataclass
class Triage:
    """What the triage agent returned for one job post."""
    id: str
    post: str
    decision: str  # keep | drop
    function: str
    work_mode: str  # full_remote | hybrid | onsite
    region: str  # europe | other
    languages: list[str]
    years_min: int | None
    salary_text: str | None
    rationale: str
    model: str = "model-small"
    tokens: tuple[int, int] = (1800, 220)  # input, output
    planted: list[str] = field(default_factory=list)  # error kinds written in on purpose


@dataclass
class Page:
    """A company page the outreach agent read."""
    account: str
    company: str
    text: str


@dataclass
class Fact:
    fact: str
    quote: str


@dataclass
class Draft:
    """What the outreach agent returned: a short dossier and a first email."""
    id: str
    account: str
    contact_name: str
    language: str  # en | fr
    dossier: list[Fact]
    subject: str
    body: str
    model: str = "model-large"
    tokens: tuple[int, int] = (2600, 380)
    planted: list[str] = field(default_factory=list)


def to_dict(obj) -> dict:
    from dataclasses import asdict
    return asdict(obj)
