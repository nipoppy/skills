#!/usr/bin/env python3
"""Print the input, output and container changes between two Boutiques descriptors."""

import argparse
import json
from pathlib import Path

# Text-only fields, ignored when comparing inputs and outputs.
IGNORED_FIELDS = {"name", "description"}


def _by_id(descriptor: dict, key: str) -> dict[str, dict]:
    """Map the ``id`` of each entry of ``descriptor[key]`` to the entry."""
    return {entry["id"]: entry for entry in descriptor.get(key, [])}


def _value(entry: dict, field: str):
    # An absent boolean field means false, e.g. "optional".
    value = entry.get(field)
    return None if value is False else value


def _field_changes(old: dict, new: dict) -> list[str]:
    """Return one line per field that differs between ``old`` and ``new``."""
    lines = []
    for field in sorted((old.keys() | new.keys()) - IGNORED_FIELDS):
        if _value(old, field) != _value(new, field):
            lines.append(
                f"    {field}: {json.dumps(old.get(field))} -> "
                f"{json.dumps(new.get(field))}"
            )
    return lines


def diff_entries(old: dict, new: dict, key: str) -> list[str]:
    """Return the added, removed and changed entries of ``key`` as text lines."""
    old_entries = _by_id(old, key)
    new_entries = _by_id(new, key)
    lines = []
    for entry_id in sorted(new_entries.keys() - old_entries.keys()):
        entry = new_entries[entry_id]
        required = "optional" if entry.get("optional") else "REQUIRED"
        lines.append(f"+ {entry_id} ({required}, {entry.get('type', 'file')})")
    for entry_id in sorted(old_entries.keys() - new_entries.keys()):
        lines.append(f"- {entry_id}")
    for entry_id in sorted(old_entries.keys() & new_entries.keys()):
        changes = _field_changes(old_entries[entry_id], new_entries[entry_id])
        if changes:
            lines.append(f"~ {entry_id}")
            lines.extend(changes)
    return lines


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("old", type=Path, help="Descriptor of the reference version.")
    parser.add_argument("new", type=Path, help="Descriptor of the new version.")
    args = parser.parse_args()

    old = json.loads(args.old.read_text())
    new = json.loads(args.new.read_text())
    for key in ("inputs", "output-files"):
        print(f"## {key}")
        print("\n".join(diff_entries(old, new, key)) or "No changes")
    if old.get("container-image") != new.get("container-image"):
        print("## container-image")
        print(
            f"{json.dumps(old.get('container-image'))} -> "
            f"{json.dumps(new.get('container-image'))}"
        )


if __name__ == "__main__":
    main()
