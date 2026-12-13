"""One Line: The Funniest Excuse for Being Late — make.fun entry.

Pure Python standard library. Writes one line, a deadpan excuse for
being late, to /output/entry.txt. Deterministic: the same line on
every run, no randomness, no network, no input files.

The line (102 characters, gate is 1-200) was picked from the
candidates in DRAFTS.md: it is specific (a pigeon, a croissant, this
morning), absurd (a rivalry with a bird), and deadpan — the speaker
treats losing breakfast to a pigeon as a contest of honour and ends
on the insult that lands the joke: the bird has no job.
"""

import os

LINE = (
    "Sorry I'm late — a pigeon stole my croissant, and I refused "
    "to lose the morning to a bird with no job."
)


def check_line(line: str) -> None:
    """Guard the brief's hard limits before anything is written.

    One line of 1-200 characters of UTF-8 text, not only whitespace —
    if a future edit breaks the gate, fail loudly instead of silently
    entering an ineligible line.
    """
    assert line == line.strip() and "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 200, "must fit the 1-200 character gate"
    assert line.strip(), "must not be only whitespace"
    # The brief's winning shape: a specific absurd culprit, a concrete
    # stolen item, and the deadpan closing insult. Keep all three
    # anchors if the line is ever edited.
    assert "a pigeon stole my croissant" in line, "keep the specific theft"
    assert "refused to lose the morning" in line, "keep the rivalry"
    assert line.endswith("a bird with no job."), "keep the closing insult"


def main() -> None:
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
