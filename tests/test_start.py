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
        ("已授权", "already authorized"), ("怎么用", "how to use"),
    ]
    if re.search(r"自动修[改订]|自动改技能|automatic edits|automatically edit", prompt, re.I):
        raise ValueError("Upfront permission request in the starter prompt")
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
            REF.parent / "SKILL.md": ("Never ask about hypothetical future edits", "Review and suggest by default"),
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
                     "docs/start-v1.2.1.md", "docs/release-v1.2.1.md"]:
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
