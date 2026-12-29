"""Offline checks for package structure and synthetic evidence. No host operations."""

from collections import defaultdict
from datetime import date, timedelta
import json
import os
from pathlib import Path, PurePosixPath
import re
import unittest
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugin"
SKILL = Path("skills/experience-to-skill/SKILL.md")
REFERENCE_NAMES = {"contract", "experience", "personal-assets", "automation", "verification"}
REFERENCES = {SKILL.parent / f"references/{name}.md" for name in REFERENCE_NAMES}
PLUGIN_FILES = {Path("plugin.json"), SKILL, *REFERENCES}
ARCHIVE = os.environ.get("ETS_RELEASE_ZIP") or os.environ.get("ETS_CANDIDATE_ZIP")
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
ID_COUNTS = {"F": 16, "I": 34, "A": 38, "R": 11, "C": 14, "O": 8, "E": 18,
             "R5-": 9, "J": 9, "BIL": 2, "G": 8}


def read(relative):
    return (ROOT / relative).read_text(encoding="utf8")


def ids_in_table(markdown, prefix):
    return re.findall(r"^\|\s*(" + re.escape(prefix) + r"\d{2})\b", markdown, re.M)


def expected_ids(prefix, count):
    return [f"{prefix}{number:02d}" for number in range(1, count + 1)]


def identified(source, event):
    return all(isinstance(value, str) and value.strip() for value in (source, event))


def group_known(rows):
    grouped = defaultdict(set)
    for source, event, evidence in rows:
        if identified(source, event):
            grouped[source, event].add(evidence)
    return grouped


def count_synthetic_rows(case):
    """Classify supplied synthetic keys and check only the domain no-change prerequisite."""
    rows = case["rows"]
    current = group_known(rows)
    history = group_known(case["history"])
    revised_keys = {tuple(key) for key in case.get("revised_keys", [])}
    requested_history = case.get("requested_history")
    covered = case.get("covered_history")
    def valid_scope(items):
        return isinstance(items, list) and all(isinstance(s, str) and s.strip() for s in items)

    covered_history = set(covered) if valid_scope(covered) else set()
    # An empty requested list cannot erase the sources actually observed.
    observed = {source for source, _ in current}
    history_complete = (valid_scope(requested_history) and valid_scope(covered)
                        and covered_history.issuperset(requested_history)
                        and covered_history.issuperset(observed))
    unknown = sum(not identified(source, event) for source, event, _ in rows)
    additional = len(rows) - unknown - len(current)
    unchanged = revised = new = 0
    for key, evidence in current.items():
        if key in history:
            if evidence - history[key] or key in revised_keys:
                revised += 1
            else:
                unchanged += 1
        elif key[0] in covered_history:
            new += 1
        else:
            unknown += 1
    # Missing fixture flags default to false. Explicit null is unknown.
    change_or_uncertainty = any(
        case.get(field, False) is not False
        for field in ("candidate_decision_changed", "rule_value_changed", "coverage_changed", "unresolved_save")
    )
    no_material_change = (
        case.get("current_coverage_complete") is True
        and history_complete
        and not (revised or new or unknown or change_or_uncertainty)
    )
    return [len(rows), additional, unchanged, revised, new, unknown, no_material_change]


