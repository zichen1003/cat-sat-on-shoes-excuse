"""Write the cat-on-shoes lateness excuse to /output/entry.txt.

The excuse escalates in three beats:
1. the cat claims both shoes as heated slippers,
2. she falls asleep in them, making them legally hers, and
3. moving her would break the household peace treaty.
The apology up front keeps it usable as an actual excuse,
while the treaty payoff is what makes it funny.
"""

import os
import stat
from pathlib import Path

MAX_CHARS = 159

APOLOGY = "Sorry I'm late"
CLAIM = "my cat claimed both shoes as heated slippers"
ESCALATION = "fell asleep in them"
PAYOFF = "moving her breaks our 7 a.m. peace treaty"
# The kicker reframes the delay as diplomacy, not laziness:
# the cat holds all the leverage and knows it.
KICKER = "she won't negotiate"

LINE = f"{APOLOGY}: {CLAIM}, {ESCALATION}, and {PAYOFF} — {KICKER}."


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"excuse must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be exactly one line")
    if line != line.strip() or "  " in line:
        raise ValueError("excuse must not contain stray whitespace")
    return line


def candidate_paths() -> list[Path]:
    """Grader output first, then a local fallback for manual runs."""
    paths = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        paths.append(Path(configured) / "entry.txt")
    paths.append(Path("/output/entry.txt"))
    paths.append(Path.cwd() / "output" / "entry.txt")
    seen: set[Path] = set()
    unique = []
    for path in paths:
        if path not in seen:
            seen.add(path)
            unique.append(path)
    return unique


def main() -> Path:
    line = validate(LINE)
    last_error: OSError | None = None
    for target in candidate_paths():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line + "\n", encoding="utf-8")
        except OSError as error:
            last_error = error
            continue
        # The grader reads /output as a different user; keep it readable.
        target.chmod(
            stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH
        )
        return target
    raise OSError("could not write entry.txt") from last_error


if __name__ == "__main__":
    main()
