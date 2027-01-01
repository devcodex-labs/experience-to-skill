"""Offline authoring contract. These checks do not measure host selection."""
from hashlib import sha256
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "plugin/skills/experience-to-skill"
AUTHOR = (SKILL / "references/personal-assets.md").read_text(encoding="utf8")
VERIFY = (SKILL / "references/verification.md").read_text(encoding="utf8")
REVIEW = VERIFY.split("## Name-only review\n", 1)[1].split("\n## ", 1)[0]


class DiscoveryContract(unittest.TestCase):
    def test_generation_path_and_contrast(self):
        main = (SKILL / "SKILL.md").read_text(encoding="utf8")
        self.assertIn("check the name alone", main)
        self.assertIn("[name-only review](verification.md)", AUTHOR)
        self.assertIn("action-and-object name", AUTHOR)
        self.assertIn("Lead the English description with the primary task", AUTHOR)
        self.assertIn("nearest exclusion", AUTHOR)
        self.assertIn("reuse an existing match", AUTHOR)
        self.assertIn("Check line items against an invoice total. Skip duplicate detection.", AUTHOR)

    def test_unchanged_identity_and_authority(self):
        self.assertIn("preserve its name, path and references unless a rename is separately authorized", AUTHOR)
        self.assertIn("scheduled review or example edit alone grants no rename permission", AUTHOR)
        self.assertIn("Do not block unrelated edits", REVIEW)
        self.assertIn("For an example-only edit preserve existing selection", AUTHOR)

    def test_blind_pass_precedes_description_review(self):
        blind, full = REVIEW.split("Reveal descriptions", 1)
        for term in ("natural request", "paraphrase", "nearby task", "explicit opt-out",
                     "Hide descriptions, labels, examples and instructions", "A tie is unresolved"):
            self.assertIn(term, blind)
        self.assertIn("opening phrase and the exclusion", full)
        self.assertIn("record the name ambiguity", full)

    def test_evidence_boundaries(self):
        for phrase in ("separate explicit selection from natural use", "successful instruction loading",
                       "mentions in the response", "task quality", "target version and turn",
                       "Without reliable evidence report unknown"):
            self.assertIn(phrase, REVIEW)

    def test_example_names_and_bilingual_parity(self):
        examples = ("check-invoice-totals", "detect-duplicate-invoices")
        for name in examples:
            self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
            self.assertLessEqual(len(name), 64)
            self.assertIn(name, AUTHOR)
        for lang in ("zh-CN", "en"):
            guide = (ROOT / f"docs/guide.{lang}.md").read_text(encoding="utf8")
            for name in examples:
                self.assertIn(name, guide)
            self.assertIn("release-v1.2.6.md", guide)

    def test_candidate_document_hashes(self):
        record = (ROOT / "tests/release-v1.2.6.md").read_text(encoding="utf8")
        for name in ("README.md", "README.en.md"):
            self.assertEqual(re.findall(r"^" + re.escape(name) + r" SHA-256: (.*)$", record, re.M),
                             [sha256((ROOT / name).read_bytes()).hexdigest()])