class PackageTests(unittest.TestCase):
    def test_inventory_and_no_symlinks(self):
        tree = list(PLUGIN.rglob("*"))
        self.assertFalse(any(path.is_symlink() for path in tree))
        self.assertEqual({path.relative_to(PLUGIN) for path in tree if path.is_file()}, PLUGIN_FILES)

    def test_manifest(self):
        manifest = json.loads(read("plugin/plugin.json"))
        self.assertEqual(set(manifest), {"$schema", "name", "version", "description", "author"})
        self.assertEqual(manifest["$schema"], SCHEMA)
        self.assertEqual(manifest["name"], SKILL.parent.name)
        self.assertEqual(manifest["version"], "1.2.0")
        self.assertIsInstance(manifest["description"], str)
        self.assertTrue(manifest["description"].strip())
        self.assertEqual(manifest["author"]["name"], "DevCodeX")

    def test_english_instructions_with_localized_examples(self):
        for path in sorted(PLUGIN_FILES):
            for line in (PLUGIN / path).read_text(encoding="utf8").splitlines():
                if path.name == "contract.md" and re.match(r"^\| I\d{2} ", line):
                    fields = line.split("|")
                    line = "|".join(fields[:2] + fields[3:])
                self.assertNotRegex(line, r"[\u4e00-\u9fff]", path.as_posix())

    def test_local_marketplace_uses_the_standard_plugin_root(self):
        marketplace = json.loads(read(".agents/plugins/marketplace.json"))
        self.assertEqual(marketplace["name"], "devcodex-labs")
        entry, = marketplace["plugins"]
        self.assertEqual(entry["name"], SKILL.parent.name)
        self.assertEqual(entry["source"], {"source": "local", "path": "./plugin"})
        self.assertEqual(entry["policy"], {"installation": "AVAILABLE", "authentication": "ON_INSTALL"})

    def test_packaged_reference_contains_the_complete_license(self):
        verification = SKILL.parent / "references/verification.md"
        expected = b"\n## License\n\n" + (ROOT / "LICENSE").read_bytes()
        self.assertTrue((PLUGIN / verification).read_bytes().endswith(expected))

    def test_archive_inventory_integrity_and_source_bytes(self):
        if ARCHIVE is None:
            self.skipTest("Source-only checks. Set ETS_CANDIDATE_ZIP or ETS_RELEASE_ZIP to compare package bytes.")
        with ZipFile(ARCHIVE) as archive:
            self.assertIsNone(archive.testzip())
            names = archive.namelist()
            self.assertEqual(len(names), len(PLUGIN_FILES))
            self.assertEqual(set(names), {path.as_posix() for path in PLUGIN_FILES})
            for name in names:
                with self.subTest(path=name):
                    path = PurePosixPath(name)
                    self.assertFalse(path.is_absolute() or ".." in path.parts)
                    self.assertEqual(archive.read(name), (PLUGIN / name).read_bytes())
                    self.assertLess(len(archive.read(name)), 2**20)
                    archive.read(name).decode("utf8")

    def test_reference_routes_and_no_private_artifact_markers(self):
        entry = (PLUGIN / SKILL).read_text(encoding="utf8")
        names = re.findall(r"\]\(references/([a-z-]+)\.md\)", entry)
        self.assertEqual(sorted(names), sorted(REFERENCE_NAMES))
        denied = re.compile(r"libfile_|rollout-|/root/|CodexBridge|thread-[0-9a-f]{4,}|BEGIN PRIVATE KEY")
        for source in PLUGIN_FILES:
            with self.subTest(path=source.as_posix()):
                self.assertIsNone(denied.search((PLUGIN / source).read_text(encoding="utf8")))

    def test_relative_document_links(self):
        for path in [ROOT / "README.md", ROOT / "README.en.md",
                     *sorted((ROOT / "docs").glob("*.md")), *sorted((ROOT / "tests").glob("*.md")),
                     *[PLUGIN / item for item in REFERENCES]]:
            text = path.read_text(encoding="utf8")
            for link in re.findall(r"\]\(([^)\s]+)\)", text):
                if not link.startswith(("https://", "#")):
                    with self.subTest(source=path.name, target=link):
                        self.assertTrue((path.parent / link.split("#")[0]).exists())


