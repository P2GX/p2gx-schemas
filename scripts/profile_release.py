"""Count how the columns of released files are filled, for the documentation pages.

Usage: python scripts/profile_release.py "HPO v2026-12-09" phenotype.hpoa genes_to_disease.txt

Updates the entries of the given files in docs/templates-linkml/release_profile.jinja2,
which the documentation templates import.
"""

import json
import sys
from collections import Counter
from pathlib import Path

from linkml_runtime import SchemaView

from p2gx_schemas.validate import FILE_TYPES, columns

OUTPUT = Path(__file__).parents[1] / "docs" / "templates-linkml" / "release_profile.jinja2"
BEFORE, AFTER = "{# Written by scripts/profile_release.py #}\n{% set profile = ", " %}\n"


def profile(path: Path, release: str) -> tuple[str, dict]:
    """Return the row class of a file and its counts."""
    with path.open(encoding="utf-8", newline="\n") as handle:
        rows = (line.rstrip("\n").split("\t") for line in handle if not line.startswith("#"))
        names = next(rows)
        file_type = next(t for group in FILE_TYPES.values() for t in group.values() if columns(t) == names)
        view = SchemaView(str(file_type.schema_path))
        enums = {
            i: name
            for i, name in enumerate(names)
            if view.induced_slot(name, file_type.row_class).range in view.all_enums()
        }
        total, filled = 0, Counter()
        values = {name: Counter() for name in enums.values()}
        for row in rows:
            total += 1
            filled.update(name for name, cell in zip(names, row) if cell)
            for i, name in enums.items():
                if row[i]:
                    values[name][row[i]] += 1
    return file_type.row_class, {
        "release": release,
        "rows": total,
        "filled": {name: filled[name] for name in names},
        "values": {name: dict(counter.most_common()) for name, counter in values.items()},
    }


def main() -> None:
    """Update the profile with the files on the command line."""
    release, *paths = sys.argv[1:]
    result = {}
    if OUTPUT.exists():
        result = json.loads(OUTPUT.read_text().removeprefix(BEFORE).removesuffix(AFTER))
    result.update(profile(Path(path), release) for path in paths)
    OUTPUT.write_text(BEFORE + json.dumps(dict(sorted(result.items())), indent=2) + AFTER)


if __name__ == "__main__":
    main()
