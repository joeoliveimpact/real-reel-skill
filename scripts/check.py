#!/usr/bin/env python3
"""Checks the Real Reel Skill repo. Stdlib only.

    python scripts/check.py           run every check, exit 1 on any failure
    python scripts/check.py --zip     rebuild real-reel-skill.zip from skills/real-reel-skill/
    python scripts/check.py --links   also load every link in README.md and CREDITS.md
"""
import json
import re
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "real-reel-skill"
METHODS = ("angles", "hook", "viral", "polarize", "rehooks")
KEYS = {"name", "description", "license", "compatibility", "metadata"}
TOOL_NAMES = ("Bash", "PowerShell", "Glob", "Grep", "WebFetch", "NotebookEdit")
DASHES = (chr(0x2013), chr(0x2014))
ZIP = ROOT / "real-reel-skill.zip"


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, text
    keys = dict(re.findall(r"^([A-Za-z0-9_-]+):\s*(.*)$", m.group(1), re.M))
    return keys, text[m.end():]


def problems():
    out = []
    skill_md = SKILL / "SKILL.md"
    files = [skill_md] + [SKILL / "references" / f"{n}.md" for n in METHODS]
    for f in files:
        if not f.is_file():
            out.append(f"missing: {f.relative_to(ROOT)}")
    if out:
        return out
    text = skill_md.read_bytes().decode("utf-8")
    keys, body = frontmatter(text)
    if keys is None:
        return ["SKILL.md: no frontmatter"]
    if set(keys) - KEYS:
        out.append(f"SKILL.md: frontmatter keys not allowed: {sorted(set(keys) - KEYS)}")
    if keys.get("name") != "real-reel-skill":
        out.append("SKILL.md: name must be real-reel-skill")
    desc = keys.get("description", "").strip("'\"")
    if not desc or len(desc) > 1024:
        out.append("SKILL.md: description missing or over 1024 characters")
    if re.search(r"\b(captions?|posts?)\b", desc, re.I):
        out.append("SKILL.md: description mentions captions or posts, which are out of scope")
    if len(body.encode("utf-8")) / 4 >= 5000:
        out.append("SKILL.md: body is 5,000 tokens or more")
    for n in METHODS:
        if f"references/{n}.md" not in body:
            out.append(f"SKILL.md: never points to references/{n}.md")
    for f in sorted(SKILL.rglob("*.md")) + [ROOT / "README.md", ROOT / "CREDITS.md"]:
        t = f.read_bytes().decode("utf-8")
        rel = f.relative_to(ROOT).as_posix()
        if "\r" in t:
            out.append(f"{rel}: CRLF line endings")
        if any(d in t for d in DASHES):
            out.append(f"{rel}: em or en dash")
        if f.suffix == ".md" and f.is_relative_to(SKILL):
            for name in TOOL_NAMES:
                if re.search(rf"\b{name}\b", t):
                    out.append(f"{rel}: names the tool {name}")
    for m in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"):
        try:
            data = json.loads((ROOT / m).read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            out.append(f"{m}: {e}")
            continue
        if data.get("name") != "real-reel-skill":
            out.append(f"{m}: name must be real-reel-skill")
    return out


def zip_entries():
    """(archive name, bytes) for every file in the skill folder, in a fixed order."""
    return [(p.relative_to(SKILL.parent).as_posix(), p.read_bytes())
            for p in sorted(SKILL.rglob("*")) if p.is_file()]


def build_zip():
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in zip_entries():
            info = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            info.external_attr = 0o644 << 16
            z.writestr(info, data, zipfile.ZIP_DEFLATED)


def zip_problems():
    if not ZIP.is_file():
        return ["real-reel-skill.zip is missing: run python scripts/check.py --zip"]
    with zipfile.ZipFile(ZIP) as z:
        inside = sorted((n, z.read(n)) for n in z.namelist())
    if inside != sorted(zip_entries()):
        return ["real-reel-skill.zip does not match skills/real-reel-skill/: run python scripts/check.py --zip"]
    return []


def links():
    out = []
    for f in ("README.md", "CREDITS.md"):
        for url in sorted(set(re.findall(r"https?://[^\s)>`]+", (ROOT / f).read_text(encoding="utf-8")))):
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            try:
                with urllib.request.urlopen(req, timeout=20) as r:
                    code = r.status
            except Exception as e:  # any failure is a broken link
                code = getattr(e, "code", e)
            if code != 200:
                out.append(f"{f}: {url} -> {code}")
    return out


if __name__ == "__main__":
    if "--zip" in sys.argv:
        build_zip()
    found = problems() + zip_problems() + (links() if "--links" in sys.argv else [])
    for p in found:
        print("FAIL", p)
    print("ok" if not found else f"{len(found)} problem(s)")
    sys.exit(1 if found else 0)
