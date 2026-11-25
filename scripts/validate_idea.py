"""Check that an Idea Builder specification contains the required sections."""

import argparse
from pathlib import Path
import re

SECTIONS = (
    "Problem, users and outcomes",
    "MVP requirements",
    "Exclusions and future enhancements",
    "Input contract",
    "Output contract",
    "Feasibility and technology",
    "Complexity, cost and risks",
    "Acceptance and evaluation",
    "Assumptions and open decisions",
)


def section_errors(markdown, expected):
    """Return missing, empty, or duplicate section errors."""
    parts = re.split(r"^## ([^\n]+)$", markdown, flags=re.MULTILINE)
    sections = {}
    errors = []
    for heading, body in zip(parts[1::2], parts[2::2]):
        if heading in sections:
            errors.append(f"Duplicate section: {heading}")
        sections[heading] = body
    for heading in expected:
        if heading not in sections:
            errors.append(f"Missing section: {heading}")
        elif not re.sub(r"<!--.*?-->", "", sections[heading], flags=re.DOTALL).strip():
            errors.append(f"Empty section: {heading}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("specification", type=Path)
    args = parser.parse_args()
    try:
        errors = section_errors(args.specification.read_text(encoding="utf-8"), SECTIONS)
    except (OSError, UnicodeError) as error:
        parser.exit(1, f"{error}\n")
    if errors:
        parser.exit(1, "\n".join(errors) + "\n")
    print(f"{args.specification}: all {len(SECTIONS)} required sections present")


if __name__ == "__main__":
    main()
