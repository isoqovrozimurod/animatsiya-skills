"""Builds a ZIP of every skill for claude.ai (Customize > Skills > Upload).
Har bir skilldan claude.ai uchun ZIP yasaydi.

Usage / Ishlatish:
    python tools/claude-ai-zip.py                 # every skill -> dist/<name>.zip
    python tools/claude-ai-zip.py gsap-core animate
    python tools/claude-ai-zip.py --max 1024      # change the description limit

claude.ai requires one folder inside the ZIP (named after the skill), name <= 64
characters and description <= 200 characters. A longer description is shortened
at a word boundary in the ZIP copy only; the file in the repo is not changed.
"""
import argparse
import json
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
SKIP_DIRS = {"__pycache__", "node_modules", ".git", ".venv", "venv"}


def read_description(frontmatter: str) -> str:
    lines = frontmatter.split("\n")
    for i, line in enumerate(lines):
        m = re.match(r"^description:\s*(.*)$", line)
        if not m:
            continue
        value = m.group(1).strip()
        if value in ("|", ">", "|-", ">-", "|+", ">+"):
            block = []
            for nxt in lines[i + 1:]:
                if nxt and not nxt[0].isspace():
                    break
                block.append(nxt.strip())
            return " ".join(x for x in block if x)
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
            value = value[1:-1]
        return value
    return ""


def replace_description(frontmatter: str, new: str) -> str:
    out, skipping = [], False
    for line in frontmatter.split("\n"):
        if skipping:
            if line and not line[0].isspace():
                skipping = False
            else:
                continue
        m = re.match(r"^description:\s*(.*)$", line)
        if m:
            out.append("description: " + json.dumps(new, ensure_ascii=False))
            skipping = m.group(1).strip() in ("|", ">", "|-", ">-", "|+", ">+")
            continue
        out.append(line)
    return "\n".join(out)


def shorten(text: str, limit: int) -> str:
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    cut = text[: limit - 1].rsplit(" ", 1)[0].rstrip(" ,;:-")
    return cut + "…"


def build(name: str, limit: int, dist: str) -> str:
    folder = os.path.join(SKILLS, name)
    raw = open(os.path.join(folder, "SKILL.md"), encoding="utf-8").read().replace("\r\n", "\n")
    m = re.match(r"---\n(.*?)\n---\n?", raw, re.S)
    if not m:
        return f"{name}: no SKILL.md frontmatter, skipped"
    fm, body = m.group(1), raw[m.end():]
    desc = read_description(fm)
    note = ""
    if len(desc) > limit:
        fm = replace_description(fm, shorten(desc, limit))
        note = f" (description {len(desc)} -> {limit} characters)"
    skill_md = f"---\n{fm}\n---\n{body}"
    path = os.path.join(dist, f"{name}.zip")
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for base, dirs, files in os.walk(folder):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for f in files:
                full = os.path.join(base, f)
                arc = os.path.join(name, os.path.relpath(full, folder)).replace(os.sep, "/")
                if arc == f"{name}/SKILL.md":
                    z.writestr(arc, skill_md)
                else:
                    z.write(full, arc)
    return f"{name}.zip{note}"


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("names", nargs="*", help="skill names (empty = all)")
    p.add_argument("--max", type=int, default=200, help="description limit")
    p.add_argument("--out", default=os.path.join(ROOT, "dist"))
    a = p.parse_args()
    names = a.names or sorted(
        d for d in os.listdir(SKILLS) if os.path.isfile(os.path.join(SKILLS, d, "SKILL.md"))
    )
    os.makedirs(a.out, exist_ok=True)
    for n in names:
        if not os.path.isfile(os.path.join(SKILLS, n, "SKILL.md")):
            print(f"{n}: no such skill", file=sys.stderr)
            continue
        print(build(n, a.max, a.out))
    print(f"\nDone: {a.out}")


if __name__ == "__main__":
    main()
