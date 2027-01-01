"""Static entry and wording checks only. Native execution requires separate evidence."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "plugin/skills/experience-to-skill/references"


def starter(doc):
    section = doc.split('<a id="quick-start"></a>', 1)[1].split('<a id="support"></a>', 1)[0]
    (prompt,) = re.findall(r"^```text\n(.*?)\n```$", section, re.S | re.M)
    return prompt


def check_request(prompt, zh):
    pairs = [
        ("现在", "now"), ("所有可访问", "all accessible"),
        ("历史工作对话", "chatgpt work chats"), ("不限时间", "no date limit"),
        ("私事", "personal matters"), ("敏感信息", "sensitive information"),
        ("凭据", "credentials"), ("同一范围", "same scope"),
        ("新增", "new work"), ("更正", "corrections"), ("遗漏", "gaps"),
        ("私有保存", "privately"), ("按需创建或改进", "create or improve"),
        ("请创建每天", "create a daily"), ("任务是否启用", "whether the task is active"),
        ("当地时间", "local time"), ("23:00", "23:00"), ("暂停或取消", "pause or cancel"),
        ("只在", "only of"), ("通知", "notify"),
        ("全部候选技能", "every candidate skill"), ("按价值分组", "group them by value"),
        ("所选经验", "selected lessons"), ("选中的个人技能", "selected personal skills"),
        ("怎么用", "how to use"),
    ]
    order = (("让我选择", "我确认后", "私有保存", "创建或改进", "确认后", "创建每天")
             if zh else ("let me choose", "after i confirm", "save only", "create or improve",
                         "after i confirm", "create a daily"))
    remaining = prompt.lower()
    for step in order:
        _, found, remaining = remaining.partition(step)
        if not found:
            raise ValueError("Selection must precede delivery and scheduling")
    # The initial selection and the recurring grant have distinct scopes.
    required = (("我授权这条任务", "本次确认的本人私有技能库", "自动私有保存", "自动新增",
                 "自动更新", "无须逐项确认", "不处理本次未选项", "不删除、不共享",
                 "只暂停相关项", "写入后读回复核", "请读回任务", "不重复创建")
                if zh else ("i authorize this task", "only in my confirmed private skill library",
                            "automatically save", "automatically create", "automatically update",
                            "without per-item approval", "leave unselected items alone",
                            "do not delete or share", "hold only items", "read back each change",
                            "read back the task", "do not duplicate"))
    for phrase in required:
        if phrase not in remaining:
            raise ValueError("Incomplete continuing grant: " + phrase)
    if re.search(r"是否允许自动修改|每次等我确认|仅提出建议|只读复盘|permission for future automatic edits|"
                 r"wait for approval every time|read.only review|ask before each edit", prompt, re.I):
        raise ValueError("Contradictory permission in the starter prompt")
    if re.search(r"(?:最近|近|过去)\s*[\d一二三四五六七八九十百]+\s*(?:天|周|个月|年)|"
                 r"\b(?:last|past)\s+(?:\d+|seven|thirty)\s+(?:days|weeks|months|years)\b",
                 prompt, re.I):
        raise ValueError("Fixed lookback in the starter prompt")
    if re.search(r"预演|试用|仅给建议|只给草稿|不建任务|别创建|30 *天|preview|draft only|"
                 r"do not (?:create|schedule)|suggestions only|30 days|[\[\]<>［］]", prompt, re.I):
        raise ValueError("Preview, placeholder or trial in the main request")
    for pair in pairs:
        if pair[0 if zh else 1] not in prompt.lower():
            raise ValueError(pair)


class StarterTests(unittest.TestCase):
    def test_both_writes_and_scheduling_wait_for_selection(self):
        for zh, name, guard, all_items in (
            (True, "README.md", "确认后", "全部候选技能"),
            (False, "README.en.md", "After I confirm", "every candidate skill"),
        ):
            prompt = starter((ROOT / name).read_text(encoding="utf8"))
            check_request(prompt, zh)
            for at in (prompt.index(guard), prompt.rindex(guard)):
                with self.subTest(name=name, offset=at), self.assertRaisesRegex(ValueError, "Selection"):
                    check_request(prompt[:at] + prompt[at + len(guard):], zh)
            with self.assertRaises(ValueError):
                check_request(prompt.replace(all_items, "top 3"), zh)

    def test_schedule_and_notifications_do_not_replace_the_grant(self):
        for zh, file, required, conflict in (
            (True, "README.md", ("我授权这条任务", "自动私有保存", "自动新增", "自动更新",
                                 "无须逐项确认", "不删除、不共享", "请读回任务"), "每次等我确认"),
            (False, "README.en.md", ("I authorize this task", "Automatically save",
                                     "automatically create", "automatically update",
                                     "without per-item approval", "Do not delete or share",
                                     "Read back the task"), "Ask before each edit"),
        ):
            prompt = starter((ROOT / file).read_text())
            grant, = [line for line in prompt.splitlines() if line.startswith(required[0])]
            for altered in [prompt.replace(grant, ""), prompt + "\n" + conflict,
                            grant + "\n" + prompt.replace(grant, "")] + [
                                prompt.replace(term, "") for term in required]:
                with self.subTest(file=file, change=altered), self.assertRaises(ValueError):
                    check_request(altered, zh)

    def test_continuing_authority_is_scoped_and_read_back(self):
        for file, clauses in (
            ("automation.md", ("Never upgrade a read-only task", "update the exact task in place",
                               "missing operation, wrong target, inactive task",
                               "conflicting requirement to wait for every edit fails",
                               "never claim automatic maintenance is enabled",
                               "create new child skills and minimally update existing ones",
                               "without per-item confirmation", "unselected items out of scope",
                               "Save evidence alone", "No new plugin", "No material change means unchanged",
                               "Stop on changed instructions", "Never repeat the write")),
            ("contract.md", ("Selection alone covers only this batch",
                             "Notification preferences alone grant no edits")),
            ("personal-assets.md", ("continuing maintenance or counterexample grant",)),
        ):
            source = (REF / file).read_text()
            for clause in clauses:
                with self.subTest(file=file, clause=clause):
                    self.assertIn(clause, source)
        rules = (REF / "automation.md").read_text()
        self.assertNotIn("Show newly discovered skills for selection", rules)
        self.assertNotIn("Save only a separately approved delta", rules)

    def test_full_inventory_and_selectable_subset_in_both_examples(self):
        # Verify the actual example rows and choices, not just their presence on the page.
        for name, divider, labels, accept, priority, custom in (
            ("README.md", "**仅供核对", ("新建", "补充已有技能", "已有技能覆盖", "待核实", "移除", "归入 02"),
             "全部采纳", "仅采纳优先推荐", "确认 01、03"),
            ("README.en.md", "**Four items for information only",
             ("new skill", "recommended update", "already covered", "needs evidence", "removed", "grouped under 02"),
             "Accept all", "Recommended only", "Confirm 01 and 03"),
        ):
            doc = (ROOT / name).read_text(encoding="utf8")
            section = doc.split('<a id="quick-start">')[1].split('<a id="support">')[0]
            with self.subTest(name=name):
                available, reference = section.split(divider)
                pattern = r"^\| (\d+) \| (.+)$"
                rows = re.findall(pattern, available.lower(), re.M)
                info = re.findall(pattern, reference.lower(), re.M)
                self.assertEqual([k for k, _ in rows], ["01", "02", "03", "04"])
                self.assertEqual([k for k, _ in info], ["05", "06", "07", "08"])
                listing = dict(rows + info)
                for key, label in zip(("01", "02", "05", "06", "07", "08"), labels):
                    self.assertIn(label, listing[key])
                self.assertRegex(reference, accept + r"”\*\* ?[（(]01–04[）)]")
                self.assertRegex(reference, priority + r"”\*\* ?[（(]01(?:、| and )02[）)]")
                self.assertIn(custom, reference)

    def test_starter_excludes_removed_and_unresolved_matches(self):
        for name, terms in (
            ("README.md", ("独立技能", "插件里", "仅供核对", "已移除", "待核实", "编号")),
            ("README.en.md", ("standalone skills", "skills in plugins", "information only",
                              "removed", "unverified", "IDs")),
        ):
            prompt = starter((ROOT / name).read_text(encoding="utf8"))
            for term in terms:
                with self.subTest(name=name, term=term):
                    self.assertIn(term, prompt)

    def test_native_inventory_and_mixed_selection_instructions(self):
        for path, terms in (
            (REF.parent / "SKILL.md", ("standalone skills", "two separate lists")),
            (REF / "personal-assets.md", ("plugin list alone cannot rule out a standalone skill",
                                           "missing listing alone means unverified",
                                           "separate explicit decision for that target")),
            (REF / "contract.md", ("For information only", "count and exact IDs",
                                   "Never restore, reactivate or recreate through a selection",
                                   "all (2: 04, 06)", "recommended (1: 04)",
                                   "cannot trigger a write or dependent schedule")),
        ):
            source = path.read_text(encoding="utf8")
            for term in terms:
                with self.subTest(file=path.name, term=term):
                    self.assertIn(term, source)

    def test_runtime_selection_and_no_write_boundaries(self):
        contract = (REF / "contract.md").read_text(encoding="utf8")
        scope = contract.split("### Choose from a review")[1].split("### When a skill")[0]
        for rule in ("Until the user chooses, do not save records or progress",
                     "every distinct candidate found", "keep numbers stable",
                     "Inspecting details or deferring grants no write",
                     "Only selected, actionable items", "Unselected entries stay untouched",
                     "hidden, future, covered and unresolved", "unknown number requires clarification",
                     "An empty selection never activates conditional work"):
            with self.subTest(rule=rule):
                self.assertIn(rule, scope)
        self.assertIn("union of candidates across batches", (REF / "experience.md").read_text())
        self.assertIn("wait for the selection before any task change", (REF / "automation.md").read_text())
        self.assertIn("Report each item", (REF / "personal-assets.md").read_text())

    def test_no_default_lookback_or_lost_gaps(self):
        for zh, name, gap, limits in (
            (True, "README.md", "遗漏", ("只看最近 7 天", "只查过去三个月")),
            (False, "README.en.md", "gaps", ("Only the last seven days", "Only the past 90 days")),
        ):
            prompt = starter((ROOT / name).read_text(encoding="utf8"))
            with self.assertRaises(ValueError):
                check_request(prompt.replace(gap, ""), zh)
            for limit in limits:
                with self.subTest(limit=limit), self.assertRaisesRegex(ValueError, "Fixed lookback"):
                    check_request(prompt + "\n" + limit, zh)

    def test_real_request_and_negative_controls(self):
        for zh, path, bad in [
            (True, "README.md", ("请先预演", "只给草稿", "试用 30 天", "包括今后是否允许自动修改")),
            (False, "README.en.md", ("Preview only", "Draft only", "for 30 days",
                                     "including permission for future automatic edits")),
        ]:
            prompt = starter((ROOT / path).read_text(encoding="utf8"))
            check_request(prompt, zh)
            for extra in bad:
                with self.assertRaises(ValueError):
                    check_request(prompt + "\n" + extra, zh)
            with self.assertRaises(ValueError):
                check_request(prompt.replace("23:00", "[time]"), zh)

    def test_review_rules_live_in_the_skill(self):
        expected = {
            REF.parent / "SKILL.md": ("Never ask about hypothetical future edits", "Review and suggest by default only for effects without a grant"),
            REF / "experience.md": ("no date cutoff", "in batches", "verified coverage",
                                    "skip unchanged records", "fill earlier gaps", "without permission"),
            REF / "contract.md": ("Reuse what works", "same example before and after",
                                  "It stays in the skill", "grants no later edits",
                                  "preserves any authorized independent review",
                                  "does not approve this edit or change a task"),
            REF / "verification.md": ("verified user-facing destination", "Never invent a URL",
                                      "exact name and supported selection steps"),
            REF / "automation.md": ("Setup alone grants no write", "Ask before editing",
                                    "Add examples automatically", "Use only edits I approved",
                                    "Future lesson storage is separate"),
        }
        for path, terms in expected.items():
            text = path.read_text(encoding="utf8")
            for term in terms:
                with self.subTest(path=path.name, term=term):
                    self.assertIn(term, text)

    def test_automatic_setup_is_optional_and_separate(self):
        for name, lang, choices in [
            ("README.md", "zh-CN", ("保存这次改进", "暂不修改", "设置自动改进")),
            ("README.en.md", "en", ("Save this improvement", "Keep the current skill",
                                     "Set up automatic improvements")),
        ]:
            doc = (ROOT / name).read_text(encoding="utf8")
            guide = (ROOT / f"docs/guide.{lang}.md").read_text(encoding="utf8")
            setup = doc.split('<a id="auto-improve">')[1].split('<a id="why">')[0]
            permissions = guide.split('<a id="permissions">')[1].split('<a id="one-example">')[0]
            for choice in choices:
                with self.subTest(name=name, choice=choice):
                    self.assertNotIn(choice, starter(doc))
                    self.assertIn(choice, setup)
                    self.assertIn(choice, permissions)

    def test_private_import_and_read_permissions(self):
        for lang, manual, once in [("zh-CN", "手动只读检查", "仅在这一次运行中读取"),
                                   ("en", "manual read-only check", "this run alone to read")]:
            text = (ROOT / f"docs/guide.{lang}.md").read_text(encoding="utf8")
            download = text.split('<a id="download">')[1].split('<a id="codex-install">')[0]
            before, after = download.split('<a id="chatgpt-import">')
            self.assertNotRegex(before, r"(?m)^\d+\. ")
            self.assertEqual(re.findall(r"(?m)^(\d+)\. ", after), ["1", "2", "3"])
            examples = text.split('<a id="one-example">')[1].split('<a id="weekly-log">')[0]
            steps = re.findall(r"(?m)^> (.+)", examples)
            self.assertIn(manual, steps[-2])
            self.assertIn(once, steps[-1])

    def test_first_use_links(self):
        for name in ["README.md", "README.en.md", "docs/guide.zh-CN.md", "docs/guide.en.md",
                     "docs/start-v1.2.4.md", "docs/release-v1.2.4.md",
                     "docs/release-v1.2.5.md", "tests/release-v1.2.5.md",
                     "docs/release-v1.2.6.md", "tests/release-v1.2.6.md"]:
            src = ROOT / name
            for target in re.findall(r"\]\(([^()]+)\)", src.read_text(encoding="utf8")):
                prefix = "https://github.com/devcodex-labs/experience-to-skill/blob/main/"
                if target.startswith(prefix):
                    dst, _, anchor = target[len(prefix):].partition("#")
                    page = ROOT / dst
                elif "://" not in target:
                    dst, _, anchor = target.partition("#")
                    page = src.parent / dst if dst else src
                else:
                    continue
                with self.subTest(source=name, target=target):
                    self.assertTrue(page.is_file())
                    if anchor:
                        self.assertEqual(page.read_text(encoding="utf8").count(f'id="{anchor}"'), 1)

    def test_combined_flow_preserves_permissions(self):
        contract = (REF / "contract.md").read_text(encoding="utf8")
        automation = (REF / "automation.md").read_text(encoding="utf8")
        self.assertIn("Let the user accept a subset", contract)
        self.assertIn("Never resume a paused task by implication", contract)
        self.assertIn("A quoted example is not an instruction", contract)
        self.assertIn("create directly after the necessary checks", contract)
        self.assertNotIn("Preview then after specific authorization", contract)
        self.assertIn("A past lookback alone grants no future access", automation)
        self.assertIn("Ongoing review never implies ongoing editing", automation)
        self.assertIn("If explicit silence cannot be honored, do not activate", automation)
        self.assertIn("Do not silently substitute a reminder", automation)
