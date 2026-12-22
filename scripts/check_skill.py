"""Check that the skill is complete: header, links, headings and roles.

Usage from the repository root:  python scripts/check_skill.py
Reads files only. Standard library only.
"""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"^```.*?^```", re.M | re.S)
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def slug(heading):
    """Anchor GitHub gives to a heading."""
    text = re.sub(r"[`*]", "", heading.strip().lower())
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


def anchors(path):
    text = FENCE.sub("", path.read_text(encoding="utf-8"))
    return {slug(h) for h in re.findall(r"^#{1,6} (.+)$", text, re.M)}


def main():
    errors = []
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    head = re.match(r"---\nname: ([a-z0-9-]{1,64})\ndescription: (.{1,1024})\n---\n", skill)
    if not head:
        errors.append("SKILL.md: invalid header (name, or a one-line description up to 1024 characters)")

    pages = [ROOT / "SKILL.md", ROOT / "README.md",
             *sorted(p for d in ("references", "prompts", "templates") for p in (ROOT / d).glob("*.md"))]
    links = 0
    for page in pages:
        for target in LINK.findall(FENCE.sub("", page.read_text(encoding="utf-8"))):
            if target.startswith(("http://", "https://")):
                continue
            links += 1
            name, _, anchor = target.partition("#")
            file = (page.parent / name).resolve() if name else page
            if not file.exists():
                errors.append(f"{page.relative_to(ROOT)}: missing {target}")
            elif anchor and anchor not in anchors(file):
                errors.append(f"{page.relative_to(ROOT)}: no heading for {target}")

    guides = [p for p in pages if p.parent != ROOT]
    for p in guides:
        if str(p.relative_to(ROOT).as_posix()) not in skill:
            errors.append(f"SKILL.md does not mention {p.relative_to(ROOT).as_posix()}")

    roles = [r["id"] for r in json.loads((ROOT / "team.json").read_text(encoding="utf-8"))["roles"]]
    profiles = re.findall(r"^\*\*`([a-z-]+)`\*\*", (ROOT / "references" / "roles.md").read_text(encoding="utf-8"), re.M)
    if sorted(roles) != sorted(profiles):
        errors.append(f"team.json and references/roles.md differ: {sorted(set(roles) ^ set(profiles))}")

    for e in errors:
        print("ERROR", e)
    if not errors:
        print(f"PASS {len(guides)} guides {links} links {len(roles)} roles")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
