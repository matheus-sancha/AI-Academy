"""Print or refresh the `source:` hash that ties a translation to the English file it translates.

    python source_hash.py FILE...

A translation (`<topic>.pt-BR.md`, `overview.pt-BR.md`, `<level>.pt-BR.md`, `scenario.pt-BR.md`): writes the current hash of its English file into its
front matter as `source: <hash>`, adding the front matter if there is none. Run it after updating the
translation, so `build.py --strict` accepts it again.
An English file: prints its hash and changes nothing.
"""
import re, sys
from pathlib import Path
import course


def refresh(path):
    """Set `source:` in the translation's front matter to its English file's hash. Returns (old, new)."""
    en = course.english_of(path)
    if not en.exists():
        sys.exit(f"error: {path}: no English file {en.name} next to it")
    new, text = course.source_hash(en), path.read_text(encoding="utf-8")
    old = course.front_matter(text)[0].get("source")
    if m := re.match(r"---\n(.*?)\n---\n", text, re.S):
        lines = [l for l in m[1].splitlines() if not l.startswith("source:")]
        text = "---\n" + "\n".join(lines + [f"source: {new}"]) + "\n---\n" + text[m.end():]
    else:
        text = f"---\nsource: {new}\n---\n" + text
    path.write_text(text, encoding="utf-8", newline="\n")
    return old, new


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for arg in sys.argv[1:]:
        path = Path(arg)
        if not path.is_file():
            sys.exit(f"error: {arg}: no such file")
        if course.english_of(path) is None:
            print(f"{arg}: {course.source_hash(path)}")
        else:
            old, new = refresh(path)
            print(f"{arg}: source {new}" + ("" if old == new else f" (was {old or 'missing'})"))