class ContractTests(unittest.TestCase):
    def assert_i07_text(self, contract):
        """Pin the approved public contract text for one high-risk intent."""
        line, = (line for line in contract.splitlines() if line.startswith("| I07 "))
        action, chinese, english, effects = [cell.strip() for cell in line.strip("|").split("|")]
        self.assertEqual(action, "I07 `capture`")
        self.assertEqual(chinese, "只保存这一条经验，不创建或修改技能。", "I07 Chinese input")
        self.assertEqual(
            english, "Save only this lesson. Do not create or change any skill.", "I07 English input"
        )
        self.assertEqual(
            effects,
            "Return a draft by default. Save and read back only with explicit save authorization "
            "and a verified existing private record target. Never create a plugin, skill, or task "
            "or change a skill through capture.",
            "I07 shared outcome",
        )

    def test_i07_save_only_contract(self):
        self.assert_i07_text((PLUGIN / SKILL.parent / "references/contract.md").read_text(encoding="utf8"))

    def test_i07_unsafe_english_and_outcome_rejected_independently(self):
        contract = (PLUGIN / SKILL.parent / "references/contract.md").read_text(encoding="utf8")
        original = next(line for line in contract.splitlines() if line.startswith("| I07 "))
        cases = (
            (3, "Save this lesson and create a skill afterward.", "I07 English input"),
            (4, "Create a plugin without authorization.", "I07 shared outcome"),
        )
        for column, unsafe, expected_failure in cases:
            with self.subTest(column=column):
                cells = original.split("|")
                cells[column] = f" {unsafe} "
                altered = contract.replace(original, "|".join(cells), 1)
                self.assertNotEqual(altered, contract)
                with self.assertRaisesRegex(AssertionError, expected_failure):
                    self.assert_i07_text(altered)

    def test_historical_matrix_ids_and_fields(self):
        matrix = read("tests/acceptance.md")
        for prefix, count in ID_COUNTS.items():
            with self.subTest(prefix=prefix):
                self.assertEqual(ids_in_table(matrix, prefix), expected_ids(prefix, count))
        for line in matrix.splitlines():
            if re.match(r"^\| (?:[FIARCOEJG]|R5-|BIL)\d{2} \|", line):
                fields = [field.strip() for field in line.strip("|").split("|")]
                self.assertEqual(len(fields), 5, line)
                self.assertTrue(all(fields), line)
                self.assertTrue(fields[-1].strip(), line)

    def test_intents_have_paired_prompts_and_effects(self):
        contract = (PLUGIN / SKILL.parent / "references/contract.md").read_text(encoding="utf8")
        self.assertEqual(ids_in_table(contract, "I"), expected_ids("I", 34))
        for line in contract.splitlines():
            if re.match(r"^\| I\d{2}\b", line):
                command, chinese, english, outcome = [cell.strip() for cell in line.strip("|").split("|")]
                with self.subTest(intent=command[:3]):
                    self.assertIn("`", command)
                    self.assertRegex(chinese, r"[\u4e00-\u9fff]")
                    self.assertRegex(english, r"[a-zA-Z]{3,}")
                    self.assertTrue(outcome)

    def test_outputs_and_errors(self):
        contract = (PLUGIN / SKILL.parent / "references/contract.md").read_text(encoding="utf8")
        self.assertEqual(ids_in_table(contract, "O"), expected_ids("O", 8))
        self.assertEqual(ids_in_table(contract, "E"), expected_ids("E", 18))

    def test_nine_roles_have_paired_positive_and_negative_material(self):
        roles = read("tests/roles.md")
        self.assertEqual(ids_in_table(roles, "J"), expected_ids("J", 9))
        for line in roles.splitlines():
            if re.match(r"^\| J\d{2}\b", line):
                case, example, positive, negative, judgment = [cell.strip() for cell in line.strip("|").split("|")]
                with self.subTest(case=case):
                    self.assertTrue(example and judgment)
                    for pair in (positive, negative):
                        chinese, english = pair.split(" / ", 1)
                        self.assertRegex(chinese, r"[\u4e00-\u9fff]")
                        self.assertRegex(english, r"[a-zA-Z]{3,}")

    def test_semantic_walkthrough_evidence_is_labeled(self):
        walkthrough = read("tests/walkthrough.md")
        self.assertIn("执行者推演", walkthrough)
        self.assertEqual(ids_in_table(walkthrough, "W"), expected_ids("W", 33))
        self.assertEqual(ids_in_table(walkthrough, "J"), expected_ids("J", 9))
        self.assertEqual(ids_in_table(walkthrough, "I"), expected_ids("I", 34))

    def test_host_remediation_cases_are_present_and_pending(self):
        cases = read("tests/host-acceptance.md")
        self.assertIn("独立宿主执行", cases)
        self.assertEqual(re.findall(r"^## (RC\d{2})\b", cases, re.M), expected_ids("RC", 7))


