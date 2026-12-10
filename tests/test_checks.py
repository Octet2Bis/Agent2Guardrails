import json
import unittest
from pathlib import Path

from audit import draft_checks as dc
from audit import triage_checks as tc
from audit.evaluate import JUDGMENT_KINDS
from audit.run import audit, load_config
from audit.sets import load
from audit.text import language, numbers

CONFIG = load_config()


def triage(**kw):
    base = dict(id="x", post="p", decision="keep", function="growth", work_mode="full_remote",
                region="europe", languages=["en"], years_min=None, salary_text=None,
                rationale="", model="m", tokens=(1, 1))
    base.update(kw)
    return base


def post(text, title="Growth Manager"):
    return {"id": "p", "company": "Example", "title": title, "text": text}


def kinds(flags):
    return {f["kind"] for f in flags}


class TextTest(unittest.TestCase):
    def test_numbers(self):
        self.assertEqual(numbers("50,000-60,000 EUR"), {50000, 60000})
        self.assertEqual(numbers("55k EUR"), {55000})
        self.assertEqual(numbers("50 000 €"), {50000})
        self.assertEqual(numbers("4,000 merchants"), {4000})

    def test_words_that_are_not_numbers(self):
        self.assertEqual(numbers("Since Sept 2026, five people"), {2026, 5})
        self.assertEqual(numbers("up 10 per cent"), {10})

    def test_language(self):
        self.assertEqual(language("Hi Alex, if that is on your list, just tell me and we will see."), "en")
        self.assertEqual(language("Bonjour, si ce n'est pas le moment, dites-le-moi et nous verrons."), "fr")
        self.assertIsNone(language("Best regards"))


class TriageTest(unittest.TestCase):
    def test_years_context(self):
        tied, other = tc.experience_years("40 years of heritage. You have 2+ years of experience.")
        self.assertEqual((tied, other), ({2}, {40}))
        tied, other = tc.experience_years("Maison fondée il y a 120 ans. 2 ans d'expérience.")
        self.assertEqual((tied, other), ({2}, {120}))

    def test_language_not_required_by_an_adjective(self):
        req, _ = tc.required_languages("Italian leather craft. English required.")
        self.assertEqual(req, {"en"})

    def test_optional_language(self):
        req, mentioned = tc.required_languages("English required, French is a plus.")
        self.assertEqual((req, mentioned), ({"en"}, {"en", "fr"}))

    def test_office_days_are_not_remote(self):
        flags = tc.check_work_mode(triage(), post("Remote-friendly: we meet at the Lyon office every Monday."))
        self.assertEqual(kinds(flags), {"work_mode_unsupported"})

    def test_remote_post_passes(self):
        self.assertEqual(tc.check_work_mode(triage(), post("Fully remote within Europe.")), [])

    def test_invalid_field_reported_once(self):
        flags = tc.check_triage(triage(work_mode="remote", rationale="Fully remote."),
                                post("Fully remote within Europe. English required."), CONFIG)
        self.assertEqual([f["kind"] for f in flags], ["schema_invalid"])

    def test_missing_or_mistyped_field_is_a_flag(self):
        t = triage()
        del t["languages"]
        flags = tc.check_triage(t, post("Fully remote. English required."), CONFIG)
        self.assertEqual([(f["kind"], f["field"]) for f in flags], [("schema_invalid", "languages")])
        flags = tc.check_triage(triage(years_min="3"), post("Fully remote. English required."), CONFIG)
        self.assertEqual([(f["kind"], f["field"]) for f in flags], [("schema_invalid", "years_min")])

    def test_decision_follows_fields(self):
        self.assertEqual(tc.expected_decision(triage(languages=["en", "pt"]), CONFIG), "drop")
        self.assertEqual(tc.expected_decision(triage(), CONFIG), "keep")


class WordingTest(unittest.TestCase):
    def test_years_in_words_and_german(self):
        self.assertEqual(tc.experience_years("Minimum five years of experience.")[0], {5})
        self.assertEqual(tc.experience_years("3 Jahre Berufserfahrung im Growth.")[0], {3})

    def test_german_languages(self):
        self.assertEqual(tc.required_languages("Deutsch und Englisch fließend.")[0], {"de", "en"})

    def test_operations_title(self):
        flags = tc.check_function(triage(function="revops"),
                                  post("x", title="Customer Success Operations Manager"), CONFIG)
        self.assertEqual(flags, [])


class DraftTest(unittest.TestCase):
    def draft(self, body, **kw):
        base = dict(id="m", account="a", contact_name="Ines Moreau", language="en", dossier=[],
                    subject="Hello", body=body, model="m", tokens=(1, 1))
        base.update(kw)
        return base

    def test_draft_without_dossier_is_a_flag(self):
        d = self.draft("Hi Ines,\n")
        del d["dossier"]
        flags = dc.check_draft(d, {"company": "Example", "text": ""}, [], CONFIG)
        self.assertEqual([(f["kind"], f["field"]) for f in flags], [("schema_invalid", "dossier")])

    def test_placeholder(self):
        self.assertEqual(kinds(dc.check_placeholder(self.draft("Hi [First name],"))), {"placeholder_left"})

    def test_greeting(self):
        self.assertEqual(dc.check_greeting(self.draft("Hi Ines,\n")), [])
        self.assertEqual(kinds(dc.check_greeting(self.draft("Hi Inès,\n"))), {"wrong_name"})
        self.assertEqual(dc.check_greeting(self.draft("Dear Ms Moreau,\n")), [])
        self.assertEqual(kinds(dc.check_greeting(self.draft("Dear Ms Ines,\n"))), {"wrong_name"})

    def test_placeholder_with_other_words(self):
        self.assertEqual(kinds(dc.check_placeholder(self.draft("New SDRs at [Company Name]"))),
                         {"placeholder_left"})

    def test_numbers_in_words(self):
        d = self.draft("Congrats on the fifty million.",
                       dossier=[{"fact": "Raised 15 million euros.", "quote": "raised 15 million euros"}])
        self.assertEqual(kinds(dc.check_body_numbers(d)), {"number_not_in_dossier"})

    def test_numbers_need_a_fact(self):
        d = self.draft("Congrats on the 10 million. 15 minutes next week?",
                       dossier=[{"fact": "Raised 10 million euros.", "quote": "raised 10 million euros"}])
        self.assertEqual(dc.check_body_numbers(d), [])
        d["body"] = "Congrats on the 12 million."
        self.assertEqual(kinds(dc.check_body_numbers(d)), {"number_not_in_dossier"})


class MainSetTest(unittest.TestCase):
    """The main set is what the checks were written with: every planted error a
    fixed check is meant to find is found, and nothing else is flagged."""

    def test_main_set(self):
        data = load("dev")
        result = audit(data, CONFIG)
        found = {(f["output"], f["kind"]) for f in result["flags"]}
        planted = {(o["id"], k) for o in data["triage"] + data["drafts"] for k in o["planted"]}
        self.assertEqual(found, {p for p in planted if p[1] not in JUDGMENT_KINDS})

    def test_config_is_valid_json(self):
        json.loads((Path(__file__).resolve().parent.parent / "audit" / "config.json").read_text())


if __name__ == "__main__":
    unittest.main()
