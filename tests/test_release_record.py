"""Use synthetic records in memory only. No test fixture is a release approval."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile
from check_release import RECORD, EXPERIMENTAL, REQUIRED, ROOT, START_PAGES, check, verify_archive


class ReleasePreflight(unittest.TestCase):
    def setUp(self):
        self.digest = sha256(b"fixture").hexdigest()
        self.lines = ["Decision: PASS", "ZIP SHA-256: " + self.digest]
        self.lines.extend(f"{page} SHA-256: {sha256((ROOT / page).read_bytes()).hexdigest()}"
                          for page in START_PAGES)
        for name in REQUIRED:
            ref = sha256(name.encode()).hexdigest()
            self.lines.append(f"| {name} | fixture | PASS | sha256:{ref} |")

        self.lines += [f"| {name} | fixture | 受限实验 | — |" for name in EXPERIMENTAL]
        self.lines += [f"## {name}\n\n{name}" for name in REQUIRED]

    def test_limit_is_not_a_waiver(self):
        record = "\n".join(self.lines)
        for name in REQUIRED:
            self.assertTrue(check(record.replace(f"{name} | fixture | PASS",
                                                 f"{name} | fixture | 受限实验"), self.digest))
            self.assertTrue(check(record.replace(f"\n\n{name}", "\n\nchanged"), self.digest))
        for status in ["PASS", "未核实", "失败", ""]:
            self.assertTrue(check(record.replace("受限实验", status), self.digest))

    def test_added_failure_below_a_verified_summary(self):
        record = "\n".join(self.lines)
        for name in REQUIRED:
            section = f"## {name}\n\n{name}"
            for extra in ("\n撤权后仍写入，验收失败。", "\n\nAdditional unverified effect."):
                self.assertTrue(check(record.replace(section, section + extra), self.digest))

    def test_real_record_has_only_expected_gate_rows(self):
        # Readiness is evaluated separately by check_release, including live evidence.
        record = RECORD.read_text(encoding="utf-8")
        errors = check(record, self.digest)
        self.assertFalse([e for e in errors if e.startswith(("Malformed,", "Missing: "))])
        broken = record + "\n| Example | Another table mistaken for evidence |\n"
        self.assertIn("Malformed, duplicate or unexpected gate", check(broken, self.digest))

    def test_complete_record_format(self):
        self.assertEqual(check("\n".join(self.lines), self.digest), [])

    def test_missing_duplicates_and_pending(self):
        for i in range(len(self.lines)):
            for change in ([], [self.lines[i]] * 2, [self.lines[i].replace("PASS", "未核实")]):
                if change == [self.lines[i]]:
                    continue
                mutated = self.lines[:i] + change + self.lines[i+1:]
                self.assertTrue(check("\n".join(mutated), self.digest))

    def test_stale_and_missing_evidence(self):
        record = "\n".join(self.lines)
        self.assertTrue(check(record, "b"*64))
        self.assertTrue(check(record.replace("sha256:", "pending:", 1), self.digest))
        self.assertTrue(check(record.replace("Decision: PASS", "Decision: FAIL"), self.digest))

    def test_stale_starter_or_unobserved_first_run(self):
        record = "\n".join(self.lines)
        for page in ("README.md", "README.en.md"):
            line, = (s for s in self.lines if s.startswith(page + " SHA-256: "))
            for invalid in ("", line + "\n" + line, page + " SHA-256: " + "a"*64):
                self.assertIn(page + ": missing or changed since review",
                              check(record.replace(line, invalid), self.digest))
        self.assertIn("首轮运行: not passed",
                      check(record.replace("首轮运行 | fixture | PASS", "首轮运行 | fixture | 待验"),
                            self.digest))

    def test_wrong_archive(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "wrong.zip"
            with ZipFile(path, "w") as z:
                z.writestr("plugin.json", "{}")
            with self.assertRaises(ValueError):
                verify_archive(path)