class SyntheticReviewTests(unittest.TestCase):
    def test_d1_partitions_and_domain_no_change(self):
        cases = json.loads(read("tests/review-fixtures.json"))
        self.assertEqual(list(cases), expected_ids("S", 16))
        for name, case in cases.items():
            with self.subTest(case=name):
                actual = count_synthetic_rows(case)
                self.assertEqual(actual, case["expected"])
                self.assertEqual(actual[0], sum(actual[1:6]))

    def test_domain_no_change_requires_verified_history_scope(self):
        fixtures = json.loads(read("tests/review-fixtures.json"))
        duplicate = dict(fixtures["S02"])
        duplicate.pop("requested_history", None)
        cases = (
            ("scope omitted and no verified coverage", {"covered_history": []}, False),
            ("scope omitted with some verified coverage", {}, False),
            ("scope explicitly unknown", {"requested_history": None}, False),
            ("required source uncovered", {"requested_history": ["alpha"], "covered_history": []}, False),
            ("coverage explicitly unknown", {"requested_history": ["alpha"], "covered_history": None}, False),
            ("required sources fully covered", {"requested_history": ["alpha"]}, True),
        )
        for name, scope, no_change in cases:
            with self.subTest(scope=name):
                self.assertEqual(
                    count_synthetic_rows(duplicate | scope), [4, 1, 3, 0, 0, 0, no_change]
                )

        no_history_required = fixtures["S15"] | {"requested_history": [], "covered_history": []}
        self.assertEqual(count_synthetic_rows(no_history_required), [0, 0, 0, 0, 0, 0, True])

    def test_unverified_scope_or_state_blocks_no_change(self):
        duplicate = json.loads(read("tests/review-fixtures.json"))["S02"]
        for patch in ({"requested_history": [], "covered_history": []},
                      {"requested_history": ["beta"], "covered_history": ["beta"]},
                      {"current_coverage_complete": None}, {"coverage_changed": None},
                      {"candidate_decision_changed": None}, {"rule_value_changed": None},
                      {"unresolved_save": True}, {"unresolved_save": None}):
            with self.subTest(patch=patch):
                self.assertEqual(count_synthetic_rows(duplicate | patch), [4, 1, 3, 0, 0, 0, False])

    def test_unknown_scope_cannot_be_certified_by_matching_bad_data(self):
        cases = json.loads(read("tests/review-fixtures.json"))
        for bad in (["alpha", None], ["alpha", " "], "alpha", [["alpha"]]):
            with self.subTest(scope=bad):
                row = cases["S02"] | {"covered_history": bad, "requested_history": bad}
                self.assertIs(count_synthetic_rows(row)[-1], False)
        empty = cases["S15"] | {"requested_history": [], "covered_history": None}
        self.assertIs(count_synthetic_rows(empty)[-1], False)

    def test_unidentified_events_are_separate_pending_rows(self):
        case = json.loads(read("tests/review-fixtures.json"))["S02"]
        for row in (["alpha", "", "v1"], ["alpha", "  ", "v1"], ["", "1", "v1"], [None, "1", "v1"]):
            with self.subTest(row=row):
                self.assertEqual(count_synthetic_rows(case | {"rows": [row, row]}),
                                 [2, 0, 0, 0, 0, 2, False])

    def test_duplicate_rows_can_have_material_domain_changes(self):
        duplicate = json.loads(read("tests/review-fixtures.json"))["S02"]
        self.assertEqual(count_synthetic_rows(duplicate), [4, 1, 3, 0, 0, 0, True])
        for field in ("candidate_decision_changed", "rule_value_changed", "coverage_changed"):
            with self.subTest(change=field):
                self.assertEqual(
                    count_synthetic_rows(duplicate | {field: True}), [4, 1, 3, 0, 0, 0, False]
                )
        self.assertEqual(
            count_synthetic_rows(duplicate | {"current_coverage_complete": False}),
            [4, 1, 3, 0, 0, 0, False],
        )

    def test_competitor_readback_changes_the_delta(self):
        cases = json.loads(read("tests/review-fixtures.json"))
        before, readback = cases["S01"], cases["S02"]
        self.assertEqual(before["rows"], readback["rows"])
        self.assertEqual(count_synthetic_rows(before), [4, 1, 2, 0, 1, 0, False])
        self.assertEqual(count_synthetic_rows(readback), [4, 1, 3, 0, 0, 0, True])
        unreadable = before | {"history": [], "covered_history": []}
        self.assertEqual(count_synthetic_rows(unreadable), [4, 1, 0, 0, 0, 3, False])

    def test_known_calendar_anchor(self):
        monday = date.fromisoformat("2026-12-21")
        self.assertEqual(monday.weekday(), 0)
        friday = monday + timedelta(days=4)
        self.assertEqual(friday.isoformat(), "2026-12-25")
        self.assertEqual(friday.weekday(), 4)

    def test_forward_recovery_fixture_preserves_unrelated_edits(self):
        old_release = {"method": "verify trace", "exception": "preserve server validation"}
        current = {"method": "assume ownership", "exception": "preserve server validation",
                   "new_manual_note": "preserve input evidence", "sibling_skill": "separate goal"}
        expected = dict(current, method="verify trace")
        recovery_patch = {"method": old_release["method"]}
        actual = current | recovery_patch
        self.assertEqual(actual, expected)
        self.assertEqual(set(actual), set(current))
        self.assertEqual({key for key in current if actual[key] != current[key]}, {"method"})


if __name__ == "__main__":
    unittest.main()
