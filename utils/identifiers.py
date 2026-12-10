"""Sequential readable IDs generated from existing records."""

import re


def next_identifier(prefix: str, existing_ids: list[str]) -> str:
    pattern = re.compile(rf"^{re.escape(prefix)}(\d+)$")
    highest = 0
    for identifier in existing_ids:
        match = pattern.fullmatch(identifier)
        if match:
            highest = max(highest, int(match.group(1)))
    return f"{prefix}{highest + 1:04d}"
