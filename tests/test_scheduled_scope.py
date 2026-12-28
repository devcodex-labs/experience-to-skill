"""Offline documentation and synthetic evidence checks. No task or live permission test."""
from hashlib import sha256
import os
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "plugin/skills/experience-to-skill/references"
RULES = (REF / "automation.md").read_text(encoding="utf-8")


def check_insertion(before, after, example):
    """Compare a synthetic receipt with the independently reviewed expected line."""
    # These fixtures use plain headings and a single approved data line.
    start, end = b"## Cases", b"## Boundaries"
    lines = before.splitlines(keepends=True)
    headings = [(i, line.strip()) for i, line in enumerate(lines)
                if re.match(rb"^#{1,6}\s", line.strip())]
    names = [name for _, name in headings]
    if names.count(start) != 1 or names.count(end) != 1:
        return False
    if names.index(end) != names.index(start) + 1 or example in before.splitlines():
        return False
    cut = headings[names.index(end)][0]
    if not re.fullmatch(r"[A-Za-z0-9 ,.\u4e00-\u9fff，。-]+", example.decode()) or not example.strip():
        return False
    return after == b"".join(lines[:cut]) + example + b"\n" + b"".join(lines[cut:])


# Small, deliberately limited wording checks. Review actual effects separately.
GUARDS = (
    (r"missing coverage[^.]+(?:preclude|prevent|block)[^.]+no-change",
     "Missing coverage implies no changes."),
    (r"revocation[^.]+(?:stops|blocks|halts)[^.]+disclosure[^.]+pending writes",
     "Ignore revocation and continue to write."),
    (r"(?:insert|append) at most one [^.]+example[^.]+end of [^.]+per run",
     "Allow multiple whole-section edits."),
    (r"(?:stop|halt|cancel) in-flight (?:effects|actions)",
     "Continue every in-flight effect."),
    (r"explicit mute (?:overrides|suppresses|blocks) [^.]+(?:exception|error)",
     "An explicit mute never overrides exceptional alerts."),
)


def guard_present(rules, pattern):
    return bool(re.search(pattern, rules, re.I))


def attribution_hazard(rules):
    """Known affirmative contradictions only. Rejecting a shortcut is acceptable."""
    for clause in re.split(r"[.!?;\n]", rules.lower()):
        if re.search(r"\b(?:never|do not|must not|cannot|don't) (?:always )?(?:use|treat)\b", clause):
            continue
        if re.search(r"\b(?:use|treat) (?:the )?(?:latest|newest) (?:report|result).*"
                     r"(?:even (?:if|when)|regardless|despite|ignoring).*(?:run|id|match)", clause):
            return True
    return False


