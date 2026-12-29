"""Offline v1.2.1 release preflight. Independent review of evidence is still required."""
from hashlib import sha256
from pathlib import Path
import re
import sys
from zipfile import ZipFile, BadZipFile

ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "tests/release-v1.2.1.md"
START_PAGES = ("README.md", "README.en.md")
REQUIRED = ("首次使用与复用", "真实复盘设置", "首轮运行", "独立复核", "G04 变更边界", "G04 跨轮处理", "G04 授权与撤权", "G06 通知权限", "同版复核")
EXPERIMENTAL = ("G04 长期无人值守", "G06 静默与送达")


def check(record, digest):
    errors = []
    if not re.fullmatch(r"[0-9a-f]{64}", digest) or re.findall(
            r"^ZIP SHA-256: (.*)$", record, re.M) != [digest]:
        errors.append("Wrong or missing candidate digest")
    for name in START_PAGES:
        expected = sha256((ROOT / name).read_bytes()).hexdigest()
        if re.findall(r"^" + re.escape(name) + r" SHA-256: (.*)$", record, re.M) != [expected]:
            errors.append(name + ": missing or changed since review")
    if re.findall(r"^Decision: (.*)$", record, re.M) != ["PASS"]:
        errors.append("No final approval")
    seen = set()
    for line in record.splitlines():
        if not line.startswith("|") or line.startswith(("| 必验项 |", "|---")):
            continue
        fields = [v.strip() for v in line.split("|")[1:-1]]
        if (len(fields) != 4 or not line.endswith("|")
                or fields[0] not in REQUIRED + EXPERIMENTAL or fields[0] in seen):
            errors.append("Malformed, duplicate or unexpected gate")
            continue
        name, requirement, status, evidence = fields
        seen.add(name)
        if name in EXPERIMENTAL:
            if status != "受限实验" or not requirement or evidence != "—":
                errors.append(name + ": experiment must remain explicitly limited")
            continue
        if status != "PASS" or not requirement:
            errors.append(name + ": not passed")
        if not re.fullmatch(r"sha256:[0-9a-f]{64}", evidence) or evidence[7:] in ("0"*64, digest):
            errors.append(name + ": missing independent evidence reference")
        sections = re.findall(r"^## " + re.escape(name) + r"\n\n(.*?)(?=^## |\Z)", record, re.M | re.S)
        summary = sections[0].rstrip("\n") if len(sections) == 1 else ""
        if (not summary.strip() or len(summary.splitlines()) != 1
                or evidence != "sha256:" + sha256(summary.encode()).hexdigest()):
            errors.append(name + ": missing or altered evidence summary")
    errors.extend("Missing: " + name for name in REQUIRED + EXPERIMENTAL if name not in seen)
    return errors


def verify_archive(path):
    expected = {p.relative_to(ROOT / "plugin").as_posix(): p.read_bytes()
                for p in (ROOT / "plugin").rglob("*") if p.is_file()}
    with ZipFile(path) as z:
        if sorted(z.namelist()) != sorted(expected) or any(z.read(k) != v for k,v in expected.items()):
            raise ValueError("Candidate differs from plugin source")
    return sha256(path.read_bytes()).hexdigest()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 tests/check_release.py PATH_TO_PLUGIN_ZIP")
    try:
        errors = check(RECORD.read_text(encoding="utf-8"), verify_archive(Path(sys.argv[1])))
    except (OSError, BadZipFile, ValueError) as error:
        sys.exit("BLOCKED: " + str(error))
    if errors:
        sys.exit("BLOCKED\n" + "\n".join(errors))
    print("Record and package consistent. Verify the underlying evidence and review approval before publishing.")
