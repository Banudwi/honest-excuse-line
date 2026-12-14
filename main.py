"""No Surprises Monday — make.fun honest-excuse one-liner.

Draft candidates considered:
A. Six years of telling my wife "just ten more minutes" at 9pm;
   she finally believed me and I finished her crossword instead
   of the report, which she then framed as evidence.
B. Three years of the boss ending Fridays with "no surprises
   Monday"; the report broke late Friday, I fixed it all weekend
   instead of flagging it, and sent last week's numbers.
C. Two years of my daughter asking "are you done yet?" nightly;
   I said yes to hear her cheer and never reopened the report.

Draft gate (batch16/17/18 lessons): long duration from a named
relationship (years, not "three times"), words actually spoken
in the scene (quoted speech), and an irreversible consequence
in the final clause. Candidate B is chosen: the boss's own
Friday phrase causes the silence, and the wrong file is already
with the client. Not the first stock idea (traffic / sick pet /
forgot); one scene, one speaker, no explanation after the turn.
"""

import os

ENTRY = (
    "Sorry — for three years you've ended Fridays with 'no "
    "surprises Monday,' so when the report broke at 4:58 I "
    "fixed it all weekend instead of telling you. It's "
    "flawless, it's last week's numbers, and I already sent "
    "it to the client."
)


def validate_entry(entry, max_chars):
    """Check the bounty gate: one line, 1..max_chars characters."""
    if not 1 <= len(entry) <= max_chars:
        raise ValueError(f"entry length {len(entry)} outside 1..{max_chars}")
    if "\n" in entry:
        raise ValueError("entry must be one line")


def main():
    validate_entry(ENTRY, 280)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, gate 1-280)")


if __name__ == "__main__":
    main()
