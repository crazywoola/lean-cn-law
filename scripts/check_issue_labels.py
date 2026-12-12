"""Compare GitHub Issue Forms with a read-only list of repository labels."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

FORMS = Path(__file__).resolve().parents[1] / ".github" / "ISSUE_TEMPLATE"


def missing_labels(forms: dict[str, object], names: list[str]) -> list[str]:
    """Return diagnostics by file. GitHub label names are case-insensitive."""
    known = {name.casefold() for name in names if name.strip()}
    if not known:
        raise ValueError("empty label list; check the GitHub API response")
    if not forms:
        raise ValueError("no Issue Forms found")
    errors = []
    for filename, form in forms.items():
        if not isinstance(form, dict):
            raise ValueError(f"{filename}: expected a YAML mapping")
        labels = form.get("labels", [])
        if not isinstance(labels, list) or not all(
            isinstance(label, str) and label.strip() for label in labels
        ):
            raise ValueError(f"{filename}: labels must be a list of non-empty strings")
        for label in labels:
            if label.casefold() not in known:
                errors.append(f"{filename}: unknown label {label!r}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("labels", type=Path, help="UTF-8 text file, one label name per line")
    args = parser.parse_args()
    try:
        import yaml
    except ImportError:
        parser.error("install the optional parser with python -m pip install PyYAML")
    try:
        forms = {}
        for path in sorted(FORMS.glob("*.y*ml")):
            if path.suffix in (".yml", ".yaml") and path.stem != "config":
                with path.open(encoding="utf-8") as source:
                    forms[path.name] = yaml.safe_load(source)
        errors = missing_labels(forms, args.labels.read_text(encoding="utf-8").splitlines())
    except (OSError, ValueError, yaml.YAMLError) as exc:
        parser.error(str(exc))
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Checked {len(forms)} Issue Forms: all referenced labels exist.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
