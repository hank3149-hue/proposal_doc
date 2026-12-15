#!/usr/bin/env python3
"""verify_repo.py — proposal_doc self-check.

Checks, in this order:
  1. required entry documents exist, and the hidden maintainer pointer is in both READMEs
  2. root timeline tables: numbering, descending order, submit dates, folder + link existence
  3. README.md and README.ko.md are structurally identical (same numbers, same links)
  4. PDF detail table: numbers exist in the timeline, links resolve
  5. every numbered folder README starts with its own number
  6. CHANGELOG.md parses and its "next number" matches max+1
  7. personal-data scan over tracked Markdown files

Usage:
    python3 .github/verify_repo.py            # local check
    python3 .github/verify_repo.py --remote   # also check link targets against the pushed tree

Exit code 0 = all checks passed, 1 = at least one failure.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TIMELINE_HEADINGS = ("## Full timeline", "## 전체 타임라인")
# The detail table heading carries the number of PDF proposals, which grows with the archive
# ("The 12 PDF proposals in detail" → "The 13 …"), so it is matched by pattern, not by literal.
DETAIL_HEADING_RE = re.compile(r"^## (?:The \d+ PDF proposals in detail|PDF 제안서 \d+종)")
REQUIRED = [
    "README.md",
    "README.ko.md",
    ".github/REPO_GUIDE.md",
    ".github/CHANGELOG.md",
]
POINTER = "MAINTAINER_GUIDE"
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}\*?$")
LINK_RE = re.compile(r"\]\(([^)]+)\)")
COMPAT_FOLDER = "02-meta-instagram-threads"

failures: list[str] = []
warnings: list[str] = []


def fail(msg: str) -> None:
    failures.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def read(path: str) -> str | None:
    p = ROOT / path
    if not p.is_file():
        return None
    return p.read_text(encoding="utf-8", errors="replace")


def table_rows(text: str, headings: tuple[str, ...], pattern: re.Pattern | None = None) -> list[list[str]]:
    """Return data rows (cells) of the first table under one of these headings."""
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if any(line.startswith(h) for h in headings) or (pattern is not None and pattern.match(line)):
            start = i + 1
            break
    if start is None:
        return []
    rows: list[list[str]] = []
    seen_header = False
    for line in lines[start:]:
        if line.startswith("## "):
            break
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if not seen_header:
            seen_header = True          # header row
            continue
        if all(set(c) <= set("-: ") for c in cells):
            continue                    # separator row
        rows.append(cells)
    return rows


def rel_links(cells: list[str]) -> list[str]:
    out = []
    for raw in LINK_RE.findall(" ".join(cells)):
        raw = raw.strip()
        if raw.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path = raw.split("#", 1)[0].lstrip("./")
        if path:
            out.append(path)
    return out


def numbered_folders() -> dict[int, str]:
    found: dict[int, str] = {}
    for p in sorted(ROOT.iterdir()):
        if not p.is_dir():
            continue
        m = re.match(r"^(\d{2,3})-(.+)$", p.name)
        if not m:
            continue
        n = int(m.group(1))
        if p.name == COMPAT_FOLDER:
            continue
        if n in found:
            fail(f"[structure] duplicate folder number {n:02d}: {found[n]} / {p.name}")
        found[n] = p.name
    return found


def check_entries() -> None:
    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            fail(f"[structure] missing required file: {rel}")
    for rel in ("README.md", "README.ko.md"):
        text = read(rel) or ""
        if POINTER not in text:
            fail(f"[rules] hidden maintainer pointer {POINTER} missing from {rel}")


def check_timeline(rel: str) -> list[int]:
    text = read(rel)
    if text is None:
        return []
    rows = table_rows(text, TIMELINE_HEADINGS)
    if not rows:
        fail(f"[table] no timeline table found in {rel}")
        return []

    nums: list[int] = []
    for row in rows:
        if len(row) < 2:
            continue
        m = re.match(r"^(\d{1,3})$", row[0])
        if not m:
            continue
        n = int(m.group(1))
        nums.append(n)
        if not DATE_RE.match(row[1]):
            fail(f"[table] {rel}: row {n} has no YYYY-MM-DD submission date ({row[1]!r})")

        folder = numbered_folders().get(n)
        if folder is None:
            fail(f"[table] {rel}: row {n} has no matching NN-slug folder")
        else:
            if not (ROOT / folder / "README.md").is_file():
                fail(f"[table] {rel}: row {n} folder {folder} has no README.md")

        for link in rel_links(row):
            if not (ROOT / link).exists():
                fail(f"[table] {rel}: row {n} links to a missing path: {link}")

    if nums != sorted(nums, reverse=True):
        fail(f"[table] {rel}: rows are not in descending number order (newest must be on top)")
    dupes = {n for n in nums if nums.count(n) > 1}
    for n in sorted(dupes):
        fail(f"[table] {rel}: number {n} appears {nums.count(n)} times in the timeline")
    missing = sorted(set(range(1, (max(nums) if nums else 0) + 1)) - set(nums))
    if missing:
        warn(f"[table] {rel}: numbers missing from the timeline: {missing}")
    return nums


def check_twins(owned: dict[str, list[int]]) -> None:
    en = owned.get("README.md", [])
    ko = owned.get("README.ko.md", [])
    if en != ko:
        fail("[table] README.md and README.ko.md timelines differ in numbers or order")

    def targets(rel: str) -> list[str]:
        text = read(rel) or ""
        return [link for row in table_rows(text, TIMELINE_HEADINGS) for link in rel_links(row)]

    if targets("README.md") != targets("README.ko.md"):
        fail("[table] README.md and README.ko.md timelines link to different files")


def check_detail(rel: str, timeline: list[int]) -> None:
    text = read(rel)
    if text is None:
        return
    rows = table_rows(text, (), DETAIL_HEADING_RE)
    nums = []
    for row in rows:
        m = re.match(r"^(\d{1,3})$", row[0]) if row else None
        if not m:
            continue
        n = int(m.group(1))
        nums.append(n)
        if n not in timeline:
            fail(f"[table] {rel}: detail table number {n} is not in the timeline")
        for link in rel_links(row):
            if not (ROOT / link).exists():
                fail(f"[table] {rel}: detail row {n} links to a missing path: {link}")
    if nums != sorted(nums, reverse=True):
        fail(f"[table] {rel}: detail table is not in descending order")


def check_folder_headers() -> None:
    for n, folder in numbered_folders().items():
        text = read(f"{folder}/README.md")
        if text is None:
            fail(f"[structure] {folder}: missing README.md")
            continue
        first = next((ln.strip() for ln in text.splitlines() if ln.strip()), "")
        if not first.startswith(f"# {n:02d}") and not first.startswith(f"# {n}"):
            fail(f"[structure] {folder}/README.md: first heading does not start with '# {n:02d}': {first[:60]!r}")


def check_changelog(max_num: int) -> None:
    text = read(".github/CHANGELOG.md")
    if text is None:
        return
    m = re.search(r"\*\*다음 번호\*\*\s*\|\s*\*\*(\d+)\*\*", text)
    if not m:
        m = re.search(r"다음 번호[^\n]*?(\d{1,3})", text)
    if not m:
        warn("[changelog] could not find the next-number field")
    elif int(m.group(1)) != max_num + 1:
        fail(f"[changelog] next number says {m.group(1)} but max folder number + 1 is {max_num + 1}")

    rows = table_rows(text, ("## 변경 기록", "## Changelog"))
    if not rows:
        fail("[changelog] no changelog table found")
        return
    if not DATE_RE.match(rows[0][0]):
        fail(f"[changelog] the top row does not start with a date: {rows[0][0]!r}")
    for row in rows:
        if len(row) < 4:
            fail(f"[changelog] row has {len(row)} columns, expected 4: {row[:2]}")


SENSITIVE = [
    (re.compile(r"01[016789][\s.\-]?\d{3,4}[\s.\-]?\d{4}"), "mobile phone number"),
    (re.compile(r"\+82[\s.\-]?\d"), "international phone number"),
    (re.compile(r"\b\d{6}[\s\-]?[1-4]\d{6}\b"), "resident registration number"),
    (re.compile(r"C:\\\\?Users", re.IGNORECASE), "Windows user path"),
    (re.compile(r"(?<![\w.])/(Users|home)/[A-Za-z]"), "POSIX home path"),
    (re.compile(r"\b(?:ghp|gho|ghs|ghu)_[A-Za-z0-9]{20,}\b|\bgithub_pat_[A-Za-z0-9_]{20,}\b"), "GitHub token"),
    (re.compile(r"\b(?:sk|pk)_(?:live|test)_[A-Za-z0-9]{10,}\b"), "payment API key"),
    (re.compile(r"\bxox[bpas]-[A-Za-z0-9-]{10,}\b"), "chat platform token"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "cloud access key"),
    (re.compile(r"\b(?:\d[ -]?){13,19}\b"), "card-like long number"),
    (re.compile(r"\b\d{4}-\d{4}-\d{4}-\d{4}\b"), "device identifier"),
]


def tracked_markdown() -> list[Path]:
    try:
        out = subprocess.run(
            ["git", "ls-files", "*.md"], cwd=ROOT, capture_output=True, text=True, check=True
        ).stdout
        return [ROOT / p for p in out.splitlines() if p]
    except Exception:
        return sorted(ROOT.rglob("*.md"))


def check_sensitive() -> None:
    for path in tracked_markdown():
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        in_fence = False
        for lineno, line in enumerate(text.splitlines(), 1):
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue  # command examples and pattern illustrations are not data
            for pattern, label in SENSITIVE:
                if pattern.search(line):
                    fail(f"[security] {path.relative_to(ROOT)}:{lineno}: possible {label}")


def check_remote() -> None:
    try:
        repo = subprocess.run(
            ["gh", "repo", "view", "--json", "nameWithOwner", "-q", ".nameWithOwner"],
            cwd=ROOT, capture_output=True, text=True, check=True,
        ).stdout.strip()
        tree = subprocess.run(
            ["gh", "api", f"repos/{repo}/git/trees/main?recursive=1", "--jq", ".tree[].path"],
            cwd=ROOT, capture_output=True, text=True, check=True,
        ).stdout.splitlines()
    except Exception as exc:  # noqa: BLE001
        warn(f"[remote] could not read the pushed tree: {exc}")
        return
    remote = set(tree)
    checked = 0
    for rel in ("README.md", "README.ko.md"):
        text = read(rel) or ""
        for row in table_rows(text, TIMELINE_HEADINGS):
            for link in rel_links(row):
                checked += 1
                if link not in remote:
                    fail(f"[remote] {rel}: {link} is not in the pushed tree")
    for rel in REQUIRED:
        if rel not in remote:
            fail(f"[remote] {rel} is not in the pushed tree")
    print(f"  remote: {checked} link targets checked against the pushed tree")


def main() -> int:
    remote = "--remote" in sys.argv
    print("verify_repo — proposal_doc")
    check_entries()

    folders = numbered_folders()
    print(f"  numbered folders: {len(folders)} (max {max(folders) if folders else 0})")

    owned = {rel: check_timeline(rel) for rel in ("README.md", "README.ko.md")}
    check_twins(owned)
    for rel, nums in owned.items():
        check_detail(rel, nums)
    check_folder_headers()

    if folders:
        check_changelog(max(folders))
        in_table = set(owned.get("README.md", []))
        extra = sorted(set(folders) - in_table)
        if extra:
            warn(f"[table] numbered folders absent from the timeline: {extra}")

    check_sensitive()
    if remote:
        check_remote()

    for w in warnings:
        print(f"  WARN  {w}")
    for f in failures:
        print(f"  FAIL  {f}")
    print(f"\n{'FAILED' if failures else 'OK'} — {len(failures)} failure(s), {len(warnings)} warning(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
