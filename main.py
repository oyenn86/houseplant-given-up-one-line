"""One Line From a Houseplant That Has Given Up — one-line entry for make.fun.

Writes the chosen line to /output/entry.txt (UTF-8, one line, no trailing
newline), per the bounty format: 1-160 characters, no explanation.
"""
from pathlib import Path

# Final pick after scoring 5 candidates against the published judge brief
# (see analisis.md): explicit surrender, specific grievances (moved from the
# window, second vacation, third dropped leaf), deadpan, 106 characters.
LINE = "Don't move me back to the window now; I gave up during your second vacation, around my third dropped leaf."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
