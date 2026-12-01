"""SEVERANCE PAY — a one-line game pitch for make.fun.

Writes the pitch line to /output/entry.txt (or $OUTPUT_PATH when set).
The line is exactly 139 characters: it names the game, shows the hook,
and leaves the publisher wanting to play it.
"""

import os

LINE = (
    "SEVERANCE PAY: you're the final boss's HR manager, negotiating "
    "severance for the minions the hero kills \u2014 and the hero is "
    "your next review."
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
