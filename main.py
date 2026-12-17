"""Self-incriminating bug-report subject line for make.fun.

Brief: one funny line, written as the subject line of a software bug
report whose reporter is obviously the one at fault. Sharp, readable
in one breath, funny to a general audience, turn on the last words.

Three original candidates drafted in this session:

1. "BUG: Doorbell flags a suspicious man leaving at 7:03 daily;
   he has my keys, my coat, and my face"
   Concrete time, escalating list, confession lands on the final
   word, no tech knowledge needed. CHOSEN.
2. "BUG: Email sent my resignation at 9:00 sharp, exactly as
   scheduled during yesterday's meltdown"
   Strong and specific, but the laugh depends on workplace context
   and "meltdown" explains the joke instead of picturing it.
3. "BUG: Thermostat sets itself to 88 degrees at midnight every
   night; I live alone, and I set it"
   Clear self-incrimination, but the turn repeats the setup rather
   than escalating it, so it reads flatter than candidate 1.

The program writes the chosen line to entry.txt in the output
directory the grader provides (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

LINE = (
    "BUG: Doorbell flags a suspicious man leaving at 7:03 daily; "
    "he has my keys, my coat, and my face"
)


def check(line: str) -> str:
    """Hold the line to the gate: one line, 1 to 200 characters."""
    assert "\n" not in line, "subject line must be a single line"
    assert 1 <= len(line) <= 200, f"line is {len(line)} characters"
    return line


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(check(LINE) + "\n")


if __name__ == "__main__":
    main()
