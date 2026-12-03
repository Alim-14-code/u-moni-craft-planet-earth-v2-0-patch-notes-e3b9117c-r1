"""Planet Earth v2.0 Patch Notes - R1 entry.

Writes one dry, changelog-voiced patch note to /output/entry.txt.
Stdlib only; no network, no randomness: the same line every run.
"""

import os

# The line: a "known issue" in changelog voice. The 6,371 km figure is
# Earth's real mean radius, recast as the migration's blocker — the joke
# is the number, so it stays exact and the rest of the line stays dry.
ENTRY = (
    "Known issue: Earth's core still runs on legacy magma; "
    "migration is blocked by 6,371 km of technical debt."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
