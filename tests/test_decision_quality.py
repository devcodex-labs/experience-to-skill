"""Offline regression checks. Interpretation and host invocation need separate evidence."""
from pathlib import Path
import unittest

from test_candidate import count_synthetic_rows

REF = Path(__file__).resolve().parents[1] / "plugin/skills/experience-to-skill/references"


class DecisionQuality(unittest.TestCase):
    def test_corrections_keep_unaffected_constraints(self):
        text = (REF / "experience.md").read_text(encoding="utf8")
        for phrase in ("both manual and scheduled review", "A later suggestion alone changes nothing",
                       "supersedes only the conflicting part", "unresolved choices",
                       "one-time waiver", "independent draft", "publishing the draft"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_edit_the_failed_layer_only(self):
        text = (REF / "personal-assets.md").read_text(encoding="utf8")
        for phrase in ("fix the example", "adjust only the description", "keep its exclusions",
                       "cannot independently prove its source", "reconcile only affected fields",
                       "Preserve other decisions and coverage"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_counterexample_and_readback(self):
        text = (REF / "verification.md").read_text(encoding="utf8")
        for phrase in ("description, instructions, examples and actual read-back",
                       "fallback when that evidence is missing", "misleading example fails",
                       "Equal totals alone do not prove", "explicit opt-out",
                       "actual invocation separately from answer quality"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_group_counts_are_not_a_universal_oracle(self):
        # Synthetic business arithmetic, independent of the wording tests.
        people = {"a", "b", "c"}
        for groups, matches, complete, exclusive in (
            (({"a", "b"}, {"c"}), True, True, True),
            (({"a", "b"}, {"b", "c"}), False, True, False),
            (({"a"}, {"b"}), False, False, True),
            (({"a", "b"}, {"b"}), True, False, False),
        ):
            union = set.union(*groups)
            with self.subTest(groups=groups):
                self.assertEqual(sum(map(len, groups)) == len(people), matches)
                self.assertEqual(union == people, complete)
                self.assertEqual(groups[0].isdisjoint(groups[1]), exclusive)

    def test_new_repeat_changed_and_unknown_source(self):
        row = ["work", "event", "consumer converts"]
        for history, covered, expected in (
            ([], ["work"], [1, 0, 0, 0, 1, 0, False]),
            ([row], ["work"], [1, 0, 1, 0, 0, 0, True]),
            ([["work", "event", "owner unclear"]], ["work"], [1, 0, 0, 1, 0, 0, False]),
            ([], [], [1, 0, 0, 0, 0, 1, False]),
        ):
            with self.subTest(history=history, covered=covered):
                self.assertEqual(count_synthetic_rows(dict(
                    rows=[row], history=history, covered_history=covered,
                    requested_history=["work"], current_coverage_complete=True,
                )), expected)
