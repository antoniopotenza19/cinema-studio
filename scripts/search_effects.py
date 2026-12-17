"""Search the cinematography and effects catalog (effects/effects.csv).

Usage from the repository root:
    python scripts/search_effects.py gaze
    python scripts/search_effects.py "rack focus"
    python scripts/search_effects.py --check

Every word in a query must appear in the same entry (case and accents ignored).
Standard library only.
"""
from pathlib import Path
import csv
import sys
import unicodedata

CATALOG = Path(__file__).resolve().parents[1] / "effects" / "effects.csv"
FIELDS = ["category", "technique", "intent", "direction", "check"]


def normal(s):
    """Lowercase and strip accents so searches match loosely."""
    return "".join(c for c in unicodedata.normalize("NFD", s.casefold()) if not unicodedata.combining(c))


def load():
    """Read the catalog and validate it: five non-empty fields, unique technique names."""
    with CATALOG.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            raise ValueError(f"Unexpected header in {CATALOG.name}: {reader.fieldnames}")
        rows = list(reader)
    if not rows:
        raise ValueError(f"{CATALOG.name} is empty")
    seen = set()
    for line, row in enumerate(rows, start=2):
        if not all((row[k] or "").strip() for k in FIELDS):
            raise ValueError(f"{CATALOG.name}:{line} has an empty field")
        key = normal(row["technique"])
        if key in seen:
            raise ValueError(f"{CATALOG.name}:{line} duplicate technique {row['technique']!r}")
        seen.add(key)
    return rows


def main():
    args = sys.argv[1:]
    if not args or args in (["-h"], ["--help"]):
        print(__doc__.strip())
        return 0
    rows = load()
    if args == ["--check"]:
        print(f"{len(rows)} valid entries")
        return 0
    terms = normal(" ".join(args)).split()
    hits = [r for r in rows if all(t in normal(" ".join(r.values())) for t in terms)]
    for r in hits:
        print(*(r[k] for k in FIELDS), sep=" · ")
    if not hits:
        print("No matches. Try a single word.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