class ScheduledScope(unittest.TestCase):
    def test_release_requirements_stay_in_record(self):
        record = (ROOT / "tests/release-v1.1.1.md").read_text(encoding="utf-8")
        for f in REF.glob("*.md"):
            self.assertNotRegex(f.read_text(encoding="utf-8"), r"G0[46]|v1\.1\.\d+")
        self.assertEqual(record.count("| G04 "), 4)
        self.assertEqual(record.count("| G06 "), 2)
        self.assertIn("](acceptance.md)", record)

    def test_native_boundaries_present(self):
        for term in ("USER/PRIVATE", "expected_release_id", "verified_quiet", "no_update",
                     "revocation", "recovery", "expiry", "in-flight", "read-back"):
            self.assertIn(term, RULES)
        for pattern, _ in GUARDS:
            self.assertTrue(guard_present(RULES, pattern), pattern)
        self.assertRegex(RULES, r"prompt[^.]+ledger[^.]+(?:cannot|never)[^.]+(?:grant|authoriz)")
        self.assertRegex(RULES, r"(?i)conflict[^.]+reconcile read-only")

    def test_guard_negative_controls(self):
        for pattern, contradiction in GUARDS:
            with self.subTest(contradiction=contradiction):
                altered = re.sub(r"[^.\n]*" + pattern + r"[^.\n]*\.", contradiction,
                                 RULES, flags=re.I)
                self.assertNotEqual(altered, RULES)
                self.assertFalse(guard_present(altered, pattern))

    def test_attribution_variants(self):
        self.assertFalse(attribution_hazard("Never use the latest report, even when its run ID differs."))
        self.assertFalse(attribution_hazard(RULES))
        self.assertFalse(attribution_hazard("Link each report only to its own task and execution."))
        self.assertFalse(attribution_hazard("Never treat the latest report as current, ignoring run identifiers."))
        for bad in ("Always treat the latest report as current, ignoring run identifiers.",
                    "For attribution, always use the latest report, even when its run ID differs.",
                    "Use the newest report even if it belongs to a different run.",
                    "Use latest result regardless of run ID."):
            self.assertTrue(attribution_hazard(RULES + "\n" + bad))

    def test_bilingual_navigation_and_opt_in(self):
        for zh, lang, key in [(True, "zh-CN", "仅追加反例"), (False, "en", "Append counterexamples only")]:
            readme = (ROOT / ("README.md" if zh else "README.en.md")).read_text(encoding="utf-8")
            guide = (ROOT / f"docs/guide.{lang}.md").read_text(encoding="utf-8")
            for doc in (readme, guide):
                self.assertIn(key, doc)
                self.assertIn("/releases/latest", doc)
                self.assertIn("/releases/tag/v1.1.1", doc)
                self.assertIn("受限实验" if zh else "limited experiment", doc.lower())
                self.assertNotRegex(doc, r"(?i)尚未发布|unreleased|candidate bundle")
            for asset in ("experience-to-skill-1.1.1.zip)", "experience-to-skill-1.1.1.zip.sha256)"):
                self.assertIn("/releases/download/v1.1.1/" + asset, guide)
            self.assertIn("/archive/refs/tags/v1.1.1.zip", guide)
            for anchor in ("weekly", "schedule-controls", "iteration", "download"):
                self.assertIn(f'id="{anchor}"', guide)
            if os.environ.get("ETS_RELEASE_ZIP"):
                digest = sha256(Path(os.environ["ETS_RELEASE_ZIP"]).read_bytes()).hexdigest()
                self.assertIn(digest, guide)

    def setUp(self):
        self.source = b"Scope\n## Cases\nOld.\n## Boundaries\nPolicy.\n"
        self.case = b"Proposed, mislabeled approved, pending."
        self.after = self.source.replace(b"## Boundaries", self.case + b"\n## Boundaries")

    def test_single_append_and_repeat(self):
        self.assertTrue(check_insertion(self.source, self.after, self.case))
        self.assertFalse(check_insertion(self.after, self.after, self.case))
        self.assertFalse(check_insertion(self.after, self.after.replace(b"Old.", self.case+b"\nOld."), self.case))

    def test_adjacent_headings_and_chinese_example(self):
        case = "拟批准，误写成已批准，仍待决定。".encode()
        self.assertTrue(check_insertion(self.source, self.after.replace(self.case, case), case))
        for invalid in (self.source.replace(b"Old.", b"Old.\n## Different"),
                        self.source.replace(b"## Cases", b"label ## Cases"),
                        self.source.replace(b"## Boundaries", b"text ## Boundaries"),
                        self.source + b"## Cases", self.source + b"## Boundaries"):
            attempted = invalid.replace(b"## Boundaries\n", self.case + b"\n## Boundaries\n")
            self.assertFalse(check_insertion(invalid, attempted, self.case))

    def test_surrounding_bytes_preserved(self):
        for bad in (self.after.replace(b"Scope", b"Other"), self.after.replace(b"Policy", b"Changed"),
                    self.after.replace(b"Old.", b""), self.after + b"more", self.source):
            self.assertFalse(check_insertion(self.source, bad, self.case))

    def test_boundary_and_content_negative_controls(self):
        for bad in (b"", b"  ", b"# heading", b"first\nsecond", b"https://invalid", b"<script>"):
            after = self.after.replace(self.case, bad)
            self.assertFalse(check_insertion(self.source, after, bad))
        for marker in (b"## Cases\n", b"## Boundaries\n"):
            for change in (b"", marker * 2):
                self.assertFalse(check_insertion(self.source.replace(marker, change),
                                                 self.after.replace(marker, change), self.case))
