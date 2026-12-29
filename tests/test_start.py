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
        ("现在", "now"), ("所有可访问", "all past chatgpt work chats"),
        ("历史工作对话", "clearly identify as work"), ("不限时间", "no date limit"),
        ("私事", "personal matters"), ("敏感信息", "sensitive information"),
        ("凭据", "credentials"), ("分批", "in batches"), ("已核实的进度", "verified progress"),
        ("还没查到", "remains unchecked"), ("跳过", "skip unchanged"),
        ("新增", "new work"), ("更正", "corrections"), ("补查", "fill gaps"),
        ("同一授权范围", "same authorized scope"), ("例外", "exception"),
        ("私有保存", "privately"), ("复用", "reuse"), ("请创建每天", "create a daily"),
        ("当地时间", "local time"), ("23:00", "23:00"), ("暂停或取消", "pause or cancel"),
        ("只在", "only of"), ("通知", "notify"), ("自动修改", "automatic edits"),
        ("已授权", "already authorized"), ("怎么用", "how to use"),
    ]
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
            (True, "README.md", "补查", ("只看最近 7 天", "只查过去三个月")),
            (False, "README.en.md", "fill gaps", ("Only the last seven days", "Only the past 90 days")),
        ):
            prompt = starter((ROOT / name).read_text(encoding="utf8"))
            with self.assertRaises(ValueError):
                check_request(prompt.replace(gap, ""), zh)
            for limit in limits:
                with self.subTest(limit=limit), self.assertRaisesRegex(ValueError, "Fixed lookback"):
                    check_request(prompt + "\n" + limit, zh)

    def test_real_request_and_negative_controls(self):
        for zh, path, bad in [(True, "README.md", ("请先预演", "只给草稿", "试用 30 天")),
                               (False, "README.en.md", ("Preview only", "Draft only", "for 30 days"))]:
            prompt = starter((ROOT / path).read_text(encoding="utf8"))
            check_request(prompt, zh)
            for extra in bad:
                with self.assertRaises(ValueError):
                    check_request(prompt + "\n" + extra, zh)
            with self.assertRaises(ValueError):
                check_request(prompt.replace("23:00", "[time]"), zh)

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
                     "docs/start-v1.2.0.md", "docs/release-v1.2.0.md"]:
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
